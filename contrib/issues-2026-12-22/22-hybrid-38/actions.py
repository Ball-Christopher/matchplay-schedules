"""Every action of a small group on the 38 bowlers and the weeks that passes the counting rules (README), up to the
choice of orbit types. usage: actions.py weeks group... ; writes cfgs/<weeks>_<group>_<n>.txt and prints them."""
import sys, itertools
import layout
from layout import close, subgroups, cfg, cyc
MIX = {15: (1, 6, 8), 14: (1, 3, 10)}
T3 = {15: {(2, 3), (2, 6)}, 14: {(2, 2), (2, 5), (8, 5)}}
def inv_ok(R, f, w):
    """order two with f fixed bowlers and w fixed weeks. A fixed bowler F in a fixed week is in FF, FFF, FFFF, Faa' or FFaa';
    in moving weeks its groups come in pairs, so its fixed-week counts have the parity of the mix (1 double)."""
    _, T, Q = MIX[R]
    if f % 2 or (R - w) % 2: return False
    if f == 0: return w >= 1                     # 19 doubles, so one is fixed, and so is its week
    m = (38 - f) // 2; best = 99; bm = 0
    for t in range(T % 2, T + 1, 2):
        q = w - 1 - t
        if q < 0 or q > Q or (q - Q) % 2: continue
        for t3 in range(t + 1):
            for q4 in range(q + 1):
                if f - 2 == 2 * t3 + 3 * q4 + (q - q4):
                    best = min(best, (t - t3) + (q - q4) / 2); bm = max(bm, (t - t3) + (q - q4))   # swapped couples used by F; couples F-orbit met in fixed weeks
    if f * best > m: return False                # each swapped couple meets once
    return f * (m - bm) <= (R - w) * m           # F's groups in moving weeks are disjoint and hold no two images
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
      's4': [perm(4,[0,1,2,3]), perm(4,[0,1])], 'sl23': None}
def run(R, name, write=True):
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
    okf = [{f for f, w in T3[R]} if order[g] == 3 else {f for f in range(0, 39) for w in range(R + 1) if inv_ok(R, f, w)} for g in cl]
    P = [(m, f) for m in multis(38) for f in [fx(m)] if all(a in s for a, s in zip(f, okf)) and (n < 4 or m[0] > 0)]
    Wk = [(m, fx(m)) for m in multis(R)]; out = []
    memo = {}
    def good(g, f, w):
        if (g, f, w) not in memo: memo[g, f, w] = (f, w) in T3[R] if order[g] == 3 else inv_ok(R, f, w)
        return memo[g, f, w]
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
    print(R, name, 'order', n, 'orbit types', size, 'layouts', len(out), file=sys.stderr)
    if write:
        for i, (m, mw) in enumerate(out):
            cfg(f'{R}_{name}_{i}', gens(m), gens(mw), MIX[R]); print(f'{R}_{name}_{i}', 'bowlers', m, 'weeks', mw, 'types', size)
if __name__ == '__main__':
    print('involutions', sys.argv[1], [(f, w) for f in range(0, 39) for w in range(16) if inv_ok(int(sys.argv[1]), f, w)], file=sys.stderr)
    for g in sys.argv[2:]: run(int(sys.argv[1]), g, True)
