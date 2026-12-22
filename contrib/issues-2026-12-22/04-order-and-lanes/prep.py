"""prep.py IN.json OUT.txt : search input for joint.cpp and dp.cpp (vacant bowler last)."""
import sys, json
from measure import measure
def prep(d, out, ref=None):
    v, k, W = d['players'], d['group'], d['weeks']; vac = d.get('vacant'); m = ref or measure(d); b = d.get('blocks') or [len(W)]
    n = v // k; lo, hi = len(W) // n, -(-len(W) // n); vs = sum(max(0, c - hi) + max(0, lo - c) for c in m.get('vac', [])) if vac else 0
    assert not vac or vac == v
    open(out, 'w').write(f"{v} {k} {len(W)} {int(bool(vac))} {len(b)} {' '.join(map(str, b))}\n{m['spread'][0]} {m['spread'][1]} {m['gap'][0]} {m['gap'][1]} {m['stay']} {m['consec']} {m['walk']} {m['season']} {m.get('patt', 0)} {vs}\n" + '\n'.join(' '.join(str(x - 1) for x in w) for w in W) + '\n')
if __name__ == '__main__': prep(json.load(open(sys.argv[1])), sys.argv[2])
