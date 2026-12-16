"""Verify headline metrics against scored episodes, using only Python's standard library."""
import csv
import hashlib
import json
import math
import re
import statistics
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path

BASE = Path(__file__).resolve().parent
SPEED = BASE / 'budget-memory'


def read_csv(path):
    with (BASE / path).open(encoding='utf-8-sig', newline='') as handle:
        return list(csv.DictReader(handle))


def check(ok, message):
    if not ok:
        raise ValueError(message)


def equal(actual, expected, label):
    check(actual == expected, f'{label}: {actual!r} != {expected!r}')


def verify_model_results():
    trials = read_csv('data/zero_shot_397b/trials.csv')
    equal(len(trials), 180, 'zero-shot count')
    equal(len({(r['round'], r['trial'], r['task']) for r in trials}), 180, 'distinct trials')
    equal(sorted(Counter(r['task'] for r in trials).values()), [30]*6, 'trials per task')
    equal(sum(r['success'] == 'True' for r in trials), 47, 'zero-shot successes')
    equal(sum(int(r['unscored_starts']) for r in trials), 247, 'unscored starts')
    paired = read_csv('data/libero_finetune/tcp_vs_frame_136220/episodes.csv')
    groups = defaultdict(dict)
    for r in paired:
        key = r['seed'], r['task'], r['state']
        check(key not in groups[r['branch']], 'duplicate LIBERO episode')
        groups[r['branch']][key] = r['success']
    equal(set(groups), {'frame','tcp','official'}, 'LIBERO branches')
    for branch, successes in [('official',439), ('frame',382), ('tcp',367)]:
        equal(len(groups[branch]), 480, branch)
        equal(groups[branch].keys(), groups['official'].keys(), branch + ' episode keys')
        equal(sum(v == 'True' for v in groups[branch].values()), successes, branch)
    official = read_csv('data/libero_finetune/official_480/episodes.csv')
    equal(len(official), 480, 'official episode count')
    check(all(groups['official'][r['seed'], r['task_id'], r['init_state']] == r['success']
              for r in official), 'official outcomes do not match')
    print('Isaac 47/180. LIBERO-Spatial official 439, frame 382, TCP 367 of 480 paired episodes.')


def verify_speed(wave):
    folder = SPEED / f'wave{wave}'
    protocol = json.loads((folder / 'protocol.json').read_text())
    rows = read_csv(folder / 'all_trials.csv')
    master = {r['condition']:r for r in read_csv(folder / 'master_pareto.csv')}
    groups = defaultdict(list)
    equal(len(master), 15 + 3*(wave-4), 'number of policies')
    equal(len(rows), 3*len(master), 'number of speed trials')
    for r in rows:
        tag = (r['condition'], r['seed'])
        groups[r['condition']].append(r)
        elapsed = float(r['total_wall_s'])
        check(math.isclose(elapsed, float(r['sim_wall_s']) + float(r['inference_s']), abs_tol=1e-5), tag)
        equal(int(r['success']), int(r['lift'])*int(r['place']), tag)
        equal(int(r['within_120s']), int(elapsed <= 120), tag)
    equal(set(groups),set(master), 'policy names')
    for policy, trials in groups.items():
        equal(sorted(int(t['seed']) for t in trials), [42,1042,2042], policy)
        for k in ['success','lift','place','within_120s']:
            equal(sum(int(t[k]) for t in trials), int(master[policy][k]), (policy,k))
        mean = statistics.mean(float(t['total_wall_s']) for t in trials)
        check(math.isclose(mean, float(master[policy]['mean_wall_s']),abs_tol=1e-5), policy)
        fast = sum(int(t['success'])*int(t['within_120s']) for t in trials)
        equal(fast,int(master[policy]['success_within_120s']),policy)
    if (folder / 'requests.csv').is_file():
        requests = read_csv(folder / 'requests.csv')
        for name in protocol['conditions']:
            for trial in groups[name]:
                steps = [r for r in requests if (r['condition'],r['seed']) == (name, trial['seed'])]
                equal(len(steps), int(trial['requests']), (name, trial['seed']))
    if wave == 5:
        replay = json.loads((folder/'sim_render_false_check.json').read_text())
        checksum = next(v for k, v in protocol['source_sha256'].items()
                        if k.endswith('sim_render_false_check.json'))
        equal(hashlib.sha256((folder/'sim_render_false_check.json').read_bytes()).hexdigest(),
              checksum, 'open-loop replay SHA-256')
        equal(protocol['max_turns'], 26, 'Wave 5 turn limit')
        equal({k[:4]: v for k, v in protocol['max_translation_cm'].items()},
              {'W5_A': 6, 'W5_B': 6, 'W5_C': 10}, 'translation caps')
        if protocol['use_render_false']:
            check(all(replay[k] for k in ('telemetry_identical','substeps_match','controller_ticks_match',
                                          'pixel_comparable','eligible')), 'replay check')
            equal((replay['samples'],replay['reference_samples']), (512,512), 'telemetry count')
            equal(replay['max_common_depth_error_cm'],0,'depth mismatch')
            equal(replay['depth_availability_mismatches'], 0, 'missing depth')
            equal((replay['observed_ticks'],replay['observed_substeps']),
                  (replay['reference_ticks'],replay['reference_substeps']), 'physics steps')
            check(replay['outcome_check']['success'],'reference placement')
        requests = read_csv(folder/'requests.csv')
        equal(len(requests), 234, 'Wave 5 requests')
        check(all(r['regex_match'] == 'True' and int(r['invalid']) == 0
                  and re.fullmatch(protocol['regex'][r['condition']], r['action']) for r in requests),
              'action format')
        for r in requests:
            cap = protocol['max_translation_cm'][r['condition']]
            check(float(r['translation_cm']) <= cap, 'move longer than configured limit')
        long_moves = [r for r in requests if float(r['translation_cm']) > 6]
        equal(Counter(r['seed'] for r in long_moves),
              Counter({'42': 3,'1042': 1,'2042': 2}), 'long moves by seed')
        check(all(r['is_holding_candidate'] == 'False' for r in long_moves), 'long carry')
        equal(sum(r['progress_cue']=='True' for r in requests),32,'progress cues')
        taper = [r for r in requests if int(r['budget'])==256]
        equal(len(taper),11,'reduced carry budget')
        equal(sum(int(r['reasoning_tokens']) >= 255 for r in taper),9,'near cap')
        before = read_csv(SPEED/'wave4/all_trials.csv')
        new = {(r['condition'],r['seed']):r for r in rows}
        for r in before:
            current = new[r['condition'],r['seed']]
            for field in ('success','lift','place','turns','total_wall_s'):
                equal(float(r[field]),float(current[field]),(r['condition'],field))
    print(f'Wave {wave} cumulative: {len(groups)} policies, {len(rows)} episodes. '
          f'{sum(int(r["success"]) for r in rows)} successes, '
          f'{sum(int(r["success"])*int(r["within_120s"]) for r in rows)} successful within 120 s.')


