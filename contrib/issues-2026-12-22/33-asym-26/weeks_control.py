"""Controls for the week test. (1) weeks.py must find the thirteen weeks of the 38-bowler draw from its bare list of groups.
(2) writes every distinct 26-bowler set as bitmasks for ../../asymmetric-2026-12-13/weeks.cpp, a separate program."""
import sys, json, itertools, collections
if sys.argv[1] == '38':
    f = sys.argv[2]; sys.argv = ['x', '38', '0', '13']; from weeks import weeks
    d = json.load(open(f)); S = {tuple(p) for w in d['weeks'] for g in w for p in g['scored']}
    B = sorted({tuple(sorted(x - 1 for x in g['group'])) for w in d['weeks'] for g in w if len(g['scored']) == 6}); c = {p for b in B for p in itertools.combinations(b, 2)}
    D = [p for p in itertools.combinations(range(38), 2) if p not in c]; import random; random.seed(1); random.shuffle(B)
    n, best, cov, sol = weeks(B, D, False); print('foursomes', len(B), 'doubles', len(D), 'possible weeks', n, 'draw found', bool(sol))
else:
    F = int(sys.argv[1]); n2 = 26 - F
    for f in sys.argv[2:]:
        for l in open(f):
            x = list(map(int, l.split())); B = set()
            for i in range(0, len(x), 4): b = tuple(sorted(x[i:i + 4])); B |= {b, tuple(sorted(p ^ 1 if p < n2 else p for p in b))}
            c = {p for b in B for p in itertools.combinations(b, 2)}; D = [p for p in itertools.combinations(range(26), 2) if p not in c]
            print(26, *[sum(1 << p for p in b) for b in sorted(B)], *[sum(1 << p for p in d) for d in D])
