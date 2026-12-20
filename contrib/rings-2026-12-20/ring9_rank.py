"""Rank the open ring-of-nine cases, then rerun the most promising.

Stage 1 (rank): each case that was UNKNOWN at 300 s is solved in maximise
mode, keeping every constraint except "each free couple shares a group" and
maximising how many of the 120 free couples do share one. A draw needs 120.
- If the proved bound is below 120, the case is ruled out (recorded as such).
- Otherwise cases are ranked by best value found (then by bound): a case that
  quickly gets close to 120 is the most promising. This is a heuristic.
Stage 2 (rerun): the top N run one at a time as feasibility problems with
all workers and a longer limit.
Run: uv run --with ortools python ring9_rank.py RANK_SECONDS JOBS TOP RERUN_SECONDS
"""
import json, glob, os, sys, subprocess
from concurrent.futures import ProcessPoolExecutor

if __name__ == "__main__":
    RANK_S, JOBS, TOP, RERUN_S = float(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
HERE = os.path.dirname(os.path.abspath(__file__))

def open_cases():
    rs = [r for f in sorted(glob.glob(os.path.join(HERE, "ring9_results_*.json"))) for r in json.load(open(f))]
    return [r for r in rs if r["status"] == "UNKNOWN"]

def run(case, seconds, maximise, workers):
    code = (f"import sys; sys.argv=['x','{seconds}']; sys.path.insert(0,{HERE!r}); import ring9_cpsat as R, json; "
            f"st,t,out=R.solve([tuple(p) for p in {case['E0m']!r}],[tuple(p) for p in {case['E1m']!r}],maximise={maximise},strict=True); "
            f"print(json.dumps([st,t,out]))")
    env = dict(os.environ, RING9_WORKERS=str(workers))
    out = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, env=env, cwd=HERE)
    return json.loads(out.stdout.strip().splitlines()[-1])

def rank_one(case):
    st, t, (best, bound) = run(case, RANK_S, True, 6)
    return {**{k: case[k] for k in ("E0", "E1", "E0m", "E1m")}, "status": st, "best": best, "bound": bound}

if __name__ == "__main__":
    cases = open_cases()
    print(len(cases), "open cases", flush=True)
    ranked = []
    with ProcessPoolExecutor(JOBS) as ex:
        for r in ex.map(rank_one, cases):
            ranked.append(r)
            print(f"  E0 {r['E0']} E1 {r['E1']}: best {r['best']:.0f} bound {r['bound']:.0f} {r['status']}", flush=True)
            json.dump(ranked, open(os.path.join(HERE, "ring9_rank.json"), "w"), indent=0)
    alive = [r for r in ranked if r["bound"] >= 120]
    print(f"ruled out by bound < 120: {len(ranked) - len(alive)}; still open: {len(alive)}", flush=True)
    alive.sort(key=lambda r: (-r["best"], -r["bound"]))
    reruns = []
    for r in alive[:TOP]:
        st, t, out = run(r, RERUN_S, False, os.cpu_count())
        print(f"RERUN E0 {r['E0']} E1 {r['E1']} (best {r['best']:.0f}): {st} {t:.0f}s", flush=True)
        reruns.append({**r, "rerun_status": st, "rerun_seconds": round(t), "draw": out})
        json.dump(reruns, open(os.path.join(HERE, "ring9_rerun.json"), "w"), indent=0)
    print("done", flush=True)
