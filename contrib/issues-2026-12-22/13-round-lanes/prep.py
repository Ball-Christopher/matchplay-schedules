"""python3 prep.py SEASON.json OUT.txt    input for rounds.cpp: groups by week with lane pairs, limits on repeats and wraps, classes of equal round mix"""
import json, sys
from collections import Counter
def gs(e): return [] if e is None else [(g, None) for g in e['wrapped']] if isinstance(e, dict) and 'wrapped' in e else [(e['group'], e['scored'])] if isinstance(e, dict) else [(e, None)]
def text(d):
    v, n, W, B = d['players'], d['lane_pairs'], d['weeks'], d['blocks']; whole = Counter(); wr = 0; o = []; mix = [[Counter() for _ in range(v)] for _ in B]; rd = [r for r, b in enumerate(B) for _ in range(b)]
    for r, w in zip(rd, W):
        it = [(l, g, sc) for l, e in enumerate(w) for g, sc in gs(e)]; wr += len(it) - len({l for l, _, _ in it}); o.append(f'{len(it)}\n' + ''.join(f"{l} {len(g)} {' '.join(str(p - 1) for p in g)}\n" for l, g, _ in it))
        for _, g, sc in it:
            whole[frozenset(g)] += 1
            for p in g: mix[r][p - 1][len(g) - 1 if sc is None else sum(p in c for c in sc)] += 1
    rep = [sum(c - 1 for g, c in whole.items() if (len(g) == 2) == two) for two in (True, False)]; s = f"{v} {n} {len(B)}\n{' '.join(map(str, B))}\n{rep[0]} {rep[1]} {wr}\n" + ''.join(o)
    for m in mix:
        k = [str(sorted(x.items())) for x in m]; ids = list(dict.fromkeys(k)); s += ' '.join(str(ids.index(x)) for x in k) + '\n'
    return s
if __name__ == '__main__': open(sys.argv[2], 'w').write(text(json.load(open(sys.argv[1]))))
