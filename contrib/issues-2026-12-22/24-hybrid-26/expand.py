"""usage: expand.py base.txt raw.json. Expands z3anneal.c output (three base weeks, parts of three fixed weeks) to 12 full weeks."""
import sys, json, collections
rows = [[list(map(int, b.split())) for b in l.split('|') if b.strip()] for l in open(sys.argv[1])]
s = lambda p, k: p if p > 23 else p // 3 * 3 + (p + k) % 3
W = [[[s(p, k) for p in b] for b in r] for r in rows[:3] for k in range(3)]
fx = [[[24, 25]], [[24, 0, 1, 2], [25, 3, 4, 5]], [[24, 6, 7, 8], [25, 9, 10, 11]]]
for f, r in zip(fx, rows[3:]):
    for b in r:
        if len(b) == 1: f.append([s(b[0], k) for k in range(3)])
        else: f += [[s(p, k) for p in b] for k in range(3)]
    W.append(f)
for w in W: print(collections.Counter(map(len, w)), len(w))
json.dump({'weeks': [[[p + 1 for p in g] for g in w] for w in W], 'symmetry': 'Z3, 8 three-cycles and 2 fixed bowlers'}, open(sys.argv[2], 'w'))
