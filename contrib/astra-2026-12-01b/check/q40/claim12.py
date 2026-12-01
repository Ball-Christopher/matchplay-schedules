import json, itertools, sys
from collections import Counter
S = {s['id']: s for s in json.load(open(sys.argv[1]))['schemes'] if s['id'] in ('M10_K4_B10','M10_K4_B11','M10_K4_B12')}
B10, B11 = S['M10_K4_B10']['draw'], S['M10_K4_B11']['draw']
def basic(D, name):
    nb = len(D); ok = True
    for b in D:
        assert len(b) == 10 and sorted(x for g in b for x in g) == list(range(1, 41)), name
    meet = Counter(); lane = Counter(); follow = Counter()
    for b in D:
        for p, g in enumerate(b):
            for x in g: lane[x, p] += 1
            for x, y in itertools.combinations(g, 2): meet[frozenset((x, y))] += 1
            a, bb, c, d = g
            for lead, fol in ((a, c), (c, bb), (bb, d), (d, a)): follow[lead, fol] += 1
    lanepro = Counter(tuple(sorted(Counter(lane[x, p] for p in range(10)).items())) for x in range(1, 41))
    opp = Counter(sum(1 for x2 in range(1, 41) if x2 != x and meet[frozenset((x, x2))]) for x in range(1, 41))
    rep = sum(v - 1 for v in meet.values() if v > 1)
    print(f"{name}: blocks={nb} lane-count profile per bowler {dict(lanepro)}; max meet={max(meet.values())}, "
          f"repeat meetings={rep}; distinct-opponent counts {dict(opp)}; max ordered follow={max(follow.values())}")
    return meet, lane, follow
basic(B10, 'B10')
m11, l11, f11 = basic(B11, 'B11')
# 11th block repeats per foursome
print('B11 block 11 repeats per foursome:', [sum(1 for x, y in itertools.combinations(g, 2) if m11[frozenset((x, y))] > 1) for g in B11[10]])
uf = Counter(frozenset(k) for k, v in f11.items() for _ in range(v))
print('B11 max unordered follow count (either direction summed):', max(uf.values()))
# renumbering: signature = pair index per block over first 10 blocks
def sig(D):
    s = {x: [None]*10 for x in range(1, 41)}
    for bi in range(10):
        for p, g in enumerate(D[bi]):
            for x in g: s[x][bi] = p
    return {x: tuple(v) for x, v in s.items()}
s10 = {v: k for k, v in sig(B10).items()}; assert len(s10) == 40
s11 = sig(B11)
sigma = {x: s10[s11[x]] for x in range(1, 41)}
assert sorted(sigma.values()) == list(range(1, 41))
same = all(sorted(sigma[x] for x in B11[bi][p]) == sorted(B10[bi][p]) for bi in range(10) for p in range(10))
print('B11 blocks 1-10 == B10 groups+lanes under renumbering:', same, ' identity renumbering?', all(sigma[x]==x for x in sigma))
# Claim 2: unmet graph after first 10 blocks has no K4
met = set()
for b in B11[:10]:
    for g in b:
        for x, y in itertools.combinations(g, 2): met.add((min(x,y), max(x,y)))
un = {x: {y for y in range(1, 41) if y != x and (min(x,y), max(x,y)) not in met} for x in range(1, 41)}
print('unmet degrees:', Counter(len(v) for v in un.values()))
k3 = sum(1 for a in range(1,41) for b in un[a] if b > a for c in un[a] & un[b] if c > b)
k4 = sum(1 for a in range(1,41) for b in un[a] if b > a for c in un[a] & un[b] if c > b for d in un[a] & un[b] & un[c] if d > c)
print(f'claim2: unmet triangles={k3}, unmet K4s (foursomes with no prior meeting)={k4}')
