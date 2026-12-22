"""Separate check of the 21 December claim that no three weeks can be clash-free.
Three clash-free weeks: call the first two lane pairs row and column; the third is a Latin square.  All 576
labelled squares are tried, since one set of lane pairs serves every week.  Each bowler (r,c) then needs three
more letters with 1 or 2 visits to every lane pair, four bowlers a cell, and all couples meeting.
usage: check_latin.py [--anylanes]   (--anylanes drops the visits rule: the positive control, which must find
the affine plane plus a sixth week)"""
import itertools, sys
miss = 0; lo, hi = (0, 6) if '--anylanes' in sys.argv else (1, 2)
P4 = list(itertools.permutations(range(4)))
squares = [s for s in itertools.product(P4, repeat=4) if all(len({r[c] for r in s}) == 4 for c in range(4))]
assert len(squares) == 576
nodes = found = 0; skipped = 0
def solve(L):
    global nodes, found
    heads = [(r, c, L[r][c]) for r in range(4) for c in range(4)]
    tails = [[t for t in itertools.product(range(4), repeat=3)
              if all(lo <= (h + t).count(s) <= hi for s in range(4))] for h in heads]
    if not all(tails): return None
    met = [[any(a == b for a, b in zip(x, y)) for y in heads] for x in heads]
    used = [[0] * 4 for _ in range(3)]; pick = {}
    def go(dom, left):
        global nodes, found
        nodes += 1
        if len(pick) == 16:
            found += 1; print("found", ["".join(map(str, heads[i] + pick[i])) for i in range(16)]); return True
        i = min(dom, key=lambda k: len(dom[k]))
        for t in dom[i]:
            bad = sum(not met[i][j] and not any(a == b for a, b in zip(t, pick[j])) for j in pick)
            if bad > left: continue
            for c in range(3): used[c][t[c]] += 1
            pick[i] = t; nd = {}
            for j, ts in dom.items():
                if j == i: continue
                nd[j] = [u for u in ts if all(used[c][u[c]] < 4 for c in range(3))
                         and (left - bad > 0 or met[i][j] or any(a == b for a, b in zip(t, u)))]
                if not nd[j]: break
            else:
                if go(nd, left - bad): return True
            del pick[i]
            for c in range(3): used[c][t[c]] -= 1
        return False
    return go({i: tails[i] for i in range(16)}, miss)
for L in squares:
    r = solve(L)
    if r is None: skipped += 1
    if r: break
print(f"576 squares, {skipped} impossible at once, {nodes} nodes, {found} found")
