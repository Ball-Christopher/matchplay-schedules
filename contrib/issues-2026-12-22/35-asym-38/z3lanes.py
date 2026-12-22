"""Input for z3lanes.cpp from a found draw and one order-three symmetry with a single fixed week: z3lanes.py sub1 weeks.json"""
import json, sys
g = json.load(open(f'cfgs/{sys.argv[1]}.json'))['gens'][0]; W = json.load(open(sys.argv[2])); wk = [x - 38 for x in g[38:]]
print(*g[:38]); fixed = [w for w in range(13) if wk[w] == w]; assert len(fixed) == 1; seen = set(fixed); O = [fixed]
for w in range(13):
    if w not in seen: O.append([w, wk[w], wk[wk[w]]]); seen |= set(O[-1])
print(*[w for o in O for w in o])
for o in O: print(len(W[o[0]]), *[' '.join(map(str, [len(b)] + [p - 1 for p in b])) for b in W[o[0]]])
for w in W: print(len(w), *[' '.join(map(str, [len(b)] + [p - 1 for p in b])) for b in w])
