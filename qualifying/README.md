# Qualifying lane movements

Who bowls with whom, who follows whom, and on which pair, in a qualifying
squad where bowlers move between blocks of games. Everything here can be
regenerated from the code in this folder (see [Reproducing](#reproducing)).

## The problem

A squad of **M pairs** (3–10) with **K bowlers per pair** (2–5) bowls N games
in blocks of g games; bowlers move pair between blocks, so there are
**B = ⌈N/g⌉ blocks** (1–12). Only the blocks matter for mixing, so all results
are by B. With g = 2 (usual in NZ), B = 3, 4, 5, 6 means N = 5–6, 7–8, 9–10,
11–12 games; with g = 1, N = B.

### Bowling order and the follow relation

On a pair the bowlers are in bowling order 1..K and start alternately on the
left and right lane (1 left, 2 right, 3 left, ...). In American format every
bowler changes lane every frame, so in frame f the bowler in position q is on
the left lane when q − 1 + f is even. Each lane therefore sees the odd
positions (in order) in one frame and the even positions the next. Both
lanes run through the same cycle, half a turn apart:

    lane cycle = 1, 3, 5, …, 2, 4, 6, …   (odd positions, then even positions)

A bowler always bowls immediately after the bowler before them in this cycle
("follows" them), on both lanes, every frame, for the whole block:

| K | lane cycle | who follows whom |
|---|---|---|
| 2 | 1 2 | 2 follows 1 and 1 follows 2 |
| 3 | 1 3 2 | 3 follows 1, 2 follows 3, 1 follows 2 |
| 4 | 1 3 2 4 | 3 follows 1, 2 follows 3, 4 follows 2, 1 follows 4 |
| 5 | 1 3 5 2 4 | 3 f 1, 5 f 3, 2 f 5, 4 f 2, 1 f 4 |

So with K = 4 the two bowlers who start on the left lane (1st and 3rd) are
always consecutive on the lane: 3rd follows 1st. For K = 2 the two bowlers
follow each other both ways, so following is the same as pairing. For odd K
the cycle still has length K (for K = 3, 1st follows 2nd: the left lane sees
1, 3 | 2 | 1, 3 | …).

### Movement rules

A **movement rule** gives every seat the same instruction each block, the same
on every pair: the bowler in (pair p, position t) moves to
(pair p + d_t mod M, position π(t)). Pairs are in a line, but movement
**wraps round**: moving left from pair 1 goes to pair M. Real centres do this.
The Illinois (IESA) state-finals sheet, for example, moves a bowler from lane 3
"left" to lane 13 at the other end of the block. Wrap-around only matters for
saying a rule as "move d pairs". An explicit draw table can use any order of
pairs. See [Without wrap-around](#without-wrap-around) for what happens
without it.

## Scoring

Every scheme is scored from its explicit draw (`model.evaluate`). The score is
lexicographic: earlier fields matter more, and smaller is better.

| # | field | meaning |
|---|---|---|
| 0 | `pair_spread` | **Hard constraint: lane-pair balance.** For each bowler, the most blocks on one pair minus the fewest. It must be at its minimum (0 if M divides B, else 1). That means every bowler bowls every pair ⌊B/M⌋ or ⌈B/M⌉ blocks, and so never repeats a pair while B ≤ M. Only schemes that meet this are recommended. |
| 1 | `max_meet` | most blocks any couple shares a pair |
| 2 | `max_follow` | most blocks any ordered (follower, followed) couple occurs |
| 3 | `repeats` | Σ over couples of (meetings − 1)⁺ (repeated meetings) |
| 4 | `follow_repeats` | Σ over ordered couples of (follows − 1)⁺ |
| 5 | `max_ufollow` | most blocks either of a couple follows the other (unordered) |
| 6 | `ufollow_repeats` | Σ (unordered follows − 1)⁺ |
| 7 | `neg_min_meet` | −(fewest meetings of any couple). For large B this rewards everyone meeting everyone (all counts within 1). |
| 8 | `side_spread` | spread across bowlers of blocks started on the left lane |
| 9 | `pos_spread` | for each bowler, most blocks in one bowling position minus the fewest |

Simplicity (a rule rather than a table) only breaks ties. Among rules, the
search also prefers fewer **structurally excluded couples**: couples who can
never share a pair however long the rule runs.

Why this order: the organiser's brief is "no advantage from the pair you bowl
on" first. After that comes "not with, or behind, the same person". Following
is scored as an ordered pair (being behind the same person every frame is the
actual grievance) and comes before total repeats. Wherever a design has no
repeated meetings, no follow can repeat either, since following needs a
meeting. Side balance matters little with g = 2. With the usual alternation
(game 2 of a block starts on the other lane), every two-game block already
gives one left start and one right start. It matters for g = 1 and for a short
last block. Position balance matters mostly for 1st (warm lane, no wait) versus
last.

Short last block (odd N with g = 2): when B ≤ M every bowler has distinct
pairs, so per-pair game counts are 2 or 1 or 0, as even as the block structure
allows. The 1-game block can be put on any pair without breaking balance. For
B > M the block-level balance leaves at most one extra game on a pair.

### Lower bounds used for "proven optimal"

* Pairings: each bowler meets (K−1)B others (with repeats) out of MK−1. That
  gives `max_meet` ≥ ⌈(K−1)B/(MK−1)⌉ and a floor on repeats. Zero repeats needs
  a **social golfer** solution with M groups of K for B rounds. The bound is
  B ≤ (MK−1)/(K−1). If M < K, only one round is possible, because a group in
  round 2 would need K bowlers from different round-1 pairs. Known and proven
  maxima come from Miller, Valkov & Abel, *Combinatorial solutions to the Social
  Golfer Problem…*, [arXiv:2507.23376](https://arxiv.org/abs/2507.23376),
  Tables B4–B7 (Warwick Harvey's results page is the older source).
* **15 bowlers on three lane pairs for ten blocks require four meetings.**
  Record each bowler's lane pair in each block as a ten-letter word over three
  symbols. If every couple met at most three times, any two words would differ
  in at least seven places. The largest such set has 14 words. A draw needs
  15, so some couple meets at least four times, even with unrestricted lane
  visits. The library draw attains four with balanced visits and no repeated
  ordered follow. [Letourneau and Houghten, *Optimal Ternary (10, 7) Error-Correcting Codes* (2002)](https://brocku.ca/mathematics-science/computer-science/wp-content/uploads/sites/109/cs0210.pdf)
* Following (K ≥ 3): each bowler follows B bowlers out of MK−1, so
  `max_follow` ≥ ⌈B/(MK−1)⌉.
* Pair, side and position spreads: 0 if the average is a whole number, else 1.
* Further bounds from Astra's second batch (24 Nov 2026, checked in
  [contrib/astra-2026-11-24b](../contrib/astra-2026-11-24b/README.md)), stored
  with their reasons in `results/astra_bounds.json`: 3×3 B=3 needs 2 follows;
  3×4 B=7 needs 3 meetings and B=11 needs 4; 5×3 B=7 needs 2 (no KTS(15) has
  balanced lanes); 6×4 B=6 needs 2 (permutation-array bound); 6×5 B=4–6 needs
  2 (no two orthogonal Latin squares of order 6). From the third batch
  ([contrib/astra-2026-11-24c](../contrib/astra-2026-11-24c/START_HERE.md)): 3×4 B=11 has
  min_meet ≤ 2 (otherwise a GBTD(4,3)), and its new draw is optimal on all ten fields.
  From the fourth batch ([contrib/astra-2026-11-25](../contrib/astra-2026-11-25/README.md)):
  5×3 B=6 needs 2 meetings (exhaustive search over all balanced draws), so the
  published draw is optimal on meetings and follows.

A scheme is **proven optimal** on a field when it reaches these bounds on that
field and on every earlier one. Lane-pair balance can push mixing above the
simple bounds (see below). In those cases the bound is not tight and "?" only
means "not proven".

## Structural facts

1. **Any movement rule excludes M − 1 partners per bowler.** Two bowlers who
   start in the same position on different pairs follow the same path,
   shifted, so they never meet, whatever π is. So each bowler can meet at most
   (K−1)M of the MK−1 others, and a rule can never get everyone to meet
   (`min_meet` = 0). Under a rule, a couple of starting positions (t, u) has
   only M possible offsets. So zero repeats is impossible once B > M, and
   `max_meet` ≥ ⌈B/M⌉. Unrestricted draws can reach the social-golfer bound,
   which can be up to (MK−1)/(K−1) ≈ M·K/(K−1).
2. **π = identity** (everyone keeps their position): positions t, u meet at
   pair offset b(d_t − d_u) in block b. B ≤ M blocks without repeats needs
   every difference d_t − d_u to be a unit mod M. Lane-pair balance also needs
   every d_t to be a unit, or else that bowler comes back to a pair. So
   {0, d_1, …, d_K} must have pairwise unit differences, which is possible iff
   **K + 1 ≤ p(M)**, the smallest prime factor of M. Under balance, such
   rules give perfect mixing for B ≤ M when M = 5 and K ≤ 4, M = 7 and K ≤ 5
   (in fact K ≤ 6), and M = 3, 5, 7, 9 when K = 2. They cannot when M is even
   and K ≥ 2 (K = 2 with even M repeats at block M/2 + 1), nor when M = 9 and
   K ≥ 3. A bowler in position t then always follows a position-pred(t) bowler
   (a different one each block) and always starts on the same side.
3. **Type-permuting rules** (π ≠ id, e.g. bowling order rotates) help a little
   for composite M. They also balance sides and positions, but they exclude
   *more* couples structurally. With lane-pair balance, the best rule has no
   repeats for this many blocks:

   | | M=3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
   |---|---|---|---|---|---|---|---|---|
   | K=2 | 3 | 2 | 5 | 3 | 7 | 4 | 9 | 5 |
   | K=3 | 1 | 2 | 5 | 3 | 7 | 4 | 3 | 5 |
   | K=4 | 1 | 1 | 5 | 3 | 7 | 4 | 4 | 5 |
   | K=5 | 1 | 1 | 1 | 2 | 7 | 5 | 5 | 5 |

4. **Lane-pair balance is not free for unrestricted draws either.** When
   M ≤ K, even 2 blocks force a repeat. A block-2 group on pair q may not
   contain anyone from block 1's group on pair q, so its K bowlers come from
   only M − 1 block-1 groups, and two of them must have met already. z3
   (`exact.py`, exact model with balance) proves the least possible
   `max_meet` under balance for the small cases: **3×3: B=2 → 2, B=3 → 3**
   (some couple shares all three blocks); **3×4 B=3 → 3**; 3×5 B=3, 4 → 3;
   4×4, 5×5, 4×5 B=2–6 → 2; 6×4 B=5 and 6×3 B=6 → 1 (found by z3, not by the
   anneal). Without balance, the affine planes give 1 for 3×3 B≤4, 4×4 B≤5 and
   5×5 B≤6. The full list is under "Where lane-pair balance forces worse
   mixing" below. Differences of 1 in the repeat counts at large B there are
   probably search noise, not real costs.

## The NZ rule (and other common rules), in plain words

The NZ rule: left-lane bowlers move one pair left, right-lane bowlers one pair
right, and everyone keeps their position. The CDE scoring software calls this
"Even to Right <-- Odd to Left". The IESA sheet says "odd lanes move left,
even lanes move right".

* **K ≥ 3:** all bowlers who start on the same lane of a pair move together for
  the whole session. With K = 4, the 1st and 3rd stay together every block, and
  3rd **follows** 1st on every frame of every game. The same goes for 2nd and
  4th. With K = 5, positions 1, 3 and 5 stay together all session. So
  `max_meet` = `max_follow` = B whatever M is.
* **Who can ever meet** (structural exclusion): a left-lane bowler only ever
  meets their lane-mate(s) and right-lane bowlers who started an *even* number
  of pairs away. They never meet another left-lane starter, and when M is even
  they never meet half the right-lane starters either.
* **K = 2:** fine for odd M (no repeats for B ≤ M). For even M, couples
  meet again after M/2 blocks (M = 4: at block 3; M = 6: at block 4).

Worked example, M = 4, K = 4, NZ rule (bowlers A–P, positions in order;
block 1 = ABCD on pair 1):

| block | pair 1 | pair 2 | pair 3 | pair 4 |
|---|---|---|---|---|
| 1 | ABCD | EFGH | IJKL | MNOP |
| 2 | ENGP | IBKD | MFOH | AJCL |
| 3 | IJKL | MNOP | ABCD | EFGH |
| 4 | MFOH | AJCL | ENGP | IBKD |

A and C are together in every block (C follows A on every frame). The
original foursomes are back together in block 3. Over any number of blocks
A only ever meets B, C, D, J and L, which is 5 of the 15 others.

The other common schemes are worse for mixing:

* "Move pairs" (all bowlers move together, CDE "Move pairs to the Right"):
  the company never changes, so `max_meet` = `max_follow` = B.
* "Single lane right" (every lane's bowlers move one lane right): a group of
  lane-mates is never split, and each bowler repeats a pair in consecutive
  blocks. That breaks lane-pair balance.

### Without wrap-around

If the pairs are a line with no wrap, a bowler who would step off an end has
to stay on the end pair. In practice they cross to its other lane and reverse
direction. Either way, they bowl the end pair two blocks running, so lane-pair
balance fails as soon as anyone reaches an end (`nz_line` in
`results/baselines.json`: `pair_spread` = 2 from B = 2 or 3). On a line, a rule
of the form "move d pairs" cannot keep every bowler on distinct pairs. A
centre that does not want bowlers walking from one end of the block to the
other must use an explicit draw table. A draw can put the pairs in any order,
but a bowler will still sometimes have to cross the block.

## Results

Legend for the first table: **R** = a movement rule achieves it; **r** = a
rule matches the best on the mixing fields, but an explicit draw has better
side or position balance (the draw is recommended); **D** = an explicit draw is
needed; **?** = max meetings or max follows not proven optimal (bounds:
counting, social golfer, z3). All entries are lane-pair balanced.

### Main findings

* **Perfect mixing** means everyone on distinct pairs, nobody shares a pair
  twice and nobody follows the same person twice. It is achieved for
  B ≤ min(M, SGP horizon) in almost every case with M > K. Rules give it for
  B ≤ M when K + 1 ≤ smallest prime factor of M (M = 5, 7, and 9 for K = 2).
  Explicit draws extend it, e.g. 4×3 B≤4, 6×3 B≤6, 6×4 B≤5, 8×4 B≤8, 9×4 B≤9,
  8×5 B≤8, 9×5 B≤9 (see the zero-repeat table).
* **The NZ rule** is perfect only for K = 2 with odd M (and for B ≤ M/2 with
  even M). For every K ≥ 3 the same-lane bowlers are together all session, so
  `max_meet` = `max_follow` = B. For 6 pairs of 4 bowling 12 games, that is 6/6
  with 132 repeated meetings, against 2/1 with 17 for the best balanced draw
  (and 1/1/0 up to 10 games).
* **Following** is never the binding problem in good designs: `max_follow` = 1
  wherever couples meet at most once. Once repeats are forced, ordered follows
  can still almost always be kept at 1.
* **Structural exclusion**: every rule leaves M − 1 partners per bowler
  unreachable (same starting position), and the NZ rule leaves many more. The
  explicit draws have no structural exclusion. For B large enough
  (B(K−1) ≥ MK−1) they can be found with everyone meeting (`min_meet` ≥ 1),
  which no rule can do.

### Eight-block draw for 21 bowlers

Number bowlers 1–21 in first-block seating order. Each cell lists the three bowlers on that lane pair in playing order.

| Block | Pair 1 | Pair 2 | Pair 3 | Pair 4 | Pair 5 | Pair 6 | Pair 7 |
|---|---|---|---|---|---|---|---|
| 1 | 1 2 3 | 4 5 6 | 7 8 9 | 10 11 12 | 13 14 15 | 16 17 18 | 19 20 21 |
| 2 | 18 12 5 | 20 9 11 | 14 21 7 | 15 19 2 | 6 1 17 | 8 13 10 | 3 4 16 |
| 3 | 9 3 14 | 21 16 1 | 12 6 19 | 2 18 13 | 5 10 20 | 11 7 4 | 17 15 8 |
| 4 | 15 10 4 | 19 13 9 | 3 18 11 | 1 5 7 | 16 20 8 | 17 21 12 | 14 2 6 |
| 5 | 13 7 20 | 10 14 17 | 5 8 19 | 6 9 16 | 2 11 21 | 12 3 15 | 18 4 1 |
| 6 | 11 16 14 | 8 12 2 | 4 17 13 | 21 15 5 | 7 19 3 | 20 6 18 | 9 1 10 |
| 7 | 17 19 11 | 3 13 6 | 1 20 15 | 8 4 14 | 18 10 21 | 9 5 2 | 12 16 7 |
| 8 | 21 6 8 | 15 7 18 | 10 2 16 | 20 17 3 | 4 12 9 | 14 1 19 | 13 11 5 |

Each bowler meets 16 distinct opponents, visits six lane pairs once and the seventh twice, and plays each position two or three times. The draw attains the lower bounds on all ten score fields.

### Nine-block draw for 24 bowlers

Number bowlers 1–24 in first-block seating order. Each cell lists the three bowlers on that lane pair in playing order.

| Block | Pair 1 | Pair 2 | Pair 3 | Pair 4 | Pair 5 | Pair 6 | Pair 7 | Pair 8 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 2 3 | 4 5 6 | 7 8 9 | 10 11 12 | 13 14 15 | 16 17 18 | 19 20 21 | 22 23 24 |
| 2 | 12 1 19 | 24 9 17 | 11 18 14 | 20 13 16 | 2 22 10 | 3 6 7 | 5 15 23 | 8 21 4 |
| 3 | 18 4 13 | 17 10 8 | 23 16 1 | 15 7 22 | 21 3 5 | 9 12 2 | 14 24 20 | 6 19 11 |
| 4 | 8 22 14 | 18 15 3 | 2 23 13 | 19 5 17 | 12 6 20 | 4 11 24 | 9 10 16 | 21 7 1 |
| 5 | 17 20 4 | 13 12 7 | 6 24 15 | 3 19 9 | 11 8 23 | 10 14 21 | 1 18 22 | 16 2 5 |
| 6 | 5 9 11 | 23 21 18 | 20 3 10 | 14 1 6 | 24 16 8 | 22 13 19 | 7 4 2 | 15 17 12 |
| 7 | 23 10 6 | 22 16 11 | 4 19 15 | 2 21 24 | 7 17 14 | 1 5 13 | 3 8 12 | 18 9 20 |
| 8 | 16 15 21 | 19 14 2 | 5 12 22 | 8 6 18 | 9 1 4 | 20 23 7 | 17 11 3 | 13 24 10 |
| 9 | 24 7 5 | 11 20 1 | 21 22 17 | 12 4 23 | 10 18 19 | 15 2 8 | 6 13 9 | 14 3 16 |

Each bowler meets 18 distinct opponents, visits seven lane pairs once and one twice, and plays each of the three positions exactly three times. The draw attains the lower bounds on all ten score fields.

### Eleven-block draw for 30 bowlers

Number bowlers 1–30 in first-block seating order. Each cell lists the three bowlers on that lane pair in playing order.

| Block | Pair 1 | Pair 2 | Pair 3 | Pair 4 | Pair 5 | Pair 6 | Pair 7 | Pair 8 | Pair 9 | Pair 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 2 3 | 4 5 6 | 7 8 9 | 10 11 12 | 13 14 15 | 16 17 18 | 19 20 21 | 22 23 24 | 25 26 27 | 28 29 30 |
| 2 | 9 22 11 | 2 27 13 | 17 10 29 | 14 4 25 | 24 18 19 | 15 21 28 | 5 7 26 | 12 30 8 | 3 16 20 | 23 6 1 |
| 3 | 29 13 16 | 20 24 14 | 27 15 23 | 11 19 5 | 21 1 17 | 30 3 7 | 8 28 22 | 6 25 10 | 18 9 4 | 26 12 2 |
| 4 | 6 27 18 | 26 15 11 | 12 21 3 | 23 28 16 | 10 30 24 | 8 13 5 | 2 25 9 | 22 20 4 | 19 1 29 | 14 17 7 |
| 5 | 25 5 21 | 7 29 23 | 24 6 28 | 18 8 2 | 16 22 26 | 3 9 19 | 15 4 10 | 27 14 1 | 17 12 20 | 13 11 30 |
| 6 | 9 24 15 | 1 10 8 | 11 16 25 | 29 3 22 | 4 7 27 | 20 26 6 | 30 2 14 | 28 19 17 | 21 23 13 | 5 18 12 |
| 7 | 7 18 10 | 3 28 14 | 13 19 4 | 1 26 24 | 11 20 2 | 23 17 25 | 12 29 6 | 21 9 27 | 30 22 5 | 16 8 15 |
| 8 | 26 4 28 | 19 25 7 | 22 2 21 | 15 30 17 | 6 3 13 | 27 24 12 | 5 16 1 | 29 11 18 | 8 14 23 | 9 10 20 |
| 9 | 14 12 19 | 17 6 22 | 25 1 30 | 20 27 8 | 28 5 9 | 2 15 29 | 18 23 3 | 10 13 26 | 24 7 11 | 4 21 16 |
| 10 | 26 8 17 | 21 30 18 | 5 29 20 | 1 9 13 | 12 23 4 | 22 10 14 | 27 11 28 | 2 7 16 | 6 15 19 | 24 3 25 |
| 11 | 30 20 23 | 16 12 9 | 14 18 26 | 7 21 6 | 8 25 29 | 4 1 11 | 17 13 24 | 15 5 3 | 10 28 2 | 19 22 27 |

Each bowler meets 22 distinct opponents, visits nine lane pairs once and one twice, and plays each position three or four times. The draw attains the lower bounds on all ten score fields.

The [1 December draw tables](qualifying-draws-2026-12-01.md) give playing orders for 14 more cases between 20 and 40 bowlers. All reach the bounds on meetings and ordered follows, and 9 reach all ten scoring bounds.

### Ten-block draw for 32 bowlers

**Every bowler meets 30 different opponents.** Each visits six lane pairs once and two twice, with at least two intervening blocks before a return. The draw also works as two five-block sessions. Within each session everyone visits five distinct lane pairs and plays each position once or twice.

Number bowlers 1–32 by their seats in block 1. Each cell lists the playing order on one lane pair. Positions 1 and 3 start on the left. Everyone starts once on each side in blocks 1–2, again in 3–4, and so on. Over ten blocks each bowler plays each position two or three times.

| Block | Pair 1 | Pair 2 | Pair 3 | Pair 4 | Pair 5 | Pair 6 | Pair 7 | Pair 8 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 2 3 4 | 5 6 7 8 | 9 10 11 12 | 13 14 15 16 | 17 18 19 20 | 21 22 23 24 | 25 26 27 28 | 29 30 31 32 |
| 2 | 28 5 32 17 | 2 25 24 29 | 4 27 8 15 | 12 3 6 31 | 14 1 22 11 | 20 13 10 7 | 18 9 30 23 | 16 21 26 19 |
| 3 | 30 11 16 25 | 26 32 9 13 | 23 17 2 6 | 19 24 4 5 | 15 31 28 10 | 27 29 12 14 | 8 20 21 1 | 3 7 18 22 |
| 4 | 24 12 13 18 | 11 15 17 21 | 32 16 20 3 | 22 8 25 9 | 7 4 29 26 | 6 28 1 30 | 31 19 14 2 | 10 23 5 27 |
| 5 | 15 22 29 19 | 23 20 12 28 | 25 1 18 31 | 27 21 32 7 | 5 30 3 13 | 2 26 11 8 | 17 10 16 4 | 6 14 24 9 |
| 6 | 20 27 9 2 | 31 16 22 5 | 13 29 21 6 | 28 11 4 18 | 8 23 14 32 | 10 3 19 25 | 30 24 7 15 | 1 12 26 17 |
| 7 | 14 21 28 3 | 18 10 29 8 | 22 17 30 27 | 24 26 31 20 | 12 7 2 16 | 9 1 5 15 | 11 19 6 32 | 13 4 23 25 |
| 8 | 26 6 10 22 | 4 30 20 14 | 7 28 19 9 | 16 23 1 29 | 27 24 3 11 | 8 31 17 13 | 21 5 25 12 | 15 18 32 2 |
| 9 | 30 12 8 19 | 3 15 26 23 | 1 32 24 10 | 17 25 14 7 | 31 9 4 21 | 6 16 27 18 | 2 13 22 28 | 20 29 11 5 |
| 10 | 23 11 7 31 | 19 27 13 1 | 5 14 18 26 | 10 2 21 30 | 25 20 15 6 | 32 22 12 4 | 29 3 9 17 | 28 8 16 24 |

**Optional blocks 11 and 12** use the same bowler numbers and leave the first ten blocks unchanged. Block 11 brings together all 16 couples who have yet to meet. No two bowlers share a lane pair in both extra blocks. Across all twelve blocks, no couple repeats a follow, even with the direction reversed. Everyone plays each position exactly three times.

| Block | Pair 1 | Pair 2 | Pair 3 | Pair 4 | Pair 5 | Pair 6 | Pair 7 | Pair 8 |
|---|---|---|---|---|---|---|---|---|
| 11 | 14 18 10 21 | 32 9 25 16 | 22 13 20 11 | 3 28 8 29 | 26 5 2 30 | 19 17 23 24 | 12 7 15 1 | 4 31 6 27 |
| 12 | 29 25 1 20 | 7 6 28 14 | 24 4 30 12 | 18 19 27 26 | 21 32 17 22 | 11 15 5 3 | 16 8 31 23 | 9 2 13 10 |

All three lengths reach all ten scoring bounds. Ten blocks give 480 meetings, all distinct. Eleven and twelve give 528 and 576 meetings among only 496 possible couples, so at least 32 and 80 repeats respectively are unavoidable. The draw attains both counts, with no couple meeting more than twice.

**Construction.** Before renumbering by seat, arrange the bowlers in four rows of eight. Number the columns 0–7. The [checker](check_draw32.py) lists ten starting foursomes. Translate each through all eight column shifts. For each pair of different rows, the starters use every column difference once. Within each row they use the three circular distances 1, 2 and 3 once each. The translated groups therefore cover every couple once except the 16 at distance 4 in the same row.

The search partitioned these 80 groups into ten blocks, then chose eight disjoint lists of groups for the lane pairs. Each list takes one group per block and contains each bowler once or twice. Ordering the blocks spaces out return visits. For the optional finish, positions 1 and 2 never follow one another, and neither do 3 and 4. Each repeated couple occupies one of these two position pairs in at least one of its meetings.

Run `python3 qualifying/check_draw32.py` to verify the construction, both five-block sessions and all three published draws.

### Ten-block draw for 36 bowlers

Each bowler meets 30 distinct opponents, visits eight lane pairs once and the ninth twice, and starts five times on each side. Each playing position occurs two or three times per bowler. This reaches all ten lower bounds.

Number bowlers 1–36 in first-block seating order. Each cell gives the playing order on one lane pair.

| Block | Pair 1 | Pair 2 | Pair 3 | Pair 4 | Pair 5 | Pair 6 | Pair 7 | Pair 8 | Pair 9 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 2 3 4 | 5 6 7 8 | 9 10 11 12 | 13 14 15 16 | 17 18 19 20 | 21 22 23 24 | 25 26 27 28 | 29 30 31 32 | 33 34 35 36 |
| 2 | 34 17 7 24 | 11 23 15 26 | 35 29 1 5 | 12 30 18 21 | 22 33 27 4 | 28 2 14 31 | 19 36 8 9 | 6 16 3 10 | 25 13 32 20 |
| 3 | 8 25 11 35 | 36 28 1 21 | 7 18 27 16 | 10 23 33 32 | 24 13 2 12 | 30 19 3 26 | 6 22 20 31 | 14 9 5 34 | 29 4 15 17 |
| 4 | 26 5 13 31 | 4 12 19 14 | 17 2 6 23 | 34 1 22 8 | 25 16 9 29 | 18 32 36 15 | 24 10 30 35 | 20 7 28 33 | 3 21 11 27 |
| 5 | 28 23 29 18 | 16 35 22 32 | 26 24 14 33 | 2 20 9 27 | 36 11 30 5 | 6 4 34 25 | 15 12 7 3 | 21 17 13 8 | 31 1 10 19 |
| 6 | 16 21 33 19 | 10 18 25 2 | 4 8 30 20 | 29 26 36 6 | 23 31 34 3 | 9 7 13 35 | 32 11 17 14 | 27 24 1 15 | 12 28 22 5 |
| 7 | 27 32 12 6 | 33 9 31 17 | 22 3 36 13 | 5 25 24 19 | 8 15 28 10 | 20 1 16 11 | 2 34 21 29 | 26 35 18 4 | 7 14 23 30 |
| 8 | 30 15 9 22 | 3 20 24 29 | 19 34 32 28 | 31 11 4 7 | 35 6 21 14 | 5 27 10 17 | 1 33 18 13 | 23 36 12 25 | 16 8 2 26 |
| 9 | 14 36 20 10 | 13 27 34 30 | 15 31 21 25 | 35 3 17 28 | 32 7 26 1 | 8 29 12 33 | 4 5 23 16 | 11 19 2 22 | 18 9 24 6 |
| 10 | 32 21 4 9 | 20 12 26 34 | 31 24 16 36 | 14 3 8 18 | 33 15 5 2 | 19 27 35 23 | 10 22 29 7 | 17 30 25 1 | 28 13 6 11 |

The [construction](constructions.py) labels bowlers by a row and a pair of base-three digits. Lane pairs also have two digits. In the first nine blocks, add the same offset to each bowler’s digits and the lane digits, working modulo three without carries. Use each of the nine offsets once. In block ten, translate one foursome across the nine lane pairs. Two bowlers from fixed rows keep the same digit difference under translation, so avoiding duplicate differences within each row combination prevents repeat meetings.

The eleven-block case remains open. Any new foursome contains couples who met in at least two different blocks of this draw. Even with free lane assignments, a repeat-free eleven-block draw can therefore retain at most eight of these blocks. Run `python3 qualifying/check_draw36.py` to [check the draw and all possible foursomes](check_draw36.py).

### Ten-block draw for 40 bowlers

Every bowler visits all ten lane pairs once, meets 30 distinct opponents, starts five times on each side, and plays each position two or three times. This draw reaches all ten scoring bounds. The groups come from Leonard Soicher’s ten-by-ten array. Each row gives one block and each column one lane pair. Each bowler occurs once per row and column, and any two share at most one cell. [Soicher’s original SOMA(4,10)](https://webspace.maths.qmul.ac.uk/l.h.soicher/soma/#SOMA(4,10))

Number the bowlers by their seats in the first block. Each cell lists playing order.

| Block | Pair 1 | Pair 2 | Pair 3 | Pair 4 | Pair 5 | Pair 6 | Pair 7 | Pair 8 | Pair 9 | Pair 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 2 3 4 | 5 6 7 8 | 9 10 11 12 | 13 14 15 16 | 17 18 19 20 | 21 22 23 24 | 25 26 27 28 | 29 30 31 32 | 33 34 35 36 | 37 38 39 40 |
| 2 | 30 39 28 33 | 20 29 40 35 | 14 19 6 21 | 10 25 34 37 | 24 1 16 9 | 18 3 26 5 | 38 11 8 23 | 36 7 2 27 | 22 13 12 31 | 4 15 32 17 |
| 3 | 31 24 25 38 | 15 28 36 22 | 32 33 5 13 | 8 9 21 26 | 39 27 4 10 | 11 37 29 1 | 6 35 18 2 | 23 17 14 34 | 19 40 30 7 | 12 16 20 3 |
| 4 | 26 32 22 19 | 27 31 17 11 | 16 36 38 30 | 28 12 24 6 | 2 8 37 14 | 7 20 10 15 | 34 4 13 29 | 40 21 33 18 | 3 23 9 39 | 35 5 1 25 |
| 5 | 15 37 23 35 | 26 2 12 38 | 34 7 31 3 | 22 1 17 30 | 25 11 21 36 | 4 40 9 14 | 19 10 5 16 | 13 24 20 39 | 18 32 8 28 | 6 33 29 27 |
| 6 | 36 18 14 12 | 16 23 33 4 | 2 25 40 17 | 35 19 39 31 | 3 22 38 29 | 27 34 30 8 | 32 20 37 9 | 1 6 10 26 | 24 15 11 5 | 7 13 28 21 |
| 7 | 11 16 6 34 | 9 30 18 25 | 23 28 1 20 | 40 3 27 32 | 31 26 15 33 | 17 38 35 13 | 14 39 7 22 | 5 12 4 37 | 21 29 2 10 | 8 36 24 19 |
| 8 | 10 8 13 40 | 39 21 34 1 | 37 27 22 18 | 29 5 36 23 | 12 35 32 7 | 28 31 16 2 | 33 17 3 24 | 38 9 19 15 | 20 4 25 6 | 30 14 26 11 |
| 9 | 5 27 20 21 | 32 24 14 10 | 15 29 8 39 | 7 4 18 38 | 6 13 30 23 | 19 12 25 33 | 1 40 31 36 | 11 3 35 28 | 26 16 37 17 | 34 2 9 22 |
| 10 | 29 7 17 9 | 13 19 3 37 | 24 26 4 35 | 2 11 33 20 | 40 34 28 5 | 39 32 36 6 | 12 15 21 30 | 16 25 22 8 | 27 1 38 14 | 10 31 23 18 |

### Eleven-block draw for 40 bowlers

The first ten blocks use the same groups and lane assignments as the ten-block draw, with playing positions chosen for the longer event. The eleventh block has ten repeated meetings, one per foursome. Twenty bowlers meet 32 distinct opponents and the other twenty meet 33. Everyone visits nine lane pairs once and one twice, starts on each side five or six times, and plays each position two or three times. Nobody follows the same opponent twice in either direction.

Number bowlers by their seats in block 1 of this table. Each cell lists playing order.

| Block | Pair 1 | Pair 2 | Pair 3 | Pair 4 | Pair 5 | Pair 6 | Pair 7 | Pair 8 | Pair 9 | Pair 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 2 3 4 | 5 6 7 8 | 9 10 11 12 | 13 14 15 16 | 17 18 19 20 | 21 22 23 24 | 25 26 27 28 | 29 30 31 32 | 33 34 35 36 | 37 38 39 40 |
| 2 | 30 35 26 40 | 33 18 31 39 | 13 7 22 20 | 10 37 36 28 | 9 16 24 3 | 17 5 1 25 | 38 23 6 11 | 34 4 8 27 | 29 21 12 15 | 2 19 14 32 |
| 3 | 38 24 29 28 | 26 34 21 14 | 32 35 5 15 | 22 6 25 9 | 40 10 27 2 | 37 31 3 11 | 33 17 4 7 | 23 13 36 19 | 30 39 20 8 | 18 16 12 1 |
| 4 | 21 32 20 25 | 19 29 11 27 | 34 30 38 16 | 7 26 12 24 | 6 37 4 13 | 18 10 8 14 | 2 36 15 31 | 35 17 22 39 | 23 40 1 9 | 5 28 33 3 |
| 5 | 37 23 33 14 | 38 12 25 4 | 1 8 29 36 | 19 30 21 3 | 22 28 34 11 | 39 13 2 9 | 20 16 10 5 | 40 15 24 18 | 6 17 26 32 | 7 27 35 31 |
| 6 | 13 34 17 12 | 35 23 16 2 | 39 4 28 19 | 20 33 29 40 | 31 1 38 21 | 6 27 30 36 | 32 9 37 18 | 25 3 10 7 | 5 11 14 24 | 22 8 15 26 |
| 7 | 36 11 16 7 | 28 9 17 30 | 18 3 23 26 | 27 32 39 1 | 25 14 35 29 | 19 15 33 38 | 40 8 21 13 | 2 12 37 5 | 31 22 10 4 | 20 24 34 6 |
| 8 | 39 15 6 10 | 36 3 40 22 | 27 21 37 17 | 31 5 23 34 | 8 12 32 33 | 26 4 16 29 | 24 1 19 35 | 14 9 20 38 | 28 2 7 18 | 11 25 13 30 |
| 9 | 27 5 18 22 | 24 32 13 10 | 14 31 40 6 | 8 2 38 17 | 15 7 30 23 | 12 20 28 35 | 3 39 34 29 | 11 1 26 33 | 16 25 19 37 | 4 36 9 21 |
| 10 | 8 31 9 19 | 15 20 1 37 | 24 25 2 33 | 4 11 18 35 | 36 39 5 26 | 32 40 7 34 | 12 14 22 30 | 16 28 6 21 | 3 27 13 38 | 10 29 17 23 |
| 11 | 3 35 8 6 | 12 20 27 23 | 11 21 39 2 | 15 18 25 34 | 4 19 40 5 | 7 29 9 37 | 28 26 31 13 | 14 24 36 17 | 16 38 32 22 | 1 33 30 10 |

Ten repeats is optimal for this opening. After the first ten blocks, every possible foursome contains at least one pair that has already met, and the last block needs ten foursomes. A repeat-free eleven-block draw would need to change at least three of the ten original blocks. For each of the 45 ways to retain eight, enumerating all partitions into previously unmet foursomes yields no three partitions that can coexist without a repeat. [Extension checker](check_soma40.py)

A separate search ruled out deleting one block from the published twelve-block qualifying groups, even with arbitrary lane reassignment. It also ruled out all eleven-block subsets of the 176 archived thirteen-block schedules from PG(3,3). For each subset, the checker enumerates every choice of one foursome per block that puts all 40 bowlers on one lane pair over the season. It then asks whether ten such choices can use every foursome exactly once. A simultaneous rotation reduces the 13,728 geometry cases to 3,168 representatives. The unrestricted eleven-block problem remains open. [Lane checker](check_lanes40.py)

### Seven and eight blocks for 50 bowlers

Use the first seven blocks for 28 distinct opponents per bowler, or all eight for 32. Nobody visits a lane pair twice. Each bowler plays each position once or twice and starts on the left four or five times. Both lengths attain all ten scoring bounds.

Number bowlers 1–50 in first-block seating order. Each cell gives the playing order on one lane pair.

| Block | Pair 1 | Pair 2 | Pair 3 | Pair 4 | Pair 5 | Pair 6 | Pair 7 | Pair 8 | Pair 9 | Pair 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 2 3 4 5 | 6 7 8 9 10 | 11 12 13 14 15 | 16 17 18 19 20 | 21 22 23 24 25 | 26 27 28 29 30 | 31 32 33 34 35 | 36 37 38 39 40 | 41 42 43 44 45 | 46 47 48 49 50 |
| 2 | 32 28 24 10 16 | 37 33 29 15 21 | 42 38 34 20 26 | 47 43 39 25 31 | 2 48 44 30 36 | 7 3 49 35 41 | 12 8 4 40 46 | 17 13 9 45 1 | 22 18 14 50 6 | 27 23 19 5 11 |
| 3 | 18 49 30 21 12 | 23 4 35 26 17 | 28 9 40 31 22 | 33 14 45 36 27 | 38 19 50 41 32 | 43 24 5 46 37 | 48 29 10 1 42 | 3 34 15 6 47 | 8 39 20 11 2 | 13 44 25 16 7 |
| 4 | 19 45 26 37 48 | 24 50 31 42 3 | 29 5 36 47 8 | 34 10 41 2 13 | 39 15 46 7 18 | 44 20 1 12 23 | 49 25 6 17 28 | 4 30 11 22 33 | 9 35 16 27 38 | 14 40 21 32 43 |
| 5 | 15 31 27 8 44 | 20 36 32 13 49 | 25 41 37 18 4 | 30 46 42 23 9 | 35 1 47 28 14 | 40 6 2 33 19 | 45 11 7 38 24 | 50 16 12 43 29 | 5 21 17 48 34 | 10 26 22 3 39 |
| 6 | 36 7 23 34 50 | 41 12 28 39 5 | 46 17 33 44 10 | 1 22 38 49 15 | 6 27 43 4 20 | 11 32 48 9 25 | 16 37 3 14 30 | 21 42 8 19 35 | 26 47 13 24 40 | 31 2 18 29 45 |
| 7 | 47 33 9 20 41 | 2 38 14 25 46 | 7 43 19 30 1 | 12 48 24 35 6 | 17 3 29 40 11 | 22 8 34 45 16 | 27 13 39 50 21 | 32 18 44 5 26 | 37 23 49 10 31 | 42 28 4 15 36 |
| 8 | 13 29 35 46 22 | 18 34 40 1 27 | 23 39 45 6 32 | 28 44 50 11 37 | 33 49 5 16 42 | 38 4 10 21 47 | 43 9 15 26 2 | 48 14 20 31 7 | 3 19 25 36 12 | 8 24 30 41 17 |

The [construction](constructions.py) puts the ten bowlers who start in the same position into one row. Each row moves around the ten lane pairs using its own list of eight distinct offsets. Two bowlers meet when the difference between their initial lane indices equals the difference between their rows’ offsets modulo ten. For every pair of rows, those differences are all distinct. Rotating the playing order one seat per block balances positions.

**Nine blocks remain open.** Even if the lanes are reassigned, each lane must see eight different bowlers from each row in the first eight blocks. That leaves room for only two more from each row. Every repeat-free group of five containing bowler 2 would need at least three from that bowler’s row.

A different choice of cyclic offsets also fails for nine blocks. Shift the first row’s offsets to omit 9 and order the blocks so that row reads 0 through 8. Shift each other row to start at 0. Of the 928 rows compatible with the first, no four are mutually compatible. Run `python3 qualifying/check_draw50.py` to [verify both draws and both nine-block restrictions](check_draw50.py).

### Best achievable mixing (max meetings / max ordered follows per couple)

| M×K | B=1 | B=2 | B=3 | B=4 | B=5 | B=6 | B=7 | B=8 | B=9 | B=10 | B=11 | B=12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3×2 | 1/1 R | 1/1 r | 1/1 r | 1/1 D | 1/1 D | 2/2 D | 2/2 D | 2/2 D | 2/2 D | 2/2 D | 3/3 D | 3/3 D |
| 4×2 | 1/1 R | 1/1 r | 1/1 D | 1/1 D | 1/1 D | 1/1 D | 1/1 D | 2/2 D | 2/2 D | 2/2 D | 2/2 D | 2/2 D |
| 5×2 | 1/1 R | 1/1 r | 1/1 r | 1/1 r | 1/1 r | 1/1 D | 1/1 D | 1/1 D | 1/1 D | 2/2 D | 2/2 D | 2/2 D |
| 6×2 | 1/1 R | 1/1 r | 1/1 r | 1/1 D | 1/1 D | 1/1 D | 1/1 D | 1/1 D | 1/1 D | 1/1 D | 1/1 D | 2/2 D |
| 7×2 | 1/1 R | 1/1 r | 1/1 r | 1/1 r | 1/1 r | 1/1 r | 1/1 r | 1/1 D | 1/1 D | 1/1 D | 1/1 D | 1/1 D |
| 8×2 | 1/1 R | 1/1 r | 1/1 r | 1/1 r | 1/1 D | 1/1 D | 1/1 D | 1/1 D | 1/1 D | 1/1 D | 1/1 D | 1/1 D |
| 9×2 | 1/1 R | 1/1 r | 1/1 r | 1/1 r | 1/1 r | 1/1 r | 1/1 r | 1/1 r | 1/1 r | 1/1 D | 1/1 D | 1/1 D |
| 10×2 | 1/1 R | 1/1 r | 1/1 r | 1/1 r | 1/1 r | 1/1 D | 1/1 D | 1/1 D | 1/1 D | 1/1 D | 1/1 D | 1/1 D |
| 3×3 | 1/1 R | 2/1 R | 3/2 r | 2/1 D | 2/1 D | 2/1 D | 2/1 D | 2/1 D | 3/2 D | 3/2 D | 3/2 D | 3/2 D |
| 4×3 | 1/1 R | 1/1 r | 1/1 D | 1/1 D | 2/1 D | 2/1 D | 2/1 D | 2/1 D | 2/1 D | 2/1 D | 2/1 D | 3/2 D |
| 5×3 | 1/1 R | 1/1 r | 1/1 r | 1/1 r | 1/1 r | 2/1 D | 2/1 D | 2/1 D | 2/1 D | 2/1 D | 2/1 D | 2/1 D |
| 6×3 | 1/1 R | 1/1 r | 1/1 R | 1/1 D | 1/1 D | 1/1 D | 1/1 D | 1/1 D | 2/1 D | 2/1 D | 2/1 D | 2/1 D |
| 7×3 | 1/1 R | 1/1 r | 1/1 r | 1/1 r | 1/1 r | 1/1 r | 1/1 r | 1/1 D | 1/1 D | 1/1 D | 2/1 D | 2/1 D |
| 8×3 | 1/1 R | 1/1 r | 1/1 r | 1/1 r | 1/1 D | 1/1 D | 1/1 D | 1/1 D | 1/1 D | 1/1 D | 1/1 D | 2/1 D |
| 9×3 | 1/1 R | 1/1 r | 1/1 r | 1/1 D | 1/1 D | 1/1 D | 1/1 D | 1/1 D | 1/1 D | 1/1 D | 1/1 D | 1/1 D |
| 10×3 | 1/1 R | 1/1 r | 1/1 r | 1/1 r | 1/1 r | 1/1 D | 1/1 D | 1/1 D | 1/1 D | 1/1 D | 1/1 D | 1/1 D |
| 3×4 | 1/1 R | 2/1 r | 3/1 r | 2/1 D | 2/1 D | 2/1 D | 3/1 D | 3/1 D | 3/1 D | 3/2 D? | 4/1 D | 4/2 D |
| 4×4 | 1/1 R | 2/1 r | 2/1 D | 2/1 D | 2/1 D | 2/1 D | 2/1 D | 2/1 D | 2/1 D | 2/1 D | 3/1 D | 3/1 D |
| 5×4 | 1/1 R | 1/1 r | 1/1 r | 1/1 r | 1/1 r | 2/1 D | 2/1 D | 2/1 D | 2/1 D | 2/1 D | 2/1 D | 3/1 D? |
| 6×4 | 1/1 R | 1/1 r | 1/1 R | 1/1 D | 1/1 D | 2/1 D | 2/1 D? | 2/1 D | 2/1 D | 2/1 D | 2/1 D | 2/1 D |
| 7×4 | 1/1 R | 1/1 r | 1/1 r | 1/1 r | 1/1 r | 1/1 r | 1/1 r | 1/1 D | 1/1 D | 2/1 D | 2/1 D | 2/1 D |
| 8×4 | 1/1 R | 1/1 r | 1/1 r | 1/1 R | 1/1 D | 1/1 D | 1/1 D | 1/1 D | 1/1 D | 1/1 D | 2/1 D | 2/1 D |
| 9×4 | 1/1 R | 1/1 r | 1/1 r | 1/1 R | 1/1 D | 1/1 D | 1/1 D | 1/1 D | 1/1 D | 1/1 D | 2/1 D? | 2/1 D |
| 10×4 | 1/1 R | 1/1 r | 1/1 r | 1/1 r | 1/1 r | 1/1 D | 1/1 D | 1/1 D | 1/1 D | 1/1 D | 2/1 D? | 1/1 D |
| 3×5 | 1/1 R | 2/1 r | 3/1 r | 3/1 D | 2/1 R | 2/1 D | 3/1 D | 3/1 D | 3/1 D | 4/1 D | 4/1 D | 4/1 D |
| 4×5 | 1/1 R | 2/1 r | 2/1 r | 2/1 r | 2/1 D | 2/1 D | 2/1 D | 2/1 D | 3/1 D? | 3/1 D | 3/1 D | 3/1 D |
| 5×5 | 1/1 R | 2/1 r | 2/1 r | 2/1 D | 2/1 D | 2/1 D | 2/1 D | 2/1 D | 2/1 D | 2/1 D | 2/1 D | 2/1 D |
| 6×5 | 1/1 R | 1/1 r | 1/1 D | 2/1 D | 2/1 D | 2/1 D | 2/1 D? | 2/1 D | 2/1 D | 2/1 D | 3/1 D? | 3/1 D? |
| 7×5 | 1/1 R | 1/1 r | 1/1 r | 1/1 r | 1/1 r | 1/1 r | 1/1 r | 2/1 D? | 2/1 D | 2/1 D | 2/1 D | 2/1 D |
| 8×5 | 1/1 R | 1/1 r | 1/1 r | 1/1 r | 1/1 R | 1/1 D | 1/1 D | 1/1 D | 2/1 D? | 2/1 D | 2/1 D | 2/1 D |
| 9×5 | 1/1 R | 1/1 r | 1/1 r | 1/1 r | 1/1 R | 1/1 D | 1/1 D | 1/1 D | 1/1 D | 2/1 D? | 2/1 D? | 2/1 D |
| 10×5 | 1/1 R | 1/1 r | 1/1 r | 1/1 r | 1/1 R | 1/1 D | 1/1 D | 1/1 D | 2/1 D? | 2/1 D? | 2/1 D? | 2/1 D? |

### Zero-repeat horizon: largest B with nobody sharing a pair twice

| M×K | NZ rule | best rule | any draw (found) | social-golfer max (known / proven) |
|---|---|---|---|---|
| 3×2 | 3 | 3 | 5 | 5 / 5 |
| 4×2 | 2 | 2 | 7 | 7 / 7 |
| 5×2 | 5 | 5 | 9 | 9 / 9 |
| 6×2 | 3 | 3 | 11 | 11 / 11 |
| 7×2 | 7 | 7 | 12 | 13 / 13 |
| 8×2 | 4 | 4 | 12 | 15 / 15 |
| 9×2 | 9 | 9 | 12 | 17 / 17 |
| 10×2 | 5 | 5 | 12 | 19 / 19 |
| 3×3 | 1 | 1 | 1 | 4 / 4 |
| 4×3 | 1 | 2 | 4 | 4 / 4 |
| 5×3 | 1 | 5 | 5 | 7 / 7 |
| 6×3 | 1 | 3 | 8 | 8 / 8 |
| 7×3 | 1 | 7 | 10 | 10 / 10 |
| 8×3 | 1 | 4 | 11 | 11 / 11 |
| 9×3 | 1 | 3 | 12 | 13 / 13 |
| 10×3 | 1 | 5 | 12 | 14 / 14 |
| 3×4 | 1 | 1 | 1 | 1 / 1 |
| 4×4 | 1 | 1 | 1 | 5 / 5 |
| 5×4 | 1 | 5 | 5 | 5 / 5 |
| 6×4 | 1 | 3 | 5 | 7 / 7 |
| 7×4 | 1 | 7 | 9 | 9 / 9 |
| 8×4 | 1 | 4 | 10 | 10 / 10 |
| 9×4 | 1 | 4 | 10 | 11 / 11 |
| 10×4 | 1 | 5 | 12 | 13 / 13 |
| 3×5 | 1 | 1 | 1 | 1 / 1 |
| 4×5 | 1 | 1 | 1 | 1 / 1 |
| 5×5 | 1 | 1 | 1 | 6 / 6 |
| 6×5 | 1 | 2 | 3 | 6 / 7 |
| 7×5 | 1 | 7 | 7 | 7 / 8 |
| 8×5 | 1 | 5 | 8 | 8 / 9 |
| 9×5 | 1 | 5 | 9 | 9 / 11 |
| 10×5 | 1 | 5 | 8 | 9 / 12 |

### NZ rule versus best, g=2 (B = 3, 4, 5, 6 ⇒ N = 6, 8, 10, 12 games)

Cells: max meetings / max ordered follows / repeated meetings (couple-blocks beyond the first).

| M×K | NZ B=3 | best B=3 | NZ B=4 | best B=4 | NZ B=5 | best B=5 | NZ B=6 | best B=6 |
|---|---|---|---|---|---|---|---|---|
| 3×2 | 1/1/0 | 1/1/0 | 2/2/3 | 1/1/0 | 2/2/6 | 1/1/0 | 2/2/9 | 2/2/3 |
| 4×2 | 2/2/4 | 1/1/0 | 2/2/8 | 1/1/0 | 3/3/12 | 1/1/0 | 3/3/16 | 1/1/0 |
| 5×2 | 1/1/0 | 1/1/0 | 1/1/0 | 1/1/0 | 1/1/0 | 1/1/0 | 2/2/5 | 1/1/0 |
| 6×2 | 1/1/0 | 1/1/0 | 2/2/6 | 1/1/0 | 2/2/12 | 1/1/0 | 2/2/18 | 1/1/0 |
| 7×2 | 1/1/0 | 1/1/0 | 1/1/0 | 1/1/0 | 1/1/0 | 1/1/0 | 1/1/0 | 1/1/0 |
| 8×2 | 1/1/0 | 1/1/0 | 1/1/0 | 1/1/0 | 2/2/8 | 1/1/0 | 2/2/16 | 1/1/0 |
| 9×2 | 1/1/0 | 1/1/0 | 1/1/0 | 1/1/0 | 1/1/0 | 1/1/0 | 1/1/0 | 1/1/0 |
| 10×2 | 1/1/0 | 1/1/0 | 1/1/0 | 1/1/0 | 1/1/0 | 1/1/0 | 2/2/10 | 1/1/0 |
| 3×3 | 3/3/6 | 3/2/6 | 4/4/15 | 2/1/9 | 5/5/24 | 2/1/12 | 6/6/33 | 2/1/27 |
| 4×3 | 3/3/16 | 1/1/0 | 4/4/28 | 1/1/0 | 5/5/40 | 2/1/3 | 6/6/52 | 2/1/7 |
| 5×3 | 3/3/10 | 1/1/0 | 4/4/15 | 1/1/0 | 5/5/20 | 1/1/0 | 6/6/35 | 2/1/1 |
| 6×3 | 3/3/12 | 1/1/0 | 4/4/30 | 1/1/0 | 5/5/48 | 1/1/0 | 6/6/66 | 1/1/0 |
| 7×3 | 3/3/14 | 1/1/0 | 4/4/21 | 1/1/0 | 5/5/28 | 1/1/0 | 6/6/35 | 1/1/0 |
| 8×3 | 3/3/16 | 1/1/0 | 4/4/24 | 1/1/0 | 5/5/48 | 1/1/0 | 6/6/72 | 1/1/0 |
| 9×3 | 3/3/18 | 1/1/0 | 4/4/27 | 1/1/0 | 5/5/36 | 1/1/0 | 6/6/45 | 1/1/0 |
| 10×3 | 3/3/20 | 1/1/0 | 4/4/30 | 1/1/0 | 5/5/40 | 1/1/0 | 6/6/70 | 1/1/0 |
| 3×4 | 3/3/12 | 3/1/12 | 4/4/30 | 2/1/24 | 5/5/48 | 2/1/36 | 6/6/66 | 2/1/54 |
| 4×4 | 3/3/32 | 2/1/12 | 4/4/56 | 2/1/24 | 5/5/80 | 2/1/24 | 6/6/104 | 2/1/29 |
| 5×4 | 3/3/20 | 1/1/0 | 4/4/30 | 1/1/0 | 5/5/40 | 1/1/0 | 6/6/70 | 2/1/6 |
| 6×4 | 3/3/24 | 1/1/0 | 4/4/60 | 1/1/0 | 5/5/96 | 1/1/0 | 6/6/132 | 2/1/17 |
| 7×4 | 3/3/28 | 1/1/0 | 4/4/42 | 1/1/0 | 5/5/56 | 1/1/0 | 6/6/70 | 1/1/0 |
| 8×4 | 3/3/32 | 1/1/0 | 4/4/48 | 1/1/0 | 5/5/96 | 1/1/0 | 6/6/144 | 1/1/0 |
| 9×4 | 3/3/36 | 1/1/0 | 4/4/54 | 1/1/0 | 5/5/72 | 1/1/0 | 6/6/90 | 1/1/0 |
| 10×4 | 3/3/40 | 1/1/0 | 4/4/60 | 1/1/0 | 5/5/80 | 1/1/0 | 6/6/140 | 1/1/0 |
| 3×5 | 3/3/24 | 3/1/24 | 4/4/54 | 3/1/34 | 5/5/84 | 2/1/60 | 6/6/114 | 2/1/90 |
| 4×5 | 3/3/56 | 2/1/24 | 4/4/96 | 2/1/48 | 5/5/136 | 2/1/60 | 6/6/176 | 2/1/80 |
| 5×5 | 3/3/40 | 2/1/15 | 4/4/60 | 2/1/30 | 5/5/80 | 2/1/89 | 6/6/130 | 2/1/52 |
| 6×5 | 3/3/48 | 1/1/0 | 4/4/108 | 2/1/6 | 5/5/168 | 2/1/22 | 6/6/228 | 2/1/41 |
| 7×5 | 3/3/56 | 1/1/0 | 4/4/84 | 1/1/0 | 5/5/112 | 1/1/0 | 6/6/140 | 1/1/0 |
| 8×5 | 3/3/64 | 1/1/0 | 4/4/96 | 1/1/0 | 5/5/176 | 1/1/0 | 6/6/256 | 1/1/0 |
| 9×5 | 3/3/72 | 1/1/0 | 4/4/108 | 1/1/0 | 5/5/144 | 1/1/0 | 6/6/180 | 1/1/0 |
| 10×5 | 3/3/80 | 1/1/0 | 4/4/120 | 1/1/0 | 5/5/160 | 1/1/0 | 6/6/260 | 1/1/0 |

### Recommended for g = 2 (B = 3..6), K = 2, 3, 4

Per cell: **R** = a movement rule is as good as the best balanced draw found (on balance + all mixing fields); **D a/b (rule c/d)** = use the explicit draw from schemes.json (max meet/max follow a/b; the best lane-pair-balanced rule only manages c/d).  The rules column gives one rule in plain words covering the R cells.

| M×K | B=3 | B=4 | B=5 | B=6 | rule for the R cells |
|---|---|---|---|---|---|
| 3×2 | R | D 1/1 (rule 2/2) | D 1/1 (rule 2/2) | D 2/2 (rule 2/2) | 1st (left lane): move 1 pair left, keep position; 2nd (right lane): move 1 pair right, keep position |
| 4×2 | D 1/1 (rule 2/2) | D 1/1 (rule 2/2) | D 1/1 (rule 3/3) | D 1/1 (rule 3/3) |  |
| 5×2 | R | R | R | D 1/1 (rule 2/2) | 1st (left lane): move 1 pair left, keep position; 2nd (right lane): move 1 pair right, keep position |
| 6×2 | R | D 1/1 (rule 2/2) | D 1/1 (rule 2/2) | D 1/1 (rule 2/2) | 1st (left lane): move 2 pairs right, keep position; 2nd (right lane): move 1 pair right, keep position |
| 7×2 | R | R | R | R | 1st (left lane): move 1 pair left, keep position; 2nd (right lane): move 1 pair right, keep position |
| 8×2 | R | R | D 1/1 (rule 2/2) | D 1/1 (rule 2/2) | 1st (left lane): move 2 pairs right, keep position; 2nd (right lane): move 1 pair right, keep position |
| 9×2 | R | R | R | R | 1st (left lane): move 1 pair left, keep position; 2nd (right lane): move 1 pair right, keep position |
| 10×2 | R | R | R | D 1/1 (rule 2/2) | 1st (left lane): move 2 pairs right, keep position; 2nd (right lane): move 1 pair right, keep position |
| 3×3 | R | D 2/1 (rule 3/3) | D 2/1 (rule 3/3) | D 2/1 (rule 3/3) | 1st (left lane): move 1 pair left, keep position; 2nd (right lane): move 1 pair right, bowl 3rd (left lane); 3rd (left lane): move 1 pair right, bowl 2nd (right lane) |
| 4×3 | D 1/1 (rule 2/2) | D 1/1 (rule 4/2) | D 2/1 (rule 3/3) | D 2/1 (rule 2/2) |  |
| 5×3 | R | R | R | D 2/1 (rule 2/2) | 1st (left lane): move 1 pair left, keep position; 2nd (right lane): move 2 pairs right, keep position; 3rd (left lane): move 1 pair right, keep position |
| 6×3 | R | D 1/1 (rule 2/2) | D 1/1 (rule 3/3) | D 1/1 (rule 3/3) | 1st (left lane): move 3 pairs right, bowl 2nd (right lane); 2nd (right lane): move 2 pairs right, bowl 3rd (left lane); 3rd (left lane): move 1 pair right, bowl 1st (left lane) |
| 7×3 | R | R | R | R | 1st (left lane): move 1 pair left, keep position; 2nd (right lane): move 2 pairs right, keep position; 3rd (left lane): move 1 pair right, keep position |
| 8×3 | R | R | D 1/1 (rule 2/2) | D 1/1 (rule 2/2) | 1st (left lane): move 1 pair left, keep position; 2nd (right lane): move 2 pairs right, keep position; 3rd (left lane): move 1 pair right, keep position |
| 9×3 | R | D 1/1 (rule 2/2) | D 1/1 (rule 2/2) | D 1/1 (rule 2/2) | 1st (left lane): move 1 pair left, keep position; 2nd (right lane): move 3 pairs right, keep position; 3rd (left lane): move 1 pair right, keep position |
| 10×3 | R | R | R | D 1/1 (rule 2/2) | 1st (left lane): move 1 pair left, keep position; 2nd (right lane): move 2 pairs right, keep position; 3rd (left lane): move 1 pair right, keep position |
| 3×4 | R | D 2/1 (rule 2/1) | D 2/1 (rule 3/2) | D 2/1 (rule 3/2) | 1st (left lane): move 1 pair left, bowl 2nd (right lane); 2nd (right lane): move 1 pair left, bowl 1st (left lane); 3rd (left lane): move 1 pair right, bowl 4th (right lane); 4th (right lane): move 1 pair right, bowl 3rd (left lane) |
| 4×4 | D 2/1 (rule 2/1) | D 2/1 (rule 2/1) | D 2/1 (rule 3/1) | D 2/1 (rule 3/1) |  |
| 5×4 | R | R | R | D 2/1 (rule 2/2) | 1st (left lane): move 1 pair left, keep position; 2nd (right lane): move 2 pairs left, keep position; 3rd (left lane): move 2 pairs right, keep position; 4th (right lane): move 1 pair right, keep position |
| 6×4 | R | D 1/1 (rule 2/1) | D 1/1 (rule 3/2) | D 2/1 (rule 3/2) | 1st (left lane): move 3 pairs right, bowl 2nd (right lane); 2nd (right lane): move 1 pair left, bowl 3rd (left lane); 3rd (left lane): move 2 pairs right, bowl 4th (right lane); 4th (right lane): move 1 pair right, bowl 1st (left lane) |
| 7×4 | R | R | R | R | 1st (left lane): move 1 pair left, keep position; 2nd (right lane): move 2 pairs left, keep position; 3rd (left lane): move 2 pairs right, keep position; 4th (right lane): move 1 pair right, keep position |
| 8×4 | R | R | D 1/1 (rule 2/2) | D 1/1 (rule 2/2) | 1st (left lane): move 2 pairs left, bowl 2nd (right lane); 2nd (right lane): move 1 pair left, bowl 3rd (left lane); 3rd (left lane): move 2 pairs right, bowl 4th (right lane); 4th (right lane): move 1 pair right, bowl 1st (left lane) |
| 9×4 | R | R | D 1/1 (rule 2/1) | D 1/1 (rule 2/1) | 1st (left lane): move 2 pairs left, bowl 2nd (right lane); 2nd (right lane): move 1 pair left, bowl 3rd (left lane); 3rd (left lane): move 2 pairs right, bowl 4th (right lane); 4th (right lane): move 1 pair right, bowl 1st (left lane) |
| 10×4 | R | R | R | D 1/1 (rule 2/2) | 1st (left lane): move 1 pair left, keep position; 2nd (right lane): move 2 pairs left, keep position; 3rd (left lane): move 2 pairs right, keep position; 4th (right lane): move 1 pair right, keep position |

### Universal rules (one rule, optimal among rules for every B up to the limit)

| M×K | optimal among rules for B ≤ | rule |
|---|---|---|
| 3×2 | 12 | 1st (left lane): move 1 pair left, keep position; 2nd (right lane): move 1 pair right, keep position |
| 4×2 | 2 | 1st (left lane): move 2 pairs right, keep position; 2nd (right lane): move 1 pair right, keep position |
| 5×2 | 12 | 1st (left lane): move 1 pair left, keep position; 2nd (right lane): move 1 pair right, keep position |
| 6×2 | 3 | 1st (left lane): move 2 pairs right, keep position; 2nd (right lane): move 1 pair right, keep position |
| 7×2 | 12 | 1st (left lane): move 1 pair left, keep position; 2nd (right lane): move 1 pair right, keep position |
| 8×2 | 4 | 1st (left lane): move 2 pairs right, keep position; 2nd (right lane): move 1 pair right, keep position |
| 9×2 | 12 | 1st (left lane): move 1 pair left, keep position; 2nd (right lane): move 1 pair right, keep position |
| 10×2 | 5 | 1st (left lane): move 2 pairs right, keep position; 2nd (right lane): move 1 pair right, keep position |
| 3×3 | 1 | 1st (left lane): move 1 pair left, keep position; 2nd (right lane): move 1 pair right, keep position; 3rd (left lane): stay on the pair, keep position |
| 4×3 | 3 | 1st (left lane): move 1 pair left, keep position; 2nd (right lane): move 2 pairs right, bowl 3rd (left lane); 3rd (left lane): move 1 pair right, bowl 2nd (right lane) |
| 5×3 | 12 | 1st (left lane): move 1 pair left, keep position; 2nd (right lane): move 2 pairs right, keep position; 3rd (left lane): move 1 pair right, keep position |
| 6×3 | 2 | 1st (left lane): move 3 pairs right, keep position; 2nd (right lane): move 2 pairs right, keep position; 3rd (left lane): move 1 pair right, keep position |
| 7×3 | 12 | 1st (left lane): move 1 pair left, keep position; 2nd (right lane): move 2 pairs right, keep position; 3rd (left lane): move 1 pair right, keep position |
| 8×3 | 4 | 1st (left lane): move 1 pair left, keep position; 2nd (right lane): move 2 pairs right, keep position; 3rd (left lane): move 1 pair right, keep position |
| 9×3 | 3 | 1st (left lane): move 1 pair left, keep position; 2nd (right lane): move 3 pairs right, keep position; 3rd (left lane): move 1 pair right, keep position |
| 10×3 | 5 | 1st (left lane): move 1 pair left, keep position; 2nd (right lane): move 2 pairs right, keep position; 3rd (left lane): move 1 pair right, keep position |
| 3×4 | 1 | 1st (left lane): move 1 pair left, bowl 2nd (right lane); 2nd (right lane): move 1 pair right, bowl 3rd (left lane); 3rd (left lane): stay on the pair, bowl 4th (right lane); 4th (right lane): stay on the pair, bowl 1st (left lane) |
| 4×4 | 2 | 1st (left lane): move 2 pairs right, keep position; 2nd (right lane): move 1 pair left, bowl 3rd (left lane); 3rd (left lane): move 2 pairs right, bowl 2nd (right lane); 4th (right lane): move 1 pair right, keep position |
| 5×4 | 12 | 1st (left lane): move 1 pair left, keep position; 2nd (right lane): move 2 pairs left, keep position; 3rd (left lane): move 2 pairs right, keep position; 4th (right lane): move 1 pair right, keep position |
| 6×4 | 2 | 1st (left lane): move 1 pair left, keep position; 2nd (right lane): move 2 pairs left, keep position; 3rd (left lane): move 2 pairs right, bowl 4th (right lane); 4th (right lane): move 1 pair right, bowl 3rd (left lane) |
| 7×4 | 12 | 1st (left lane): move 1 pair left, keep position; 2nd (right lane): move 2 pairs left, keep position; 3rd (left lane): move 2 pairs right, keep position; 4th (right lane): move 1 pair right, keep position |
| 8×4 | 2 | 1st (left lane): move 1 pair left, keep position; 2nd (right lane): move 2 pairs left, keep position; 3rd (left lane): move 2 pairs right, bowl 4th (right lane); 4th (right lane): move 1 pair right, bowl 3rd (left lane) |
| 9×4 | 3 | 1st (left lane): move 1 pair left, keep position; 2nd (right lane): move 3 pairs right, keep position; 3rd (left lane): move 2 pairs right, keep position; 4th (right lane): move 1 pair right, keep position |
| 10×4 | 2 | 1st (left lane): move 2 pairs left, keep position; 2nd (right lane): move 3 pairs left, keep position; 3rd (left lane): move 2 pairs right, bowl 4th (right lane); 4th (right lane): move 1 pair right, bowl 3rd (left lane) |
| 3×5 | 1 | 1st (left lane): move 1 pair right, keep position; 2nd (right lane): move 1 pair left, bowl 3rd (left lane); 3rd (left lane): move 1 pair right, bowl 4th (right lane); 4th (right lane): stay on the pair, bowl 5th (left lane); 5th (left lane): stay on the pair, bowl 2nd (right lane) |
| 4×5 | 1 | 1st (left lane): move 2 pairs right, bowl 2nd (right lane); 2nd (right lane): stay on the pair, bowl 3rd (left lane); 3rd (left lane): move 1 pair left, bowl 4th (right lane); 4th (right lane): move 1 pair right, bowl 5th (left lane); 5th (left lane): stay on the pair, bowl 1st (left lane) |
| 5×5 | 1 | 1st (left lane): move 1 pair left, keep position; 2nd (right lane): move 2 pairs left, keep position; 3rd (left lane): move 2 pairs right, keep position; 4th (right lane): move 1 pair right, keep position; 5th (left lane): stay on the pair, keep position |
| 6×5 | 1 | 1st (left lane): move 2 pairs left, keep position; 2nd (right lane): move 1 pair left, bowl 3rd (left lane); 3rd (left lane): move 1 pair right, bowl 2nd (right lane); 4th (right lane): move 1 pair right, bowl 5th (left lane); 5th (left lane): stay on the pair, bowl 4th (right lane) |
| 7×5 | 12 | 1st (left lane): move 1 pair left, keep position; 2nd (right lane): move 2 pairs left, keep position; 3rd (left lane): move 3 pairs right, keep position; 4th (right lane): move 2 pairs right, keep position; 5th (left lane): move 1 pair right, keep position |
| 8×5 | 2 | 1st (left lane): move 1 pair left, keep position; 2nd (right lane): move 2 pairs left, keep position; 3rd (left lane): move 3 pairs left, keep position; 4th (right lane): move 2 pairs right, bowl 5th (left lane); 5th (left lane): move 1 pair right, bowl 4th (right lane) |
| 9×5 | 3 | 1st (left lane): move 1 pair left, keep position; 2nd (right lane): move 2 pairs left, keep position; 3rd (left lane): move 3 pairs right, keep position; 4th (right lane): move 2 pairs right, keep position; 5th (left lane): move 1 pair right, keep position |
| 10×5 | 2 | 1st (left lane): move 1 pair left, keep position; 2nd (right lane): move 2 pairs left, keep position; 3rd (left lane): move 1 pair right, keep position; 4th (right lane): move 3 pairs right, bowl 5th (left lane); 5th (left lane): move 2 pairs right, bowl 4th (right lane) |

### Where lane-pair balance forces worse mixing than the unconstrained best found

Mixing tuple = (max meet, max follow, repeats, follow repeats, max unordered follow, unordered follow repeats, -min meet).

- 3×3 B=2: balanced [2, 1, 3, 0, 2, 3, 0] vs unconstrained [1, 1, 0, 0, 1, 0, 0]
- 3×3 B=3: balanced [3, 2, 6, 3, 3, 6, 0] vs unconstrained [1, 1, 0, 0, 1, 0, 0]
- 3×3 B=4: balanced [2, 1, 9, 0, 2, 9, 0] vs unconstrained [1, 1, 0, 0, 1, 0, -1]
- 3×3 B=5: balanced [2, 1, 12, 0, 2, 12, 0] vs unconstrained [2, 1, 9, 0, 2, 9, -1]
- 3×3 B=6: balanced [2, 1, 27, 0, 2, 27, 0] vs unconstrained [2, 1, 18, 0, 2, 18, -1]
- 4×3 B=12: balanced [3, 2, 78, 14, 3, 78, -2] vs unconstrained [3, 2, 78, 13, 3, 78, -2]
- 5×3 B=6: balanced [2, 1, 1, 0, 2, 1, 0] vs unconstrained [1, 1, 0, 0, 1, 0, 0]
- 5×3 B=7: balanced [2, 1, 5, 0, 2, 5, 0] vs unconstrained [1, 1, 0, 0, 1, 0, -1]
- 7×3 B=12: balanced [2, 1, 43, 0, 2, 43, 0] vs unconstrained [2, 1, 42, 0, 2, 42, -1]
- 3×4 B=2: balanced [2, 1, 6, 0, 1, 0, 0] vs unconstrained [2, 1, 3, 0, 1, 0, 0]
- 3×4 B=3: balanced [3, 1, 12, 0, 1, 0, 0] vs unconstrained [2, 1, 9, 0, 1, 0, 0]
- 3×4 B=4: balanced [2, 1, 24, 0, 2, 2, 0] vs unconstrained [2, 1, 18, 0, 2, 2, 0]
- 3×4 B=5: balanced [2, 1, 36, 0, 2, 8, 0] vs unconstrained [2, 1, 30, 0, 2, 6, 0]
- 3×4 B=6: balanced [2, 1, 54, 0, 2, 18, 0] vs unconstrained [2, 1, 45, 0, 2, 9, 0]
- 3×4 B=8: balanced [3, 1, 78, 0, 2, 30, -1] vs unconstrained [3, 1, 78, 0, 2, 30, -2]
- 3×4 B=10: balanced [3, 2, 114, 5, 3, 55, -2] vs unconstrained [3, 2, 114, 3, 3, 54, -2]
- 3×4 B=11: balanced [4, 1, 132, 0, 2, 66, -2] vs unconstrained [3, 2, 132, 8, 3, 66, -3]
- 3×4 B=12: balanced [4, 2, 150, 12, 3, 78, -2] vs unconstrained [4, 2, 150, 12, 3, 78, -3]
- 4×4 B=2: balanced [2, 1, 4, 0, 1, 0, 0] vs unconstrained [1, 1, 0, 0, 1, 0, 0]
- 4×4 B=3: balanced [2, 1, 12, 0, 1, 0, 0] vs unconstrained [1, 1, 0, 0, 1, 0, 0]
- 4×4 B=4: balanced [2, 1, 24, 0, 2, 8, 0] vs unconstrained [1, 1, 0, 0, 1, 0, 0]
- 4×4 B=5: balanced [2, 1, 24, 0, 2, 1, 0] vs unconstrained [1, 1, 0, 0, 1, 0, -1]
- 4×4 B=6: balanced [2, 1, 29, 0, 2, 1, 0] vs unconstrained [2, 1, 24, 0, 2, 2, -1]
- 4×4 B=7: balanced [2, 1, 50, 0, 2, 6, 0] vs unconstrained [2, 1, 48, 0, 2, 5, -1]
- 4×4 B=9: balanced [2, 1, 96, 0, 2, 43, -1] vs unconstrained [2, 1, 96, 0, 2, 24, -1]
- 4×4 B=10: balanced [2, 1, 120, 0, 2, 48, -2] vs unconstrained [2, 1, 120, 0, 2, 40, -2]
- 4×4 B=11: balanced [3, 1, 144, 0, 2, 56, -1] vs unconstrained [3, 1, 144, 0, 2, 56, -2]
- 5×4 B=8: balanced [2, 1, 52, 0, 2, 2, 0] vs unconstrained [2, 1, 50, 0, 2, 2, -1]
- 5×4 B=9: balanced [2, 1, 83, 0, 2, 10, 0] vs unconstrained [2, 1, 80, 0, 2, 8, -1]
- 5×4 B=10: balanced [2, 1, 110, 0, 2, 33, -1] vs unconstrained [2, 1, 110, 0, 2, 17, -1]
- 5×4 B=11: balanced [2, 1, 140, 0, 2, 37, -1] vs unconstrained [2, 1, 140, 0, 2, 32, -1]
- 6×4 B=6: balanced [2, 1, 17, 0, 1, 0, 0] vs unconstrained [2, 1, 1, 0, 1, 0, 0]
- 6×4 B=7: balanced [2, 1, 19, 0, 1, 0, 0] vs unconstrained [2, 1, 8, 0, 1, 0, 0]
- 6×4 B=8: balanced [2, 1, 34, 0, 1, 0, 0] vs unconstrained [2, 1, 24, 0, 1, 0, 0]
- 6×4 B=9: balanced [2, 1, 57, 0, 1, 0, 0] vs unconstrained [2, 1, 49, 0, 1, 0, 0]
- 6×4 B=10: balanced [2, 1, 91, 0, 2, 4, 0] vs unconstrained [2, 1, 84, 0, 2, 3, -1]
- 6×4 B=11: balanced [2, 1, 126, 0, 2, 17, 0] vs unconstrained [2, 1, 120, 0, 2, 13, -1]
- 6×4 B=12: balanced [2, 1, 160, 0, 2, 25, 0] vs unconstrained [2, 1, 156, 0, 2, 26, -1]
- 7×4 B=10: balanced [2, 1, 59, 0, 2, 2, 0] vs unconstrained [2, 1, 50, 0, 1, 0, 0]
- 7×4 B=11: balanced [2, 1, 91, 0, 2, 3, 0] vs unconstrained [2, 1, 84, 0, 1, 0, -1]
- 7×4 B=12: balanced [2, 1, 134, 0, 2, 11, 0] vs unconstrained [2, 1, 126, 0, 2, 5, -1]
- 9×4 B=11: balanced [2, 1, 47, 0, 1, 0, 0] vs unconstrained [2, 1, 23, 0, 1, 0, 0]
- 9×4 B=12: balanced [2, 1, 59, 0, 1, 0, 0] vs unconstrained [2, 1, 46, 0, 1, 0, 0]
- 10×4 B=11: balanced [2, 1, 10, 0, 1, 0, 0] vs unconstrained [2, 1, 9, 0, 1, 0, 0]
- 3×5 B=2: balanced [2, 1, 12, 0, 1, 0, 0] vs unconstrained [2, 1, 6, 0, 1, 0, 0]
- 3×5 B=3: balanced [3, 1, 24, 0, 1, 0, 0] vs unconstrained [2, 1, 18, 0, 1, 0, 0]
- 3×5 B=4: balanced [3, 1, 34, 0, 1, 0, 0] vs unconstrained [2, 1, 36, 0, 1, 0, 0]
- 3×5 B=9: balanced [3, 1, 174, 0, 2, 39, 0] vs unconstrained [3, 1, 165, 0, 2, 30, -1]
- 3×5 B=11: balanced [4, 1, 225, 0, 2, 61, -2] vs unconstrained [4, 1, 225, 0, 2, 60, -2]
- 4×5 B=2: balanced [2, 1, 8, 0, 1, 0, 0] vs unconstrained [2, 1, 4, 0, 1, 0, 0]
- 4×5 B=3: balanced [2, 1, 24, 0, 1, 0, 0] vs unconstrained [2, 1, 12, 0, 1, 0, 0]
- 4×5 B=4: balanced [2, 1, 48, 0, 1, 0, 0] vs unconstrained [2, 1, 24, 0, 1, 0, 0]
- 4×5 B=5: balanced [2, 1, 60, 0, 1, 0, 0] vs unconstrained [2, 1, 40, 0, 1, 0, 0]
- 4×5 B=6: balanced [2, 1, 80, 0, 1, 0, 0] vs unconstrained [2, 1, 60, 0, 1, 0, 0]
- 4×5 B=7: balanced [2, 1, 120, 0, 1, 0, 0] vs unconstrained [2, 1, 91, 0, 1, 0, 0]
- 4×5 B=9: balanced [3, 1, 170, 0, 2, 3, -1] vs unconstrained [3, 1, 170, 0, 2, 1, -1]
- 4×5 B=12: balanced [3, 1, 294, 0, 2, 54, 0] vs unconstrained [3, 1, 290, 0, 2, 50, -1]
- 5×5 B=2: balanced [2, 1, 5, 0, 1, 0, 0] vs unconstrained [1, 1, 0, 0, 1, 0, 0]
- 5×5 B=3: balanced [2, 1, 15, 0, 1, 0, 0] vs unconstrained [1, 1, 0, 0, 1, 0, 0]
- 5×5 B=4: balanced [2, 1, 30, 0, 1, 0, 0] vs unconstrained [1, 1, 0, 0, 1, 0, 0]
- 5×5 B=5: balanced [2, 1, 89, 0, 1, 0, 0] vs unconstrained [1, 1, 0, 0, 1, 0, 0]
- 5×5 B=6: balanced [2, 1, 52, 0, 1, 0, 0] vs unconstrained [1, 1, 0, 0, 1, 0, -1]
- 5×5 B=7: balanced [2, 1, 73, 0, 1, 0, 0] vs unconstrained [2, 1, 50, 0, 1, 0, -1]
- 5×5 B=8: balanced [2, 1, 111, 0, 1, 0, 0] vs unconstrained [2, 1, 101, 0, 1, 0, 0]
- 6×5 B=4: balanced [2, 1, 6, 0, 1, 0, 0] vs unconstrained [1, 1, 0, 0, 1, 0, 0]
- 6×5 B=5: balanced [2, 1, 22, 0, 1, 0, 0] vs unconstrained [1, 1, 0, 0, 1, 0, 0]
- 6×5 B=6: balanced [2, 1, 41, 0, 1, 0, 0] vs unconstrained [2, 1, 6, 0, 1, 0, 0]
- 6×5 B=7: balanced [2, 1, 51, 0, 1, 0, 0] vs unconstrained [2, 1, 33, 0, 1, 0, 0]
- 6×5 B=8: balanced [2, 1, 83, 0, 1, 0, 0] vs unconstrained [2, 1, 65, 0, 1, 0, 0]
- 6×5 B=9: balanced [2, 1, 124, 0, 1, 0, 0] vs unconstrained [2, 1, 110, 0, 1, 0, 0]
- 6×5 B=10: balanced [2, 1, 182, 0, 1, 0, 0] vs unconstrained [2, 1, 166, 0, 1, 0, 0]
- 6×5 B=11: balanced [3, 1, 228, 0, 1, 0, 0] vs unconstrained [2, 1, 225, 0, 1, 0, -1]
- 6×5 B=12: balanced [3, 1, 289, 0, 1, 0, 0] vs unconstrained [3, 1, 287, 0, 1, 0, 0]
- 7×5 B=10: balanced [2, 1, 150, 0, 1, 0, 0] vs unconstrained [2, 1, 122, 0, 1, 0, 0]
- 7×5 B=11: balanced [2, 1, 280, 0, 2, 41, 0] vs unconstrained [2, 1, 180, 0, 1, 0, 0]
- 7×5 B=12: balanced [2, 1, 350, 0, 2, 63, 0] vs unconstrained [2, 1, 247, 0, 1, 0, 0]
- 8×5 B=9: balanced [2, 1, 96, 0, 1, 0, 0] vs unconstrained [2, 1, 46, 0, 1, 0, 0]
- 8×5 B=10: balanced [2, 1, 121, 0, 1, 0, 0] vs unconstrained [2, 1, 84, 0, 1, 0, 0]
- 8×5 B=11: balanced [2, 1, 169, 0, 1, 0, 0] vs unconstrained [2, 1, 133, 0, 1, 0, 0]
- 8×5 B=12: balanced [2, 1, 228, 0, 1, 0, 0] vs unconstrained [2, 1, 194, 0, 1, 0, 0]
- 9×5 B=10: balanced [2, 1, 119, 0, 1, 0, 0] vs unconstrained [2, 1, 52, 0, 1, 0, 0]
- 9×5 B=11: balanced [2, 1, 130, 0, 1, 0, 0] vs unconstrained [2, 1, 92, 0, 1, 0, 0]
- 9×5 B=12: balanced [2, 1, 186, 0, 1, 0, 0] vs unconstrained [2, 1, 141, 0, 1, 0, 0]
- 10×5 B=9: balanced [2, 1, 82, 0, 1, 0, 0] vs unconstrained [2, 1, 10, 0, 1, 0, 0]
- 10×5 B=10: balanced [2, 1, 139, 0, 1, 0, 0] vs unconstrained [2, 1, 30, 0, 1, 0, 0]
- 10×5 B=11: balanced [2, 1, 145, 0, 1, 0, 0] vs unconstrained [2, 1, 59, 0, 1, 0, 0]
- 10×5 B=12: balanced [2, 1, 168, 0, 1, 0, 0] vs unconstrained [2, 1, 101, 0, 1, 0, 0]

### Open: max meetings or max follows not proven optimal

Tuple = (pair_spread, max_meet, max_follow, repeats, follow_repeats, max_ufollow, ufollow_repeats, -min_meet); bound = simple counting bound, or z3 where run.

- 3×4 B=10: best [1, 3, 2, 114, 5, 3, 55, -2] vs bound [1, 3, 1, 114, 0, 2, 54, -2] (first gap: max_follow)
- 5×4 B=12: best [1, 3, 1, 170, 0, 2, 50, -1] vs bound [1, 2, 1, 170, 0, 2, 50, -1] (first gap: max_meet)
- 6×4 B=7: best [1, 2, 1, 19, 0, 1, 0, 0] vs bound [1, 1, 1, 0, 0, 1, 0, 0] (first gap: max_meet)
- 9×4 B=11: best [1, 2, 1, 47, 0, 1, 0, 0] vs bound [1, 1, 1, 0, 0, 1, 0, 0] (first gap: max_meet)
- 10×4 B=11: best [1, 2, 1, 10, 0, 1, 0, 0] vs bound [1, 1, 1, 0, 0, 1, 0, 0] (first gap: max_meet)
- 4×5 B=9: best [1, 3, 1, 170, 0, 2, 3, -1] vs bound [1, 2, 1, 170, 0, 1, 0, -1] (first gap: max_meet)
- 6×5 B=7: best [1, 2, 1, 51, 0, 1, 0, 0] vs bound [1, 1, 1, 0, 0, 1, 0, 0] (first gap: max_meet)
- 6×5 B=11: best [1, 3, 1, 228, 0, 1, 0, 0] vs bound [1, 2, 1, 225, 0, 1, 0, -1] (first gap: max_meet)
- 6×5 B=12: best [0, 3, 1, 289, 0, 1, 0, 0] vs bound [0, 2, 1, 285, 0, 1, 0, -1] (first gap: max_meet)
- 7×5 B=8: best [1, 2, 1, 16, 0, 1, 0, 0] vs bound [1, 1, 1, 0, 0, 1, 0, 0] (first gap: max_meet)
- 8×5 B=9: best [1, 2, 1, 96, 0, 1, 0, 0] vs bound [1, 1, 1, 0, 0, 1, 0, 0] (first gap: max_meet)
- 9×5 B=10: best [1, 2, 1, 119, 0, 1, 0, 0] vs bound [1, 1, 1, 0, 0, 1, 0, 0] (first gap: max_meet)
- 9×5 B=11: best [1, 2, 1, 130, 0, 1, 0, 0] vs bound [1, 1, 1, 0, 0, 1, 0, -1] (first gap: max_meet)
- 10×5 B=9: best [1, 2, 1, 82, 0, 1, 0, 0] vs bound [1, 1, 1, 0, 0, 1, 0, 0] (first gap: max_meet)
- 10×5 B=10: best [0, 2, 1, 139, 0, 1, 0, 0] vs bound [0, 1, 1, 0, 0, 1, 0, 0] (first gap: max_meet)
- 10×5 B=11: best [1, 2, 1, 145, 0, 1, 0, 0] vs bound [1, 1, 1, 0, 0, 1, 0, 0] (first gap: max_meet)
- 10×5 B=12: best [1, 2, 1, 168, 0, 1, 0, 0] vs bound [1, 1, 1, 0, 0, 1, 0, 0] (first gap: max_meet)

## Files

* `model.py`: draw model, follow relation, evaluator (`evaluate`), rule →
  draw (`rule_draw`), structural exclusion (`rule_exclusion`), plain-words
  rule description.
* `rulesearch.c`: exhaustive search over all movement rules (all d ∈ Z_M^K,
  all π ∈ S_K) for each (M, K). It works on classes (t, u, offset), using
  translation invariance. It writes the best rule for every B ≤ 12 and the
  "universal" rule (optimal among rules for the longest run of B). Output is in
  `results/rules/`.
* `anneal.c` and `optimum.py`: unrestricted draws. Lower bounds come from
  `optimum.bounds`. The anneal has two phases. Phase 1 decides who shares
  which pair, with lane-pair balance as a hard constraint, using swap, group
  swap and balance-preserving double-swap moves. Phase 2 sets the bowling
  order to optimise following, side and position. Runs start from the best
  rule, from the GF(q) construction or from scratch. Output is in
  `results/opt/`. `results/opt_free/` holds the earlier runs without the balance
  constraint, used for the "balance costs mixing" comparison.
* `results/astra/`: 33 draws from Astra's second batch, read by `build_schemes.py` as extra candidates (the best draw wins on the full score). `results/astra_bounds.json`: the lower bounds proved there.
* `exact.py`: exact z3 model (lane-pair balance + cap on meetings). It proves
  the least `max_meet` for small cases (`results/exact*.json`), and its
  solutions are polished by the anneal and kept when better.
* `repair.py`: tries to re-seat the groups of an unconstrained draw onto pairs
  in a balanced way (z3). It found the zero-repeat groupings of 3×3, 4×4, 5×5
  and 6×4 B=6 cannot be balanced.
* `constructions.py`: GF(q) resolvable transversal designs (q = 3, 4, 5, 7, 8,
  9). They have M rounds with no repeats for any K ≤ M, and are balanced for
  K < M.
* `baselines.py`: NZ rule, move-pairs, single-lane and NZ-without-wrap, all
  scored (`results/baselines.json`).
* `build_schemes.py` writes `schemes.json` (the recommended scheme for every
  (M, K, B) with explicit draw, rule parameters if it is a rule, score, lower
  bounds and the NZ score). `report.py` writes the tables above
  (`results/tables.md`).
* `verify.py` re-scores every scheme in `schemes.json` from its draw alone,
  checks rule draws against the rule, and checks the stored bounds.

`schemes.json` conventions: bowlers are numbered 1..MK by their block-1 seat
((pair − 1)·K + position), and pairs are numbered 1..M.
`draw[block][pair]` lists the bowlers in bowling order. A rule
`{d, pi}` means the bowler in (pair p, position t) moves to
(pair p + d[t] mod M, position pi[t]), with 0-based t and pi.

## Reproducing

```sh
cc -O2 -o rulesearch rulesearch.c && cc -O2 -o anneal anneal.c -lm
for K in 2 3 4 5; do for M in 3 4 5 6 7 8 9 10; do ./rulesearch $M $K 12 > results/rules/M${M}_K${K}.jsonl; done; done
python3 baselines.py
python3 optimum.py --from-rule --secs 20      # then --construct, plain, --from-free, --soft
python3 exact.py 3,3,3 4,4,4 ... --timeout 90  # z3 bounds + designs for small / hard cases
python3 build_schemes.py && python3 verify.py && python3 report.py > results/tables.md
```

Sources: CDE Software KB "Lane Assignments" (lane-change methods), IESA bowling
state-finals lane assignments, and Miller–Valkov–Abel arXiv:2507.23376
(social golfer tables).
