"""Independent re-count of hybrid/asymmetric/v24.md (does not use Astra's verify.py)."""
import re, sys
from collections import Counter, defaultdict
from itertools import combinations
rows = [l for l in open(sys.argv[1]) if re.match(r'\|\s*\d+\s*\|\s*\d+\s*\|', l)]
cols = {(1, 2, 6): 3, (2, 0, 7): 4}
for mix, ci in cols.items():
    scored, prof = Counter(), defaultdict(Counter)
    lanes, pos, wk = defaultdict(Counter), defaultdict(Counter), defaultdict(list)
    for l in rows:
        c = [x.strip() for x in l.strip().strip('|').split('|')]
        w, L, grp = int(c[0]), int(c[1]), [int(x) for x in c[2].split(',')]
        wk[w] += grp
        for i, p in enumerate(grp): lanes[p][L] += 1; pos[p][i] += 1
        pairs = list(combinations(sorted(grp), 2)) if c[ci] == 'All' else \
            [tuple(sorted(map(int, t.split('-')))) for t in c[ci].split(',')]
        assert all(a in grp and b in grp for a, b in pairs)
        scored.update(pairs)
        d = Counter(x for pr in pairs for x in pr)
        for p in grp: prof[p][d[p]] += 1
    assert all(sorted(v) == list(range(1, 25)) for v in wk.values()) and len(wk) == 9
    assert set(scored) == set(combinations(range(1, 25), 2)) and max(scored.values()) == 1
    assert all(prof[p] == Counter({1: mix[0], 2: mix[1], 3: mix[2]}) - Counter() for p in range(1, 25)), mix
    print(mix, 'ok: 276 couples once, every bowler', mix,
          '| lane visits', sorted(Counter(lanes[p][L] for p in lanes for L in range(1, 7)).items()),
          '| positions', sorted(Counter(pos[p][i] for p in pos for i in range(4)).items()))