def verify_final_study():
    wave6 = SPEED / 'wave6'
    subprocess.run([sys.executable, '-B', str(wave6 / 'verify6.py')], check=True)
    banana = read_csv(SPEED / 'wave5/all_trials.csv') + read_csv(wave6 / 'trials.csv')
    equal((len(banana), sum(int(r['success']) for r in banana)), (60, 7), 'banana totals')
    cross = SPEED / 'cross'
    trials = read_csv(cross / 'closed_loop.csv')
    key = lambda row: (row['task'], row['mode'], int(row['seed']))
    expected = {(task, mode, seed) for task in ('1.1.2', '1.2.1')
                for mode in ('fixed640', 'adaptive640', 'fixed512', 'adaptive512')
                for seed in (42, 1042)}
    equal(Counter(map(key, trials)), Counter(expected), 'cross-task design')
    equal([key(t) for t in trials if int(t['success'])], [('1.2.1', 'fixed512', 42)], 'successes')
    requests = read_csv(cross / 'requests.csv')
    equal(len(requests), 379, 'decisions')
    errors = {(key(r), int(r['step'])) for r in read_csv(cross / 'errors.csv')}
    equal(len(errors), 107, 'execution errors')
    for trial in trials:
        k = key(trial)
        steps = [r for r in requests if key(r) == k]
        equal([int(r['step']) for r in steps], list(range(1, 1+int(trial['turns']))), k)
        for i, r in enumerate(steps, 1):
            equal(int(r['visual_tokens']), i*(576 if k[1].endswith('512') else 900), k)
            equal(r['error'] == 'True', (k, i) in errors, k)
            check(0 <= int(r['reasoning_tokens']) <= int(r['budget']), k)
        for source, total in [('reasoning_tokens', 'reasoning'), ('visual_tokens', 'visual')]:
            equal(sum(int(r[source]) for r in steps), int(trial[total]), (k, total))
    for name, counts in [('history.csv', (150, 2912)), ('motion/summary.csv', (436, 53514))]:
        rows = [r for r in read_csv(cross / name) if r['task'] != 'all']
        equal(tuple(sum(int(r[k]) for r in rows) for k in ('episodes', 'steps')), counts, name)
    print('Verified 60 banana episodes, 16 cross-task trials and 379 decisions. Offline checks separate.')


if __name__ == '__main__':
    verify_model_results()
    verify_speed(4)
    if (SPEED/'wave5').exists():
        verify_speed(5)
    verify_final_study()
    equal(len(list((BASE/'videos').rglob('*.mp4'))), 19, 'video count')
