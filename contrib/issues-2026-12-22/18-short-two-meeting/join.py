"""Raw round files with the bowlers' classes (their round mixes), numbered alike in both rounds of a season, for build_season.py.
python3 join.py ROUND1 ROUND2 OUT1 OUT2 ; a round is raw ({"players","weeks"}) or a library file with :N to leave bowler N out."""
import json, sys, collections
def load(spec):
    p, _, drop = spec.partition(':'); d = json.load(open(p)); drop = [int(x) for x in drop.split('+')] if drop else []; W = []
    for w in d['weeks']:
        k = d.get('group')
        if k: w = [w[i:i + k] for i in range(0, len(w), k)]
        gs = [g for e in w if e for g in (e['wrapped'] if isinstance(e, dict) else [e])]; W.append([[p for p in g if p not in drop] for g in gs])
    keep = [p for p in range(1, d['players'] + 1) if p not in drop]; m = {p: i + 1 for i, p in enumerate(keep)}; W = [[[m[p] for p in g] for g in w if g] for w in W]
    assert all(2 <= len(g) <= 4 for w in W for g in w); return len(keep), W
def mix(v, W): 
    c = {p: [0] * 5 for p in range(1, v + 1)}
    for w in W:
        for g in w:
            for p in g: c[p][len(g)] += 1
    return {p: tuple(x[2:]) for p, x in c.items()}
(v, A), (v2, B) = load(sys.argv[1]), load(sys.argv[2]); assert v == v2; ma, mb = mix(v, A), mix(v, B)
ca, cb = collections.Counter(ma.values()), collections.Counter(mb.values()); tot = tuple(sum(z) // v for z in zip(*ma.values(), )); S = tuple((sum(x[k] for x in ma.values()) + sum(x[k] for x in mb.values())) // v for k in range(3))
print('round 1', dict(ca), 'round 2', dict(cb), 'season', S)
kinds = sorted(ca); assert all(ca[x] == cb[tuple(s - y for s, y in zip(S, x))] for x in kinds), 'the mixes do not pair up'
for W, m, out, f in ((A, ma, sys.argv[3], lambda x: x), (B, mb, sys.argv[4], lambda x: tuple(s - y for s, y in zip(S, x)))):
    json.dump({'players': v, 'weeks': W, 'cls': [kinds.index(f(m[p])) for p in range(1, v + 1)]}, open(out, 'w'))
