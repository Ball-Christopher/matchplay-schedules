"""Recounts a draw or trial from its file alone. usage: check.py file.json"""
import json, sys
d = json.load(open(sys.argv[1])); v = d['players']; n = [[0] * (v + 1) for _ in range(v + 1)]; mix = [[0] * 4 for _ in range(v + 1)]; at = []; vis = [[0] * (d['lane_pairs'] + 1) for _ in range(v + 1)]; pos = {}; shapes = {}
for w in d['weeks']:
    here = {}
    assert len({g['lane'] for g in w}) == len(w)
    for g in w:
        assert 1 <= g['lane'] <= d['lane_pairs'] and 2 <= len(g['group']) <= 4
        deg = {p: 0 for p in g['group']}; assert len(deg) == len(g['group'])
        for a, b in g['scored']: assert a != b; n[a][b] += 1; n[b][a] += 1; deg[a] += 1; deg[b] += 1
        for i, p in enumerate(g['group']): assert p not in here; here[p] = g['lane']; mix[p][deg[p]] += 1; vis[p][g['lane']] += 1; pos.setdefault((p, len(g['group'])), [0] * len(g['group']))[i] += 1
        k = tuple(sorted(deg.values())); shapes[k] = shapes.get(k, 0) + 1
    assert sorted(here) == list(range(1, v + 1)); at.append(here)
P = [(a, b) for a in range(1, v + 1) for b in range(a + 1, v + 1)]
print('weeks', len(d['weeks']), 'mixes', {tuple(m) for m in mix[1:]}, 'score shapes', shapes)
print('couples', len(P), 'scored', sum(n[a][b] > 0 for a, b in P), 'missing', [p for p in P if not n[p[0]][p[1]]], 'repeated', [(p, n[p[0]][p[1]]) for p in P if n[p[0]][p[1]] > 1])
lo, hi = len(at) // d['lane_pairs'], -(-len(at) // d['lane_pairs'])
print('off lanes', sum(any(not lo <= x <= hi for x in q[1:]) for q in vis[1:]), 'most visits', max(map(max, vis)), 'same lane next week', sum(a[p] == b[p] for a, b in zip(at, at[1:]) for p in a), 'position spread', max(max(x) - min(x) for x in pos.values()))
