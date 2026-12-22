"""python3 prep.py HYBRID.json > round.txt : v n W, then per week: per lane k (groups) and each group: size bowlers (0-based)"""
import json, sys
d = json.load(open(sys.argv[1])); v = d['players']; n = d['lane_pairs']; print(v, n, len(d['weeks']))
for w in d['weeks']:
    for e in w:
        gs = [] if e is None else e['wrapped'] if isinstance(e, dict) else [e]
        print(len(gs), *[x for g in gs for x in [len(g)] + [p - 1 for p in g]], end='  ')
    print()
