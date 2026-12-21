"""Vacancy search: v24_even with bowler p empty, all lanes and week order free. python3 vac_run.py SECONDS SEEDS OUTDIR"""
import subprocess, sys, itertools, os
from concurrent.futures import ThreadPoolExecutor
from measure import load
SC = os.environ["SC"]; W, _ = load("../../../../4way/v24_even.json"); T = 23
def run(job):
    p, seed, env = job
    s = f"{p} {T} 0 0 0 " + "0 " * T + "-1 " * 24 + " ".join(str(x) for w in W for g in w for x in g)
    o = subprocess.run([f"{SC}/relay", sys.argv[1], str(seed)], input=s, capture_output=True, text=True, env={**os.environ, **env}).stdout
    tag = f"{p}_{seed}_" + "_".join(f"{a}{b}" for a, b in env.items()); open(f"{sys.argv[3]}/{tag}.txt", "w").write(o); return tag, o.split("\n")[0]
os.makedirs(sys.argv[3], exist_ok=True)
E = [dict(WS="6", WO="2"), dict(WS="4", WO="3"), dict(WS="8", WO="1", WK="0.05")]
with ThreadPoolExecutor(3) as ex:
    for t, o in ex.map(run, [(p, s, e) for p in (1, 22, 13, 2) for s in range(int(sys.argv[2])) for e in E]): print(t, o, flush=True)
