"""Lanes and positions for a joint.py result: python3 finish_joint.py IN.json lane_pairs seconds"""
import sys, json, os
from collections import Counter
from build_season import build, dump, HERE, ROOT
import check_multi
d = json.load(open(sys.argv[1])); n = int(sys.argv[2]); v = d['players']; paths = []
mixes = [[tuple(Counter(len(g) for w in r for g in w if p in g)[k] for k in (2, 3, 4)) for p in range(1, v + 1)] for r in d['rounds']]
kinds = sorted(set(zip(*mixes))); cls = [kinds.index(m) for m in zip(*mixes)]
print('round mixes 2/3/4-way and bowlers:', {str(k): cls.count(i) for i, k in enumerate(kinds)})
for i, r in enumerate(d['rounds'], 1):
    f = f'{HERE}/rounds/v{v}_{len(r)}w_joint{sum(d["mix"])}w_round{i}.json'; paths.append(f)
    json.dump({'players': v, 'lane_pairs': n, 'cls': cls, 'weeks': [[g if len(g) > 2 else {'group': g, 'scored': [g]} for g in w] for w in r], 'from': 'joint.cpp'}, open(f, 'w'))
best = None
for seed in range(1, 5):
    s = build(paths, n, float(sys.argv[3]), seed, how='anneal'); s.pop('lanes_by'); s['rounds'] = [os.path.relpath(p, ROOT) for p in paths]
    s['method'] = 'Regular groups, every couple in a group scores. Both rounds annealed at once (joint.cpp): each couple once in each round and the same number of 2-, 3- and 4-way nights over the season for everyone, though not inside each round. Lane pairs and labels (within a class of equal round mixes) annealed by season.cpp; positions by equitable edge-colouring.'
    t = os.environ['TMP_OUT'] + '/fj.json'; dump(s, t); r = check_multi.check(t); print(json.dumps(r))
    if r['valid'] and (best is None or r['lanes_off'] < best): best = r['lanes_off']; os.replace(t, f"{HERE}/v{v}_{r['weeks']}w_{'-'.join(map(str, d['mix']))}.json")
    if best == 0: break
