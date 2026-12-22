"""Score fin output with qualifying/model.py against the library. usage: cmp.py M K B FILE... [-o OUT.json]"""
import sys, json
from pathlib import Path
H = Path(__file__).resolve().parent; Q = H.parents[2]/'qualifying'; sys.path.insert(0, str(Q)); sys.dont_write_bytecode = True
import model
a = sys.argv[1:]; out = None
if '-o' in a: i = a.index('-o'); out = a[i+1]; del a[i:i+2]
M, K, B = map(int, a[:3]); sid = f'M{M}_K{K}_B{B}'
def key(d): r = model.evaluate(d); r['links'] = model.links(d); return (r['score'], model.full_key(r)), r
def show(t, k, r):
    s, h, w, l = r['succession'], r['sharing'], r['walk'], r['links']
    print(f"{t:10} score {k[0]} links {k[1][0]} gap {s['succ_max']}/{s['succ_sum']} share {h['share_max']}/{h['share_over']} conn {l['lambda2']} walk {w['worst_walk']}/{w['longest_move']}/{w['total_walk']} stays {w['stays']} quick {w['quick_returns']} pairs-met {M*K*(M*K-1)//2-r['never_met']}")
pub = next(s for s in json.load(open(Q/'schemes.json'))['schemes'] if s['id'] == sid)
kp, rp = key([[[p-1 for p in g] for g in w] for w in pub['draw']]); show('published', kp, rp)
L = []
for f in a[3:]:
    for line in open(f):
        if not line.startswith('DRAW'): continue
        x = list(map(int, line.split('|')[1].split())); assert len(x) == M*K*B
        d = [[x[(b*M+l)*K:(b*M+l)*K+K] for l in range(M)] for b in range(B)]
        ren = {p: i for i, p in enumerate(sum(d[0], []))}; d = [[[ren[p] for p in g] for g in w] for w in d]
        k, r = key(d); w = r['walk']; ok = w['stays'] <= rp['walk']['stays'] and w['quick_returns'] <= rp['walk']['quick_returns']
        L.append((not ok, k, line.split()[1], d, r))
L.sort(key=lambda z: z[:3])
for z in L[:4]: show(z[2][:10] + ('' if not z[0] else ' CAP'), z[1], z[4])
print(len(L), 'draws,', sum(not z[0] for z in L), 'within the caps')
if out and L: json.dump({'id': sid, 'draw': [[[p+1 for p in g] for g in w] for w in L[0][3]], 'source': 'contrib/issues-2026-12-22/45-other-entries: ' + L[0][2]}, open(out, 'w'))
