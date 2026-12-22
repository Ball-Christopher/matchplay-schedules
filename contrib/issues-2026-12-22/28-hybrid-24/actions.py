"""Every action of a small group on the 24 bowlers and 9 weeks whose elements of order 2 and 3 pass counts.py, up to the
choice of orbit types. usage: actions.py group... ; writes cfgs/<group>_<n>.txt and prints them. From ../22-hybrid-38/actions.py."""
import sys, os
import layout
from layout import close, subgroups, cfg
MIX = (1, 2, 6); V = 24; R = 9
T3 = {(0, 3), (0, 6)}                                                        # counts.py; (6, 3) is excluded by hand (README)
T2 = {(0, 1), (0, 3), (0, 5), (0, 7), (0, 9), (2, 1), (2, 3), (4, 3), (6, 3)}
if os.environ.get('CONTROL'):                                                # 2/0/7, where seasons are known
    MIX = (2, 0, 7); T3 = {(0, 0), (0, 3), (0, 6), (3, 3)}; T2 = {(0, 1), (0, 3), (0, 5), (0, 7), (0, 9), (2, 1), (4, 1), (4, 3), (8, 3), (8, 5)}
def perm(n, *cs):
    p = list(range(n))
    for c in cs:
        for a, b in zip(c, c[1:] + c[:1]): p[a] = b
    return tuple(p)
GR = {'z4': [perm(4, [0,1,2,3])], 'v4': [perm(4, [0,1]), perm(4, [2,3])], 'z6': [perm(5, [0,1,2],[3,4])], 's3': [perm(3,[0,1,2]), perm(3,[0,1])],
      'z12': [perm(7,[0,1,2],[3,4,5,6])], 'z6z2': [perm(7,[0,1,2]), perm(7,[3,4]), perm(7,[5,6])], 'a4': [perm(4,[0,1,2]), perm(4,[0,1],[2,3])],
      'd6': [perm(5,[0,1,2]), perm(5,[0,1]), perm(5,[3,4])], 'dic3': [perm(7,[0,1,2]), perm(7,[0,1],[3,4,5,6])],
      'z9': [perm(9,list(range(9)))], 'z3z3': [perm(6,[0,1,2]),perm(6,[3,4,5])], 'z8': [perm(8,list(range(8)))], 'z4z2': [perm(6,[0,1,2,3]), perm(6,[4,5])], 'd4': [perm(4,[0,1,2,3]), perm(4,[0,2])], 'z2_3': [perm(6,[0,1]),perm(6,[2,3]),perm(6,[4,5])],
      'q8': [perm(8,[0,1,2,3],[4,5,6,7]), perm(8,[0,4,2,6],[1,7,3,5])],
      's4': [perm(4,[0,1,2,3]), perm(4,[0,1])], 'z2': [perm(2,[0,1])], 'z3': [perm(3,[0,1,2])], 'z4z2z2': [perm(8,[0,1,2,3]),perm(8,[4,5]),perm(8,[6,7])],
      'sl23': [perm(8,[0,1,2,3],[4,5,6,7]), perm(8,[0,4,2,6],[1,7,3,5]), perm(8,[1,4,7],[3,6,5])]}
def run(name, write=True):
    G = close(GR[name]); n = len(G); idx = {g: i for i, g in enumerate(G)}; ng = len(GR[name]); gi = [idx[g] for g in GR[name]]
    mul = [[idx[tuple(a[i] for i in b)] for b in G] for a in G]
    subs = subgroups(G, range(n)); acts = []
    for H in subs:
        cos, seen = [], {}
        for a in range(n):
            c = frozenset(mul[a][h] for h in H)
            if c not in seen: seen[c] = len(cos); cos.append(c)
        acts.append([[seen[frozenset(mul[g][x] for x in c)] for c in cos] for g in range(n)])
    order = []
    for g in range(n):
        x, o = g, 1
        while x: x = mul[g][x]; o += 1
        order.append(o)
    cl = [g for g in range(n) if order[g] in (2, 3)]; fix = [[sum(a[g][i] == i for i in range(len(a[g]))) for g in cl] for a in acts]
    size = [len(a[0]) for a in acts]
    def multis(tot):
        def rec(k, left):
            if k == len(size):
                if left == 0: yield ()
                return
            for c in range(left // size[k] + 1):
                for r in rec(k + 1, left - c * size[k]): yield (c,) + r
        return rec(0, tot)
    def fx(m): return tuple(sum(c * fix[k][j] for k, c in enumerate(m)) for j in range(len(cl)))
    TB = {2: T2, 3: T3}; okf = [{f for f, w in TB[order[g]]} for g in cl]
    P = [(m, f) for m in multis(V) for f in [fx(m)] if all(a in s for a, s in zip(f, okf)) ]
    Wk = [(m, fx(m)) for m in multis(R)]; out = []
    good = lambda g, f, w: (f, w) in TB[order[g]]
    for m, f in P:
        for mw, fw in Wk:
            if all(good(g, a, b) for g, a, b in zip(cl, f, fw)): out.append((m, mw))
    def gens(m):
        res = [[] for _ in gi]
        for k, c in enumerate(m):
            for _ in range(c):
                b = len(res[0])
                for r, g in zip(res, gi): r += [b + x for x in acts[k][g]]
        return res
    print(name, 'order', n, 'orbit types', size, 'layouts', len(out), file=sys.stderr)
    if write:
        for i, (m, mw) in enumerate(out):
            cfg(f'{name}_{i}', gens(m), gens(mw), MIX); print(f'{name}_{i}', 'bowlers', m, 'weeks', mw, 'types', size)
if __name__ == '__main__':
    for g in sys.argv[1:]: run(g)
