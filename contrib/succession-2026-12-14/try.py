import json, subprocess, sys
sys.path.insert(0, '../../qualifying')
from model import evaluate, SCORE_FIELDS as FIELDS
S = {s['id']: s for s in json.load(open('../../qualifying/schemes.json'))['schemes']}
def run(id, secs, seed=1, prog='./succ'):
    s = S[id]; M, K, B = s['M'], s['K'], s['B']
    d = [[[x - 1 for x in pr] for pr in b] for b in s['draw']]
    inp = f"{M} {K} {B} {secs} {seed} {s['walk']['stays']} {s['walk']['quick_returns']}\n"
    if prog == './full': inp += " ".join(str(s['score'][f]) for f in FIELDS) + "\n"
    inp += "\n".join(" ".join(str(x) for pr in b for x in pr) for b in d)
    out = subprocess.run([prog], input=inp, capture_output=True, text=True).stdout.split("\n")
    nd = [[list(map(int, l.split()))[p * K:p * K + K] for p in range(M)] for l in out[1:B + 1]]
    r, r0 = evaluate(nd), evaluate(d)
    return r['score'] == r0['score'], r['succession'], r['walk'], r0['succession'], r0['walk']
if __name__ == '__main__':
    for id in sys.argv[3:]: print(id, *run(id, float(sys.argv[2]), prog=sys.argv[1]))
