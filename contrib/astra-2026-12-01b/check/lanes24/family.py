"""Enumerate sevenfold designs: points Z_7 x {0,1,2} U {inf0,inf1,inf2},
trio week {(x,0),(x,1),(x,2)} + {inf0,inf1,inf2}; base fours week W0 whose
+1 mod 7 orbit covers every non-trio couple once. Reduce up to isomorphism."""
import itertools, json, sys, time
import networkx as nx
from networkx.algorithms.isomorphism import GraphMatcher

P = lambda x, i: 7 * i + x  # layer point
INF = [21, 22, 23]
NPTS = 24


def coords(p):
    return (None, p - 21) if p >= 21 else (p % 7, p // 7)


def orbit(a, b):
    (x, i), (y, j) = coords(a), coords(b)
    if x is None and y is None:
        return None  # inf-inf: trio pair
    if x is None:
        return ("inf", i, j)
    if y is None:
        return ("inf", j, i)
    if i == j:
        d = (y - x) % 7
        return ("in", i, min(d, 7 - d))
    if i > j:
        (x, i), (y, j) = (y, j), (x, i)
    d = (y - x) % 7
    return None if d == 0 else ("x", i, j, d)


def shift(p, t):
    return p if p >= 21 else P((p % 7 + t) % 7, p // 7)


def enumerate_base():
    sols = []

    def rec(used, cov, blocks):
        if len(blocks) == 6:
            sols.append(tuple(sorted(tuple(sorted(b)) for b in blocks)))
            return
        p = min(q for q in range(NPTS) if q not in used)
        rest = [q for q in range(NPTS) if q not in used and q > p]
        for trip in itertools.combinations(rest, 3):
            blk = (p,) + trip
            os_ = [orbit(a, b) for a, b in itertools.combinations(blk, 2)]
            if None in os_ or len(set(os_)) < 6 or any(o in cov for o in os_):
                continue
            rec(used | set(blk), cov | set(os_), blocks + [blk])

    rec(set(), frozenset(), [])
    return sols


def design(W0):
    trio = [[P(x, 0), P(x, 1), P(x, 2)] for x in range(7)] + [INF[:]]
    weeks = [[[shift(p, t) for p in b] for b in W0] for t in range(7)] + [trio]
    return [[[p + 1 for p in g] for g in w] for w in weeks]  # bowlers 1..24


def graph(weeks):
    G = nx.Graph()
    for b in range(1, 25):
        G.add_node(("b", b), c=0)
    for wi, w in enumerate(weeks):
        G.add_node(("w", wi), c=2)
        for gi, g in enumerate(w):
            G.add_node(("g", wi, gi), c=1)
            G.add_edge(("w", wi), ("g", wi, gi))
            for b in g:
                G.add_edge(("g", wi, gi), ("b", b))
    return G


def iso(G, H):
    return GraphMatcher(G, H, node_match=lambda a, b: a["c"] == b["c"]).is_isomorphic()


if __name__ == "__main__":
    sys.path.insert(0, ".")
    from lanes import validate, cpsat_max

    t = time.time()
    raw = enumerate_base()
    print(f"raw base weeks: {len(raw)}  ({time.time()-t:.1f}s)")
    canon = set()
    for W in raw:
        orb = [tuple(sorted(tuple(sorted(shift(p, s) for p in b)) for b in W)) for s in range(7)]
        assert len(set(orb)) == 7  # no base week is shift-invariant
        canon.add(min(orb))
    canon = sorted(canon)
    print("after removing common shifts:", len(canon))
    designs = [design(W) for W in canon]
    for d in designs:
        validate(d)
    print("all", len(designs), "designs valid")
    t = time.time()
    graphs = [graph(d) for d in designs]
    reps = []  # (index, graph)
    cls = []
    for i, G in enumerate(graphs):
        for k, (j, H) in enumerate(reps):
            if iso(G, H):
                cls[k].append(i)
                break
        else:
            reps.append((i, G))
            cls.append([i])
    print(f"isomorphism classes: {len(reps)} sizes {[len(c) for c in cls]} ({time.time()-t:.1f}s)")
    # where does the published file sit?
    f = json.load(open(sys.argv[1]))
    fw = [[g for g in w if g] for w in f["weeks"]]
    Gf = graph(fw)
    print("published file isomorphic to class:", [k for k, (j, H) in enumerate(reps) if iso(Gf, H)])
    json.dump({"base_weeks": canon, "classes": cls}, open("family.json", "w"))
    for k, (j, _) in enumerate(reps):
        print(f"class {k} rep base week {canon[j]}")
        json.dump(designs[j], open(f"class{k}_design.json", "w"))
        if "--nolanes" in sys.argv: continue
        print("  CP-SAT maximise:", cpsat_max(designs[j]))
        print("  CP-SAT >=13:", cpsat_max(designs[j], at_least=13))
