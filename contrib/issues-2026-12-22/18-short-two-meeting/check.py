"""Independent check of the two-meeting seasons here, sharing no code with the search or the library: python3 check.py FILE..."""
import json, sys
def check(d):
    v, n, W, blocks = d['players'], d['lane_pairs'], d['weeks'], d['blocks']; assert sum(blocks) == len(W) and len(blocks) == 2
    ids = set(range(1, v + 1)); nights = {p: [0] * 5 for p in ids}; lanes = {p: [0] * n for p in ids}; pos = {p: {k: [0] * k for k in (2, 3, 4)} for p in ids}
    t = shared = 0; off = []; stay = 0; last = {}; allg = []
    for b in blocks:
        met = {p: set() for p in ids}; own = {p: [0] * n for p in ids}
        for wk in W[t:t + b]:
            assert len(wk) == n; here = {}
            for l, e in enumerate(wk):
              if isinstance(e, dict): assert len(e['wrapped']) == 2 and all(len(g) == 2 for g in e['wrapped']); shared += 1
              for g in ([] if e is None else e['wrapped'] if isinstance(e, dict) else [e]):
                assert isinstance(g, list) and 2 <= len(g) <= 4; allg.append(tuple(sorted(g)))
                for i, p in enumerate(g):
                    assert p not in here; here[p] = l; nights[p][len(g)] += 1; lanes[p][l] += 1; own[p][l] += 1; pos[p][len(g)][i] += 1
                    others = set(g) - {p}; assert len(others) == len(g) - 1 and not others & met[p], 'met twice in a round'; met[p] |= others
            assert set(here) == ids; stay += sum(last.get(p) == here[p] for p in ids); last = here
        assert all(met[p] == ids - {p} for p in ids), 'someone not met'
        off.append(sum(not all(b // n <= c <= -(-b // n) for c in own[p]) for p in ids)); t += b
    R = len(W); mixes = {tuple(x[2:]) for x in nights.values()}; assert len(mixes) == 1
    return dict(weeks=R, mix=mixes.pop(), lane_pairs=n, off_season=sum(not all(R // n <= c <= -(-R // n) for c in lanes[p]) for p in ids), off_each_round=off,
                position_spread=max(max(c) - min(c) for p in ids for c in pos[p].values()), same_lane_two_weeks_running=stay, shared_lane_pairs=shared, repeated_groups=len(allg) - len(set(allg)))
for f in sys.argv[1:]:
    d = json.load(open(f)); print(f.split('/')[-1], check(d))
    a, b = [g for g in d['weeks'][3] if isinstance(g, list)][:2]; a[0], b[0] = b[0], a[0]     # must fail with two bowlers swapped
    try: check(d); sys.exit('swapped copy passed')
    except AssertionError: pass
