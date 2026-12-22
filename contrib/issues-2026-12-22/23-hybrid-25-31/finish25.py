"""usage: lanecol 0 < g25.txt | finish25.py raw.json out.json. Puts the groups on the lanes lanecol found and balances positions."""
import sys, json, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/../../../tools'); from positions import assign
W = json.load(open(sys.argv[1]))['weeks']; l = next(x for x in sys.stdin if x.startswith('lanes')); n = 8
lane = {int(g): i for i, c in enumerate(l.split('|')[1:]) for g in c.split()}; k = 0; ids = []
for w in W: ids.append(list(range(k, k + len(w)))); k += len(w)
W = [[list(g) for g in w] for w in W]
for s in (3, 4):
    o = assign([[g for g in w if len(g) == s] for w in W], s)
    for w, q in zip(W, o):
        it = iter(q)
        for i, g in enumerate(w):
            if len(g) == s: w[i] = next(it)
out = []
for w, I in zip(W, ids):
    r = [None] * n
    for g, i in zip(w, I): assert r[lane[i]] is None; r[lane[i]] = g
    out.append(r)
json.dump({'players': 25, 'lane_pairs': n, 'mix_2_3_4': [0, 6, 4], 'lane_bowlers_off': 0, 'wrapped_lanes': 0,
           'method': 'Order-five symmetry on bowlers (5 five-cycles) and weeks (2 five-cycles), complete orbit search; lanes by complete search', 'weeks': out}, open(sys.argv[2], 'w'), indent=1)
