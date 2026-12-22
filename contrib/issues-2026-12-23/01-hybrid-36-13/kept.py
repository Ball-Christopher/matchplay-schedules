"""All ways to lay the kept week (6 fours, 6 doubles) with a given number of shared lane pairs, the other twelve weeks fixed. Orders the weeks for each with walk.c (or for CAP of them at random, default 1500)
and writes the best three by same-lane weeks, then walking. COUNT=1: only counts them.   usage: kept.py wraps_wanted max_stays out_dir files.lan..."""
import sys, os, subprocess, random
want = int(sys.argv[1]); ms = int(sys.argv[2]); out = sys.argv[3]; os.makedirs(out, exist_ok=True); seen = {}
for f in sys.argv[4:]:
    raw = [list(map(int, x.split())) for x in open(f) if x.strip()]; v, n, R = raw[0]; raw = raw[1:]; S = []
    for w in range(R):
        wk = []
        for r in raw[w*n:(w+1)*n]:
            g = []; i = 0
            while i < len(r):
                if r[i]: g.append(r[i+1:i+1+r[i]])
                i += r[i] + 1
            wk.append(g)
        S.append(wk)
    D = max(range(R), key=lambda w: sum(map(len, S[w]))); hi = -(-R//n); c = [[0]*n for _ in range(v)]
    for w in range(R):
        if w != D:
            for l in range(n):
                for g in S[w][l]:
                    for p in g: c[p][l] += 1
    G = sorted((g for l in S[D] for g in l), key=lambda g: -len(g)); ok = []
    for g in G: ok.append([l for l in range(n) if all(c[p][l] < hi and all(c[p][m] > 0 or m == l for m in range(n)) for p in g)])
    sols = []; at = [[] for _ in range(n)]
    def rec(i, wr):
        if wr > want: return
        if i == len(G): sols.append([list(x) for x in at]) if wr == want else None; return
        for l in ok[i]:
            if not at[l] or (len(G[i]) == 2 and len(at[l]) == 1 and len(G[at[l][0]]) == 2): at[l].append(i); rec(i + 1, wr + (len(at[l]) == 2)); at[l].pop()
    rec(0, 0); res = []
    if os.environ.get('COUNT'): print(f, len(sols), flush=True); continue
    total = len(sols); random.seed(1); random.shuffle(sols); sols = sols[:int(os.environ.get('CAP', 1500))]
    for k, z in enumerate(sols):
        S[D] = [[G[i] for i in x] for x in z]; T = [[0]*v for _ in range(R)]
        for w in range(R):
            for l in range(n):
                for g in S[w][l]:
                    for p in g: T[w][p] = l
        o = subprocess.run(['tmp/walk', '0.02', '1', '1'], input=f"{v} {n} {R}\n" + '\n'.join(' '.join(map(str, t)) for t in T), text=True, capture_output=True).stdout.strip().split('\n')[-1]; res.append((int(o.split()[0]), int(o.split()[2]), k))
    for st, wa, k in sorted(res)[:3]:
        if st > ms: break
        S[D] = [[G[i] for i in x] for x in sols[k]]
        with open(f"{out}/{os.path.basename(f)[:-4]}_{k}.lan", 'w') as h:
            print(v, n, R, file=h)
            for w in S:
                for l in w: print(*([y for g in l for y in [len(g)] + g] or [0]), file=h)
    print(f, 'kept-week layouts', total, 'tried', len(res), 'best (same-lane weeks, walk)', min(res, default=(None, None))[:2], flush=True)
