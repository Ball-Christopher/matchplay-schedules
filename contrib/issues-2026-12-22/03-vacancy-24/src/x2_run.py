"""Two-round search: weeks 1-23 = v24_even (pinned), round 2 renamed and re-laid. python3 x2_run.py SECONDS SEEDS OUTDIR"""
import subprocess, sys, os
from concurrent.futures import ThreadPoolExecutor
from measure import load, cuts
SC = os.environ["SC"]; Q = "../../../../4way/"
R1, _ = load(Q + "v24_even.json"); OIL, d = load(Q + "v24_oil.json"); LIB = load(Q + "v24_x2.json")[0][23:]
seen = {p: set() for p in range(1, 25)}
cnt = {p: [0]*4 for p in range(1, 25)}
for w in R1:
    for g in w:
        for q, p in enumerate(g): cnt[p][q] += 1
miss = [cnt[p].index(5) for p in range(1, 25)]            # seat each bowler has had 5 times, not 6
b1 = cuts(R1); id1 = [i for i, b in enumerate(b1) for _ in range(b)]
o = d["blocks"]; st = [sum(o[:i]) for i in range(4)]
def task(kind):
    if kind == "even": return 0, [0]*46, R1
    src = LIB if kind.startswith("lib") else OIL
    order = dict(oil=[0, 1, 2, 3], join=[1, 0, 2, 3], lib=[0, 1, 2, 3], libjoin=[1, 3, 0, 2])[kind]
    ids, W = list(id1), []; nxt = id1[-1] + 1
    for j, b in enumerate(order):
        this = id1[-1] if kind.endswith("join") and j == 0 else nxt; nxt += this == nxt
        ids += [this]*o[b]; W += src[st[b]:st[b]+o[b]]
    return 1, ids, W
def run(job):
    kind, seed, env = job; fb, ids, W2 = task(kind)
    s = f"0 46 23 1 {fb} " + " ".join(map(str, ids + miss)) + " " + " ".join(str(x) for w in R1 + W2 for g in w for x in g)
    r = subprocess.run([f"{SC}/relay", sys.argv[1], str(seed)], input=s, capture_output=True, text=True, env={**os.environ, **env}).stdout
    tag = f"{kind}_{seed}_" + "_".join(f"{a}{b}" for a, b in env.items()); open(f"{sys.argv[3]}/{tag}.txt", "w").write(r); return tag, r.split("\n")[0]
os.makedirs(sys.argv[3], exist_ok=True)
A = dict(WP="2", WT="15", WF="80", WO="3", WB="60", T0="7", WR="20", WS="12", WG="4")
if os.environ.get("ALT"): A = dict(kv.split("=") for kv in os.environ["ALT"].split(","))
E = {k: A for k in ("oil", "join", "lib", "libjoin")} | {"even": dict(WT="15", WF="60", WO="4", T0="12")}
if os.environ.get("ALT"): E = {k: A for k in E}     # weights given by hand, any kind
kinds = sys.argv[4].split(",") if len(sys.argv) > 4 else list(E)
with ThreadPoolExecutor(3) as ex:
    for t, r in ex.map(run, [(k, s, E[k]) for s in range(int(sys.argv[2])) for k in kinds]): print(t, r, flush=True)
