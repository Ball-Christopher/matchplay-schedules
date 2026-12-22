"""pick.py [LIBFILE ...]: gather every draw in out/ (BEST and END lines) that is no worse than the library file on every measure, take the best by one score, write it with finish.py.
Vacancy files are also tried as each new full round (draws/) with each bowler left out."""
import sys, json, re, glob
from collections import defaultdict
from measure import measure, LIB
from finish import build, better, HERE
def score(m): return 1000 * m['spread'][0] + 3 * m['spread'][1] + 10 * m['gap'][0] + .1 * m['gap'][1] + 1.2 * m['stay'] + .7 * m['consec'] + .003 * m['walk']
C = defaultdict(set)
for f in glob.glob('out/*'):
    nm = f.split('/')[1]; z = re.search(r'(\dw\d+(?:_vacant|_oil_lanes|_even_lanes|_oil)?)(L|s\d+.*|_L.*|_s.*)?$', nm)
    if not z or nm.endswith('.err'): continue
    lib = z[1].replace('w', 'way/v', 1); mo = None
    for x in open(f):
        if x[:3] in ('BES', 'END') and x.count('|') == 2 and x.endswith('\n'):
            a, b, c = x.split('|'); C[lib].add((tuple(map(int, a.split()[2:])), tuple(map(int, b.split()[1:])), c.strip()))
if __name__ == '__main__':
    want = sys.argv[1:] or sorted(C)
    for lib in want:
        old = json.loads((LIB / f'{lib}.json').read_text()); mo = measure(old); v, k = old['players'], old['group']; P = []
        for q, b, c in C[lib]:
            s0, s1, g0, g1, st, co, wa, se, pa, vs = q
            if (s0, s1) <= mo['spread'][:2] and (g0, g1) <= mo['gap'] and st <= mo['stay'] and co <= mo['consec'] and wa <= mo['walk'] and se <= mo['season']: P.append((dict(spread=(s0, s1), gap=(g0, g1), stay=st, consec=co, walk=wa), b, [int(x) for x in c.split()]))
        full = HERE / 'draws' / (lib.replace('/', '_').replace('_vacant', '') + '.json')
        if '_vacant' in lib and full.exists():
            d = json.loads(full.read_text()); bl = d.get('blocks')
            for p in range(1, v + 1):
                sw = lambda x: v if x == p else p if x == v else x
                e = dict(old); e['weeks'] = [[sw(x) for x in w] for w in d['weeks']]
                if 'blocks' in old: e['blocks'] = bl
                m = measure(e)
                if better(dict(m, bowlers_off=m['bowlers_off']), mo) is not None and max(m['vac']) - min(m['vac']) <= max(1, max(mo['vac']) - min(mo['vac'])): P.append((m, bl or [0], [x - 1 for w in e['weeks'] for x in w]))
        P.sort(key=lambda z: score(z[0]))
        if not P: print(lib, 'nothing'); continue
        m, mo = build(lib, P[0][2], list(P[0][1])); b = better(m, mo); s = lib.replace('/', '_')
        print(f"{lib:20} {b}  spread {mo['spread'][:2]}->{m['spread'][:2]} gap {mo['gap']}->{m['gap']} stay {mo['stay']}->{m['stay']} consec {mo['consec']}->{m['consec']} walk {mo['walk']}->{m['walk']}")
        if b is None or not set(b) - {'walk'}:
            for e in ('json', 'toml'): (HERE / 'draws' / f'{s}.{e}').unlink()
