"""Second count of the exact symmetric layouts for one base week, to check g12.cpp: lays the groups one at a time (g12 fills lane pairs one at a time), on lane pairs built as sets of cosets, from the visits of all 36 bowlers.
usage: count.py base_file line group(0 Z12, 1 dicyclic) 632|6311|631"""
import sys
b = [list(map(int, l.split()[1:])) for l in open(sys.argv[1]) if l.startswith('BASE')][int(sys.argv[2])]; dic = sys.argv[3] == '1'; kind = sys.argv[4]
def mul(a, c):
    if not dic: return (a + c) % 12
    i, j, k, l = a % 6, a // 6, c % 6, c // 6  # x^i y^j x^k y^l with y x = x^-1 y, y^2 = x^3
    return (i + (-k if j else k) + (3 if j and l else 0)) % 6 + 6*((j + l) % 2)
G = range(12); order = lambda g: next(n for n in range(1, 13) if __import__('functools').reduce(lambda a, _: mul(a, g), range(n), 0) == 0)
h = [g for g in G if order(g) == 2]; assert len(h) == 1; h = h[0]
def gen(*s):
    S = {0}
    while True:
        T = S | {mul(a, c) for a in S for c in s}
        if T == S: return frozenset(S)
        S = T
q = next(g for g in G if order(g) == 4); six = next(g for g in G if order(g) == 6); subs = [gen(h), gen(q)] + ([gen(six)] if kind == '632' else [frozenset(G)]*(2 if kind == '6311' else 1))
L = []
for i, K in enumerate(subs): L += sorted({(i, tuple(sorted(mul(g, k) for k in K))) for g in G})
ix = {(i, x): n for n, (i, c) in enumerate(L) for x in c}; n = len(L); act = [[ix[i, mul(g, c[0])] for i, c in L] for g in G]; mv = lambda g, x: x//12*12 + mul(g, x % 12)
size = [4]*7 + [3, 3, 2]; B = []; k = 0
for s in size: B.append(b[k:k+s]); k += s
total = 0
for d in [l for l in range(n) if L[l][0] == 1]:
    c = [[0]*n for _ in range(36)]
    for g in G:
        l = act[g][ix[0, 0]]
        for x in (12, 24): c[mv(g, x)][l] += 1
        c[mv(g, 0)][act[g][d]] += 1
    put = [[[(mv(g, x), act[g][l]) for x in B[i] for g in G] for l in range(n)] for i in range(10)]
    def rec(i, used):
        global total
        if i == 10: total += all(1 <= y <= 2 for r in c for y in r); return
        for l in range(n):
            if l not in used:
                for x, m in put[i][l]: c[x][m] += 1
                if all(c[12*o][m] <= 2 for o in range(3) for m in range(n)) and all(sum(y > 1 for y in c[12*o]) <= 13 - n for o in range(3)): rec(i + 1, used | {l})
                for x, m in put[i][l]: c[x][m] -= 1
    rec(0, frozenset())
print(sys.argv[1], 'line', sys.argv[2], kind, 'exact layouts', total)
