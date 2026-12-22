"""Independent comparison of one-meeting hybrid files (no code shared with the searches). usage: measure.py files..."""
import json, sys
from itertools import combinations
from collections import Counter
for f in sys.argv[1:]:
    d = json.load(open(f)); v, n, W = d['players'], d['lane_pairs'], d['weeks']; R = len(W); lo, hi = R // n, (R + n - 1) // n; bad = []
    met, mix, lane, pos = Counter(), {}, {}, {}; wr = 0; trail = {p: [] for p in range(1, v + 1)}; opts = 0
    for w in W:
        if len(w) != n: bad.append('lanes')
        seen = set()
        for l, e in enumerate(w):
            if e is None: continue
            gs = [e] if isinstance(e, list) else e['wrapped']; wr += len(gs) == 2
            if len(gs) > 2 or (len(gs) == 2 and max(map(len, gs)) > 2): bad.append('wrap')
            for g in gs:
                if not 2 <= len(g) <= 4: bad.append('size')
                for i, p in enumerate(g):
                    if p in seen: bad.append('twice')
                    seen.add(p); trail[p].append(l); mix.setdefault(p, Counter())[len(g)] += 1; pos.setdefault((p, len(g)), Counter())[i] += 1
                for a, b in combinations(g, 2): met[frozenset((a, b))] += 1
        if seen != set(range(1, v + 1)): bad.append('absent')
    if len(met) != v * (v - 1) // 2 or max(met.values()) != 1: bad.append('meetings')
    if len({tuple(sorted(c.items())) for c in mix.values()}) != 1: bad.append('mix')
    out = [sum(max(0, t.count(l) - hi) + max(0, lo - t.count(l)) for l in range(n)) for t in trail.values()]
    same = [sum(a == b for a, b in zip(t, t[1:])) for t in trail.values()]
    from itertools import groupby
    run = max(sum(1 for _ in g) for t in trail.values() for _, g in groupby(t))
    spread = max(max(c[i] for i in range(s)) - min(c[i] for i in range(s)) for (p, s), c in pos.items())
    c1 = mix[1]; print(f"{f.split('/')[-1]}: {'VALID' if not bad else bad[:3]} v{v} weeks {R} mix {c1[2]}/{c1[3]}/{c1[4]} lanes {n} | off {sum(x>0 for x in out)} visits out {sum(out)} most visits {max(max(Counter(t).values()) for t in trail.values())} fewest {min(min(t.count(l) for l in range(n)) for t in trail.values())} | wraps {wr} | same-lane moves {sum(same)} most {max(same)} longest run {run} | position spread {spread}")
