"""Re-lay a published qualifying draw for links (20 December 2026).

Late-acceptance hill climbing from the published draw. A move swaps two seats
in one block (blocks 2 on; block 1 only labels the bowlers), across pairs or
within a pair. Draws compare lexicographically on the ten fields (never worse
than published), then model.full_key (links, takeovers and sharing, lambda2,
walking). Stays and quick returns may not rise (as in build_schemes). The
20 December run used the earlier order, with lambda2 inside the links key. Writes ../../qualifying/results/links/<id>.json
(1-based) only if it beats the published draw on that order.
Run: python3 relink.py ID SECONDS SEED [compound]
"compound" also swaps whole groups between pairs, and reshuffles the order on both
pairs (for draws with tight sides and positions).
"""
import json, os, random, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
Q = os.path.join(HERE, "../../qualifying")
sys.path.insert(0, Q)
import model

sid, T, seed = sys.argv[1], float(sys.argv[2]), int(sys.argv[3])
COMPOUND = len(sys.argv) > 4 and sys.argv[4] == "compound"
random.seed(seed)
S = {s["id"]: s for s in json.load(open(os.path.join(Q, "schemes.json")))["schemes"]}
pub = [[[x - 1 for x in pr] for pr in blk] for blk in S[sid]["draw"]]
B, M, K = len(pub), len(pub[0]), len(pub[0][0])

def full(d):
    r = model.evaluate(d)
    r["links"] = model.links(d)
    return r

def key(r, ref):
    w = r["walk"]
    bad = int(w["stays"] > ref["stays"] or w["quick_returns"] > ref["quick_returns"])
    return (tuple(r["score"]), bad, model.full_key(r))

r0 = full(pub); ref = r0["walk"]; k0 = key(r0, ref)
cur, kc = pub, k0
best, kb = pub, k0
L = 200; hist = [k0] * L; i = 0; end = time.time() + T; tried = 0
while time.time() < end:
    t = random.randrange(1, B)
    p1, p2 = random.randrange(M), random.randrange(M)
    q1, q2 = random.randrange(K), random.randrange(K)
    if (p1, q1) == (p2, q2):
        continue
    d = [blk if b != t else [pr[:] for pr in blk] for b, blk in enumerate(cur)]
    if COMPOUND and p1 != p2 and random.random() < 0.3:
        # move two whole groups between pairs: meetings, follows, sides and
        # positions stay; only which pairs bowlers visit changes
        d[t][p1], d[t][p2] = d[t][p2], d[t][p1]
    else:
        d[t][p1][q1], d[t][p2][q2] = d[t][p2][q2], d[t][p1][q1]
    if COMPOUND and p1 != p2 and random.random() < 0.5:
        # also reshuffle the bowling order on both pairs, so side, position and
        # follow balance can be kept when bowlers change pair
        random.shuffle(d[t][p1]); random.shuffle(d[t][p2])
    tried += 1
    r = full(d)
    if tuple(r["score"]) > k0[0]:
        continue
    k = key(r, ref)
    if k <= kc or k <= hist[i % L]:
        cur, kc = d, k
        if k < kb:
            best, kb = d, k
    hist[i % L] = kc; i += 1
rb = full(best)
print(sid, "moves", tried, "| links", r0["links"], "->", rb["links"])
print("  turn", model.turn_key(r0), "->", model.turn_key(rb), "| walk", model.walk_key(r0["walk"]), "->", model.walk_key(rb["walk"]))
if kb < k0:
    os.makedirs(os.path.join(Q, "results", "links"), exist_ok=True)
    json.dump({"id": sid, "draw": [[[x + 1 for x in pr] for pr in blk] for blk in best],
               "source": "contrib/qualifying-subgroups-2026-12-20/relink.py"},
              open(os.path.join(Q, "results", "links", f"{sid}.json"), "w"))
    print("  written")
else:
    print("  no improvement")
