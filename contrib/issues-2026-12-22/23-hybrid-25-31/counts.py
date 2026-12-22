"""Counting table for a symmetry of prime order p that maps weeks to weeks, in a hybrid of trios and fours.
usage: counts.py v trios fours weeks. For each prime and number f of fixed bowlers, lists the possible shapes (trios, fours) of the fixed weeks.
Uses: a group with two fixed bowlers, or a fixed bowler's group in a fixed week, is fixed; cycles of bowlers are met inside at most once."""
import sys, itertools, functools
def table(v, D3, D4, R, p):
    shapes = [(a, b) for a in range(v // 3 + 1) for b in range(v // 4 + 1) if 3 * a + 4 * b == v]; T3 = v * D3 // 3; T4 = v * D4 // 4
    @functools.lru_cache(None)
    def week(sh, f):
        """possible totals (couples among fixed bowlers, whole cycles met, fixed bowlers in fours) of a fixed week"""
        a, b = sh; m = (v - f) // p; out = set()
        # fixed blocks as (size, fixed bowlers, whole cycles)
        kinds = [(s, j, (s - j) // p) for s in (3, 4) for j in range(s + 1) if (s - j) % p == 0]
        for n in itertools.product(*[range(((a if k[0] == 3 else b)) + 1) for k in kinds]):
            if sum(x * k[1] for x, k in zip(n, kinds)) != f: continue
            fa = a - sum(x for x, k in zip(n, kinds) if k[0] == 3); fb = b - sum(x for x, k in zip(n, kinds) if k[0] == 4)
            if fa < 0 or fb < 0 or fa % p or fb % p: continue
            w = sum(x * k[2] for x, k in zip(n, kinds))
            if w + fa + fa // p * (3 - p) + fb + fb // p * (4 - p) != m: continue   # p images of a block hold as many cycles as the block has bowlers
            inner = sum(x * k[2] * (1 if p < 5 else 0) for x, k in zip(n, kinds))
            out.add((sum(x * k[1] * (k[1] - 1) // 2 for x, k in zip(n, kinds)), inner, sum(x * k[1] for x, k in zip(n, kinds) if k[0] == 4)))
        return out
    res = {}
    for f in range(v % p, v, p):
        m = (v - f) // p; ok = []
        for F in range(R % p, R + 1, p):
            for c in itertools.combinations_with_replacement(shapes, F):
                rest = [T3 - sum(x[0] for x in c), T4 - sum(x[1] for x in c)]; B = (R - F) // p
                if not any(sum(x[0] for x in b) * p == rest[0] and sum(x[1] for x in b) * p == rest[1] and (f < 2 or all(f <= x[0] + x[1] for x in b)) for b in itertools.combinations_with_replacement(shapes, B)): continue
                S = {(0, 0, 0)}
                for sh in c: S = {(x + i, y + j, z + k) for x, y, z in S for i, j, k in week(sh, f) if x + i <= f * (f - 1) // 2 and y + j <= m}
                # fixed-fixed couples all met; for p = 2 every swapped pair must meet in a fixed group; fours of a fixed bowler: 4-places left over come in p's
                if any(x == f * (f - 1) // 2 and (p > 2 or y == m) and z <= f * D4 and f * F - z <= f * D3 and (f != 1 or ((D4 - z) % p == 0 and (D3 - F + z) % p == 0)) for x, y, z in S): ok.append(c)
        if ok: res[f] = ok
    return res
if __name__ == '__main__':
    v, a, b, R = map(int, sys.argv[1:])
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31):
        t = table(v, a, b, R, p) if p <= v else {}
        print('order', p, 'impossible' if not t else '')
        for f, ok in t.items(): print('  ', f, 'fixed bowlers:', len(ok), 'sets of fixed weeks', [''.join(map(str, [f'{x[0]}+{x[1]} ' for x in c])) or 'none' for c in ok[:12]])
