"""Independent check: are all shared groups of the 30-bowler asymmetric draw made only of complete scored groups? Writes them as plain groups."""
import json, sys, itertools
d = json.load(open(sys.argv[1])); C = {}; W = []; kinds = {}
for wk in d['weeks']:
    row = []
    for e in wk:
        S = {frozenset(x) for x in e['scored']}; left = set(e['group']); comps = []
        while left:
            c = {left.pop()}; grow = True
            while grow:
                grow = False
                for x in S:
                    if x & c and not x <= c: c |= x; grow = True
            left -= c; comps.append(sorted(c))
        for c in comps:
            assert len(c) > 1 and all(frozenset(x) in S for x in itertools.combinations(c, 2)), e
            for x in itertools.combinations(c, 2): C[x] = C.get(x, 0) + 1
            row.append(c)
        k = tuple(sorted(map(len, comps))); kinds[k] = kinds.get(k, 0) + 1
    W.append(row)
v = d['players']; assert len(C) == v * (v - 1) // 2 and set(C.values()) == {1}
print('all scored groups complete; lane contents', kinds)
json.dump({'weeks': W}, open(sys.argv[2], 'w'))
