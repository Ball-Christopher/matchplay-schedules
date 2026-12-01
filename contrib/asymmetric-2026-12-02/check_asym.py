"""Check an asymmetric season JSON: every couple scored once, same mix for all, scored couples share a group."""
import json, sys
from collections import Counter, defaultdict
from itertools import combinations
d = json.load(open(sys.argv[1])); v = d['players']; mix = d['mix_1_2_3']
sc, prof, sizes = Counter(), defaultdict(Counter), Counter()
lane, pos = defaultdict(Counter), defaultdict(Counter)
for wk in d['weeks']:
    assert sorted(p for g in wk for p in g['group']) == list(range(1, v + 1))
    for g in wk:
        sizes[len(g['group'])] += 1
        for i, p in enumerate(g['group']):
            pos[p][len(g['group']), i] += 1
            if 'lane' in g: lane[p][g['lane']] += 1
        assert 2 <= len(g['group']) <= 4
        prs = [tuple(sorted(e)) for e in g['scored']]
        assert all(a in g['group'] and b in g['group'] for a, b in prs)
        sc.update(prs); deg = Counter(x for e in prs for x in e)
        for p in g['group']: prof[p][deg[p]] += 1
assert set(sc) == set(combinations(range(1, v + 1), 2)) and max(sc.values()) == 1, 'couples'
want = Counter({k + 1: n for k, n in enumerate(mix) if n})
bad = [p for p in range(1, v + 1) if prof[p] != want]
assert not bad, bad
R = len(d['weeks']); G = max(len(wk) for wk in d['weeks'])
off = sum(any(not (R // G <= lane[p][L] <= -(-R // G)) for L in range(1, G + 1)) for p in range(1, v + 1)) if lane else None
pspread = max(max(pos[p][k, i] for i in range(k)) - min(pos[p][k, i] for i in range(k))
              for p in pos for k in {kk for kk, _ in pos[p]})
print(f'{sys.argv[1]}: ok, {v} bowlers, {len(d["weeks"])} weeks, mix {mix}, group sizes {dict(sizes)}, lane pairs {G}, bowlers off lane balance {off}, worst position spread {pspread}')
