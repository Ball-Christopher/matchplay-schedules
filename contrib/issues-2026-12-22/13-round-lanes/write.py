"""python3 write.py SEASON.json SOL_FILE OUT.json    last SOL line of rounds.cpp -> season file. Positions from tools/positions.py, one group size at a
time over the season (every bowler as even as possible after every week)."""
import json, sys, os
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../tools'))
import positions
from prep import gs
METHOD = ' On 22 December 2026 lane pairs, week order inside each round and the bowlers\' names in the later rounds were chosen again for even lanes within every round (contrib/issues-2026-12-22/13-round-lanes/rounds.cpp).'
def build(d, line):
    v, n = d['players'], d['lane_pairs']; _, o, la, pm = line.split('|'); o, la, pm = (list(map(int, z.split())) for z in (o, la, pm)); it = iter(la); W = []; rd = [r for r, b in enumerate(d['blocks']) for _ in range(b)]
    for r, w in zip(rd, d['weeks']):
        f = lambda p: pm[r * v + p - 1] + 1
        W.append([[next(it), [f(p) for p in g], sc and [sorted(map(f, c)) for c in sc]] for e in w for g, sc in gs(e)])
    W = [W[t] for t in o]
    for k in (2, 3, 4):
        for w, nw in zip(W, positions.assign([[g for _, g, _ in w if len(g) == k] for w in W], k)):
            q = iter(nw)
            for x in w:
                if len(x[1]) == k: x[1] = next(q)
    out = []
    for w in W:
        row = [None] * n
        for l, g, sc in w:
            e = {'group': g, 'scored': sorted(sc)} if sc is not None else g; row[l] = e if row[l] is None else {'wrapped': [row[l], e]}
        out.append(row)
    return {**d, 'method': d.get('method', '') + METHOD, 'weeks': out}
def dump(d, f):
    open(f, 'w').write('{\n' + ''.join(f' {json.dumps(k)}: {json.dumps(x)},\n' for k, x in d.items() if k != 'weeks') + ' "weeks": [\n' + ',\n'.join('  [' + ', '.join(json.dumps(e) for e in w) + ']' for w in d['weeks']) + '\n ]\n}\n')
if __name__ == '__main__': dump(build(json.load(open(sys.argv[1])), [l for l in open(sys.argv[2]) if l.startswith('SOL')][-1]), sys.argv[3])
