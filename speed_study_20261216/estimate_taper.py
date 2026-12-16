"""Estimate direct time savings from fewer reasoning tokens on two fixed W4_C successes.

This calculation holds all observations, actions, token rates and simulation costs
fixed. It makes no claim that a live rollout with smaller budgets would succeed.
Run with Python 3.9+ from any directory. No model or network access is required.
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent
POLICY = "W4_C_carry512_turbo128_approach"


def load(name):
    with (ROOT / 'wave4' / name).open(encoding="utf-8-sig", newline='') as f:
        return [r for r in csv.DictReader(f) if r['condition'] == POLICY]


def estimate():
    requests = load('requests.csv')
    for trial in load('all_trials.csv'):
        if trial['success'] != '1':
            continue
        turns = sorted((r for r in requests if r['seed'] == trial['seed']),
                       key=lambda r: int(r['step']))
        if [int(t['step']) for t in turns] != list(range(1, int(trial['turns']) + 1)):
            raise ValueError('Missing or duplicated turn')
        held = [r for r in turns if r['is_holding_candidate'] == 'True']
        for scope, subset in [('after_first_three_candidates',held[3:]),
                              ('all_candidates',held), ('all_turns',turns)]:
            removed = saved = 0
            for r in subset:
                # Reserve one token to terminate the reasoning block.
                cut = max(0, int(r['reasoning_tokens']) - 255)
                removed += cut
                saved += cut * float(r['decode_s']) / int(r['decode_tokens'])
            wall = float(trial['total_wall_s'])
            yield dict(seed=trial['seed'],scope=scope,eligible_turns=len(subset),
                       measured_wall_s=f'{wall:.3f}',tokens_removed=removed,
                       estimated_savings_s=f'{saved:.3f}',estimated_wall_s=f'{wall-saved:.3f}',
                       remaining_over_120_s=f'{wall-saved-120:.3f}')


if __name__ == '__main__':
    import sys
    rows = list(estimate())
    writer = csv.DictWriter(sys.stdout,fieldnames=list(rows[0]),lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
