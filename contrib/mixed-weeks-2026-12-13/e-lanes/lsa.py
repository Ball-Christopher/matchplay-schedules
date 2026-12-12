"""Wrapper for lsa.c. usage: lsa.py LSA_BINARY in.json out.json G SEED SECONDS ITERS W   (prints bowlers off)"""
import json, sys, subprocess
from lanes_util import flat, positions
b, src, out, G, seed, secs, it, W = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), *sys.argv[5:9]
def run(d, G, seed, secs, it, W):
    weeks = [flat(w) for w in d['weeks']]
    txt = f"{d['players']} {G} {len(weeks)}\n" + '\n'.join(str(len(w)) + ' ' + ' '.join(f"{len(g)} {' '.join(map(str, g))}" for g in w) for w in weeks)
    r = subprocess.run([b, str(seed), str(secs), str(it), str(W)], input=txt, capture_output=True, text=True).stdout.split('\n')
    k = int(r[0]); W2 = []; i = 1
    for w in weeks:
        row = []
        for L in range(G):
            q = list(map(int, r[i].split())); i += 1
            row.append(None if q[0] == 0 else w[q[1]] if q[0] == 1 else {'wrapped': [w[q[1]], w[q[2]]]})
        W2.append(row)
    return k, W2
if __name__ == '__main__':
    d = json.load(open(src)); k, W2 = run(d, G, seed, secs, it, W)
    json.dump({'players': d['players'], 'lane_pairs': G, 'weeks': positions(W2), 'lane_bowlers_off': k}, open(out, 'w')); print(src, G, 'off', k, flush=True)
