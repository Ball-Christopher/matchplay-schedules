"""Rough expected number of seasons (up to relabelling) for each order-three layout, if weeks were independent random fillings.
usage: expect.py layoutfile...   Each week covers a set of couple orbits; the sets must be disjoint and fill everything, and fours must balance.
Only the order of magnitude means anything, and seasons with extra symmetry are not predicted by it."""
import sys, math, random
import numpy as np
lf = lambda n: math.lgamma(n + 1)
CACHE = {}
def run(path):
    L = [l.split() for l in open(path) if l.strip()]; p, v, f, D = map(int, L[0]); cy = (v - f) // p; m = cy * p
    sh = lambda a, k: a if a >= m else a // p * p + (a + k) % p
    pid = {}; cat = []
    for a in range(v):
        for b in range(a):
            if (a, b) not in pid:
                for k in range(p): x, y = sh(a, k), sh(b, k); pid[x, y] = pid[y, x] = len(cat)
                cat.append(0 if a < m and a // p == b // p else 1 if a >= m > b else 2 if a < m else 3)
    N = [cat.count(c) for c in range(3)]
    for l in L[1:]:
        weeks = ' '.join(l[1:]).split(' / '); ln = 0; mu = np.zeros(cy + f); cov = np.zeros((cy + f,) * 2); left = N[:]; S = 3000; rng = random.Random(1)
        for w in weeks:
            t = w.split(); cells = []
            if t[0] == 'B': cells = [('B', 3)] * int(t[1]) + [('B', 4)] * int(t[2]); ln += lf(v) - int(t[1]) * math.log(6) - lf(int(t[1])) - int(t[2]) * math.log(24) - lf(int(t[2]))
            else:
                ln += lf(cy) + lf(f)
                for x in t[1:]:
                    n = int(x.split('*')[1]) if '*' in x else 1; x = x.split('*')[0]; ln -= lf(n)
                    if x[0] == 'T': s = int(x[1]); cells += [('T', s)] * n; ln += n * ((s - 1) * math.log(p) - lf(s))
                    else: k, j = int(x[1]), int(x[3]); cells += [('W', k, j)] * n; ln -= n * (lf(k) + lf(j))
            if (path, w) in CACHE: good, tries, usage, Fm, Fc = CACHE[path, w]
            good = 0 if (path, w) not in CACHE else good; F = []; it = 0 if (path, w) not in CACHE else 10**9; usage = np.zeros(3) if it == 0 else usage
            while good < 250 and it < 400000:
                it += 1
                fd = np.zeros(cy + f); seen = []; P = list(range(v)) if t[0] == 'B' else [p * i + rng.randrange(p) for i in range(cy)]; X = list(range(m, v)); rng.shuffle(P); rng.shuffle(X)
                for c in cells:
                    if c[0] == 'W': g = [P.pop() for _ in range(c[1])]; h = [X.pop() for _ in range(c[2])]; sz = p * c[1] + c[2]; seen += [pid[a, sh(a, 1)] for a in g] + [pid[a, b] for a in g for b in h]; g = g + h
                    else: g = [P.pop() for _ in range(c[1])]; sz = c[1]; seen += [pid[g[i], g[j]] for i in range(len(g)) for j in range(i)]
                    if sz == 4:
                        for a in g: fd[a // p if a < m else cy + a - m] += p if c[0] == 'B' and a >= m else 1
                if len(set(seen)) == len(seen): good += 1; F.append(fd); usage += [sum(cat[q] == c for q in seen) for c in range(3)]
            if not good: ln = -math.inf; break
            if (path, w) not in CACHE: F = np.array(F); CACHE[path, w] = (good, it, usage / good, F.mean(0), np.cov(F.T))
            good, tries, usage, Fm, Fc = CACHE[path, w]; ln += math.log(good / tries); mu += Fm; cov += Fc
            # chance that this week's orbits avoid those already used, class by class (pure, fixed-moving, moving-moving)
            for c in range(3):
                u = usage[c]
                pass
                r = max(left[c] - u, 0); ln += lf(left[c]) - lf(r) - lf(N[c]) + lf(max(N[c] - u, 0)); left[c] = r
        if ln == -math.inf: print(l[0], 'none'); continue
        k = cy - 1; C = cov[:k, :k]; d = mu[:k] - D; s, ld = np.linalg.slogdet(2 * math.pi * C); ln += -0.5 * ld - 0.5 * d @ np.linalg.solve(C, d)
        nb = sum(w[0] == 'B' for w in weeks); sym = lf(cy) + cy * math.log(p) + lf(f) + nb * math.log(p) - math.log(p) + math.log(2) + sum(lf(weeks.count(w)) for w in set(weeks))
        print(f'{l[0]:5s} expected seasons 10^{(ln - sym) / math.log(10):.1f}   leftover orbits {[round(x, 1) for x in left]}', flush=True)
for a in sys.argv[1:]: print(a); run(a)
