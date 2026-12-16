"""Validate a frozen 397B observation trace and examine the allocation of the 27B policy."""
from collections import Counter, defaultdict
import csv
import json
from pathlib import Path
from strategy import HIGH, ROUTINE, Reading, Schedule

BASE = Path(__file__).resolve().parent
TASKS = ["1.1.1","1.1.2","1.2.1","1.2.2","1.3"]

def load(p):
    with p.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

def table(p, data):
    with p.open("w", newline="") as f:
        out = csv.DictWriter(f, fieldnames=data[0].keys(), lineterminator="\n")
        out.writeheader()
        out.writerows(data)

def episode(seq):
    policies={mode:Schedule(mode) for mode in ("adaptive640","adaptive512","fixed640","fixed512")}
    c=Counter(episodes=1)
    last,err="",False
    for i,(p,n,w,action,failed) in enumerate(seq):
        obs = Reading(p,n,w)
        choices={key:gate.choose(obs,last,err) for key,gate in policies.items()}
        cap, events = choices["adaptive640"]
        high=cap==HIGH
        assert choices["adaptive512"]==(cap,events)
        assert choices["fixed640"]==choices["fixed512"]==(HIGH,events)
        assert cap==(HIGH if events else ROUTINE)
        # Outcomes are examined only after the allocation is committed.
        if i==0: assert high
        if err: assert "execution_error" in events and high
        onset=failed and not err
        repeat=failed and err
        c.update(steps=1,high=int(high),budget=cap,errors=int(failed),
                 onset=int(onset),onset_high=int(onset and high),
                 continued_error=int(repeat),after_error=int(err),
                 after_error_only=int(events==["execution_error"]),
                 unknown_depth=int("unknown_depth" in events))
        last,err=action,failed
    # Expected coverage for a uniform schedule with the same high count for
    # this episode, reserving the initial step as high in both schedules.
    first=int(seq[0][4])
    c["expected_onset"]=first+(c["onset"]-first)*(c["high"]-1)/max(1,c["steps"]-1)
    return c

def summarize(task,c):
    assert c["errors"]==c["onset"]+c["continued_error"]
    assert c["budget"]==HIGH*c["high"]+ROUTINE*(c["steps"]-c["high"])
    return dict(task=task, **dict(c), mean_cap=c["budget"]/c["steps"],
                reduction=1-c["budget"]/(HIGH*c["steps"]),high_share=c["high"]/c["steps"],
                onset_coverage=c["onset_high"]/c["onset"] if c["onset"] else None,
                reference_coverage=c["expected_onset"]/c["onset"] if c["onset"] else None)

if __name__=="__main__":
    rows=json.loads((BASE/"observations.json").read_text())
    by_task=defaultdict(Counter)
    episodes=[]
    for r in rows:
        task=r["task"]
        c=episode(r["steps"])
        by_task[task].update(c)
        episodes.append(dict(round=r["round"],trial=r["trial"],**summarize(task,c)))
    all_c=sum(by_task.values(),Counter())
    assert sorted(by_task)==TASKS and all_c["steps"]==2912
    for line in load(BASE/"resolution.csv"):
        task=line["task"]
        if task=="all": continue
        assert by_task[task]["episodes"]==30 and by_task[task]["steps"]==int(line["recorded_turns"])
        frames=[v for v in load(BASE/"visual_samples.csv") if v["task"]==task]
        cells=sum(len(r["steps"])*(len(r["steps"])+1)//2 for r in rows if r["task"]==task)
        for width,tokens in (("640",900),("512",576)):
            assert sum(int(f["bytes_"+width]) for f in frames)==int(line["bytes_"+width])
            assert cells*tokens==int(line["projected_visual_"+width])
    table(BASE/"history_trials.csv",episodes)
    table(BASE/"history.csv",[summarize(task,by_task[task]) for task in TASKS]+[summarize("all",all_c)])
    print("Verified",len(episodes),"episodes with",all_c["steps"],"decisions.")
