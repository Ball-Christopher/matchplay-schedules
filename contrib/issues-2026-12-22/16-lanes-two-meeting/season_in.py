"""Split a season file into round files and a start line for fast: python3 season_in.py FILE PREFIX [copies]"""
import json, sys
d = json.load(open(sys.argv[1])); t = 0; st = []; v = d['players']
for r, b in enumerate(d['blocks'], 1):
    out = [f"{v} {d['lane_pairs']} {b}"]
    for w in d['weeks'][t:t + b]:
        l = []
        for i, e in enumerate(w):
            gs = [] if e is None else e['wrapped'] if isinstance(e, dict) else [e]; l += [len(gs)] + [x for g in gs for x in [len(g)] + [p - 1 for p in g]]; st += [i] * len(gs)
        out.append(' '.join(map(str, l)))
    t += b; open(f'{sys.argv[2]}_{r}.txt', 'w').write('\n'.join(out) + '\n')
open(sys.argv[2] + '_s.txt', 'w').write((' '.join(map(str, st + list(range(v)))) + '\n') * int(sys.argv[3] if len(sys.argv) > 3 else 1))
