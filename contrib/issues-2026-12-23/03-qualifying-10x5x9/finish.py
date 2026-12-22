"""Finish draws: order (order.c, exact), seat (CP-SAT) and rank them with qualifying/model.py against the published draw.
usage: finish.py OUT.json < SOL lines"""
import sys, json, subprocess
from pathlib import Path
from ortools.sat.python import cp_model
H = Path(__file__).resolve().parent; Q = H.parents[2]/'qualifying'; sys.path.insert(0, str(Q)); sys.dont_write_bytecode = True
import model
M, K, B = 10, 5, 9
def seats(d):                     # nobody meets twice, so no follow repeats; positions once or twice each, left lane five or six times
    m = cp_model.CpModel(); x = {}
    for b, w in enumerate(d):
        for g in w:
            for p in g:
                for q in range(K): x[p, b, q] = m.new_bool_var('')
                m.add_exactly_one(x[p, b, q] for q in range(K))
            for q in range(K): m.add_exactly_one(x[p, b, q] for p in g)
    for p in range(M*K):
        for q in range(K): m.add_linear_constraint(sum(x[p, b, q] for b in range(B)), 1, 2)
        m.add_linear_constraint(sum(x[p, b, q] for b in range(B) for q in (0, 2, 4)), 5, 6)
    s = cp_model.CpSolver(); s.parameters.num_workers = 1; s.parameters.max_time_in_seconds = 100
    assert s.solve(m) in (cp_model.OPTIMAL, cp_model.FEASIBLE)
    return [[sorted(g, key=lambda p: next(q for q in range(K) if s.value(x[p, b, q]))) for g in w] for b, w in enumerate(d)]
def key(d): r = model.evaluate(d); r['links'] = model.links(d); return (r['score'], model.full_key(r)), r
def show(t, k, r):
    print(t, 'score', k[0], 'links', k[1][0], 'takeover', r['succession'], 'sharing', r['sharing'], 'lambda2', r['links']['lambda2'], 'far', r['links']['far'], 'walk', r['walk'], 'never met', r['never_met'])
pub = next(s for s in json.load(open(Q/'schemes.json'))['schemes'] if s['id'] == 'M10_K5_B9')['draw']
show('published', *key([[[p-1 for p in g] for g in w] for w in pub]))
best = None
for line in sys.stdin:
    if not line.startswith('SOL'): continue
    v = list(map(int, line.split()[2:])); L = [v[50*b:50*b+50] for b in range(B)]
    o = subprocess.run([str(H/'order'), '40'], input=line, capture_output=True, text=True).stdout.split('|')
    print(o, flush=True); od, pos = [list(map(int, t.split())) for t in o[1:3]]
    d = [[[] for _ in range(M)] for _ in range(B)]
    for i, b in enumerate(od):
        for p in range(50): d[i][pos[L[b][p]]].append(p)
    d = seats(d); new = {p: i for i, p in enumerate(sum(d[0], []))}; d = [[[new[p] for p in g] for g in w] for w in d]
    k, r = key(d); show(line.split()[1], k, r)
    if best is None or k < best[0]: best = (k, d)
json.dump({'id': 'M10_K5_B9', 'draw': [[[p+1 for p in g] for g in w] for w in best[1]]}, open(sys.argv[1], 'w'))
