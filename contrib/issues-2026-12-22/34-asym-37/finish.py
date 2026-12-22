"""trial.txt + lanes_t.txt -> v37_trial.json. usage: finish.py"""
import json, sys, itertools
from collections import Counter
sys.dont_write_bytecode = True; sys.path.insert(0, '../../../tools')
from positions import assign
A, Z = [1, 2, 2, 3, 3, 3], [0, 0, 1, 0, 1, 2]; W = []
for l in open('trial.txt'):
    w = []
    for g in l.split('|'):
        if g.strip():
            b, m = g.split('/'); b = [int(x) + 1 for x in b.split()]; w.append((b, [sorted((b[A[e]], b[Z[e]])) for e in range(6) if int(m) >> e & 1]))
    W.append(w)
rows = []
for line in open('lanes_t.txt'):
    w, *l = map(int, line.split()); r = {}
    for (b, s), x in zip(W[w], l): c = r.setdefault(x, [[], []]); c[0] += b; c[1] += s
    rows.append(r)
pos = [{l: None for l in sorted(r)} for r in rows]
for k in (2, 3, 4):
    o = assign([[r[l][0] for l in sorted(r) if len(r[l][0]) == k] for r in rows], k)
    for r, p, q in zip(rows, pos, o):
        for l, g in zip([l for l in sorted(r) if len(r[l][0]) == k], q): p[l] = list(g)
weeks = [[{'lane': l + 1, 'group': p[l], 'scored': sorted(r[l][1])} for l in sorted(r)] for r, p in zip(rows, pos)]
c = Counter(tuple(e) for w in weeks for g in w for e in g['scored']); al = set(itertools.combinations(range(1, 38), 2))
seen = Counter((x, g['lane']) for w in weeks for g in w for x in g['group'])
d = {'players': 37, 'weeks_count': 13, 'lane_pairs': 10, 'status': 'Research trial only. Two couples never score and two score twice.', 'mix_1_2_3': [1, 1, 11],
     'distinct_opponent_pairs': len(c), 'missing': sorted(map(list, al - set(c))), 'repeated': sorted(list(e) for e in c if c[e] > 1), 'lane_bowlers_off': sum(any(seen[p, l] not in (1, 2) for l in range(1, 11)) for p in range(1, 38)),
     'method': 'The 38-bowler draw in 13 weeks (35-asym-38) without one bowler, then annealed with every mix kept exact (near.cpp).'}
open('v37_trial.json', 'w').write('{\n ' + ',\n '.join(json.dumps(k) + ': ' + json.dumps(v) for k, v in d.items()) + ',\n "weeks": [\n' + ',\n'.join('  ' + json.dumps(w) for w in weeks) + '\n ]\n}\n'); print({k: v for k, v in d.items() if k != 'weeks'})
