"""Copied from d-hybrid-34-38/orbit_anneal.py, with a mix for every bowler cycle instead of one mix for all
(mix = list of (a2,a3,a4), one per cycle in cyc). Driver: race_mix.py."""
import sys, random, itertools, json, collections, subprocess, time, os
from math import lcm, gcd
def lens(s):
    out = []
    for t in s.split(","):
        a, _, k = t.partition("x"); out += [int(a)] * int(k or 1)
    return out
def add(a, b): return tuple(x + y for x, y in zip(a, b))
class Family:
    def __init__(F, v, mix, cyc, wks, cap=20000):
        F.v, F.mixes, F.cyc, F.order = v, mix, cyc, sorted(wks, reverse=True); F.mix = [max(x[k] for x in mix) for k in range(3)]; F.m = m = lcm(*cyc, *wks)
        # couples {x, g^(m/2) x} in full cycles can only meet in groups with a stabiliser of even order
        F.par = m % 2 == 0 and all(c in (m, 1) for c in cyc)
        F.target = tuple(sum(c * x[s - 2] for c, x in zip(cyc, mix)) // s for s in (2, 3, 4)) + ((cyc.count(m),) if F.par else (0,))
        # extra totals: nights by group size, and couples, for each class of bowlers (cycle length), when the
        # class of every cell is determined by its week and H-cycle length
        F.cl = {}; amb = False
        for L in set(wks):
            for C in set(cyc):
                amb |= F.cl.setdefault((L, C // gcd(C, L)), C) != C
        F.cs = sorted(set(cyc)); F.ext = not amb and len(F.cs) > 1
        if F.ext:
            N = {C: C * cyc.count(C) for C in F.cs}
            F.ek = [("n", C, k) for C in F.cs[:-1] for k in (2, 3)] + [("p", C, E) for i, C in enumerate(F.cs) for E in F.cs[i:]]
            F.target += tuple(sum(C * x[q[2] - 2] for C, x in zip(cyc, mix) if C == q[1]) if q[0] == "n" else N[q[1]] * N[q[2]] if q[1] != q[2] else N[q[1]] * (N[q[1]] - 1) // 2 for q in F.ek)
        # couples {x, g^(m/3) x}: at most one group stabilised by an element of order 3 per full cycle
        F.t3 = m % 3 == 0 and all(c in (m, 1, 2) for c in cyc); F.target += ((cyc.count(m),) if F.t3 else (0,))
        F.BT = {L: F.btypes(L) for L in set(wks)}; F.G = {L: F.weeks(L, cap) for L in set(wks)}
        S = [{(0,) * (len(F.target) - 1) + (z,) for z in range(F.target[-1] + 1)}]
        for L in reversed(F.order):
            S.append({add(x, g) for x in S[-1] for g in F.G[L] if all(a <= t for a, t in zip(add(x, g), F.target))})
        F.S = S[::-1]; F.ok = F.target in F.S[0]
    def hcyc(F, L): return collections.Counter(c // gcd(c, L) for c in F.cyc for _ in range(gcd(c, L)))
    def btypes(F, L):
        q = F.m // L; H = F.hcyc(L); res = []
        for e in (d for d in range(1, q + 1) if q % d == 0):
            ch = [j for j in (1, 2, 3, 4) if (j * q) % e == 0 and (j * q // e) in H and e % j == 0]
            for k in (2, 3, 4):
                if F.mix[k - 2]:
                    for n in range(1, k + 1):
                        for js in itertools.combinations_with_replacement(ch, n):
                            if sum(js) == k and all(js.count(j) <= H[j * q // e] for j in js): res.append((e, js, k, q // e))
        return res
    def weeks(F, L, cap):
        T, H = F.BT[L], F.hcyc(L); q = F.m // L; res = []
        use = [collections.Counter(j * q // e for j in js) for e, js, k, n in T]
        reach = [set() for _ in range(len(T) + 1)]
        for i in range(len(T) - 1, -1, -1): reach[i] = reach[i + 1] | set(use[i])
        def rec(i, left, cur):
            if len(res) >= cap: return
            if any(left[c] and c not in reach[i] for c in left): return
            if i == len(T): res.append(tuple(cur)); return
            for t in range(min(left[c] // n for c, n in use[i].items()), -1, -1):
                l2 = dict(left)
                for c, n in use[i].items(): l2[c] -= n * t
                rec(i + 1, l2, cur + [t])
        rec(0, dict(H), []); G = collections.defaultdict(list)
        E = []
        for e, js, k, n in T:
            c = collections.Counter(); cl = [F.cl[L, j * n] for j in js]
            for i, j in enumerate(js):
                c["n", cl[i], k] += j * n * L; c["p", cl[i], cl[i]] += j * (j - 1) // 2 * n * L
                for i2 in range(i): c[("p", *sorted((cl[i], cl[i2])))] += j * js[i2] * n * L
            E.append([c[x] for x in F.ek] if F.ext else [])
        for r in res:
            g = [0, 0, 0, 0]
            for t, (e, js, k, n) in zip(r, T):
                g[k - 2] += t * n * L
                if F.par: g[3] += t * sum(1 for j in js if j == e and j % 2 == 0)
            if F.ext: g += [sum(t * E[i][x] for i, t in enumerate(r) if t) for x in range(len(F.ek))]
            g.append(sum(t * sum(1 for j in js if j == e and j == 3) for t, (e, js, k, n) in zip(r, T)) if F.t3 else 0)
            if all(a <= b for a, b in zip(g, F.target)): G[tuple(g)].append(r)
        return G
    def sample(F, rng):
        left = F.target; res = []
        for i, L in enumerate(F.order):
            g = rng.choice([g for g in F.G[L] if all(a >= b for a, b in zip(left, g)) and tuple(a - b for a, b in zip(left, g)) in F.S[i + 1]])
            res.append((L, rng.choice(F.G[L][g]), g[:3])); left = tuple(a - b for a, b in zip(left, g))
        return res
    def run(F, rng, per, extra, out, tp=None):
        tp = tp or F.sample(rng); lines = [f"{F.v} {F.m} {len(F.cyc)} " + " ".join(map(str, F.cyc)), *[" ".join(map(str, x)) for x in F.mixes], str(len(F.order))]
        for L, r, g in tp:
            lines.append(f"{L} {sum(r)}")
            for t, (e, js, k, im) in zip(r, F.BT[L]): lines += [f"{e} {len(js)} " + " ".join(map(str, js))] * t
        o = subprocess.run(["nice", "-n", "10", os.environ.get("ORBIT_EXE", "tmp/oam"), per, str(rng.randrange(1 << 30)), *extra],
                           input="\n".join(lines), capture_output=True, text=True).stdout.split("\n")
        b = float(o[0].split()[1]) if len(o[0].split()) > 1 else 999.0
        if b == 0: F.save(o[1:], out)
        return b, [g for _, _, g in tp]
    def save(F, lines, out):
        g = []; s = 0; v = F.v
        for c in F.cyc: g += [s + (i + 1) % c for i in range(c)]; s += c
        pw = [list(range(v))]
        for _ in range(F.m): pw.append([g[x] for x in pw[-1]])
        base = collections.defaultdict(set)
        for l in lines:
            if l:
                w, _, *p = map(int, l.split()); L = F.order[w]
                for t in range(F.m // L): base[w].add(tuple(sorted(pw[L * t][x] for x in p)))
        W = [[[pw[i][x] + 1 for x in b] for b in sorted(base[w])] for w, L in enumerate(F.order) for i in range(L)]
        c = collections.Counter(tuple(sorted(e)) for w in W for b in w for e in itertools.combinations(b, 2))
        assert len(c) == v * (v - 1) // 2 and set(c.values()) == {1} and all(sorted(x for b in w for x in b) == list(range(1, v + 1)) for w in W)
        json.dump({"players": v, "mixes": F.mixes, "weeks": W, "cycles": F.cyc, "week_cycles": F.order}, open(out, "w"))
    def race(F, rng, per, extra, out, n, secs):
        """successive halving: many templates briefly, then the best ones for longer"""
        t0 = time.time(); seen = {}
        for _ in range(4 * n):
            tp = F.sample(rng); seen.setdefault(repr(sorted(tp)), tp)
            if len(seen) >= n: break
        pool = [(0, [], tp) for tp in seen.values()]; per = float(per); mv = float(extra[0]); best = []
        while pool and time.time() - t0 < secs:
            nxt = []
            for _, _, tp in pool:
                b, g = F.run(rng, f"{per}", [f"{mv:.0f}", *extra[1:]], out, tp); nxt.append((b, g, tp))
                if b == 0 or time.time() - t0 > secs: break
            nxt.sort(key=lambda z: z[0]); best = nxt if not best or nxt[0][0] <= best[0][0] else best
            if nxt[0][0] == 0: break
            pool = nxt[:max(1, len(nxt) // 4)]; per *= 3; mv *= 3
        return best[0][0], best[0][1], len(seen), mv
