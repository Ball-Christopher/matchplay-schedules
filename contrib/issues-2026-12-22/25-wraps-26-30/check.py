"""Independent check of a one-meeting hybrid file. usage: check.py file.json ...   Counts everything from the raw weeks; also reports same-lane moves."""
import json, sys
def check(f):
    d = json.load(open(f)); v, n, W = d['players'], d['lane_pairs'], d['weeks']; bad = []; met = [[0] * (v + 1) for _ in range(v + 1)]; vis = [[0] * n for _ in range(v + 1)]; mix = {p: [0] * 5 for p in range(1, v + 1)}
    pos = {}; wrap = 0; last = {}; same = 0; ng = []
    for t, wk in enumerate(W):
        if len(wk) != n: bad.append(f'week {t+1} has {len(wk)} lane pairs')
        now = {}; c = 0
        for L, e in enumerate(wk):
            if not e: continue
            G = e['wrapped'] if isinstance(e, dict) else [e]
            if len(G) == 2: wrap += 1; bad += [f'week {t+1}: wrapped group is not a double'] * any(len(g) != 2 for g in G)
            for g in G:
                c += 1
                for i, p in enumerate(g):
                    if p in now: bad.append(f'week {t+1}: {p} twice')
                    now[p] = L; vis[p][L] += 1; mix[p][len(g)] += 1; pos.setdefault((p, len(g)), [0] * len(g))[i] += 1
                    for q in g[:i]: met[p][q] += 1; met[q][p] += 1
        if set(now) != set(range(1, v + 1)): bad.append(f'week {t+1}: somebody missing')
        same += sum(last.get(p) == L for p, L in now.items()); last = now; ng.append(c)
    b = sum(met[p][q] != 1 for p in range(1, v + 1) for q in range(1, p))
    if b: bad.append(f'{b} couples not met once')
    lo, hi = len(W) // n, -(-len(W) // n); off = [p for p in range(1, v + 1) if not all(lo <= x <= hi for x in vis[p])]
    print(f, 'OK' if not bad else bad[:4], '| mixes', {tuple(m[2:]) for m in mix.values()}, '| wraps', wrap, '| off lanes', len(off), off, '| off positions', sum(max(x) - min(x) > 1 for x in pos.values()), '| same lane next week', same, '| groups per week', ng)
for f in sys.argv[1:]: check(f)
