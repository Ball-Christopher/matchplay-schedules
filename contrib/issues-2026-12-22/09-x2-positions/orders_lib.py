import itertools
from rename import junction
def orders_of(B, v, sp=2):
    """all week orders of round B with prefix spread <= sp: (same-lane, repeat meetings, order)"""
    n = len(B); J = [[junction(B[i], B[j]) if i != j else None for j in range(n)] for i in range(n)]; out = []
    cp = list(itertools.combinations(range(1, v+1), 2)); inc = [[int(any(a in g and b in g for g in w)) for a, b in cp] for w in B]
    def go(o, left, s, m, c):
        if max(c)-min(c) > sp: return
        if not left: out.append((s, m, tuple(o))); return
        for j in left:
            x = J[o[-1]][j] if o else (0, 0, 0); go(o+[j], left-{j}, s+x[0], m+x[1], [p+q for p, q in zip(c, inc[j])])
    go([], frozenset(range(n)), 0, 0, [0]*len(cp)); return out
