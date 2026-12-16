"""Check the six Wave 6 episodes and derived tables with the Python standard library."""
import csv,hashlib,json,math,re,statistics
from collections import Counter
from pathlib import Path
from carry_cue import CarryCue
BASE=Path(__file__).resolve().parent

def rows(name):
    with (BASE/name).open(encoding="utf8",newline="") as f:return list(csv.DictReader(f))

def verify():
    def check(ok,at):
        if not ok:raise ValueError(at)
    for row in (BASE/"SHA256SUMS").read_text().splitlines():
        h,k=row.split("  ",1)
        check(hashlib.sha256((BASE/k).read_bytes()).hexdigest()==h,k)
    cfg=json.loads((BASE/"protocol.json").read_text())
    check(cfg["exit_code"]==0 and cfg["smoke"]["replayed"]==65 and cfg["smoke"]["grammar"],"batch")
    check(cfg["runner_sha256"]["carry_cue.py"]==hashlib.sha256((BASE/"carry_cue.py").read_bytes()).hexdigest(),"cue implementation")
    logs=rows("requests.csv")
    trials=rows("trials.csv")
    pairs=rows("pairs.csv")
    stats=rows("comparison.csv")
    check(len(stats)==20 and len(pairs)==3 and len(trials)==6,"counts")
    check(sum(int(r["turns"]) for r in trials)==len(logs),"turns")
    def select(items,**filters):return [r for r in items if all(r[k]==v for k,v in filters.items())]
    for arm in ("control","cue"):
        res=select(trials,arm=arm)
        check(sorted(int(r["seed"]) for r in res)==[42,1042,2042],arm)
        summary,=select(stats,condition="W6_"+arm)
        elapsed=[float(t["total_wall_s"]) for t in res]
        for k,calc in (("mean_wall_s",statistics.mean),("worst_wall_s",max)):
            check(math.isclose(float(summary[k]),calc(elapsed)),(arm,k))
        for k in ("success","place","lift","within_120s","success_within_120s"):
            check(sum(int(r[k]) for r in res)==int(summary[k]),(arm,k))
        check(int(summary["meets_joint_target"])==int(max(elapsed)<=120 and int(summary["success"])>=1),arm)
        for trial in res:
            seed=trial["seed"]
            key=arm,seed
            seq=select(logs,arm=arm,seed=seed)
            check(len(seq)==int(trial["turns"])<=28,key)
            check(sum(int(r["closed"]) for r in seq)==int(trial["closed_steps"]),key)
            check(sum(int(r["error"]) for r in seq)==int(trial["errors"]),key)
            duration=float(trial["total_wall_s"])
            check(math.isclose(sum(float(r["inference_s"]) for r in seq),float(trial["inference_s"])),key)
            check(math.isclose(float(trial["inference_s"])+float(trial["sim_wall_s"]),duration),key)
            check(abs(sum(float(r["step_wall_s"]) for r in seq)-duration)<1,key)
            check(int(trial["within_120s"])==int(duration<=120),key)
            check(int(trial["lift"])==int(int(trial["qualified_samples"])>0),key)
            check(int(trial["place"])==int(all(int(trial[k]) for k in ("inside","supported","released","quiet"))),key)
            check(int(trial["success"])==int(trial["lift"])*int(trial["place"]),key)
            check(int(trial["success_within_120s"])==int(trial["success"])*int(duration<=120),key)
            gate=CarryCue()
            prev=None
            for i,r in enumerate(seq,1):
                check(int(r["step"])==i and int(r["request_seed"])==int(seed)+i-1,(key,i))
                check(re.fullmatch(cfg["regex"],r["action"]) and float(r["translation_cm"])<=6,(key,i))
                check(0<=int(r["reasoning_tokens"])<=int(r["budget"]) and int(r["budget"]) in (512,128),(key,i))
                hold=prev is not None and float(prev["grip_request"])<=.1 and .05<float(r["gripper"])<.85
                on=gate.observe(hold,prev["action"] if prev else "",bool(prev and int(prev["error"])))
                check(int(r["candidate"])==int(hold) and int(r["eligible"])==int(on) and int(r["cue"])==int(arm=="cue" and on),(key,i))
                prev=r
    for pair in pairs:
        a,b=[select(logs,arm=arm,seed=pair["seed"]) for arm in ("control","cue")]
        first=next((x["step"] for x,y in zip(a,b) if x["action"]!=y["action"]),"")
        check(pair["first_action_difference"]==first,pair)
        check(pair["first_cue"]==next((x["step"] for x in b if x["cue"]=="1"),""),pair)
    print("Verified 6 episodes,",len(logs),"requests, 3 pairs and both Wave 6 summaries.")

if __name__=="__main__":verify()
