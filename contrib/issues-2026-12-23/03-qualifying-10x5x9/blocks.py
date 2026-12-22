"""Other ways to sort the 90 (group, lane pair) entries of a draw into nine blocks. Reads SOL lines."""
import sys
for line in sys.stdin:
    if not line.startswith('SOL'): continue
    v = list(map(int, line.split()[2:])); L = [v[50*b:50*b+50] for b in range(9)]
    by = [[sum(1 << p for p in range(50) if L[b][p] == l) for b in range(9)] for l in range(10)]
    full = (1 << 50)-1; par = []
    def rec(l, used, pick):
        if l == 10: par.append(tuple(pick)); return
        for i, g in enumerate(by[l]):
            if not used & g: rec(l+1, used | g, pick+[i])
    rec(0, 0, []); n = 0
    def cov(i, left):
        global n
        if i == 9: n += 1; return
        for c in par:
            if c[0] == i and all(left[l] >> c[l] & 1 for l in range(10)): cov(i+1, [left[l] & ~(1 << c[l]) for l in range(10)])
    cov(0, [511]*10); print(line.split()[1], 'possible blocks', len(par), 'ways to sort into nine', n)
