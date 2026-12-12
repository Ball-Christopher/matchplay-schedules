"""Check seasons of several one-meeting rounds (or any lambda-meeting season with oil-pattern blocks).

  python3 check_multi.py FILE...            one JSON line per file, then ALL VALID / SOME INVALID

File format (hybrid/verify.py plus `lambda` and `blocks`):
  {"players": v, "lane_pairs": n, "lambda": L, "blocks": [weeks on pattern 1, ...],
   "weeks": [[entry, ... n entries ...], ...]}           entry i = lane pair i+1
An entry is null (lane pair empty), a group of 2-4 bowlers in playing order, {"wrapped": [[a,b],[c,d]]}
(two separate 2-way matches on one lane pair), or {"group": [...], "scored": [[a,b], ...]} for asymmetric
nights, where only the listed couples score. In a plain group every couple scores.

valid needs: every bowler once a week; blocks add up to the weeks; every couple scored exactly L times;
no couple scored twice in a block; the same season mix (nights scoring 1, 2, 3 opponents, never 0) for everyone.
Reported, not required: lanes_off = bowlers not on every lane pair floor(R/n) or ceil(R/n) times, over the
season and after each block; pos_spread = worst max-min of a bowler's position counts within one group size,
over the season and after each block; repeated_groups = whole groups that occur again, by size; round_fair;
prefix_spread = worst max-min of couple meetings after any week; unscored_again = couples that share a lane
pair a second time within a block (asymmetric only)."""
import json, sys, os
from collections import Counter, defaultdict
from itertools import combinations
def groups(e):
    """(group, scored couples) pairs on one lane pair"""
    if e is None: return []
    if isinstance(e, dict) and 'wrapped' in e:
        assert len(e['wrapped']) == 2 and all(len(g) == 2 for g in e['wrapped']), 'wrapped entry'
        return [(g, [tuple(sorted(g))]) for g in e['wrapped']]
    if isinstance(e, dict): return [(e['group'], [tuple(sorted(c)) for c in e['scored']])]
    return [(e, list(combinations(sorted(e), 2)))]
def check(path):
    d = json.load(open(path)); v, n, lam, blocks, W = (d[k] for k in ('players', 'lane_pairs', 'lambda', 'blocks', 'weeks'))
    R = len(W); errs = []; P = range(1, v + 1); pairs = list(combinations(P, 2))
    if sum(blocks) != R: errs.append('blocks do not add up to the weeks')
    ends = {sum(blocks[:i + 1]): i for i in range(len(blocks))}
    meet, share, inblock, shareb = Counter(), Counter(), Counter(), Counter()
    lane = {p: [0] * n for p in P}; pos = defaultdict(lambda: [0] * 4); mix = {p: Counter() for p in P}; sizes = {p: Counter() for p in P}
    bmix = {p: Counter() for p in P}; seen = Counter(); lanes_after, pos_after, fair, repeats_b = [], [], [], 0; spread = wrapped = unscored = 0
    def lanes_off(r): return sum(any(not r // n <= c <= -(-r // n) for c in lane[p]) for p in P)
    def pos_spread(): return max(max(c[:k]) - min(c[:k]) for (p, k), c in pos.items())
    for t, wk in enumerate(W, 1):
        if len(wk) != n: errs.append(f'week {t}: {len(wk)} lane entries')
        here = []
        for L, e in enumerate(wk):
            gs = groups(e); wrapped += len(gs) == 2
            for g, sc in gs:
                if not 2 <= len(g) <= 4: errs.append(f'week {t}: group size {len(g)}')
                if len(set(sc)) != len(sc) or any(a not in g or b not in g for a, b in sc): errs.append(f'week {t}: scored couple outside its group')
                seen[frozenset(g)] += 1; deg = Counter(x for c in sc for x in c)
                for i, p in enumerate(g):
                    here.append(p); lane[p][L] += 1; pos[p, len(g)][i] += 1
                    mix[p][deg[p]] += 1; bmix[p][deg[p]] += 1; sizes[p][len(g)] += 1
                meet.update(sc); inblock.update(sc); shareb.update(combinations(sorted(g), 2))
        if sorted(here) != list(P): errs.append(f'week {t}: not every bowler exactly once')
        c = [meet[q] for q in pairs]; spread = max(spread, max(c) - min(c))
        if t in ends:
            twice = sum(x > 1 for x in inblock.values())
            if twice: errs.append(f'block {ends[t] + 1}: {twice} couples meet twice on the pattern')
            unscored += sum(x - 1 for x in shareb.values() if x > 1)
            lanes_after.append(lanes_off(t)); pos_after.append(pos_spread())
            fair.append(len({tuple(bmix[p][k] for k in range(4)) for p in P}) == 1)
            inblock.clear(); shareb.clear(); bmix = {p: Counter() for p in P}
    bad = [q for q in pairs if meet[q] != lam]
    if bad: errs.append(f'{len(bad)} couples not scored exactly {lam} times, e.g. {bad[:3]}')
    mixes = {tuple(mix[p][k] for k in (1, 2, 3)) for p in P}
    if len(mixes) != 1 or any(mix[p][0] for p in P): errs.append(f'{len(mixes)} different season mixes')
    tot = [sum(lane[p][L] for p in P) for L in range(n)]
    return {'file': os.path.basename(path), 'v': v, 'lambda': lam, 'weeks': R, 'blocks': blocks, 'valid': not errs, 'errors': errs[:5],
            'mix_1_2_3': sorted(mixes)[:4], 'round_fair': fair, 'lane_pairs': n, 'lanes_off': lanes_off(R), 'lanes_off_after_blocks': lanes_after,
            'lane_visits_min_max': [min(min(c) for c in lane.values()), max(max(c) for c in lane.values())], 'lane_totals': tot,
            'pos_spread': pos_spread(), 'pos_spread_after_blocks': pos_after, 'wrapped': wrapped, 'prefix_spread': spread,
            'repeated_groups': {k: x for k in (2, 3, 4) if (x := sum(c - 1 for g, c in seen.items() if len(g) == k and c > 1))},
            'unscored_again': unscored if any(isinstance(e, dict) and 'scored' in e for wk in W for e in wk) else 0}
if __name__ == '__main__':
    ok = True
    for f in sys.argv[1:]:
        r = check(f); ok &= r['valid']; print(json.dumps(r))
    print('ALL VALID' if ok else 'SOME INVALID'); sys.exit(not ok)
