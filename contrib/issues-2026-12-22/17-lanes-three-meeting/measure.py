"""Independent checker and comparison for seasons with scored couples (shares no code with the searches or check_multi.py).
python3 measure.py FILE...   prints a table row per file; any fault is listed. File format: f-multi-round/check_multi.py"""
import json, sys
from collections import Counter
def full(g): return {frozenset((a, b)) for a in g for b in g if a != b}
def measure(path):
    d = json.load(open(path)); v, n, B, W = d['players'], d['lane_pairs'], d['blocks'], d['weeks']; bad = []; where = []; place = {}; mix = [Counter() for _ in range(v + 1)]; whole = Counter(); wraps = again = t = 0
    if sum(B) != len(W): bad.append('blocks')
    for k in B:
        met = Counter(); shared = Counter()
        for w in W[t:t + k]:
            if len(w) != n: bad.append('lanes')
            at = {}
            for l, e in enumerate(w):
                if e is None: continue
                if isinstance(e, list): M = [(e, full(e))]
                elif 'wrapped' in e: M = [(g, full(g)) for g in e['wrapped']]; wraps += 1; bad += ['wrap'] * (len(M) != 2 or any(len(g) != 2 for g, _ in M))
                else:
                    sc = {frozenset(c) for c in e['scored']}; M = [(e['group'], sc)]; bad += ['scored'] * (len(sc) != len(e['scored']) or not sc <= full(e['group']))
                for g, sc in M:
                    if not 2 <= len(g) <= 4: bad.append('size')
                    whole[frozenset(g)] += 1; met.update(sc); shared.update(full(g))
                    for i, p in enumerate(g):
                        if p in at: bad.append('twice in a week')
                        at[p] = l; place.setdefault((p, len(g)), [0] * len(g))[i] += 1; mix[p][sum(p in c for c in sc)] += 1
            if set(at) != set(range(1, v + 1)): bad.append('bowler missing')
            where.append(at)
        if len(met) != v * (v - 1) // 2 or set(met.values()) != {1}: bad.append('couples')
        again += sum(c - 1 for c in shared.values()); t += k
    mixes = {tuple(m[i] for i in range(4)) for m in mix[1:]}
    if len(mixes) != 1 or next(iter(mixes))[0]: bad.append('mix')
    def out(ws):
        lo, hi = len(ws) // n, -(-len(ws) // n); r = []
        for p in range(1, v + 1): c = Counter(a[p] for a in ws); r.append(sum(max(0, c[l] - hi, lo - c[l]) for l in range(n)))
        return r
    S = out(where); R = []; t = 0
    for k in B: R.append(out(where[t:t + k])); t += k
    ends = [sum(B[:i + 1]) for i in range(len(B))]
    return {'file': path.split('/')[-1], 'faults': bad[:4], 'v': v, 'lanes': n, 'weeks': len(W), 'blocks': B, 'mix': '/'.join(map(str, next(iter(mixes))[1:])), 'off': sum(x > 0 for x in S), 'out': sum(S), 'round_off': [sum(x > 0 for x in r) for r in R],
            'round_out': sum(map(sum, R)), 'cumulative_off': [sum(x > 0 for x in out(where[:e])) for e in ends], 'same': sum(a[p] == b[p] for a, b in zip(where, where[1:]) for p in a), 'same_worst': max(sum(a[p] == b[p] for a, b in zip(where, where[1:])) for p in range(1, v + 1)),
            'repeats': sum(c - 1 for g, c in whole.items() if c > 1), 'wraps': wraps, 'pos': max(max(c) - min(c) for c in place.values()), 'unscored_again': again}
if __name__ == '__main__':
    print('| File | Mix | Lanes | Off (visits out) | Off per round (visits out) | Off after each round | Same lane (worst bowler) | Repeated groups | Shared | Positions | Unscored again |\n|---|---|--:|---|---|---|---|--:|--:|--:|--:|')
    for f in sys.argv[1:]:
        m = measure(f); print(f"| {m['file']} | {m['mix']} | {m['lanes']} | {m['off']} ({m['out']}) | {m['round_off']} ({m['round_out']}) | {m['cumulative_off']} | {m['same']} ({m['same_worst']}) | {m['repeats']} | {m['wraps']} | {m['pos']} | {m['unscored_again']} |" + (f" FAULTS {m['faults']}" if m['faults'] else ''))
