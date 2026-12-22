"""Slow check of the exact lane solver (col.h): on small random seasons compare its least number of bowlers off with plain brute force.
Seasons: 9 bowlers in trios, 4 weeks on 3 lane pairs (lo 1, hi 2), and 12 bowlers in trios, 5 weeks on 4 lane pairs, weeks drawn at random."""
import random, itertools, subprocess
rng = random.Random(5); bad = 0; n = 0
for v, G, R, N in ((9, 3, 4, 40), (9, 3, 5, 40), (12, 4, 5, 12)):
    for _ in range(N):
        W = []
        for w in range(R):
            p = list(range(v)); rng.shuffle(p); W.append([p[i:i + 3] for i in range(0, v, 3)])
        if rng.random() < .5: W[-1] = [[p for g in W[-1][:2] for p in g][:4], [p for g in W[-1][:2] for p in g][4:] ] + W[-1][2:]   # a week with other sizes
        t = f'{v} {G} {R}\n' + '\n'.join(f'{len(w)} ' + ' '.join(f'{len(g)} ' + ' '.join(map(str, g)) for g in w) for w in W); open('tmp/ck.txt', 'w').write(t)
        full = max(range(R), key=lambda w: len(W[w])); rest = [w for w in range(R) if w != full]
        best = 99; perms = list(itertools.permutations(range(G)))
        base = [[0] * G for _ in range(v)]
        for l, g in enumerate(W[full]):
            for p in g: base[p][l] += 1
        def rec(k, c):
            global best
            if k == len(rest): best = min(best, sum(any(not 1 <= x <= 2 for x in r) for r in c)); return
            for q in perms:
                d = [r[:] for r in c]
                for l, g in zip(q, W[rest[k]]):
                    for p in g: d[p][l] += 1
                rec(k + 1, d)
        rec(0, base)
        K = 0
        while 'impossible' in subprocess.run(['./col', 'tmp/ck.txt', str(K)], capture_output=True, text=True).stdout: K += 1
        n += 1; bad += K != best
print('seasons', n, 'disagreements', bad)
