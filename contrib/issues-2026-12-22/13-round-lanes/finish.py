"""python3 finish.py [NAME...]    from every SOL line in tmp/NAME.*: the best season that is worse than the library's on nothing ranked above lanes within
rounds, written to draws/NAME.json and measured from the file. Order: season (bowlers off, visits out), wraps, repeats, within rounds, same lane, positions."""
import json, sys, glob, os
from write import build, dump
from measure import measure
HERE = os.path.dirname(os.path.abspath(__file__)); LIB = os.path.join(HERE, '../../../hybrid/seasons/')
def key(m): return (m['season_off'], m['season_out'], m['wraps'], sum(m['rep']), m['out'], m['same'], m['same_max'], m['run'], m['pos'], sum(m['pos_after']), m['walk'])
def best(name, src, alias=()):
    d = json.load(open(src)); old = measure(src); L = {}
    for a in (name, *alias):
        for f in glob.glob(f'{HERE}/tmp/{a}.*'):
            if f.endswith(('.txt', '.json', '.err')): continue
            for l in open(f):
                if l.startswith('SOL') and l.count('|') == 3: L[l[l.index('|'):]] = (tuple(map(int, l.split('|')[0].split()[1:])), a)
    lim = [old['season_off'], old['season_out'], old['rep'], old['wraps']]; C = []
    for l, (h, a) in L.items():
        C.append(((h[0], h[1], h[2] + h[3], h[4], h[5] if len(h) > 5 else 99, h[6] if len(h) > 6 else 99), l, a))
    C.sort(); res = None; n = 0
    for h, l, a in C:
        dd = json.load(open(f'{HERE}/tmp/{a}.json')) if a in alias else d
        new = build(dd, 'SOL ' + l); f = f'{HERE}/tmp/cand.json'; dump(new, f); m = measure(f); n += 1; assert m['valid'], (name, m['errors'])
        if m['season_off'] <= lim[0] and m['season_out'] <= lim[1] and all(x <= y for x, y in zip(m['rep'], lim[2])) and m['wraps'] <= lim[3] and key(m) < key(old) and (res is None or key(m) < key(res[0])): res = m, new
        if n > 60: break
    return old, res
def show(m): return f"S {m['season_off']}/{m['season_out']} w {m['wraps']} rep {m['rep']} R {m['round_out']} same {m['same']} ({m['same_max']}, run {m['run']}) pos {m['pos']} {m['pos_after']} again {m['shared_again']} walk {m['walk']}"
ALIAS = {'v18_18w_2-16-0': ('v18x2',), 'v24_16w_0-2-14_asym': ('alt24_asym',)}
if __name__ == '__main__':
    os.makedirs(HERE + '/draws', exist_ok=True)
    for name in sys.argv[1:]:
        name = name.strip(); old, r = best(name, LIB + name + '.json', ALIAS.get(name, ()))
        print(name, '\n   old', show(old), '\n   new', show(r[0]) if r else 'none better', flush=True)
        if r: dump(r[1], f'{HERE}/draws/{name}.json')
