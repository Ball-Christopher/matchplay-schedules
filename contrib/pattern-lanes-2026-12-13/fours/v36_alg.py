import itertools, sys
def add(a, b): return (a % 3 + b % 3) % 3 + 3 * ((a // 3 + b // 3) % 3)
def neg(a): return (-a % 3) % 3 + 3 * ((-(a // 3)) % 3)
def mul(a, b):
    a0, a1, b0, b1 = a % 3, a // 3, b % 3, b // 3
    return (a0 * b0 - a1 * b1) % 3 + 3 * ((a0 * b1 + a1 * b0) % 3)
Q = sorted({mul(a, a) for a in range(1, 9)}); Nn = [a for a in range(1, 9) if a not in Q]
for G in ("z4", "v4"):
    ksub = (lambda a, b: (a - b) % 4) if G == "z4" else (lambda a, b: a ^ b)
    cands = {}
    for pq in itertools.permutations(range(4)):
        for pn in itertools.permutations(range(4)):
            phi = dict(zip(Q, pq)); phi.update(dict(zip(Nn, pn)))
            miss = []; ok = True
            for d in range(1, 9):
                vals = [ksub(phi[add(s, d)], phi[s]) for S in (Q, Nn) for s in S if add(s, d) in S]
                if len(vals) != 3 or len(set(vals)) != 3: ok = False; break
                miss.append([x for x in range(4) if x not in vals][0])
            if ok: cands.setdefault(tuple(miss), []).append(phi)
    print(G, "valid phi:", sum(len(v) for v in cands.values()), "miss vectors:", len(cands))
    ms = sorted(cands); found = 0
    for a in ms:
        for b in ms:
            if b <= a or any(x == y for x, y in zip(a, b)): continue
            for c in ms:
                if c <= b or any(x == y or x == z for x, y, z in zip(c, a, b)): continue
                d = tuple(6 - x - y - z if G == "z4" else x ^ y ^ z for x, y, z in zip(a, b, c))
                d = tuple([w for w in range(4) if w not in (x, y, z)][0] for x, y, z in zip(a, b, c))
                if d in cands and d > c:
                    found += 1
                    if found <= 2: print(" solution", [cands[t][0] for t in (a, b, c, d)])
    print(G, "quadruples:", found)
