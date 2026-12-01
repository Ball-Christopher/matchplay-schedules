"""Fast isomorphism classification of the 96 designs: strong invariant
(week-triple triangle counts) to bucket, then VF2 inside buckets to confirm."""
import itertools, json, sys, time
from collections import Counter
import family as F
from networkx.algorithms.isomorphism import GraphMatcher

def invariant(weeks):
    wk = {}
    for wi, w in enumerate(weeks):
        for g in w:
            for a, b in itertools.combinations(g, 2):
                wk[frozenset((a, b))] = wi
    trio = [i for i, w in enumerate(weeks) if len(w[0]) == 3][0]
    T = Counter(); per = {b: Counter() for b in range(1, 25)}
    for a, b, c in itertools.combinations(range(1, 25), 3):
        s = (wk[frozenset((a, b))], wk[frozenset((a, c))], wk[frozenset((b, c))])
        if len(set(s)) == 3:
            T[frozenset(s)] += 1
            k = trio in s
            for x in (a, b, c): per[x][k] += 1
    # week-triple counts, labelled only by whether trio week is in the triple
    inv1 = tuple(sorted((trio in s, n) for s, n in T.items()))
    inv2 = tuple(sorted(tuple(sorted(c.items())) for c in per.values()))
    # per-week: sorted counts of triples containing that week
    inv3 = tuple(sorted((w == trio, tuple(sorted(n for s, n in T.items() if w in s))) for w in range(8)))
    return (inv1, inv2, inv3)

if __name__ == "__main__":
    canon = [tuple(tuple(b) for b in W) for W in json.load(open("family.json"))["base_weeks"]] if len(sys.argv) < 2 else None
    t = time.time()
    raw = F.enumerate_base() if canon is None else None
    if canon is None:
        canon = sorted({min(tuple(sorted(tuple(sorted(F.shift(p, s) for p in b)) for b in W)) for s in range(7)) for W in raw})
    designs = [F.design(W) for W in canon]
    buckets = {}
    for i, d in enumerate(designs):
        buckets.setdefault(invariant(d), []).append(i)
    print(f"{len(designs)} designs, invariant buckets sizes {sorted(len(v) for v in buckets.values())} ({time.time()-t:.1f}s)")
    classes = []
    for v in buckets.values():
        reps = []
        for i in v:
            G = F.graph(designs[i])
            for r in reps:
                if GraphMatcher(G, r[1], node_match=lambda a, b: a["c"] == b["c"]).is_isomorphic():
                    r[2].append(i); break
            else:
                reps.append([i, G, [i]])
        classes += [r[2] for r in reps]
    print(f"isomorphism classes: {len(classes)} sizes {[len(c) for c in classes]} ({time.time()-t:.1f}s)")
    f = json.load(open("/Users/chris/Documents/projects/League/schedules/hybrid/files/v24_0-1-7.json"))
    fw = [[g for g in w if g] for w in f["weeks"]]
    fi = invariant(fw)
    for k, c in enumerate(classes):
        same = invariant(designs[c[0]]) == fi and GraphMatcher(F.graph(fw), F.graph(designs[c[0]]), node_match=lambda a, b: a["c"] == b["c"]).is_isomorphic()
        print(f"class {k}: rep base week {canon[c[0]]}; published file isomorphic: {same}")
        json.dump(designs[c[0]], open(f"class{k}_design.json", "w"))
    json.dump({"base_weeks": canon, "classes": classes}, open("family_classes.json", "w"))
