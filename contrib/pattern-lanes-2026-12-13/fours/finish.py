"""Shared last step: order the patterns, order the weeks inside each pattern and rename
the lane pairs of whole patterns.  None of this changes who meets whom in a pattern or
how often a bowler visits a lane pair in a pattern.  Simulated annealing on
   1000 x (bowlers on the same lane pair in consecutive weeks)
 +  100 x (couples meeting in consecutive weeks)
 +        (total lane-pair movement, a line with no wrap-around)
 + 100000 x (season visits of a bowler to a lane pair outside floor/ceil of weeks/L).
A pattern is a list of weeks; a week is a list of L groups (lane order); bowlers 0..v-1.
"""
import json, random, math, itertools


def cost(seq, v):
    c = 0
    L = len(seq[0]); lo, hi = len(seq) // L, -(-len(seq) // L)       # season visits must stay floor/ceil
    cnt = {}
    for wk in seq:
        for l, g in enumerate(wk):
            for p in g: cnt[p, l] = cnt.get((p, l), 0) + 1
    for p in range(v):
        for l in range(L):
            x = cnt.get((p, l), 0); c += 100000 * (max(0, x - hi) + max(0, lo - x))
    for a, b in zip(seq, seq[1:]):
        la = {p: l for l, g in enumerate(a) for p in g}
        lb = {p: l for l, g in enumerate(b) for p in g}
        mv = 0
        for p in range(v):
            d = abs(la[p] - lb[p]); mv += d
            if d == 0: c += 1000
        ca = {frozenset(x) for g in a for x in itertools.combinations(g, 2)}
        cb = {frozenset(x) for g in b for x in itertools.combinations(g, 2)}
        c += 100 * len(ca & cb) + mv
    return c


def build(blocks, order, worder, lperm):
    seq = []
    for b in order:
        for w in worder[b]:
            wk = blocks[b][w]; L = len(wk)
            new = [None] * L
            for l in range(L): new[lperm[b][l]] = wk[l]
            seq.append(new)
    return seq


def optimise(blocks, v, iters=20000, seed=1, fix_order=None):
    rnd = random.Random(seed); nb = len(blocks); L = len(blocks[0][0])
    order = list(range(nb)) if fix_order is None else list(fix_order)
    worder = [list(range(len(b))) for b in blocks]
    lperm = [list(range(L)) for _ in blocks]
    cur = cost(build(blocks, order, worder, lperm), v); best = (cur, list(order), [list(x) for x in worder], [list(x) for x in lperm])
    T0 = 300.0
    for it in range(iters):
        T = T0 * (1 - it / iters) + 0.5
        r = rnd.random(); b = rnd.randrange(nb)
        if r < 0.1 and fix_order is None:
            i, j = rnd.sample(range(nb), 2); order[i], order[j] = order[j], order[i]
            def undo(i=i, j=j): order[i], order[j] = order[j], order[i]
        elif r < 0.55:
            i, j = rnd.sample(range(len(worder[b])), 2); wb = worder[b]; wb[i], wb[j] = wb[j], wb[i]
            def undo(wb=wb, i=i, j=j): wb[i], wb[j] = wb[j], wb[i]
        else:
            i, j = rnd.sample(range(L), 2); lb = lperm[b]; lb[i], lb[j] = lb[j], lb[i]
            def undo(lb=lb, i=i, j=j): lb[i], lb[j] = lb[j], lb[i]
        new = cost(build(blocks, order, worder, lperm), v)
        if new <= cur or rnd.random() < math.exp((cur - new) / T):
            cur = new
            if cur < best[0]: best = (cur, list(order), [list(x) for x in worder], [list(x) for x in lperm])
        else:
            undo()
    c, order, worder, lperm = best
    return build(blocks, order, worder, lperm), [len(blocks[b]) for b in order], c


def write(path, seq, blens, v, method):
    weeks = [[p + 1 for g in wk for p in sorted(g)] for wk in seq]
    with open(path, "w") as f:
        f.write('{"players": %d, "group": 4, "lambda": 3, "blocks": %s,\n "weeks": [\n' % (v, json.dumps(blens)))
        f.write(",\n".join("  " + json.dumps(w) for w in weeks))
        f.write('\n ],\n "method": %s}\n' % json.dumps(method))
