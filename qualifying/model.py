"""Qualifying lane-movement model and evaluator.

A *draw* is a list of blocks; each block is a list of M pairs; each pair is a
list of K bowler ids (0..M*K-1) in bowling order (position 1 first).

Bowling order position q (1-based) starts on the left lane if q is odd and on
the right lane if q is even.  American format: every bowler changes lane every
frame.  In frame f (0-based) the bowler in position q is on the left lane iff
(q - 1 + f) is even, and the bowlers on a lane bowl in bowling order.  So the
left lane sees odd positions (ascending) in frame 1, even positions in frame 2,
odd again in frame 3 ...; the right lane sees the same cycle half a turn out of
phase.  Both lanes therefore run through the single cyclic order

    LANE_CYCLE(K) = 1, 3, 5, ..., 2, 4, 6, ...     (odds then evens)

and a bowler always bowls immediately after the bowler before them in that
cycle ("follows" them), on both lanes, all block.

    K=2: 1 2        -> 2 follows 1 and 1 follows 2
    K=3: 1 3 2      -> 3 follows 1, 2 follows 3, 1 follows 2
    K=4: 1 3 2 4    -> 3 f 1, 2 f 3, 4 f 2, 1 f 4
    K=5: 1 3 5 2 4  -> 3 f 1, 5 f 3, 2 f 5, 4 f 2, 1 f 4
"""
from __future__ import annotations

from itertools import combinations

# pair_spread comes first: lane-pair balance is a hard constraint (every
# bowler on every pair floor/ceil(B/M) blocks), ahead of all mixing fields.
SCORE_FIELDS = ("pair_spread", "max_meet", "max_follow", "repeats", "follow_repeats",
                "max_ufollow", "ufollow_repeats", "neg_min_meet",
                "side_spread", "pos_spread")
MIXING_FIELDS = SCORE_FIELDS[1:8]

# Walking, scored after the ten fields above and kept apart from them. Lane pairs
# stand in a line, so a move from pair p to pair q is |p - q| pairs (no wrap-around).
WALK_FIELDS = ("worst_walk", "longest_move", "total_walk")

# Taking over a pair (14 Dec 2026), scored after the ten fields and before walking.
# a "takes over from" b once for every earlier block in which b bowled on a pair
# that a bowls on later (any number of blocks earlier; bowling on it together
# is a meeting, not a takeover).  Each couple should split these evenly.
SUCC_FIELDS = ("succ_max", "succ_sum")

# Sharing a pair (15 Dec 2026), scored after takeovers and before walking.  A couple
# share a pair once for every (earlier block, later block) in which one bowls on the
# pair the other bowls on later: a-over-b plus b-over-a.  Two takeovers each way are
# worse than one each way, so the largest count and the excess over the even spread
# are kept down.
SHARE_FIELDS = ("share_max", "share_over")

# Links (20 Dec 2026): each squad should be comparable on its own, with no
# separate subgroups. groups..link_spread are scored after the ten fields and
# before takeovers and sharing; lambda2 after takeovers and sharing and before
# walking (walking is the lowest priority).
LINK_FIELDS = ("groups", "unlinked", "neg_min_link", "link_spread")


def lane_cycle(K):
    return list(range(1, K + 1, 2)) + list(range(2, K + 1, 2))


def predecessor(K):
    """pred[q] = position (1-based) that position q follows on the lane."""
    c = lane_cycle(K)
    return {c[i]: c[i - 1] for i in range(K)}


