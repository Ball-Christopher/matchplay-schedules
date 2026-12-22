"""Starts for near.cpp: the 38-bowler draw without bowler p, whose doubles partner was q. Weeks are refitted to an allowed shape."""
import json, itertools, os
W = json.load(open('weeks_a.json')); os.makedirs('st', exist_ok=True); n = 0
for p in range(1, 39):
    ws = [[[x for x in g if x != p] for g in w] for w in W]; d = [sum(len(g) == 2 for g in w) for w in W]
    w0 = next(i for i, w in enumerate(ws) for g in w if len(g) == 1)
    if d[w0] != 3: continue
    others = [i for i in range(13) if d[i] == 3 and i != w0]
    for keep in others:
        for r in range(2):
            for k in range(3):
                V = [[list(g) for g in w] for w in ws]
                w = V[w0]; q = next(g for g in w if len(g) == 1); w.remove(q); pr = [g for g in w if len(g) == 2]; pr[r].extend(q)
                o = next(i for i in others if i != keep); w = V[o]; pr = [g for g in w if len(g) == 2]; a, b = [g for i, g in enumerate(pr) if i != k]; a.extend(b); w.remove(b)
                f = lambda x: x - 1 - (x > p)
                open(f'st/{p}_{keep}_{r}{k}.txt', 'w').write('\n'.join(' | '.join(' '.join(str(f(x)) for x in g) for g in w) + ' |' for w in V) + '\n'); n += 1
print(n, 'starts')
