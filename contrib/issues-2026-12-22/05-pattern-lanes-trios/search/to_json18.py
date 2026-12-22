"""Expand lines of zero18.txt (long18.cpp) into weeks.  usage: to_json18.py zero18.txt line-number out.json"""
import sys, json
line = open(sys.argv[1]).read().splitlines()[int(sys.argv[2])]; q = list(map(int, line.split('|')[1].split())); P = {}; desc = []
sh = lambda p, s: p // 3 * 3 + (p % 3 + s) % 3
nm = lambda t: '{' + ','.join('abcdef'[p // 3] + str(p % 3) for p in t) + '}'
while q:
    kind, k = q[:2]; n = 6 if kind else 18; b = q[2:2 + n]; q = q[2 + n:]; W = P.setdefault(k, [])
    if kind: W.append([[sh(p, g) + 1 for p in b[3 * t:3 * t + 3]] for t in range(2) for g in range(3)])
    else: W += [[[sh(p, s) + 1 for p in b[3 * (l // 3 * 3 + (l - s) % 3):][:3]] for l in range(6)] for s in range(3)]
    desc.append('pattern %d %s ' % (k + 1, 'fixed week (one trio per track, developed over its 3 lane pairs)' if kind else 'base week (developed mod 3)') + ' '.join(nm(b[i:i + 3]) for i in range(0, n, 3)))
json.dump({"players": 18, "group": 3, "rounds": 1, "lambda": 2, "blocks": [len(P[k]) for k in sorted(P)], "weeks": [sum(w, []) for k in sorted(P) for w in P[k]],
  "method": "18 bowlers as 6 classes a-f of Z_3 (bowler = 3*class + x + 1); x -> x+1 rotates lane pairs 1-3 and 4-6 (before renaming). " + '; '.join(desc)}, open(sys.argv[3], 'w'))
