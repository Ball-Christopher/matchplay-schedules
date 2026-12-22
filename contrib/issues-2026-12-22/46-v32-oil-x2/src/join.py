"""Join a second round to round 1: for ordered rounds with the given same-lane count, tries the round forwards and backwards and with its
lane pairs renamed, shortest walk first, until CP-SAT finds a renaming with nobody staying and no couple meeting across the join and lane gap <= 4.
usage (from the folder): uv run -q --with ortools python -B src/join.py ROUND1.json STAY SECONDS OUT ORDERED..."""
import sys, random, time; from build import *
f1, stay, secs, out, *fs = sys.argv[1:]; one = json.loads(Path(f1).read_text()); A = [[tuple(w[j:j+4]) for j in range(0, 32, 4)] for w in one["weeks"]]; miss = missing(one["weeks"], 4, 32); random.seed(4); t0 = time.time(); c = []
for f in fs:
    B, C = second(f); at = [{p: l for l, g in enumerate(w) for p in g} for w in C]; mv = Counter((at[t-1][p], at[t][p]) for t in range(1, 31) for p in at[0])
    if sum(mv[l, l] for l in range(8)) != int(stay): continue
    for q in [list(range(8)), list(range(8))[::-1]]+[random.sample(range(8), 8) for _ in range(300)]:      # q[l] = old lane pair now called l
        n = [q.index(l) for l in range(8)]
        for rev in (0, 1): c.append((sum(x*abs(n[a]-n[b]) for (a, b), x in mv.items()), f, rev, q))
c.sort(); print(len(c), "to try; walks", c[0][0], "to", c[-1][0])
for i, (w, f, rev, q) in enumerate(c):
    if time.time()-t0 > float(secs): print("none in", i, "tries"); sys.exit(1)
    B, C = second(f); B, C = (B[::-1], C[::-1]) if rev else (B, C); E = [[x[l] for l in q] for x in C]
    if solve(A, E, miss, 4, 32, (0, 0, None, 4), 5)[1]:
        print("walk", w, f, "backwards" if rev else "forwards", q, "after", i+1, "tries"); Path(out).write_text("32 31 4 "+" ".join(map(str, B))+"\n"+"\n".join(" ".join(str(p) for g in x for p in g) for x in E)+"\n"); break
