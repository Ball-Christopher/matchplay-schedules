"""Separate checker for one-meeting hybrid files; shares no code with the searches or the library's verifier. usage: check.py files...
Each line: every scored measure, or what is wrong. --damage: also checks that a copy with two groups' lane pairs swapped, and one with two bowlers swapped, are caught."""
import json, sys, copy
import collections
def look(d):
    v, n, wk = d['players'], d['lane_pairs'], d['weeks']; R = len(wk); bad = set(); seat = {}; meets = collections.defaultdict(list); kinds = [[0, 0, 0] for _ in range(v)]; wraps = 0
    for t in range(R):
        if len(wk[t]) != n: bad.add('lane pairs')
        for l, cell in enumerate(wk[t]):
            if cell is None: continue
            if isinstance(cell, dict):
                gs = cell['wrapped']; wraps += 1
                if len(gs) != 2 or any(len(g) != 2 for g in gs): bad.add('shared pair not two doubles')
            else: gs = [cell]
            for g in gs:
                if len(g) not in (2, 3, 4): bad.add('group size'); continue
                for i, a in enumerate(g):
                    if (a, t) in seat: bad.add('bowler twice in a week')
                    seat[a, t] = (l, i, len(g)); kinds[a - 1][len(g) - 2] += 1
                    for b in g[:i]: meets[min(a, b), max(a, b)].append(t)
    if set(seat) != {(a, t) for a in range(1, v + 1) for t in range(R)}: bad.add('bowler missing')
    if any(len(meets[a, b]) != 1 for b in range(1, v + 1) for a in range(1, b)): bad.add('couples not once each')
    if any(k != kinds[0] for k in kinds): bad.add('mix differs')
    if bad: return 'WRONG: ' + ', '.join(sorted(bad))
    lo = R // n; hi = lo + (R % n > 0); off = tot = most = stay = walk = run = 0; spread = 0
    for a in range(1, v + 1):
        path = [seat[a, t][0] for t in range(R)]; h = [path.count(l) for l in range(n)]; miss = sum(lo - x if x < lo else x - hi if x > hi else 0 for x in h); off += miss > 0; tot += miss; most = max(most, max(h))
        r = 1
        for x, y in zip(path, path[1:]): stay += x == y; walk += abs(x - y); r = r + 1 if x == y else 1; run = max(run, r)
        for s in (2, 3, 4):
            q = [seat[a, t][1] for t in range(R) if seat[a, t][2] == s]
            if q: h = [q.count(i) for i in range(s)]; spread = max(spread, max(h) - min(h))
    again = sum(any(y - x == 1 for x, y in zip(z, z[1:])) for z in map(sorted, meets.values()))
    return f"valid, {v} bowlers, {R} weeks, {n} lane pairs, mix {'/'.join(map(str, kinds[0]))}, off {off}, visits out {tot}, most visits {most}, wraps {wraps}, same-lane weeks {stay}, couples two weeks running {again}, position spread {spread}, mean lane change {walk/v/(R-1):.2f}"
for f in [x for x in sys.argv[1:] if x != '--damage']:
    d = json.load(open(f)); print(f.split('/')[-1] + ':', look(d))
    if '--damage' in sys.argv:
        e = copy.deepcopy(d); w = e['weeks'][0]; i, j = [k for k, c in enumerate(w) if isinstance(c, list)][:2]; w[i], w[j] = w[j], w[i]; print('   two groups swap lanes:', look(e))
        e = copy.deepcopy(d); w = e['weeks'][0]; w[i][0], w[j][0] = w[j][0], w[i][0]; print('   two bowlers swap groups:', look(e))
