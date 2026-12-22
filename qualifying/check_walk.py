"""Independent check of the library against the archived one (does not import model.py).

    python3 check_walk.py

For every scheme, from the explicit draws alone:
  * every block seats each bowler once, M pairs of K;
  * the ten score fields, recomputed here, equal the stored ones and none is
    worse than in archive/schemes-2026-12-14.json;
  * lane-pair balance: every bowler on every pair floor(B/M) or ceil(B/M) times;
  * walking along the line (|p - q|, no wrap) equals the stored fields, and no
    bowler stays on a pair, or comes straight back to it, more often in total
    than in the archived draw;
  * takeovers (a bowls on a pair b bowled on in an earlier block), counted
    here, give a (largest gap, total gap) no worse than the archived draw's;
    walking is no worse than the archived draw's under (worst + longest,
    worst, total) unless that takeover key is better;
  * a listed rule's own draw follows the rule and scores the same;
  * the documented nested draws: 32 bowlers (10, 11, 12 blocks share blocks;
    blocks 1-5 and 6-10 each visit five pairs; nobody back on a pair within two
    blocks; one start on each side in blocks 1-2, 3-4, ...), 50 bowlers (seven
    blocks are the first seven of eight).
"""
import json
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent


def cycle(K):
    c = list(range(0, K, 2)) + list(range(1, K, 2))    # 0-based positions in lane order
    return {c[i]: c[i - 1] for i in range(K)}           # position -> position it bowls after


def score(draw):
    M, K = len(draw[0]), len(draw[0][0])
    n = M * K
    before = cycle(K)
    meet, fol = {}, {}
    visits = [[0] * M for _ in range(n)]
    pos = [[0] * K for _ in range(n)]
    left = [0] * n
    for blk in draw:
        assert len(blk) == M and sorted(x for g in blk for x in g) == list(range(1, n + 1))
        for p, g in enumerate(blk):
            assert len(g) == K
            for a, b in combinations(sorted(g), 2):
                meet[a, b] = meet.get((a, b), 0) + 1
            for t, a in enumerate(g):
                visits[a - 1][p] += 1
                pos[a - 1][t] += 1
                left[a - 1] += t % 2 == 0
                b = g[before[t]]
                if b != a:
                    fol[a, b] = fol.get((a, b), 0) + 1
    m = [meet.get(c, 0) for c in combinations(range(1, n + 1), 2)]
    f = [fol.get((a, b), 0) for a in range(1, n + 1) for b in range(1, n + 1) if a != b]
    u = [fol.get((a, b), 0) + fol.get((b, a), 0) for a, b in combinations(range(1, n + 1), 2)]
    over = lambda v: sum(max(0, x - 1) for x in v)
    return dict(pair_spread=max(max(v) - min(v) for v in visits), max_meet=max(m), max_follow=max(f),
                repeats=over(m), follow_repeats=over(f), max_ufollow=max(u), ufollow_repeats=over(u),
                neg_min_meet=-min(m), side_spread=max(left) - min(left),
                pos_spread=max(max(v) - min(v) for v in pos)), visits


def pairs(draw):
    return [{x: p for p, g in enumerate(blk) for x in g} for blk in draw]


def walking(draw):
    P = pairs(draw)
    moves = {x: [abs(P[b][x] - P[b - 1][x]) for b in range(1, len(P))] for x in P[0]}
    return dict(worst_walk=max(sum(v) for v in moves.values()),
                longest_move=max(max(v, default=0) for v in moves.values()),
                total_walk=sum(sum(v) for v in moves.values()),
                stays=sum(v.count(0) for v in moves.values()),
                quick_returns=sum(P[b][x] == P[b - 2][x] for b in range(2, len(P)) for x in P[0]))


def key(w):
    return w["worst_walk"] + w["longest_move"], w["worst_walk"], w["total_walk"]


def rule(M, K, B, d, pi):
    seat = {p * K + t + 1: (p, t) for p in range(M) for t in range(K)}
    out = []
    for _ in range(B):
        blk = [[0] * K for _ in range(M)]
        for a, (p, t) in seat.items():
            blk[p][t] = a
        out.append(blk)
        seat = {a: ((p + d[t]) % M, pi[t]) for a, (p, t) in seat.items()}
    return out


def words(draw):
    """Each bowler's pairs, block by block. Two draws with the same words have the
    same groups on the same pairs (bowlers with equal words would always meet)."""
    P = pairs(draw)
    return sorted(tuple(r[x] for r in P) for x in P[0])


def takeovers(draw):
    """(largest, total) gap between a-takes-over-from-b and b-from-a counts."""
    seen, T = {}, {}
    for blk in draw:
        for p, g in enumerate(blk):
            for a in g:
                for b in seen.get(p, []):
                    if a != b:
                        T[a, b] = T.get((a, b), 0) + 1
        for p, g in enumerate(blk):
            seen.setdefault(p, []).extend(g)
    gaps = [abs(T.get((a, b), 0) - T.get((b, a), 0)) for (a, b) in set(T) | {(b, a) for a, b in T} if a < b]
    return max(gaps, default=0), sum(gaps)


