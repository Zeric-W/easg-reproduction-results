"""CPU-only LIBERO replay. Evaluate high-budget allocation before a grip change."""
import csv
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import platform
import sys
import tempfile
import traceback
from collections import Counter, defaultdict
import h5py
import numpy as np
from schedule import MotionSchedule

HERE = Path(__file__).resolve().parent

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def utc():
    return dt.datetime.now(dt.timezone.utc).isoformat()

def save(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n")

def table(path, rows):
    with path.open("x", newline="") as f:
        w = csv.DictWriter(f, fieldnames=rows[0].keys(), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)

def episode(xyz, grips):
    assert len(xyz) == len(grips) >= 3
    scheduler = MotionSchedule()
    # Row i+1 commands the transition from i to i+1. Do not read it to select a cap.
    decisions = [scheduler.choose(xyz[i], bool(grips[i]) if i else None)
                 for i in range(len(grips)-1)]
    c = Counter(episodes=1)
    for i, (cap, reasons) in enumerate(decisions):
        forced = any(reason != "slow" for reason in reasons)
        high = cap == scheduler.high
        c.update(steps=1, high=int(high), budget=cap, fixed=scheduler.high,
                 forced=int(forced), extra=int(high and not forced))
        if i and grips[i] != grips[i+1]:
            kind = "close" if grips[i+1] else "open"
            c.update([kind, "events"])
            c["forced_hits"] += int(forced)
            c["hits"] += int(high)
            c[kind+"_hits"] += int(high)
    # Randomize only the extra high steps, within each episode. Exact expectation.
    free = c["steps"] - c["forced"]
    c["matched_expected"] = c["forced_hits"] + (
        (c["events"]-c["forced_hits"]) * c["extra"] / free if free else 0.)
    assert c["hits"] == c["open_hits"] + c["close_hits"]
    assert c["high"] == c["extra"] + c["forced"]
    return c

def pack(task, c):
    cols = ("episodes steps budget fixed high forced extra events hits forced_hits "
            "close close_hits open open_hits matched_expected").split()
    return dict(task=task, **{k: c[k] for k in cols},
                mean_cap=c["budget"]/c["steps"], reduction=1-c["budget"]/c["fixed"],
                high_share=c["high"]/c["steps"],
                event_coverage=c["hits"]/c["events"] if c["events"] else None,
                matched_coverage=c["matched_expected"]/c["events"] if c["events"] else None)

def run(src, out):
    groups = defaultdict(Counter)
    rows = []
    for f in sorted(src.glob("*_demo_*.hdf5")):
        with h5py.File(f, "r") as h:
            xyz = h["processed/tcp_in_world"][:, :3, 3]
            cmd = h["abs_action_6d"][:, -1]
            assert set(np.unique(cmd)) <= {-1., 1.}, f.name
            assert len(cmd) == len(h["dones"])+1, f.name
            assert h.attrs["task_name"] == f.stem.rsplit("_demo_", 1)[0]
        task = f.stem.rsplit("_demo_", 1)[0]
        c = episode(xyz, cmd > 0)
        groups[task].update(c)
        rows.append(dict(file=f.name, sha256=sha(f), **pack(task, c)))
    if not rows:
        raise RuntimeError("No trajectories found")
    summary = [pack(t, c) for t, c in groups.items()]
    summary.append(pack("all", sum(groups.values(), Counter())))
    table(out/"episodes.csv", rows)
    table(out/"summary.csv", summary)
    print(json.dumps(summary[-1]))

if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python3 replay.py <libero_spatial>")
    src = Path(sys.argv[1]).resolve()
    out = Path(tempfile.mkdtemp(prefix="replay-"+dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ-"), dir=HERE))
    print(out, flush=True)
    files = ["schedule.py","replay.py","test_motion.py"]
    info = dict(start=utc(), pid=os.getpid(), seed=None, device="CPU", threads=1,
                command=[sys.executable,*sys.argv], source=str(src), python=platform.python_version(),
                numpy=np.__version__, h5py=h5py.__version__, commit=None,
                code={k:sha(HERE/k) for k in files}, previous_displacements=8, ratio=0.5,
                high=512, routine=192, state="running")
    for k in files:
        (out/k).write_bytes((HERE/k).read_bytes())
    save(out/"run.json", info)
    try:
        run(src, out)
        info.update(state="complete", exit_code=0)
    except Exception:
        info.update(state="failed", exit_code=1)
        (out/"failure.log").write_text(traceback.format_exc())
        raise
    finally:
        info.update(end=utc())
        save(out/"run.json", info)
