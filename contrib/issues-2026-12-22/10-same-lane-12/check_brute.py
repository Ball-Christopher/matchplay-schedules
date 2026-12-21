"""Second check of every search minimum, by plain enumeration, sharing no code with the C++ programs (python3 check_brute.py, a few minutes).
Lanes: split the weeks 5 + 6, tabulate each half's visit counts, join halves that give a legal season (all 3-4, or one bowler 3,3,5).
Orders: walk every order whose running spread stays within the limit; no dynamic programme."""
import json, os, sys, time
from collections import defaultdict
from itertools import combinations, permutations, product
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../..")
J = lambda f: json.load(open(os.path.join(R, f)))
five = [[[["0123456789TE".index(c) for c in g] for g in w] for w in d] for d in J("contrib/astra-2026-11-24/results/designs12.json")]
lib = lambda f: [[[p-1 for p in w[i:i+4]] for i in (0, 4, 8)] for w in J(f"4way/{f}.json")["weeks"][:11]]
PM = list(permutations(range(3)))

def lane_words(D, real, off):
    """every (lane of each bowler, week by week), first week's lanes fixed"""
    L = [[tuple(q[next(g for g in range(3) if p in w[g])] for p in real) for q in PM] for w in D]
    def half(ws, first):
        out = defaultdict(list)
        for c in product(*[L[w][:1] if w == first else L[w] for w in ws]):
            out[tuple(tuple(col.count(l) for l in range(3)) for col in zip(*c))].append(c)
        return out
    A, B = half(range(5), 0), half(range(5, 11), None)
    # bucket the second half by the first four bowlers' counts, then test the rest
    idx = defaultdict(list)
    for k, v in B.items(): idx[k[:4]].append((k, v))
    good = {(3, 4, 4), (4, 3, 4), (4, 4, 3)}; one = {(3, 3, 5), (3, 5, 3), (5, 3, 3)}; full = good | (one if off else set())
    res = []
    for a, av in A.items():
        need = [[tuple(x-y for x, y in zip(f, c)) for f in full] for c in a[:4]]
        for key in product(*need):
            for b, bv in idx.get(key, ()):
                s = [tuple(map(sum, zip(x, y))) for x, y in zip(a, b)]
                if all(t in full for t in s) and sum(t in one for t in s) <= off: res += [x+y for x in av for y in bv]
    return res

def gap_ok(word, order, n):
    c = [[0]*3 for _ in range(n)]
    for w in order:
        for i in range(n):
            c[i][word[w][i]] += 1
            if max(c[i])-min(c[i]) > 4: return False
    return True

def fewest(D, vac, off, spread, patterns=None, short=False):
    """-> number of lane words, orders, and the front {meet: fewest stays}"""
    real = [p for p in range(12) if p != vac]; words = lane_words(D, real, off)
    if short:
        h = []
        for q in words:   # lane of the empty slot = the lane with only three bowlers
            if len({min(range(3), key=wk.count) for wk in q}) == 1: h.append(q)
        words = h
    if not words: return 0, 0, {}
    cp = list(combinations(real, 2)); met = [[any(a in g and b in g for g in w) for a, b in cp] for w in D]
    opp = [[sum(x and y for x, y in zip(met[a], met[b])) for b in range(11)] for a in range(11)]
    st = [[[sum(x == y for x, y in zip(q[a], q[b])) for b in range(11)] for a in range(11)] for q in words]
    front, orders = {}, 0
    def use(o):
        nonlocal orders
        orders += 1; m = sum(opp[a][b] for a, b in zip(o, o[1:]))
        for q, s in zip(words, st):
            t = sum(s[a][b] for a, b in zip(o, o[1:]))
            if t < front.get(m, 99) and gap_ok(q, o, len(real)): front[m] = t
    if patterns:
        for ps in patterns:
            for pp in permutations(ps):
                for o in product(*[list(permutations(p)) for p in pp]): use([w for p in o for w in p])
    else:
        def go(o, c):
            if len(o) == 11: return use(o)
            for w in range(11):
                if w not in o:
                    n = [x+y for x, y in zip(c, met[w])]
                    if max(n)-min(n) <= spread: go(o+[w], n)
        go([], [0]*len(cp))
    best, out = 99, {}
    for m in sorted(front):
        if front[m] < best: best = out[m] = front[m]
    return len(words), orders, out

def splits(D):
    """every split into 2+3+3+3 weeks with the fewest repeat meetings on a pattern"""
    met = [[any(a in g and b in g for g in w) for a, b in combinations(range(12), 2)] for w in D]
    rep = lambda ws: sum(max(0, sum(met[w][i] for w in ws)-1) for i in range(66))
    r = {ws: rep(ws) for k in (2, 3) for ws in combinations(range(11), k)}; best, out = 99, []
    for two in combinations(range(11), 2):
        rest = [w for w in range(11) if w not in two]
        for a in combinations(rest[1:], 2):
            a = (rest[0],)+a; r2 = [w for w in rest if w not in a]
            for b in combinations(r2[1:], 2):
                b = (r2[0],)+b; c = tuple(w for w in r2 if w not in b); z = r[two]+r[a]+r[b]+r[c]
                if z < best: best, out = z, []
                if z == best: out.append((two, a, b, c))
    return best, out
if __name__ == "__main__":
    P = lambda *a: print(*a, flush=True); P("each line: lane assignments, week orders, {couples meeting in consecutive weeks: fewest same-lane moves}")
    P("4w12-oil, its own patterns", fewest(lib("v12_oil"), None, 1, 3, [((0, 1), (2, 3, 4), (5, 6, 7), (8, 9, 10))]))
    for i, d in enumerate(five):
        P(f"design {i}, 12 bowlers", fewest(d, None, 1, 2))
        z, s = splits(d); P(f"design {i}, oil: fewest repeats {z}, {len(s)} splits", fewest(d, None, 1, 3, s) if z == 27 else "")
        for v in range(12):
            r = fewest(d, v, 0, 2)
            if r[2]: P(f"design {i}, bowler {v} missing", r, "| empty slot on one lane pair", fewest(d, v, 0, 2, short=True)[2])
