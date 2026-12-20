"""Rerun every ring-of-nine case still open, one at a time on all cores.

Open = UNKNOWN in ring9_results_*.json and not settled in ring9_rerun.json.
Results go to ring9_finish.json after each case; rerunning the script skips
cases already there, so it can be stopped and resumed.
Run: uv run --with ortools python ring9_finish.py [seconds]
"""
import json, os, sys
from ring9_rank import HERE, open_cases, run

LIMIT = float(sys.argv[1]) if len(sys.argv) > 1 else 1800
key = lambda r: (r["E0"], r["E1"])
done = {key(r) for r in json.load(open(os.path.join(HERE, "ring9_rerun.json")))}
path = os.path.join(HERE, "ring9_finish.json")
out = json.load(open(path)) if os.path.exists(path) else []
done |= {key(r) for r in out}
todo = [c for c in open_cases() if key(c) not in done]
print(len(todo), "cases to run", flush=True)
for c in todo:
    st, t, draw = run(c, LIMIT, False, os.cpu_count())
    print(f"E0 {c['E0']} E1 {c['E1']}: {st} {t:.0f}s", flush=True)
    out.append({k: c[k] for k in ("E0", "E1", "E0m", "E1m")} | {"status": st, "seconds": round(t), "draw": draw})
    json.dump(out, open(path, "w"), indent=0)
print("done", flush=True)
