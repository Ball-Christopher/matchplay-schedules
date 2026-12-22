"""Current library files against the new ones: the library's own measures (tools/polish/metrics.py) and a separate count written here."""
import sys, json
from pathlib import Path
from itertools import combinations
from collections import Counter
R = Path(__file__).resolve().parents[3]; sys.path.insert(0, str(R / 'tools/polish'))
from metrics import metrics
for n in (12, 18, 24, 30, 36):
    for tag, p in (('now', R / '3way' / ('v12.json' if n == 12 else f'v{n}_oil.json')), ('new', Path(__file__).parent / f'v{n}.json')):
        d = json.loads(p.read_text()); L = n // 3; W = [[w[i:i + 3] for i in range(0, n, 3)] for w in d['weeks']]
        m = metrics({'weeks': [[[g] for g in w] for w in W], 'blocks': d['blocks'], 'k': 3})
        met = [{c for g in w for c in combinations(sorted(g), 2)} for w in W]; tot = Counter(c for s in met for c in s)
        assert all(sorted(sum(w, [])) == list(range(1, n + 1)) for w in W) and len(tot) == n * (n - 1) // 2 and set(tot.values()) == {2}
        a = off = 0; per = []
        for b in d['blocks']:
            assert max(Counter(c for s in met[a:a + b] for c in s).values()) == 1
            v = Counter((x, l) for w in W[a:a + b] for l, g in enumerate(w) for x in g); a += b
            per.append(sum(max(0, b // L - v[x, l], v[x, l] - -(-b // L)) for x in range(1, n + 1) for l in range(L)))
        s = Counter((x, l) for w in W for l, g in enumerate(w) for x in g); assert all(s[x, l] in (2, 3) for x in range(1, n + 1) for l in range(L))
        assert sum(per) == m['patt_exc']; pos = Counter((x, q) for w in W for g in w for q, x in enumerate(g)); r = n - 1
        run = Counter(); sp = []; ps = Counter(); pg = 0
        for w, k in zip(W, met):
            run.update(k); q = [run[c] for c in tot]; sp.append(max(q) - min(q))
            for g in w: ps.update((x, i) for i, x in enumerate(g))
            pg = max(pg, max(max(ps[x, i] for i in range(3)) - min(ps[x, i] for i in range(3)) for x in range(1, n + 1)))
        assert all(r // 3 <= pos[x, q] <= -(-r // 3) for x in range(1, n + 1) for q in range(3))
        print(f"{n} {tag} patterns {'+'.join(map(str, d['blocks']))}: within patterns {sum(per)} ({'/'.join(map(str, per))}), same lane next week {m['stay']}, consecutive {sum(len(x & y) for x, y in zip(met, met[1:]))}, repeated trios {m['rep3']}, spread {max(sp)} ({sp.count(2)} weeks at 2), walk {m['walk']}, position spread {pg}")
