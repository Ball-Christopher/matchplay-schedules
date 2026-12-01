"""Classify the 96 shift-reduced base weeks:
 (a) upper bound on #classes: explicit isomorphisms x->u*x (u in Z7*), layer perm pi, inf perm tau (216 maps)
     -- each such map sends a valid base week to a valid base week of an isomorphic design;
 (b) lower bound: invariant (week-triple triangle counts) separates buckets."""
import itertools, json, time
import family as F
from iso_fast import invariant

t = time.time()
raw = F.enumerate_base()
def canon(W):
    return min(tuple(sorted(tuple(sorted(F.shift(p, s) for p in b)) for b in W)) for s in range(7))
C = sorted({canon(W) for W in raw})
print("raw", len(raw), "shift-reduced", len(C), f"({time.time()-t:.1f}s)")
Cset = set(C)
def mapper(u, pi, tau):
    def m(p):
        if p >= 21: return 21 + tau[p - 21]
        return F.P((u * (p % 7)) % 7, pi[p // 7])
    return m
maps = [mapper(u, pi, tau) for u in range(1, 7) for pi in itertools.permutations(range(3)) for tau in itertools.permutations(range(3))]
parent = {c: c for c in C}
def find(c):
    while parent[c] != c: c = parent[c]
    return c
for c in C:
    for m in maps:
        d = canon([[m(p) for p in b] for b in c])
        assert d in Cset, "map left the family"
        parent[find(d)] = find(c)
orbits = {}
for c in C: orbits.setdefault(find(c), []).append(c)
print("orbits under multiplier/layer/inf maps:", sorted(len(v) for v in orbits.values()))
invs = {}
for r, v in orbits.items():
    iv = {invariant(F.design(c)) for c in v}
    assert len(iv) == 1
    invs[r] = iv.pop()
print("distinct invariants across orbits:", len(set(invs.values())))
f = json.load(open("/Users/chris/Documents/projects/League/schedules/hybrid/files/v24_0-1-7.json"))
fi = invariant([[g for g in w if g] for w in f["weeks"]])
for k, (r, v) in enumerate(sorted(orbits.items(), key=lambda kv: len(kv[1]))):
    json.dump(F.design(r), open(f"class{k}_design.json", "w"))
    print(f"class {k}: size {len(v)}, rep {r}, published file has same invariant: {invs[r] == fi}")
print(f"total {time.time()-t:.1f}s")
