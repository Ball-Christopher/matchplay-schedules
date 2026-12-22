"""Stand-alone check of M10_K5_B9.json beside the published draw. Standard library only, no code shared with the search or the library.
Counts block by block with dictionaries. python3 check.py"""
import json
from collections import defaultdict
from pathlib import Path
H = Path(__file__).resolve().parent
new = json.load(open(H/'M10_K5_B9.json'))['draw']
old = next(s for s in json.load(open(H.parents[2]/'qualifying/schemes.json'))['schemes'] if s['id'] == 'M10_K5_B9')['draw']
FOLLOWS = {1: 4, 3: 1, 5: 3, 2: 5, 4: 2}          # position -> the position bowled straight after, five on a pair
def measure(D):
    everyone = set(range(1, 51)); assert len(D) == 9
    met, fol, seat, went = defaultdict(int), defaultdict(int), defaultdict(int), {p: [] for p in everyone}
    over = defaultdict(int); before = [[] for _ in range(10)]     # before[l]: earlier visitors, one entry a visit
    for block in D:
        assert len(block) == 10 and all(len(g) == 5 for g in block) and set().union(*block) == everyone
        for l, g in enumerate(block):
            for a in g:
                went[a].append(l); pos = g.index(a)+1; seat[a, pos] += 1; fol[a, g[FOLLOWS[pos]-1]] += 1
                for b in g:
                    if a < b: met[a, b] += 1
                for b in before[l]:
                    if a != b: over[a, b] += 1    # a takes over from b
        for l, g in enumerate(block): before[l] += g
    couples = [(a, b) for a in everyone for b in everyone if a < b]
    gap = [abs(over[c]-over[c[::-1]]) for c in couples]; share = [over[c]+over[c[::-1]] for c in couples]
    either = [fol[c]+fol[c[::-1]] for c in couples]; m = [met[c] for c in couples]; visits = [went[p].count(l) for p in everyone for l in range(10)]
    left = [seat[p, 1]+seat[p, 3]+seat[p, 5] for p in everyone]; spots = [[seat[p, q] for q in range(1, 6)] for p in everyone]
    even = -(-sum(share)//len(share)); link = [sum(i in went[p] and j in went[p] for p in everyone) for j in range(10) for i in range(j)]
    move = {p: [abs(x-y) for x, y in zip(went[p], went[p][1:])] for p in everyone}
    friends = {p: {q for c, times in met.items() if times and p in c for q in c if q != p} for p in everyone}
    reach, todo = {1}, [1]
    while todo:
        for q in friends[todo.pop()]-reach: reach.add(q); todo.append(q)
    return {'visits to one lane pair, fewest and most': (min(visits), max(visits)), 'most meetings of a couple': max(m), 'repeated meetings': sum(x-1 for x in m if x > 1),
      'fewest meetings of a couple': min(m), 'couples who meet': sum(x > 0 for x in m), 'opponents per bowler, fewest and most': (min(map(len, friends.values())), max(map(len, friends.values()))),
      'most ordered follows, repeats': (max(fol.values()), sum(x-1 for x in fol.values() if x > 1)), 'most follows either way, repeats': (max(either), sum(x-1 for x in either if x > 1)),
      'left starts, fewest and most': (min(left), max(left)), 'spread of positions': max(max(s)-min(s) for s in spots),
      'one connected group': len(reach) == 50, 'bowlers linking two lane pairs, fewest and most': (min(link), max(link)),
      'takeover gap: worst, total': (max(gap), sum(gap)), 'couples whose takeovers add to an odd number': sum(s % 2 for s in share),
      'sharing: most, over the even share': (max(share), sum(max(0, s-even) for s in share)),
      'walk: worst bowler, longest move, total': (max(map(sum, move.values())), max(map(max, move.values())), sum(map(sum, move.values()))),
      'stays, quick returns': (sum(x.count(0) for x in move.values()), sum(w[i] == w[i-2] for w in went.values() for i in range(2, 9)))}
a, b = measure(old), measure(new)
for k in a: print(f'{k:50} published {str(a[k]):12} new {str(b[k]):12}{"" if a[k] != b[k] else "same"}')
assert b['most meetings of a couple'] == 1 and b['couples who meet'] == 900 and b['visits to one lane pair, fewest and most'] == (0, 1)
