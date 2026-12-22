"""Counting conditions for a regular 13-bowler season: 19 weeks, three one-meeting rounds, one season mix.
Prints the season mixes, then every (round lengths, fours per round) split that survives, with the week shapes of each round."""
from itertools import combinations_with_replacement as cwr, product
S = [(a, b, c) for a in range(7) for b in range(5) for c in range(4) if 2*a + 3*b + 4*c == 13]
print('week shapes (pairs, trios, fours):', S)
for a4 in range(13):
    a3 = 17 - 2*a4; a2 = 19 - a3 - a4
    if a3 >= 0 and a2 >= 0:
        ok = 13*a2 % 2 == 0 and 13*a3 % 3 == 0 and 13*a4 % 4 == 0
        print('season mix', (a2, a3, a4), 'whole groups' if ok else 'not whole groups')
def rounds(w):
    """fours -> list of shape multisets with 78 couples and a possible per-bowler split. In w weeks a bowler with
    k fours has 12-w-2k trios and 2w-12+k pairs."""
    ks = [k for k in range(5) if 12 - w - 2*k >= 0 and 2*w - 12 + k >= 0]; out = {}
    for m in cwr(S, w):
        P, T, F = (sum(x[i] for x in m) for i in range(3))
        if P + 3*T + 6*F == 78 and 3*T == 13*(12 - w) - 8*F and 13*min(ks) <= 4*F <= 13*max(ks): out.setdefault(F, []).append(m)
    return ks, out
R = {w: rounds(w) for w in range(5, 10)}
for w, (ks, o) in R.items(): print('round of', w, 'weeks: fours per bowler', ks, 'fours in round -> sets of shapes', {f: len(m) for f, m in o.items()})
def shapes(w, F): return R[w][1][F]
if __name__ == '__main__':
    for ws in cwr(range(5, 10), 3):
        if sum(ws) != 19: continue
        hits = [f for f in product(*(sorted(R[w][1]) for w in ws)) if sum(f) == 13]
        print(ws, sorted({tuple(sorted(zip(ws, f))) for f in hits}))
    import json
    json.dump([[w, F, ms] for w, (k, o) in R.items() for F, ms in o.items()], open('tmp/shapes.json', 'w'))
