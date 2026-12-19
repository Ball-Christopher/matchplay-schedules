"""Ring of ten, clean: count the host layouts (stage A).

R = 0..9. Week w (0..8) has R pairs {w+i, w-i} mod 9 for i = 1..4 and {9, w}.
A clean layout chooses E0 (five R pairs left alone, one per week, a perfect
matching), E1 (five R pairs taking one free player), and 15 rainbow matchings,
one per free player: perfect matchings of R whose edges lie in five different
weeks. Every R pair outside E0 and E1 is used by exactly two free players,
every E1 pair by exactly one, E0 pairs by none.
"""
import sys
from itertools import combinations
from functools import lru_cache

R = range(10)
def week(e):
    a, b = e
    if b == 9:
        return a
    return (a + b) * 5 % 9          # (a+b)/2 mod 9
EDGES = [e for e in combinations(R, 2)]
assert sorted(week(e) for e in EDGES).count(0) == 5

def perfect_matchings(vs):
    if not vs:
        yield []
        return
    a = vs[0]
    for b in vs[1:]:
        rest = [v for v in vs if v not in (a, b)]
        for m in perfect_matchings(rest):
            yield [(a, b)] + m

RAINBOW = [tuple(sorted(m)) for m in perfect_matchings(list(R)) if len({week(e) for e in m}) == 5]
print("rainbow matchings:", len(RAINBOW), flush=True)

# symmetries of the circle method: x -> a*x + b on Z9 (a unit), 9 fixed; they permute weeks
def sym(a, b):
    return lambda x: 9 if x == 9 else (a * x + b) % 9
SYMS = [sym(a, b) for a in (1, 2, 4, 5, 7, 8) for b in range(9)]
for s in SYMS:   # check each maps week classes to week classes
    for w in range(9):
        ws = {week(tuple(sorted((s(x), s(y))))) for (x, y) in EDGES if week((x, y)) == w}
        assert len(ws) == 1
def img(m, s):
    return tuple(sorted(tuple(sorted((s(x), s(y)))) for x, y in m))

reps, seen = [], set()
for m in RAINBOW:
    if m in seen:
        continue
    orb = {img(m, s) for s in SYMS}
    seen |= orb
    reps.append(m)
print("E0 classes:", len(reps))

def stage_a(E0, E1):
    """All multisets of 15 rainbow matchings meeting the cover counts.
    Branch on the uncovered edge with fewest options and take ALL its remaining
    covers at once (one candidate, or an unordered pair i <= j), so every
    multiset is produced exactly once."""
    need = {e: 2 for e in EDGES}
    for e in E0: need[e] = 0
    for e in E1: need[e] = 1
    cands = [m for m in RAINBOW if all(need[e] > 0 for e in m)]
    by_edge = {e: [i for i, m in enumerate(cands) if e in m] for e in EDGES}
    sols, chosen = [], []
    def ok(i, k=1):
        return all(need[f] >= k for f in cands[i])
    def rec(left):
        if left == 0:
            if all(v == 0 for v in need.values()):
                sols.append(tuple(sorted(chosen)))
            return
        best, bopts, bestf = None, None, None
        for e, v in need.items():
            if v == 0: continue
            opts = [i for i in by_edge[e] if ok(i)]
            # branching factor: n for a single cover, n(n+1)/2 for a pair
            f = len(opts) if v == 1 else len(opts) * (len(opts) + 1) // 2
            if best is None or f < bestf:
                best, bopts, bestf = e, opts, f
            if not opts: return
        v = need[best]
        if v == 1:
            choices = [(i,) for i in bopts]
        else:
            choices = [(i, j) for a, i in enumerate(bopts) for j in bopts[a:]]
        for c in choices:
            if len(c) > left: continue
            for i in c:
                for f in cands[i]: need[f] -= 1
            chosen.extend(c)
            if all(x >= 0 for x in need.values()):
                rec(left - len(c))
            for _ in c: chosen.pop()
            for i in c:
                for f in cands[i]: need[f] += 1
    rec(15)
    return {tuple(cands[i] for i in s) for s in set(sols)}

if __name__ == "__main__":
    total = 0
    for k, E0 in enumerate(reps):
        E0s = set(E0)
        w0 = {week(e) for e in E0}
        E1s = [m for m in RAINBOW if not (set(m) & E0s)]
        n = 0
        for E1 in E1s:
            s = stage_a(E0s, set(E1))
            n += len(s)
        print(f"E0 class {k}: {len(E1s)} choices of E1, {n} layouts (with repeats across symmetric E1)")
        total += n
        sys.stdout.flush()
    print("total", total)
