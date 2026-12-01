# dump draws as text: one line per block, 40 ints (10 groups of 4, 0-based), pair order kept
import json, sys
S = {s['id']: s for s in json.load(open(sys.argv[1]))['schemes']}
for sid in ('M10_K4_B10','M10_K4_B11','M10_K4_B12'):
    with open(sid + '.txt', 'w') as f:
        for b in S[sid]['draw']:
            f.write(' '.join(str(x-1) for g in b for x in g) + '\n')
# PG(3,3) designs: point [c,r] -> n = c + 8r ; translate r -> r+1 mod 5
with open('pg33_designs.txt', 'w') as f:
    for line in open(sys.argv[2]):
        d = json.loads(line)
        tr = lambda L, t: [c + 8*((r+t) % 5) for c, r in L]
        spreads = []
        for sp in d['fixed']:
            spreads.append([tr(L, t) for L in sp for t in range(5)])
        for sp in d['orbit']:
            for t in range(5): spreads.append([tr(L, t) for L in sp])
        assert len(spreads) == 13
        for sp in spreads:
            assert len(sp) == 10 and sorted(x for L in sp for x in L) == list(range(40))
        pairs = set()
        for sp in spreads:
            for L in sp:
                for i in range(4):
                    for j in range(i+1, 4): pairs.add((min(L[i],L[j]), max(L[i],L[j])))
        assert len(pairs) == 780, len(pairs)  # every pair exactly once (130 lines * 6 = 780)
        f.write(' '.join(str(x) for sp in spreads for L in sp for x in L) + '\n')
print('ok')
