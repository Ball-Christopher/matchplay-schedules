"""Other exact lanings of the 3w18 groups already in the library (its vacancy file, archived versions, rounds of old two-round files), as search inputs with the present file's limits."""
import json, sys, pynauty
from pathlib import Path
from measure import measure, LIB
import aut, prep
name = sys.argv[1]; vname = name + '_vacant'; cur = json.loads((LIB / f'{name}.json').read_text()); v, k, r = cur['players'], cur['group'], len(cur['weeks']); ref = measure(cur); key = pynauty.certificate(aut.G(dict(cur)))
seen = set(); i = 0
for p in sorted(LIB.rglob('*.json')):
    if '04-order-and-lanes' in str(p) or p.stat().st_size > 3e6: continue
    try: d = json.loads(p.read_text())
    except Exception: continue
    if not isinstance(d, dict) or 'weeks' not in d or d.get('players') != v or d.get('group') != k: continue
    W = d['weeks']
    for part in range(0, len(W) - r + 1, r):
        w = W[part:part + r]
        try:
            e = dict(players=v, group=k, weeks=w)
            if pynauty.certificate(aut.G(e)) != key: continue
        except Exception: continue
        m = measure(e); t = tuple(sorted(tuple(x) for x in w))
        if m['season'] or m['meet'] != ref['meet'] or t in seen: continue
        # rename to the present groups
        a, b = pynauty.canon_label(aut.G(e)), pynauty.canon_label(aut.G(dict(cur))); inv = {a[j]: b[j] for j in range(len(a))}; w2 = [[inv[x - 1] + 1 for x in y] for y in w]
        assert sorted(sorted(tuple(sorted(y[z:z + k])) for z in range(0, v, k)) for y in w2) == sorted(sorted(tuple(sorted(y[z:z + k])) for z in range(0, v, k)) for y in cur['weeks'])
        seen.add(t); prep.prep(dict(e, weeks=w2), f"in/{name.replace('way/v', 'w')}L_alt{i}.txt", ref); print(i, p.relative_to(LIB), part, m['spread'][:2], m['gap'], m['stay'], m['consec'], m['walk']); i += 1
