"""Read-only verification against the raw terminal measurements. No simulator imports."""
import json
import math
import statistics as stats

from audit_history import BASE, table
from strategy import Schedule, Reading, MODES, HIGH, ROUTINE, previous

def read(p):
    return json.loads(p.read_text())

def verify(item):
    r,u,seq=item["episode"],item["terminal"],item["steps"]
    task,seed,mode=r["task_id"],r["seed"],r["condition"]
    if task=="1.2.1":
        closed=abs(u["final_joint_deg"])<3 and abs(u["joint_velocity_rad_s"])<.03
        assert closed==r["closed"] and u["final_joint_deg"]==r["angle_deg"]
        ok=closed and u["initial_joint_deg"]>45 and u["robot_lid_contact_seen"]
    else:
        assert task=="1.1.2"
        start=end=u["samples"][-1][0]
        for tm,z,force in reversed(u["samples"]):
            if force<=.1 or z-u["height"]<=.01:break
            start=tm
        assert math.isclose(end-start,r["bilateral_hold_s"])
        assert u["clearance"]==r["bottom_clearance_m"] and u["lift"]==r["final_lift_m"]
        ok=end-start>=.5 and u["min_force"]>.1 and u["lift"]>.01 and u["clearance"]>.002
    assert r["success"]==ok and 1<=len(seq)==r["turns"]<=28
    assert r["termination"]=="model_declared_done" or (r["termination"]=="step_limit" and len(seq)==28)
    gate=Schedule(mode)
    last,error="",False
    run=longest=stalls=reactive=repeat_trigger=0
    for i,x in enumerate(seq,1):
        sig=x["signals"]
        cap,why=gate.choose(Reading(sig["positive"],sig["negative"],sig["gripper"]),last,error)
        assert (cap,why)==(x["budget"],x["events"])
        assert x["step"]==sig["step"]==i and x["request_seed"]==seed+i-1
        assert 0<=x["reasoning_tokens"]<=cap
        assert x["visual_tokens"]==(576 if MODES[mode].width==512 else 900)*i
        assert x["prompt_tokens"]>=x["visual_tokens"] and x["cached_tokens"]<=x["prompt_tokens"]
        now=previous(x["action"])
        if now and now[1]:
            run=run+1 if now==previous(last) else 1
        else:
            run=0
        longest=max(longest,run)
        stalls+=int(run>=2)
        repeat_trigger+=int("repeated_stationary" in why)
        reactive+=int("execution_error" in why)
        last,error=x["action"],x["error"]
    def total(k):return sum(v[k] for v in seq)
    assert math.isclose(total("inference_s"),r["inference_s"])
    assert total("error")==r["action_errors"]
    return dict(task=task,seed=seed,mode=mode,gpu=r["gpu"],success=int(ok),turns=len(seq),
        wall_s=r["elapsed_wall_s"],inference_s=r["inference_s"],wall_per_step=r["elapsed_wall_s"]/len(seq),
        inference_per_step=r["inference_s"]/len(seq),errors=total("error"),reasoning=total("reasoning_tokens"),
        reasoning_per_step=total("reasoning_tokens")/len(seq),visual=total("visual_tokens"),
        cache_ratio=total("cached_tokens")/total("prompt_tokens"),ttft_per_step=total("ttft_s")/len(seq),
        low=sum(x["budget"]==ROUTINE for x in seq),high=sum(x["budget"]==HIGH for x in seq),
        longest_stationary=longest,repeated_stationary_actions=stalls,stationary_trigger=repeat_trigger,
        error_trigger=reactive,
        near_limit=sum(x["reasoning_tokens"]>=x["budget"]-1 for x in seq),
        angle_deg=r.get("angle_deg"),lid_contact=u.get("robot_lid_contact_seen"),
        closed=r.get("closed"),lift_m=r.get("final_lift_m"),clearance_m=r.get("bottom_clearance_m"),
        hold_s=r.get("bilateral_hold_s"))

def effects(rows):
    # Equal weight to each matched episode contrast, irrespective of episode length.
    records={(r["task"],r["seed"],r["mode"]):r for r in rows}
    assert len(records)==len(rows)==16
    contrasts=[]
    for label,pairs in [
            ("budget",[("fixed640","adaptive640"),("fixed512","adaptive512")]),
            ("image",[("fixed640","fixed512"),("adaptive640","adaptive512")]),
            ("joint",[("fixed640","adaptive512")])]:
        for task in ("1.1.2","1.2.1","all"):
            a=[(records[t,s,m],records[t,s,n]) for t in ("1.1.2","1.2.1") if task in ("all",t)
               for s in (42,1042) for m,n in pairs]
            def avg(k,j):return stats.mean(p[j][k] for p in a)
            wins=sum(x["success"]<y["success"] for x,y in a)
            losses=sum(x["success"]>y["success"] for x,y in a)
            out=dict(effect=label,task=task,pairs=len(a),wins=wins,losses=losses,
                     both_pass=sum(x["success"] and y["success"] for x,y in a),
                     both_fail=sum(not x["success"] and not y["success"] for x,y in a))
            for k in ("success","turns","errors","wall_s","inference_s","reasoning_per_step",
                      "inference_per_step","ttft_per_step","reasoning","visual","cache_ratio"):
                out[k+"_ref"]=avg(k,0)
                out[k+"_alt"]=avg(k,1)
                out[k+"_delta"]=avg(k,1)-avg(k,0)
            contrasts.append(out)
    return contrasts

if __name__=="__main__":
    data=read(BASE/"evidence.json")
    rows=[verify(item) for item in data]
    table(BASE/"closed_loop.csv",rows)
    table(BASE/"effects.csv",effects(rows))
    print("Recomputed",len(rows),"physical scores and",sum(r["turns"] for r in rows),"budget assignments.")
    for r in rows:
        print(r["task"],r["seed"],r["mode"],r["success"],r["turns"],round(r["reasoning_per_step"],1),round(r["inference_per_step"],2))
