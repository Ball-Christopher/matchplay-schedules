"""Copy of ../17-lanes-three-meeting/run3.py.  python3 polish.py SOURCE.json OUT.json seed iterations restarts    (weights and RELABEL from the environment, see lanes3.cpp)
Re-lay a season file with lanes3 and write it. Without renaming, playing orders are untouched; with it, positions are assigned again."""
import json, sys, os, subprocess
from collections import Counter, defaultdict
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(HERE + '/../../..'); sys.path.insert(0, ROOT + '/tools')
import positions
def gs(e): return [] if e is None else [(g, None) for g in e['wrapped']] if isinstance(e, dict) and 'wrapped' in e else [(e['group'], e['scored'])] if isinstance(e, dict) else [(e, None)]
def text(d):
    v, n, W = d['players'], d['lane_pairs'], d['weeks']; items = []; cl = [defaultdict(Counter) for _ in range(v + 1)]; r = 0; end = d['blocks'][0]; t = 0
    s = f"{v} {n} {len(d['blocks'])}\n{' '.join(map(str, d['blocks']))}\n"
    for t, w in enumerate(W):
        if t == end: r += 1; end += d['blocks'][r]
        it = [(l, g, sc) for l, e in enumerate(w) for g, sc in gs(e)]; items.append(it)
        s += f"{len(it)}\n" + ''.join(f"{l} {len(g)} {' '.join(str(p - 1) for p in g)}\n" for l, g, _ in it)
        for l, g, sc in it:
            for p in g: cl[p][r][sum(p in c for c in sc) if sc is not None else len(g) - 1] += 1
    # class in a round: that round's nights against 1, 2, 3 opponents, so a renaming inside it keeps every season mix
    for r in range(len(d['blocks'])):
        key = [str(sorted(cl[p][r].items())) for p in range(1, v + 1)]; ids = {k: i for i, k in enumerate(dict.fromkeys(key))}; s += ' '.join(str(ids[k]) for k in key) + '\n'
    return s, items
def dump(d, out):
    body = ',\n'.join('  [' + ', '.join(json.dumps(e) for e in w) + ']' for w in d['weeks'])
    open(out, 'w').write('{\n' + ''.join(f' {json.dumps(k)}: {json.dumps(x)},\n' for k, x in d.items() if k != 'weeks') + ' "weeks": [\n' + body + '\n ]\n}\n')
def apply(d, items, line):
    _, o, l, names = line.split('|'); o = list(map(int, o.split())); l = iter(map(int, l.split())); names = list(map(int, names.split())); v, n = d['players'], d['lane_pairs']
    rd = [r for r, k in enumerate(d['blocks']) for _ in range(k)]; new = []; moved = False
    for t, it in enumerate(items):
        q = names[rd[t] * v:(rd[t] + 1) * v]; moved |= q != list(range(v)); f = lambda p: q[p - 1] + 1
        new.append([(next(l), [f(p) for p in g], sc and [sorted(map(f, c)) for c in sc]) for _, g, sc in it])
    weeks = [new[w] for w in o]
    if moved:
        for k in (2, 3, 4):
            a = positions.assign([[g for _, g, _ in w if len(g) == k] for w in weeks], k)
            for w, nw in zip(weeks, a):
                q = iter(nw)
                for i, (x, g, sc) in enumerate(w):
                    if len(g) == k: w[i] = (x, next(q), sc)
    W = []
    for w in weeks:
        row = [None] * n
        for x, g, sc in w:
            e = {'group': g, 'scored': sc} if sc is not None else g; row[x] = e if row[x] is None else {'wrapped': [row[x], g]}
        W.append(row)
    return {**d, 'weeks': W}
if __name__ == '__main__':
    src, out, seed, it, rs = sys.argv[1:6]; d = json.load(open(src)); s, items = text(d)
    r = subprocess.run(['nice', '-n', '10', HERE + '/tmp/lanes3', seed, it, rs], input=s, stdout=subprocess.PIPE, text=True).stdout.strip().split('\n')
    print(r[0], '->', r[-1].split('|')[0], flush=True); dump(apply(d, items, r[-1]), out)
