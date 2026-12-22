"""Many lane solutions of each good design, each week-ordered briefly; the best by same-lane moves*2 + consecutive couples are ordered again for longer.
usage (from the folder): python3 -B src/pick.py DESIGNS R CAP NSOL TAG   (needs work/exact32 and work/order)"""
import sys, subprocess; from pathlib import Path; from collections import Counter; from pick0 import order
D, R, CAP, N, TAG = sys.argv[1:]; w = Path("work")/("p"+TAG); w.mkdir(exist_ok=True); X = []
for i, line in enumerate(Path(D).read_text().splitlines()):
    s = w/"s"; q = subprocess.run(["nice", "work/exact32", R, CAP, str(s), N], input=line+"\n", capture_output=True, text=True).stdout
    sols = [x.split("\n", 1) for x in s.read_text().split("# ")[1:]]; seen = {}
    for j, (h, b) in enumerate(sols):
        # signature: same-lane matrix between weeks -> isomorphic copies are skipped
        d = list(map(int, b.split()))[7:]; W = [d[k:k+128//4] for k in range(0, len(d), 32)]; at = [{p: k//4 for k, p in enumerate(x)} for x in W]
        sig = tuple(sum(at[a][p] == at[c][p] for p in at[0]) for a in range(31) for c in range(a))
        if sig in seen: continue
        f = w/f"{i}_{j}.txt"; f.write_text(b); seen[sig] = 1; g = Counter(frozenset(x[k:k+4]) for x in W for k in range(0, 32, 4)); rep = sum(c-1 for c in g.values())
        r = order(str(f), str(w/"o"), 1, 60000); X.append((2*r[1]+r[2]+100*r[0], r, rep, h, str(f)))
    if sols: print(i, sols[0][0], len(sols), "solutions", len(seen), "different; best so far", min(X)[:4], flush=True)
X.sort(); print("---")
for n, x in enumerate(X[:12]):
    r = order(x[4], str(w/f"best{n}.txt"), 12, 400000, 7); print(n, r, "repeated foursomes", x[2], x[3], x[4], flush=True)