def evaluate(draw):
    """Score a draw.  Returns a dict of metrics; 'score' is the lexicographic
    tuple (smaller is better) in SCORE_FIELDS order."""
    B = len(draw)
    M = len(draw[0])
    K = len(draw[0][0])
    n = M * K
    pred = predecessor(K)
    meet = [[0] * n for _ in range(n)]
    follow = [[0] * n for _ in range(n)]  # follow[a][b]: a bowls right after b
    visits = [[0] * M for _ in range(n)]
    posc = [[0] * K for _ in range(n)]
    left = [0] * n
    for blk in draw:
        assert len(blk) == M
        seen = sorted(x for pr in blk for x in pr)
        assert seen == list(range(n)), "each bowler exactly once per block"
        for p, pr in enumerate(blk):
            assert len(pr) == K
            for a, b in combinations(pr, 2):
                meet[a][b] += 1
                meet[b][a] += 1
            for i, a in enumerate(pr):
                q = i + 1
                visits[a][p] += 1
                posc[a][i] += 1
                if q % 2 == 1:
                    left[a] += 1
                b = pr[pred[q] - 1]
                if b != a:
                    follow[a][b] += 1
    pairs = [meet[a][b] for a in range(n) for b in range(a + 1, n)]
    fol = [follow[a][b] for a in range(n) for b in range(n) if a != b]
    ufol = [follow[a][b] + follow[b][a] for a in range(n) for b in range(a + 1, n)]
    r = dict(M=M, K=K, B=B)
    r["max_meet"] = max(pairs)
    r["min_meet"] = min(pairs)
    r["repeats"] = sum(max(0, m - 1) for m in pairs)
    r["never_met"] = sum(1 for m in pairs if m == 0)
    r["max_follow"] = max(fol)
    r["follow_repeats"] = sum(max(0, f - 1) for f in fol)
    r["max_ufollow"] = max(ufol)
    r["ufollow_repeats"] = sum(max(0, f - 1) for f in ufol)
    # distinct bowlers each bowler follows / is followed by (min over bowlers)
    r["min_distinct_followed"] = min(sum(1 for b in range(n) if follow[a][b]) for a in range(n))
    r["min_distinct_followers"] = min(sum(1 for b in range(n) if follow[b][a]) for a in range(n))
    r["pair_spread"] = max(max(v) - min(v) for v in visits)
    r["side_spread"] = max(left) - min(left)
    r["pos_spread"] = max(max(c) - min(c) for c in posc)
    r["score"] = tuple(-r["min_meet"] if f == "neg_min_meet" else r[f]
                       for f in SCORE_FIELDS)
    r["walk"] = walk(draw)
    r["succession"] = succession(draw)
    r["sharing"] = sharing(draw)
    return r


def walk(draw):
    """Walking between blocks, pairs numbered along the line (never wrapping).

    worst_walk:    most pairs any one bowler walks in the whole draw
    longest_move:  longest single move between consecutive blocks
    total_walk:    pairs walked by all bowlers together
    stays:         bowler-blocks on the same pair as the block before
    quick_returns: bowler-blocks back on the pair of two blocks before
    """
    pair = [{x: p for p, pr in enumerate(blk) for x in pr} for blk in draw]
    steps = {x: [abs(pair[b][x] - pair[b - 1][x]) for b in range(1, len(draw))] for x in pair[0]}
    return dict(worst_walk=max((sum(s) for s in steps.values()), default=0),
                longest_move=max((max(s, default=0) for s in steps.values()), default=0),
                total_walk=sum(sum(s) for s in steps.values()),
                stays=sum(s.count(0) for s in steps.values()),
                quick_returns=sum(pair[b][x] == pair[b - 2][x] for b in range(2, len(draw)) for x in pair[0]))


def succession(draw):
    """Takeover balance.  T[a][b] = (earlier block, later block, pair) with b on the
    pair in the earlier block and a in the later one.

    succ_max:  largest |T[a][b] - T[b][a]| over couples
    succ_sum:  that difference added over all couples
    succ_odd:  couples whose T[a][b] + T[b][a] is odd: they cannot split evenly,
               so succ_sum >= succ_odd and succ_max >= 1 if succ_odd > 0
               (for this layout; T[a][b] + T[b][a] depends on which pairs a and b share)
    """
    B, M = len(draw), len(draw[0])
    n = sum(len(pr) for pr in draw[0])
    T = [[0] * n for _ in range(n)]
    for p in range(M):
        for t in range(B):
            for u in range(t + 1, B):
                for b in draw[t][p]:
                    for a in draw[u][p]:
                        if a != b:
                            T[a][b] += 1
    d = [abs(T[a][b] - T[b][a]) for a in range(n) for b in range(a + 1, n)]
    odd = sum((T[a][b] + T[b][a]) % 2 for a in range(n) for b in range(a + 1, n))
    return dict(succ_max=max(d, default=0), succ_sum=sum(d), succ_odd=odd)


