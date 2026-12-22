"""Fewest same-lane weeks over all orders of the twelve moving weeks (the kept week is left out). usage: stays12.py files.lan"""
import sys
for f in sys.argv[1:]:
    raw = [list(map(int, x.split())) for x in open(f) if x.strip()]; v, n, R = raw[0]; raw = raw[1:]; T = []
    for w in range(12):
        t = [0]*v
        for l, r in enumerate(raw[w*n:(w+1)*n]):
            for p in r[1:]: t[p] = l
        T.append(t)
    s = [[sum(a == b for a, b in zip(x, y)) for y in T] for x in T]; N = 1 << 12; INF = 999; D = [[INF]*12 for _ in range(N)]
    D[1][0] = 0  # the group acts transitively on the weeks, but paths need not start at week 0, so start anywhere
    for i in range(12): D[1 << i][i] = 0
    for m in range(1, N):
        for i in range(12):
            d = D[m][i]
            if d < INF:
                for j in range(12):
                    if not m >> j & 1 and d + s[i][j] < D[m | 1 << j][j]: D[m | 1 << j][j] = d + s[i][j]
    print(f, min(D[N-1]))
