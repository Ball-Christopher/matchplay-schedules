"""Extract fours weeks from v24 archives, list distinct mutually clash-free triples.
Writes cases file: each line = 72 ints (3 weeks x 24, groups consecutive), 0-based."""
import json, glob, itertools, sys
R = '/Users/chris/Documents/projects/League/schedules/'
def fours(path):
    d = json.load(open(path)); out = []
    for w in d['weeks']:
        if w and all(isinstance(x, int) for x in w):          # flat 4way format
            gs = [w[4*k:4*k+4] for k in range(len(w)//4)]
        else:
            gs = [g for g in w if g]
            if not all(isinstance(g, list) and len(g) == 4 and all(isinstance(x, int) for x in g) for g in gs): continue
        if len(gs) == 6 and sorted(x for g in gs for x in g) == list(range(1, 25)):
            out.append(frozenset(frozenset(g) for g in gs))
    return out
def pairs(W): return {frozenset(p) for g in W for p in itertools.combinations(g, 2)}
def triples(files):
    T = set()
    for f in files:
        ws = list(dict.fromkeys(fours(f)))
        for t in itertools.combinations(ws, 3):
            P = [pairs(w) for w in t]
            if all(not (P[i] & P[j]) for i in range(3) for j in range(i)): T.add(frozenset(t))
        print(f.replace(R, ''), 'fours weeks', len(ws), file=sys.stderr)
    return T
H = triples(sorted(glob.glob(R + 'hybrid/files/v24*.json')))
F = triples(sorted(glob.glob(R + '4way/v24*.json')))
print('hybrid triples', len(H), '| 4way triples', len(F), '| 4way not in hybrid', len(F - H), '| union', len(H | F))
with open('cases_catalogue.txt', 'w') as o:
    for tag, S in (('H', H), ('F', F - H)):
        for t in sorted(S, key=lambda t: sorted(sorted(sorted(g) for g in w) for w in t)):
            o.write(tag + ' ' + ' '.join(str(x - 1) for w in sorted(t, key=lambda w: sorted(sorted(g) for g in w)) for g in sorted(sorted(g) for g in w) for x in g) + '\n')
# claim 1 cases: 35 keeps of published weeks
W = fours(R + 'hybrid/files/v24_0-1-7.json'); assert len(W) == 7
with open('cases_published.txt', 'w') as o:
    for k in itertools.combinations(range(7), 3):
        o.write('K' + ''.join(str(i+1) for i in k) + ' ' + ' '.join(str(x - 1) for i in k for g in W[i] for x in sorted(g)) + '\n')
    o.write('ALL7 ' + ' '.join(str(x - 1) for w in W for g in w for x in sorted(g)) + '\n')
