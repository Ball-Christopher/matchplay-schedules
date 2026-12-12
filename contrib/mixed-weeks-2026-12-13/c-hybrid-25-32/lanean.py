"""usage: lanean.py binary in.json out.json lane_pairs maxwraps secs [method]. Anneals exact lanes, balances positions, writes hybrid/verify.py format."""
import json, sys, os, subprocess
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + '/../../../tools')
from positions import assign
B, src, out, n, K, T = sys.argv[1:7]; n = int(n); W = []
for wk in json.load(open(src))['weeks']: W.append([list(g) for e in wk if e for g in (e['wrapped'] if isinstance(e, dict) else [e])])
v = max(p for g in W[0] for p in g); s = f'{v} {len(W)} {n} {K}\n' + '\n'.join(f'{len(w)} ' + ' '.join(f'{len(g)} ' + ' '.join(map(str, g)) for g in w) for w in W)
r = subprocess.run([B, '0.45', '0.2', '100000000', T, '1'], input=s, stdout=subprocess.PIPE, text=True)
if r.returncode and not os.environ.get('ALLOW'): sys.exit(r.returncode)   # ALLOW=1 keeps the best inexact lanes
for k in (2, 3, 4):
    o = assign([[g for g in wk if len(g) == k] for wk in W], k)
    for wk, q in zip(W, o):
        it = iter(q)
        for i, g in enumerate(wk):
            if len(g) == k: wk[i] = next(it)
res = []; nw = 0
for wk, l in zip(W, r.stdout.strip().split('\n')):
    L = list(map(int, l.split())); row = []
    for x in range(n):
        G = [g for g, y in zip(wk, L) if y == x]; nw += len(G) == 2; row.append(None if not G else G[0] if len(G) == 1 else {'wrapped': G})
    res.append(row)
cnt = {}
for wk in res:
    for L, e in enumerate(wk):
        for g in (e['wrapped'] if isinstance(e, dict) else [e] if e else []):
            for p in g: cnt[p, L] = cnt.get((p, L), 0) + 1
off = sum(any(not len(W) // n <= cnt.get((p, L), 0) <= -(-len(W) // n) for L in range(n)) for p in range(1, v + 1)); print('off', off, file=sys.stderr)
json.dump({'players': v, 'lane_pairs': n, 'mix_2_3_4': [sum(len(g) == k for wk in W for g in wk if 1 in g) for k in (2, 3, 4)], 'lane_bowlers_off': off,
           'wrapped_lanes': nw, 'method': sys.argv[7] if len(sys.argv) > 7 else '', 'weeks': res}, open(out, 'w'), indent=1)
