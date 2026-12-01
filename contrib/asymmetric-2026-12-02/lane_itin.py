"""Exact lanes for fixed groups, by itineraries: one lane = one group per week, every bowler 1-2 visits.
Exact lanes exist iff G disjoint itineraries cover every (week, group) cell. Plain DFS, written without lane_bound.py."""
import json, sys
d = json.load(open(sys.argv[1])); W = [[set(g['group']) for g in wk] for wk in d['weeks']]
v, R, G = d['players'], len(W), max(len(w) for w in W)
assert all(len(w) == G for w in W)
its = []
def go(t, cnt, pick):
    if any(c > 2 for c in cnt.values()): return
    missing = sum(1 for p in range(1, v + 1) if cnt.get(p, 0) == 0)
    if missing > 4 * (R - t): return
    if t == R:
        if missing == 0: its.append(tuple(pick))
        return
    for i, g in enumerate(W[t]):
        for p in g: cnt[p] = cnt.get(p, 0) + 1
        go(t + 1, cnt, pick + [i])
        for p in g: cnt[p] -= 1
go(0, {}, [])
print('legal single-lane itineraries:', len(its))
by_first = {}
for it in its: by_first.setdefault(it[0], []).append(it)
def cover(k, used):
    if k == G: return True
    for it in by_first.get(k, []):          # lane k takes week-1 group k
        if all(it[w] not in used[w] for w in range(R)):
            for w in range(R): used[w].add(it[w])
            if cover(k + 1, used): return True
            for w in range(R): used[w].discard(it[w])
    return False
print('exact lanes possible:', cover(0, [set() for _ in range(R)]))
