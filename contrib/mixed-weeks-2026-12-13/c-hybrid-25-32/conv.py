"""Conversions that keep the published lanes. (a) 3way/v27_vacant.toml -> 26 bowlers 1/12/0. (b) v30 asymmetric draw -> regular, wrapped pairs written out."""
import json, tomllib
d = tomllib.load(open('../../../3way/v27_vacant.toml', 'rb'))['schedule']['weeks']
W = [[[p for p in w[i:i+3] if p != 27] for i in range(0, 27, 3)] for w in d]
json.dump({'players': 26, 'lane_pairs': 9, 'mix_2_3_4': [1, 12, 0], 'lane_bowlers_off': 0, 'wrapped_lanes': 0, 'method': 'The 27-slot trios round with slot 27 empty (3way/v27_vacant.toml), written as a regular hybrid: the bowler pair beside the empty slot plays 2-way.', 'weeks': W}, open('v26_13w_1-12-0.json', 'w'), indent=1)
import sys; sys.path.insert(0, '../../../tools')
from positions import assign
def spread(f):
    d = json.load(open(f)); W = d['weeks']
    for k in (2, 3, 4):
        it = [x for wk in W for x in wk if isinstance(x, list) and len(x) == k]
        o = assign([[x for x in wk if isinstance(x, list) and len(x) == k] for wk in W], k)
        for a, b in zip(it, [x for r in o for x in r]): a[:] = b
    json.dump(d, open(f, 'w'), indent=1)
spread('v26_13w_1-12-0.json'); a = json.load(open('../../../hybrid/asymmetric/draws/v30_11w_1-2-8.json')); R = []; nw = 0
for wk in a['weeks']:
    row = [None] * 8
    for e in wk:
        if len(e['scored']) == 2 and len(e['group']) == 4:
            row[e['lane'] - 1] = {'wrapped': [list(x) for x in e['scored']]}; nw += 1
        else:
            assert len(e['scored']) == len(e['group']) * (len(e['group']) - 1) // 2; row[e['lane'] - 1] = e['group']
    R.append(row)
json.dump({'players': 30, 'lane_pairs': 8, 'mix_2_3_4': [1, 2, 8], 'lane_bowlers_off': 0, 'wrapped_lanes': nw, 'method': 'hybrid/asymmetric/draws/v30_11w_1-2-8.json (32-bowler hybrid minus a matched pair) rewritten as a regular hybrid: every scored group is complete; two doubles on one lane pair are a wrapped lane.', 'weeks': R}, open('v30_11w_1-2-8.json', 'w'), indent=1)
