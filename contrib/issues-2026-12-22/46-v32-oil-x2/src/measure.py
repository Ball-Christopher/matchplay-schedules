"""Every measure the library scores, from the weeks alone (standard library only; shares no code with the search).
m(weeks, k, vacant=None, blocks=None) -> dict. Blocks default to the greedy clash-free cut."""
from itertools import combinations
from collections import Counter
def m(W, k, vac=None, B=None):
    v = len(W[0]); L = v//k; T = len(W); P = [p for p in range(1, v+1) if p != vac]; r = {}
    assert all(sorted(w) == list(range(1, v+1)) for w in W)
    at = [{p: i//k for i, p in enumerate(w)} for w in W]; ps = [{p: i % k for i, p in enumerate(w)} for w in W]
    G = [[frozenset(w[i:i+k])-{vac} for i in range(0, v, k)] for w in W]; E = [{frozenset(c) for g in w for c in combinations(g, 2)} for w in G]
    met = Counter(); sp = []
    for e in E: met.update(e); x = [met[frozenset(c)] for c in combinations(P, 2)]; sp.append(max(x)-min(x))
    def off(a, ts, N):
        t = 0; n = 0
        for p in P: q = Counter(a[i][p] for i in ts); e = sum(max(0, q[l]-(-(-len(ts)//N)))+max(0, len(ts)//N-q[l]) for l in range(N)); t += e; n += e > 0
        return t, n
    r["couples meet"] = sorted(set(x)); r["season lane visits off"] = off(at, range(T), L)[0]; r["season positions off"] = off(ps, range(T), k)[0]
    run, seen, gr = 0, set(), []
    for e in E:
        if e & seen: gr.append(run); run, seen = 0, set()
        seen |= e; run += 1
    gr.append(run); r["clash-free patterns (greedy)"] = len(gr); B = B or gr
    a = 0; ex = []; cl = 0; bo = 0
    for b in B: z = off(at, range(a, a+b), L); ex.append(z[0]); bo += z[1]; cl += sum(c-1 for c in Counter(e for s in E[a:a+b] for e in s).values()); a += b
    r["patterns"] = "+".join(map(str, B)); r["repeat meetings on a pattern"] = cl; r["lane visits off within patterns"] = sum(ex); r["  by pattern"] = "+".join(map(str, ex)); r["  bowlers off, summed over patterns"] = f"{bo} of {len(P)*len(B)}"
    r["same lane pair next week"] = sum(at[t][p] == at[t-1][p] for t in range(1, T) for p in P); r["couples in consecutive weeks"] = sum(len(E[t] & E[t-1]) for t in range(1, T))
    if T == 62:
        r["  same lane / couples across the join"] = f"{sum(at[31][p] == at[30][p] for p in P)} / {len(E[31] & E[30])}"
        r["  same lane / couples, round 2 alone"] = f"{sum(at[t][p] == at[t-1][p] for t in range(32, T) for p in P)} / {sum(len(E[t] & E[t-1]) for t in range(32, T))}"
        r["  lane visits off, round 2 alone"] = off(at, range(31, T), L)[0]
        h = {g for w in G[:31] for g in w}; r["groups of round 1 again"] = sum(g in h for w in G[31:] for g in w)
    c = Counter(g for w in G for g in w); r["foursomes repeated, all"] = sum(n-1 for g, n in c.items() if len(g) == 4)
    if vac: r["threesomes repeated"] = sum(n-1 for g, n in c.items() if len(g) == 3); r["threesomes inside a foursome"] = sum(n for g, n in c.items() if len(g) == 3 for h in c if len(h) == 4 and g < h)
    r["worst prefix spread"] = max(sp); r["sum of prefix spreads"] = sum(sp); r["weeks at spread 2"] = sp.count(2); gl = gp = 0
    for p in P:
        l = [0]*L; q = [0]*k
        for t in range(T): l[at[t][p]] += 1; q[ps[t][p]] += 1; gl = max(gl, max(l)-min(l)); gp = max(gp, max(q)-min(q))
    r["worst running lane gap"] = gl; r["worst running position gap"] = gp; r["lane pairs walked"] = sum(abs(at[t][p]-at[t-1][p]) for t in range(1, T) for p in P)
    r["mean walk"] = round(r["lane pairs walked"]/len(P)/(T-1), 3)
    if vac: r["empty slot's weeks on each lane pair"] = [sum(a[vac] == l for a in at) for l in range(L)]; r["empty slot, same lane next week"] = sum(at[t][vac] == at[t-1][vac] for t in range(1, T))
    return r
def table(cols, keys=None):
    ks = keys or list(dict.fromkeys(k for d in cols.values() for k in d)); print("| Measure | "+" | ".join(cols)+" |\n|---|"+"---|"*len(cols))
    for k in ks: print(f"| {k.strip()} | "+" | ".join(str(d.get(k, "-")) for d in cols.values())+" |")
