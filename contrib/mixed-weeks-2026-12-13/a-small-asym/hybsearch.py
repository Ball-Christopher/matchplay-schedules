"""usage: hybsearch.py BIN v a2-a3-a4 iters_per_spec [rounds]  -- every multiset of week shapes with the right totals"""
import sys, subprocess
from itertools import combinations_with_replacement as cwr
b, v, mix, it = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4]; a = list(map(int, mix.split('-'))); R = sum(a)
T = [((v-3*t-4*q)//2, t, q) for q in range(v//4+1) for t in range((v-4*q)//3+1) if (v-3*t-4*q) % 2 == 0]
tot = tuple(v*x//k for x, k in zip(a, (2, 3, 4)))
S = [c for c in cwr(T, R) if tuple(map(sum, zip(*c))) == tot]
print(len(S), 'shape sets', flush=True); sc = []
for r in range(int(sys.argv[5]) if len(sys.argv) > 5 else 1):
    for c in S:
        spec = ','.join('4'*q+'3'*t+'2'*p for p, t, q in c); n = max(map(len, spec.split(',')))
        x = subprocess.run([b, str(v), str(n), spec, str(r+1), it, '1', mix], capture_output=True, text=True)
        sc.append((int(x.stderr.split('best ')[1].split()[0]), spec))
        if x.stdout: print('FOUND', spec); print(x.stdout, flush=True); sys.exit()
    sc.sort(); print(r, sc[:12], flush=True); S = S
