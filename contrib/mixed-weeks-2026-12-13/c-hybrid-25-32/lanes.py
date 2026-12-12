"""Give a one-round hybrid lanes and positions. usage: lanes.py in.json out.json lane_pairs time [maxoff] [workers] [method text]
in.json: {"weeks": [[group,...],...]} (1-based ids; lane entries and wrapped/null allowed, lanes ignored).
Two 2-way groups may share a lane pair (wrapped); minimises wrapped lanes with every bowler floor/ceil (up to maxoff bowlers exempt)."""
import json, os, sys
from ortools.sat.python import cp_model
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + '/../../../tools')
from positions import assign
src, out, n, tl = sys.argv[1], sys.argv[2], int(sys.argv[3]), float(sys.argv[4])
moff = int(sys.argv[5]) if len(sys.argv) > 5 else 0; nw = int(sys.argv[6]) if len(sys.argv) > 6 else 8
d = json.load(open(src)); W = []
for wk in d['weeks']:
    row = []
    for e in wk:
        if not e: continue
        if isinstance(e, dict) and 'wrapped' in e: row += e['wrapped']
        elif isinstance(e, dict): row.append(e['group'])
        else: row.append(e)
    W.append(sorted(row, key=len, reverse=True))
v = max(p for g in W[0] for p in g); R = len(W); lo, hi = R // n, -(-R // n)
m = cp_model.CpModel(); y = {}; wr = []
need = sum(max(0, len(wk) - n) for wk in W)
for w, wk in enumerate(W):
    for g in range(len(wk)):
        for L in range(n): y[w, g, L] = m.NewBoolVar('')
        m.AddExactlyOne(y[w, g, L] for L in range(n))
    D = [g for g in range(len(wk)) if len(wk[g]) == 2]
    for L in range(n):
        x = m.NewBoolVar(''); 
        if len(D) < 2: m.Add(x == 0)
        for g in range(len(wk)):
            if len(wk[g]) > 2: m.AddImplication(y[w, g, L], x.Not())
        m.AddAtMostOne(y[w, g, L] for g in range(len(wk)) if len(wk[g]) > 2)
        m.Add(sum(2 * y[w, g, L] if len(wk[g]) > 2 else y[w, g, L] for g in range(len(wk))) <= 2)
        m.Add(sum(y[w, g, L] for g in D) <= 1 + x); wr.append(x)
if os.environ.get('HINT'):      # lanes from lanean (stdout saved), same group order as in.json
    raw = [[list(g) for e in wk if e for g in (e['wrapped'] if isinstance(e, dict) else [e])] for wk in d['weeks']]
    for w, l in enumerate(open(os.environ['HINT'])):
        lane = {tuple(g): int(x) for g, x in zip(raw[w], l.split())}
        for g in range(len(W[w])):
            for L in range(n): m.AddHint(y[w, g, L], int(lane[tuple(W[w][g])] == L))
else:
    for g in range(min(n, sum(len(x) > 2 for x in W[0]))): m.Add(y[0, g, g] == 1)
off = [m.NewBoolVar('') for _ in range(v)]
for p in range(1, v + 1):
    gs = [(w, g) for w in range(R) for g in range(len(W[w])) if p in W[w][g]]
    for L in range(n):
        c = sum(y[w, g, L] for w, g in gs)
        m.Add(c >= lo).OnlyEnforceIf(off[p-1].Not()); m.Add(c <= hi).OnlyEnforceIf(off[p-1].Not())
m.Add(sum(off) <= moff); m.Add(sum(wr) >= need); m.Minimize(100 * sum(off) + sum(wr))
s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = tl; s.parameters.num_workers = nw
st = s.Solve(m); print(n, 'lane pairs', s.StatusName(st), f'{s.WallTime():.0f}s', end=' ')
if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): print(); sys.exit(1)
no = sum(s.Value(x) for x in off); nwr = sum(s.Value(x) for x in wr)
print('off', no, 'wrapped', nwr, 'bound', s.BestObjectiveBound())
for k in (2, 3, 4):
    o = assign([[g for g in wk if len(g) == k] for wk in W], k)
    for wk, r in zip(W, o):
        it = iter(r)
        for i, g in enumerate(wk):
            if len(g) == k: wk[i] = next(it)
res = []
for w, wk in enumerate(W):
    row = []
    for L in range(n):
        G = [wk[g] for g in range(len(wk)) if s.Value(y[w, g, L])]
        row.append(None if not G else G[0] if len(G) == 1 else {'wrapped': G})
    res.append(row)
mix = [sum(len(g) == k for wk in W for g in wk if 1 in g) for k in (2, 3, 4)]
json.dump({'players': v, 'lane_pairs': n, 'mix_2_3_4': mix, 'lane_bowlers_off': no, 'wrapped_lanes': nwr,
           'method': sys.argv[7] if len(sys.argv) > 7 else d.get('method', ''), 'weeks': res}, open(out, 'w'), indent=1)
