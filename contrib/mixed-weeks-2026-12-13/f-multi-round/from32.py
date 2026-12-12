"""31 and 32 bowlers in 11 weeks, nobody ever scoring one opponent, from the 32-bowler 1/0/10 hybrid.
The last (2-way) week seats two matches on each lane pair. Let each such four score one more 2-way matching, taken
out of two earlier foursomes: 0/2/9 for 32. Without one bowler d, d's partner joins the match beside him: 0/3/8 for 31.
Lane pairs are untouched, so the exact balance of the hybrid carries over."""
import json, sys
from rescore import rescore
from build_season import dump, HERE, ROOT, positions, combinations
import check_multi
h = json.load(open(ROOT + '/hybrid/files/v32_1-0-10.json'))
W = [[(L, list(e) if isinstance(e, list) else sum(e['wrapped'], [])) for L, e in enumerate(w) if e] for w in h['weeks']]
def save(W, sc, v, mix, note):
    new = {k: positions.assign([[g for _, g in w if len(g) == k] for w in W], k) for k in (3, 4)}; out = []
    for t, w in enumerate(W):
        it = {k: iter(new[k][t]) for k in new}; row = [None] * 8
        for i, (L, g) in enumerate(w):
            g2 = next(it[len(g)]); full = len(sc[t][i]) == len(g) * (len(g) - 1) // 2
            row[L] = g2 if full else {'group': g2, 'scored': sc[t][i]}
        out.append(row)
    f = f'{HERE}/v{v}_11w_{mix}_asym.json'
    dump({'players': v, 'lane_pairs': 8, 'lambda': 1, 'blocks': [11], 'weeks': out, 'method': note + ' Scoring nights by CP-SAT (rescore.py), positions by tools/positions.py. Script: from32.py.'}, f)
    print(check_multi.check(f))
r = rescore([[g for _, g in w] for w in W], 32, [(0, 2, 9, 32)])
print('32:', bool(r)); r and save(W, r[0], 32, '0-2-9', 'hybrid/files/v32_1-0-10.json with the two 2-way matches on each lane pair in week 11 merged into a four that scores four couples, two of them moved out of earlier foursomes.')
for d in range(32, 0, -1):
    ren = {p: i for i, p in enumerate([p for p in range(1, 33) if p != d], 1)}
    V = [[(L, [ren[p] for p in g if p != d]) for L, g in w] for w in W]
    r = rescore([[g for _, g in w] for w in V], 31, [(0, 3, 8, 31)]); print('31 without', d, bool(r), flush=True)
    if r: save(V, r[0], 31, '0-3-8', f'hybrid/files/v32_1-0-10.json without bowler {d}; in week 11 the partner left over joins the match on the same lane pair and the other lane pairs hold fours scoring four couples, the extra couples moved out of earlier foursomes.'); break