def shares(draw):
    """(largest, excess over the even spread, even spread) of a-over-b plus b-over-a,
    counted afresh: for each pair, every earlier visit times every later one by
    someone else."""
    occ = {}
    for t, blk in enumerate(draw):
        for p, g in enumerate(blk):
            occ.setdefault(p, []).extend((t, x) for x in g)
    people = sorted(x for g in draw[0] for x in g)
    U = {(a, b): 0 for i, a in enumerate(people) for b in people[i + 1:]}
    for vs in occ.values():
        for t, a in vs:
            for u, b in vs:
                if t < u and a != b:
                    U[min(a, b), max(a, b)] += 1
    even = -(-sum(U.values()) // len(U)) if U else 0
    return max(U.values(), default=0), sum(max(0, v - even) for v in U.values()), even


def links(draw):
    """Links (20 Dec 2026), written apart from model.links: separate groups of
    bowlers who never meet, couples of pairs no bowler bowls on both, the fewest
    bowlers on any two pairs (negated), most minus fewest, and the algebraic
    connectivity of the meeting graph (negated, rounded)."""
    import numpy as np
    from itertools import combinations as C
    M = len(draw[0]); people = sorted({x for g in draw[0] for x in g}); ix = {x: i for i, x in enumerate(people)}
    n = len(people); root = list(range(n))
    def find(a):
        while root[a] != a:
            a = root[a]
        return a
    A = np.zeros((n, n)); seen = [set() for _ in range(n)]
    for blk in draw:
        for p, g in enumerate(blk):
            for x in g:
                seen[ix[x]].add(p)
            for a, b in C(g, 2):
                root[find(ix[a])] = find(ix[b]); A[ix[a], ix[b]] = A[ix[b], ix[a]] = 1
    groups = len({find(i) for i in range(n)})
    cnt = {e: sum(1 for v in seen if e[0] in v and e[1] in v) for e in C(range(M), 2)} or {(0, 1): 0}
    lam = sorted(np.linalg.eigvalsh(np.diag(A.sum(1)) - A))[1]
    return (groups, sum(c == 0 for c in cnt.values()), -min(cnt.values()),
            max(cnt.values()) - min(cnt.values()), -round(float(lam), 3))


def main():
    new = {s["id"]: s for s in json.loads((HERE / "schemes.json").read_text())["schemes"]}
    old = {s["id"]: s for s in json.loads((HERE / "archive/schemes-2026-12-14.json").read_text())["schemes"]}
    assert new.keys() == old.keys()
    better = relaid = shared = linked = 0
    NESTED = {"M8_K4_B10", "M8_K4_B11", "M8_K4_B12", "M10_K4_B10", "M10_K5_B7", "M10_K5_B8"}
    for id, s in new.items():
        M, K, B = s["M"], s["K"], s["B"]
        sc, visits = score(s["draw"])
        assert sc == s["score"], id
        assert all(sc[f] <= old[id]["score"][f] for f in sc), id
        assert all(min(v) >= B // M and max(v) <= -(-B // M) for v in visits), id
        w, wo = walking(s["draw"]), walking(old[id]["draw"])
        assert w == s["walk"], id
        t, to = takeovers(s["draw"]), takeovers(old[id]["draw"])
        h, ho = shares(s["draw"]), shares(old[id]["draw"])
        assert h[0] >= h[2], id
        if "sharing" in s:
            assert (h[0], h[1]) == (s["sharing"]["share_max"], s["sharing"]["share_over"]), id
        # takeovers and sharing: worst couple on each, then totals (model.turn_key)
        tk, tko = (t[0], h[0], t[1], h[1]), (to[0], ho[0], to[1], ho[1])
        # links rank above takeovers and sharing (20 Dec 2026); the algebraic
        # connectivity (last links field) ranks after them, before walking
        lk_all, lko_all = links(s["draw"]), links(old[id]["draw"])
        lk, lko = lk_all[:4], lko_all[:4]
        assert lk <= lko or id in NESTED, id
        if "links" in s:
            L = s["links"]
            assert lk_all == (L["groups"], L["unlinked"], -L["min_link"], L["link_spread"], -L["lambda2"]), id
        assert lk < lko or tk <= tko, id
        assert lk < lko or tk < tko or lk_all[4] <= lko_all[4], id
        assert lk < lko or tk < tko or lk_all[4] < lko_all[4] or key(w) <= key(wo), id
        linked += lk < lko
        relaid += t < to
        shared += h < ho
        # only between draws with equal scores: the ten fields rank first (22 Dec 2026, 6x4 at 7)
        raised = any(sc[f] < old[id]["score"][f] for f in sc)
        assert raised or w["stays"] <= wo["stays"] and w["quick_returns"] <= wo["quick_returns"], id
        better += key(w) < key(wo)
        r = s["rule"]
        if r:
            own = r.get("draw", s["draw"])
            assert own == rule(M, K, B, r["d"], r["pi"]), id
            assert score(own)[0] == sc, id
            if "draw" in r:
                assert walking(own) == r["walk"] and key(w) <= key(walking(own)), id

    d = {b: new[f"M8_K4_B{b}"]["draw"] for b in (10, 11, 12)}
    assert d[12][:11] == d[11] and d[12][:10] == d[10]
    P = pairs(d[12])
    for half in (P[:5], P[5:10]):
        assert all(len({h[x] for h in half}) == 5 for x in half[0])
    assert all(P[b][x] not in (P[b - 1][x], P[b - 2][x]) for b in range(2, 12) for x in P[0])
    for b in range(0, 10, 2):
        lefts = [{x for g in d[12][i] for x in g[::2]} for i in (b, b + 1)]
        assert lefts[0].isdisjoint(lefts[1]) and len(lefts[0] | lefts[1]) == 32
    for half in (d[10][:5], d[10][5:]):
        sc, _ = score(half)
        assert sc["max_meet"] == 1 and sc["pos_spread"] <= 1 and sc["side_spread"] <= 1
    assert new["M10_K5_B8"]["draw"][:7] == new["M10_K5_B7"]["draw"]
    print(f"{len(new)} schemes: scores, balance and walking verified; {better} walk less than the archived draws,"
          f" {relaid} have better takeover balance, {shared} share pairs more evenly, {linked} have better links;"
          " nested 32- and 50-bowler draws verified")


if __name__ == "__main__":
    main()