def sharing(draw):
    """Sharing a pair.  U[a][b] = T[a][b] + T[b][a] (see succession): the times a and
    b bowl on the same pair in different blocks, each earlier visit counted.

    share_target: the even spread, ceil(total / couples); with every bowler's visits
                  balanced the total is fixed by M, K and B, so nobody can do better
                  than share_max = share_target
    share_max:    largest U over couples
    share_over:   sum over couples of max(0, U - share_target)
    U = (visits a and b make to the same pairs) - (times they meet), so where every
    bowler visits every pair equally often the meeting fields already fix it.
    """
    B, M = len(draw), len(draw[0])
    n = sum(len(pr) for pr in draw[0])
    U = [[0] * n for _ in range(n)]
    for p in range(M):
        for t in range(B):
            for u in range(t + 1, B):
                for b in draw[t][p]:
                    for a in draw[u][p]:
                        if a != b:
                            U[a][b] += 1
                            U[b][a] += 1
    c = [U[a][b] for a in range(n) for b in range(a + 1, n)]
    target = -(-sum(c) // len(c)) if c else 0
    return dict(share_max=max(c, default=0), share_over=sum(max(0, x - target) for x in c),
                share_target=target)


def links(draw):
    """Links between bowlers and between pairs (20 Dec 2026).

    groups:       separate groups in the meeting graph (bowlers who share a pair in
                  some block are joined); 1 means no separate subgroups
    unlinked:     couples of pairs that no bowler bowls on both (their lane
                  conditions are never compared directly)
    min_link, max_link: fewest and most bowlers who bowl on both of two pairs;
                  link_spread = max_link - min_link
    far:          couples who neither met nor met a common bowler (not scored)
    lambda2:      algebraic connectivity of the meeting graph (second-smallest
                  Laplacian eigenvalue): 0 when split, larger means the squad is
                  harder to cut into subgroups
    """
    import numpy as np
    M = len(draw[0])
    n = sum(len(pr) for pr in draw[0])
    adj = np.zeros((n, n), int)
    visits = [set() for _ in range(n)]
    for blk in draw:
        for p, pr in enumerate(blk):
            for x in pr:
                visits[x].add(p)
            for a, b in combinations(pr, 2):
                adj[a, b] = adj[b, a] = 1
    reach = adj + np.eye(n, dtype=int)
    for _ in range(max(1, n.bit_length())):
        reach = ((reach @ reach) > 0).astype(int)
    groups = len({tuple(r) for r in reach})
    two = ((adj + np.eye(n, dtype=int)) @ (adj + np.eye(n, dtype=int))) > 0
    far = int((~two).sum() // 2)
    lam = float(np.sort(np.linalg.eigvalsh(np.diag(adj.sum(1)) - adj))[1]) if n > 1 else 0.0
    co = {e: 0 for e in combinations(range(M), 2)}
    for V in visits:
        for e in combinations(sorted(V), 2):
            co[e] += 1
    vals = list(co.values()) or [0]
    return dict(groups=groups, unlinked=sum(v == 0 for v in vals), min_link=min(vals),
                max_link=max(vals), link_spread=max(vals) - min(vals), far=far,
                lambda2=round(lam, 3))


def links_key(c):
    """How draws with equal ten fields compare on links (smaller is better):
    fewest separate groups, then fewest unlinked couples of pairs, then the most
    bowlers linking the worst-linked two pairs, then the most even links. The
    algebraic connectivity is compared later, after takeovers and sharing
    (see full_key), so a tiny gain in it never costs takeover balance."""
    return (c["groups"], c["unlinked"], -c["min_link"], c["link_spread"])


def full_key(r):
    """The whole order after the ten fields (20 Dec 2026): links, takeovers and
    sharing, algebraic connectivity, then walking. r is an evaluate() result
    with r["links"] = links(draw)."""
    return (links_key(r["links"]), turn_key(r), -r["links"]["lambda2"], walk_key(r["walk"]))


def share_key(s):
    return (s["share_max"], s["share_over"])


def turn_key(r):
    """Takeovers and sharing together (15 Dec 2026): the worst couple on each first,
    then the totals.  r is an evaluate() result (or has 'succession' and 'sharing')."""
    s, h = r["succession"], r["sharing"]
    return (s["succ_max"], h["share_max"], s["succ_sum"], h["share_over"])


def succ_key(s):
    return (s["succ_max"], s["succ_sum"])


def walk_key(w):
    """How draws with equal scores compare on walking (smaller is better).

    worst_walk comes first, but one pair off it may not cost more than one pair
    on longest_move: draws compare on worst_walk + longest_move, then worst_walk,
    then total_walk."""
    return (w["worst_walk"] + w["longest_move"], w["worst_walk"], w["total_walk"])


def rule_draw(M, K, B, d, pi):
    """Explicit draw of a movement rule.  Types are positions 0..K-1.
    After each block the bowler in (pair p, position t) moves to
    (pair p + d[t] mod M, position pi[t]).  Bowler id = p*K + t at block 1."""
    slot = {p * K + t: (p, t) for p in range(M) for t in range(K)}
    draw = []
    for _ in range(B):
        blk = [[None] * K for _ in range(M)]
        for a, (p, t) in slot.items():
            blk[p][t] = a
        draw.append(blk)
        slot = {a: ((p + d[t]) % M, pi[t]) for a, (p, t) in slot.items()}
    return draw


def rule_exclusion(M, K, d, pi):
    """Couples (unordered) that can never share a pair under the rule however
    many blocks are run, and ordered couples that can never follow.  The rule
    is periodic with period dividing M * order(pi), so that horizon suffices."""
    order, x = 1, list(pi)
    while x != list(range(K)):
        x = [pi[v] for v in x]
        order += 1
    horizon = M * order
    n = M * K
    draw = rule_draw(M, K, horizon, d, pi)
    pred = predecessor(K)
    met, fol = set(), set()
    for blk in draw:
        for pr in blk:
            for a, b in combinations(sorted(pr), 2):
                met.add((a, b))
            for i, a in enumerate(pr):
                b = pr[pred[i + 1] - 1]
                if a != b:
                    fol.add((a, b))
    return dict(never_meet=n * (n - 1) // 2 - len(met),
                never_follow=n * (n - 1) - len(fol), period=horizon)


def lower_bounds(M, K, B, sgp_max):
    """Simple lower bounds on (max_meet, repeats, neg_min_meet) for any draw.
    sgp_max: best known / proven max rounds with no repeat (social golfer)."""
    n = M * K
    per = (K - 1) * B                    # meetings per bowler (with multiplicity)
    mm = max(1, -(-per // (n - 1)))
    if B > sgp_max and mm == 1:
        mm = 2
    rep = (n * max(0, per - (n - 1)) + 1) // 2
    minm = per // (n - 1)
    return mm, rep, -minm


def overlap_repeats(M, K, B, max_meet):
    """Fewest repeated meetings of any draw with balanced pair visits in which no
    couple meets more than max_meet times (21 Dec 2026).

    Take two blocks and one pair p. Of the K bowlers on p in the earlier block, d
    are on p again and the other K - d spread over the M - 1 other pairs, so at
    least C(d,2) + (cheapest split of K - d) couples meet in both blocks. Balanced
    visits fix the total of d: a bowler with v visits to a pair adds C(v,2). The
    cheapest way to share that total out bounds the sum over couples of C(meetings,2),
    and repeats that large need at least the returned number (None if impossible)."""
    c2 = lambda x: x * (x - 1) // 2
    q, r = divmod(B, M)
    stay = M * K * (r * c2(q + 1) + (M - r) * c2(q))
    cost = []
    for d in range(K + 1):
        a, b = divmod(K - d, M - 1)
        cost.append(c2(d) + b * c2(a + 1) + (M - 1 - b) * c2(a))
    best = [0] + [10**9] * stay
    for _ in range(M * c2(B)):
        best = [min(best[x - d] + cost[d] for d in range(min(K, x) + 1)) for x in range(stay + 1)]
    need, pairs, tot = best[stay], c2(M * K), B * M * c2(K)
    for z in range(pairs + 1):          # z couples never meet
        extra = tot - (pairs - z)       # repeated meetings
        if extra < 0 or extra > (pairs - z) * (max_meet - 1):
            continue
        a, b = divmod(extra, max_meet - 1) if max_meet > 1 else (0, 0)
        if a * c2(max_meet) + c2(b + 1) >= need:
            return extra
    return None


def describe_rule(M, K, d, pi):
    """Plain-words description: one line per starting position."""
    def side(t):
        return "left" if t % 2 == 0 else "right"

    def ordinal(t):
        return {1: "1st", 2: "2nd", 3: "3rd"}.get(t, f"{t}th")

    out = []
    for t in range(K):
        dd = d[t] % M
        if dd > M // 2 or (dd * 2 == M and False):
            dd -= M
        if dd == 0:
            mv = "stay on the pair"
        elif dd > 0:
            mv = f"move {dd} pair{'s' if dd > 1 else ''} right"
        else:
            mv = f"move {-dd} pair{'s' if dd < -1 else ''} left"
        if pi[t] == t:
            nxt = "keep position"
        else:
            nxt = f"bowl {ordinal(pi[t] + 1)} ({side(pi[t])} lane)"
        out.append(f"{ordinal(t + 1)} ({side(t)} lane): {mv}, {nxt}")
    return "; ".join(out)
