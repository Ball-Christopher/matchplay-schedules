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

The lane pairs stand in a **line**, and the change between blocks is short, so
walking matters too. A move from pair p to pair q is |p − q| pairs; it never
wraps round (lanes 1–2 to lanes 19–20 is 9 pairs, not 1). Walking is scored
after the mixing and balance fields, so it never costs any of them (see
[Walking](#walking)).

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
"left" to lane 13 at the other end of the block. That is a long walk. A rule is
easy to run from memory, but an explicit table can put the pairs in any order
and walks much less. See [Without wrap-around](#without-wrap-around).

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

Taking over a pair from someone comes next (see [Taking over a pair](#taking-over-a-pair)), then walking (see [Walking](#walking)). Simplicity (a rule rather than a table) only breaks exact ties. Among rules, the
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

### Taking over a pair

`max_follow` is about one block: in American format you bowl straight after
the same person every frame of that block. It says nothing about the pair you
take over when you move. Bowler *a* **takes over from** *b* once for every
earlier block in which *b* bowled on the pair *a* is on now. So if 11 bowled on
lanes 5–6 in block 2 and 1 bowls there in block 4, 1 has taken over from 11.
Over the draw the count can be lopsided, say 1 takes over from 11 four times
and 11 from 1 only once, and then 1 always arrives on lanes 11 has worked over.

For each couple the **takeover gap** is the difference between the two
counts. It is scored after the ten fields and before walking (`succession` in
`schemes.json`, `model.succession`):

| field | meaning |
|---|---|
| `succ_max` | largest takeover gap of any couple |
| `succ_sum` | takeover gaps added over all couples |
| `succ_odd` | couples whose two counts add to an odd number (kept for the bound) |

Draws with the same ten fields compare on `succ_max` first (since 15 December
2026 together with sharing a pair, below). A couple
whose counts add to an odd number cannot be level, so `succ_sum` ≥ `succ_odd`;
a draw whose gaps are all 0 or 1 reaches that bound and is best possible on
takeovers for its groups and lanes.

The seven draws with stated nesting properties (8×4 for 10–12 blocks, 10×4 for
10–11, 10×5 for 7–8: longer draws extend shorter ones, and the 32-bowler draw
keeps its two sessions) were left as they were: re-laying them for takeovers
would break the structure described for them below.

### Sharing a pair

The takeover gap only says whether a couple's takeovers are level. Taking over
from the same bowler twice and being taken over by them twice is level, but it
is worse mixing than once each way. A couple **share a pair** once for every
earlier block in which one of them bowled on the pair the other is on now,
whichever way round: the two takeover counts added together. Two bowlers who
end up on the same lane pairs in different blocks share a lot; two who visit
different pairs share little.

The even share is the total over all couples divided by the number of couples,
rounded up. With every bowler's pair visits balanced that total is fixed by M,
K and B, so no draw can have its worst couple below the even share. Scored as
`sharing` in `schemes.json` (`model.sharing`):

| field | meaning |
|---|---|
| `share_max` | most times any one couple share a pair |
| `share_over` | added over couples: how far each is above the even share |
| `share_target` | the even share (a bound for `share_max`) |

A couple's sharing is the visits they make to the same pairs minus the times
they meet. So where the number of blocks is a multiple of the number of pairs,
everyone visits every pair equally often and the meeting fields already fix
it. The other draws depend on which pairs each bowler visits, which none of the
ten fields look at. In 4 blocks on 8 pairs, for example, two bowlers who visit
the same four pairs without meeting take over from each other twice each way.

Takeovers and sharing are compared together, after the ten fields and before
walking: worst takeover gap, then worst sharing, then the takeover total, then
the sharing total (`model.turn_key`). Worst couples come first because a total
can fall while one couple gets worse. The nested draws are left as they are.

### Links (no separate subgroups)

Added 20 December 2026. Each squad should be comparable on its own. The ten fields only limit repetition, and before this 10 published draws split into groups who never met. Three of those were really two separate events, one on each half of the centre: 10×2 for 2 blocks, 8×3 for 4 and 10×4 for 3. `model.links` measures:

| field | meaning |
|---|---|
| `groups` | separate groups in the meeting graph (1 = none) |
| `unlinked` | couples of pairs that no bowler bowls on both |
| `min_link`, `link_spread` | fewest bowlers bowling on both of two pairs (higher is better), then most minus fewest |
| `lambda2` | algebraic connectivity of the meeting graph: 0 when split, higher means harder to cut into subgroups |
| `far` | couples who neither met nor met a common bowler (reported, not scored) |

The order after the ten fields is (`model.full_key`):
1. groups, unlinked, min_link, link_spread;
2. takeovers and sharing;
3. lambda2;
4. walking, which is the lowest priority.

λ₂ comes after takeovers so that a tiny gain in it never costs takeover balance. Linking pair 1 to pair M directly means some bowler walks the length of the centre.

Now no draw of two or more blocks splits into groups. Every draw that can link every two pairs does: 51 draws changed, with the ten fields unchanged. Nine 2-block draws (6–10×2, 8–10×3, 10×4) can't link every two pairs. With 2 blocks each bowler links one couple of pairs, and there are more couples of pairs than bowlers. [Survey, test and re-lay](../contrib/qualifying-subgroups-2026-12-20/README.md)

### Walking

Walking is scored after the ten fields and after takeovers and sharing, as three separate
fields (`walk` in `schemes.json`, `model.walk`). They never decide anything the
earlier fields already decide.

| field | meaning |
|---|---|
| `worst_walk` | most pairs any one bowler walks over the whole draw |
| `longest_move` | longest single move between two blocks (sets how long the change takes) |
| `total_walk` | pairs walked by all bowlers together |

Draws with the same ten fields compare on **worst_walk + longest_move**, then
worst_walk, then total_walk (`model.walk_key`). So the worst bowler's walk
comes first, but taking one pair off it may not add more than one pair to the
longest move. A pure order (worst walk, then longest move) would accept a
change that saves a single pair over a whole session for a move several pairs
longer every time; the sum rejects that.

Two more counts are kept: `stays` (bowler-blocks on the same pair as the block
before) and `quick_returns` (back on the pair of two blocks before). With
B ≤ M lane-pair balance rules both out. With B > M neither may be higher than in
the draw being improved, so less walking never comes from bowling the same pair
again sooner.

**Bounds.** `walk_bounds.py` looks at one change of blocks at a time: how many
bowlers go from each pair to each other pair. Every pair sends and receives K.
With B ≤ M nobody stays. Bowlers making the same move meet in both blocks, which
uses up repeated meetings, so the count of such couples is limited by the
draw's `repeats`. The cheapest such change, times B − 1, bounds `total_walk`.
The shortest longest move for which such a change exists bounds
`longest_move`, and total / MK bounds `worst_walk`. Combining them over every
possible longest move gives a bound on the comparison above; a draw that meets
it is marked `walk_optimal`. The bounds treat each change on its own and ignore
who met in earlier blocks, so they are far from tight for longer draws.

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

* **Block overlaps (21 December 2026, `model.overlap_repeats`).** Of the K
  bowlers on a pair in one block, some come back to it in another block and the
  rest spread over the other M − 1 pairs. With few pairs, some of them must meet
  again. Balanced visits fix how often bowlers come back, so this gives a floor on
  repeats among draws with the same `max_meet` or lower. It raises the bound in 32
  draws (3×3, and K ≥ M), and 25 of them meet it.
  [Proof and checks](../contrib/open-issues-findings-2026-12-21/README.md)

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
`results/baselines.json`: `pair_spread` = 2 from B = 2 or 3). So a rule of the
form "move d pairs" needs wrap-around, and then someone walks from one end of
the centre to the other.

The library's tables walk less. Since 13 December 2026 every draw with two or
more blocks was searched for less walking once the ten score fields were
settled (see [Walking](#walking)); the pairs, the block order and, where
nobody meets twice, the groups themselves were searched. Where a movement rule
scores the same as the table on all ten fields, `schemes.json` still lists it
(`rule`, with its own draw `rule.draw`), but the recommended draw is the table.

**When to prefer the rule.** A rule is one line that every bowler can follow
from memory, with no sheet to post or read. Use it when that matters more than
the walk. With three pairs the walk across is only two pairs, and for 3×3
with 2 blocks and 3×5 with 5 blocks the rule is still the recommended draw. With
more pairs the rule's wrap-around costs a full crossing (for example 9×4 with 4
blocks: longest move 8 and worst bowler 17 pairs by the rule, against 4 and 8
by the table), so use the table.

## Results

Legend for the first table: **R** = a movement rule scores the same as the
recommended draw on all ten fields (the draw in `schemes.json` is the
low-walking table; the rule is listed beside it); **r** = a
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
* **Walking** (13 December 2026): choosing the lane pairs, the block order
  and, where nobody meets twice, the groups, with no score field worse, cut
  the worst bowler's walk by 29% and total walking by 13% over the 352 draws
  with two or more blocks. Before, somebody crossed the whole centre in every
  one; after, in 222 (284 since takeovers were scored, below), mostly on three to six pairs, where the full width is short.
  On ten pairs of four for six blocks (12 games of two), the worst bowler walked
  16 pairs instead of 30 and the average move was 2.6 pairs instead of 3.8
  (now 21 and 3.5, for a worst takeover gap of 2 instead of 4).
  Details per draw: [archive/README.md](archive/README.md).
* **Taking over a pair** (14 December 2026): re-laying 289 of the 352 draws
  with two or more blocks, with no score field worse and nobody staying on a
  pair or coming straight back more often, gives every couple takeover counts
  within one of each other in 82 draws (44 before). The worst couple is 5 or
  more apart in 71 draws (160 before), and the gaps added over all draws fall
  from 123032 to 101358 (18%). Draws with more blocks than pairs gain most:
  five pairs of five for twelve blocks went from a worst gap of 11 to 4. Where
  nobody meets twice the groups can be rigid. The original groups on eight
  pairs of four for six blocks allow only four lane layouts. Their best gap
  was 3 (total 416), improved below by changing groups.
  **The cost is walking.** Over the 352 draws the worst bowlers' walks add up
  to 5668 pairs (4813 on 13 December), the longest moves to 1751 (1545), and
  total walking to 119838 (106718), an average move of 2.49 pairs against 2.22.
  Somebody crosses the whole centre in 284 draws (222). That is still less
  than before walking was scored (6795, 1936, 123108, all 352). Details:
  [archive/README.md](archive/README.md).
* **Four per pair, six blocks** (15 December 2026). A new block order on six
  pairs and new groups on eight, nine and ten pairs cut the eight draws’ total
  gap from 2674 to 1884. The worst gap is now 2 on eight and ten pairs and
  1 on nine. Three pairs is optimal at (2, 60), and the worst gaps on five,
  seven and nine are optimal. The lower bounds are three on four pairs and
  two on six pairs. After this pass 83 draws were within one,
  the gaps summed to 100568 and walking totalled 119848. [Results, proofs and reproduction](../contrib/six-blocks/README.md).
* **Three or four per pair, six, eight and ten blocks** (15 December 2026).
  The next pass improved 31 of 48 draws while keeping the ten fields and
  respecting the existing limits on stays and quick returns. The combined
  gap fell from 14308 to 11798 and walking rose from 19318 to 19466.
  Across the library, 89 of 352 draws are within one, 63 have a gap of
  five or more, gaps sum to 98058 and walking totals 119996.
  [All 48 draws and optimality proofs](../contrib/even-blocks/README.md).
* **Sharing a pair** (15 December 2026): 154 of the 352 draws re-laid so that
  couples share pairs more evenly, with the ten fields, the worst takeover gap,
  stays and quick returns no worse. The worst couple is at the even share in
  118 draws (79 before) and 2 or more above it in 56 (94); sharing above the even
  share adds up to 9508 (11477). Takeovers improved too where the search found
  it: within 1 in 94 draws (89), 5 or more apart in 49 (63), though the gaps
  add up to 100006 (98058). Short draws on many pairs gain most (2 to 4 blocks
  on 8 to 10 pairs, often from 3 or 4 down to the even share of 1 or 2), and
  walking is the cost there; over all draws total walking is 121550 (119996)
  and somebody crosses the whole centre in 303 (285). Details:
  [archive/README.md](archive/README.md).
* **Following** is never the binding problem in good designs: `max_follow` = 1
  wherever couples meet at most once. Once repeats are forced, ordered follows
  can still almost always be kept at 1.
* **Structural exclusion**: every rule leaves M − 1 partners per bowler
  unreachable (same starting position), and the NZ rule leaves many more. The
  explicit draws have no structural exclusion. For B large enough
  (B(K−1) ≥ MK−1) they can be found with everyone meeting (`min_meet` ≥ 1),
  which no rule can do.

### Printed draws

The draws printed below, and in the [1 December tables](qualifying-draws-2026-12-01.md),
are the versions of 14 December 2026, re-laid for takeover balance (the 32-,
40- and 50-bowler draws keep their 13 December lanes; see
[Taking over a pair](#taking-over-a-pair)). Their groups, lane pairs and block
order were chosen again, with no score field worse. Where a construction below
describes lanes (shifts, offsets, columns of an array), it describes how the
groups were found; the lanes now differ. The earlier tables are in
[archive/schemes-2026-12-14.json](archive/schemes-2026-12-14.json) (13 December,
low walking) and [archive/schemes-2026-12-13.json](archive/schemes-2026-12-13.json)
(before walking was scored).

### Eight-block draw for 21 bowlers

Number bowlers 1–21 in first-block seating order. Each cell lists the three bowlers on that lane pair in playing order.

| Block | Pair 1 | Pair 2 | Pair 3 | Pair 4 | Pair 5 | Pair 6 | Pair 7 |
|---|---|---|---|---|---|---|---|
| 1 | 1 2 3 | 4 5 6 | 7 8 9 | 10 11 12 | 13 14 15 | 16 17 18 | 19 20 21 |
| 2 | 11 9 14 | 7 10 4 | 2 19 18 | 17 1 21 | 8 16 20 | 12 15 5 | 3 6 13 |
| 3 | 11 16 19 | 9 5 1 | 21 10 13 | 18 15 8 | 17 7 6 | 20 3 4 | 14 2 12 |
| 4 | 20 5 7 | 13 19 8 | 15 11 3 | 4 14 16 | 18 12 1 | 6 21 2 | 9 17 10 |
| 5 | 10 18 6 | 14 20 1 | 12 4 19 | 2 13 5 | 3 9 21 | 11 8 17 | 15 16 7 |
| 6 | 8 21 14 | 17 15 2 | 6 12 20 | 3 18 7 | 5 19 10 | 16 13 9 | 4 1 11 |
| 7 | 21 4 15 | 12 3 16 | 5 14 17 | 19 6 9 | 7 2 11 | 10 1 8 | 20 13 18 |
| 8 | 13 12 17 | 21 18 11 | 1 6 16 | 15 10 20 | 9 4 2 | 19 7 14 | 5 8 3 |

Each bowler meets 16 distinct opponents, visits six lane pairs once and the seventh twice, and plays each position two or three times. The draw attains the lower bounds on all ten score fields.

### Nine-block draw for 24 bowlers

Number bowlers 1–24 in first-block seating order. Each cell lists the three bowlers on that lane pair in playing order.

| Block | Pair 1 | Pair 2 | Pair 3 | Pair 4 | Pair 5 | Pair 6 | Pair 7 | Pair 8 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 2 3 | 4 5 6 | 7 8 9 | 10 11 12 | 13 14 15 | 16 17 18 | 19 20 21 | 22 23 24 |
| 2 | 17 4 10 | 8 3 13 | 2 19 11 | 6 18 7 | 5 21 22 | 23 12 20 | 14 9 16 | 15 24 1 |
| 3 | 8 5 19 | 17 7 2 | 1 6 16 | 15 3 22 | 18 12 4 | 14 21 24 | 10 23 9 | 20 13 11 |
| 4 | 7 19 15 | 24 20 5 | 12 22 17 | 4 8 14 | 11 9 3 | 6 2 23 | 13 1 18 | 21 16 10 |
| 5 | 10 6 13 | 15 21 11 | 18 14 3 | 23 17 19 | 16 24 8 | 7 22 1 | 12 2 5 | 9 20 4 |
| 6 | 11 18 24 | 13 9 22 | 4 23 21 | 2 16 20 | 1 19 12 | 3 7 10 | 6 8 15 | 17 5 14 |
| 7 | 21 12 9 | 14 1 23 | 20 15 18 | 5 13 16 | 22 10 2 | 8 11 17 | 24 4 7 | 19 3 6 |
| 8 | 22 14 20 | 16 15 12 | 5 10 1 | 9 24 6 | 23 11 7 | 19 4 13 | 3 17 21 | 2 18 8 |
| 9 | 3 16 23 | 18 10 19 | 24 13 2 | 21 1 8 | 20 6 17 | 9 15 5 | 11 22 4 | 12 7 14 |

Each bowler meets 18 distinct opponents, visits seven lane pairs once and one twice, and plays each of the three positions exactly three times. The draw attains the lower bounds on all ten score fields.

### Eleven-block draw for 30 bowlers

Number bowlers 1–30 in first-block seating order. Each cell lists the three bowlers on that lane pair in playing order.

| Block | Pair 1 | Pair 2 | Pair 3 | Pair 4 | Pair 5 | Pair 6 | Pair 7 | Pair 8 | Pair 9 | Pair 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 2 3 | 4 5 6 | 7 8 9 | 10 11 12 | 13 14 15 | 16 17 18 | 19 20 21 | 22 23 24 | 25 26 27 | 28 29 30 |
| 2 | 17 27 15 | 1 7 20 | 6 24 3 | 14 26 5 | 30 4 25 | 9 23 10 | 12 22 16 | 29 19 13 | 2 28 8 | 21 11 18 |
| 3 | 16 24 21 | 3 9 29 | 17 22 28 | 11 15 1 | 2 5 20 | 19 25 6 | 26 13 10 | 12 27 30 | 18 7 14 | 23 4 8 |
| 4 | 18 26 30 | 10 20 22 | 4 15 16 | 24 8 19 | 6 27 11 | 28 3 12 | 21 2 14 | 5 17 9 | 23 1 29 | 13 25 7 |
| 5 | 10 6 14 | 8 21 27 | 18 1 28 | 16 7 30 | 19 23 17 | 20 13 24 | 29 25 5 | 22 11 4 | 12 9 2 | 3 15 26 |
| 6 | 5 30 22 | 14 17 25 | 27 2 13 | 28 21 23 | 29 10 16 | 11 8 26 | 24 9 1 | 15 12 7 | 3 19 4 | 6 18 20 |
| 7 | 13 12 23 | 2 30 11 | 9 19 26 | 29 27 20 | 24 28 5 | 1 4 14 | 3 25 18 | 8 6 16 | 21 22 15 | 17 10 7 |
| 8 | 20 9 4 | 23 16 26 | 11 14 29 | 17 3 13 | 12 18 8 | 7 5 27 | 15 28 6 | 25 1 21 | 30 24 10 | 22 19 2 |
| 9 | 8 29 15 | 4 13 28 | 25 20 12 | 9 6 22 | 26 1 17 | 21 30 3 | 23 11 7 | 18 2 10 | 19 16 5 | 27 14 24 |
| 10 | 28 7 19 | 15 18 24 | 30 6 23 | 2 16 25 | 13 21 9 | 26 29 22 | 27 10 4 | 14 3 8 | 20 17 11 | 5 12 1 |
| 11 | 11 24 25 | 14 12 19 | 10 5 21 | 4 18 29 | 7 22 3 | 15 23 2 | 30 8 17 | 26 20 28 | 1 13 6 | 9 16 27 |

Each bowler meets 22 distinct opponents, visits nine lane pairs once and one twice, and plays each position three or four times. The draw attains the lower bounds on all ten score fields.

The [1 December draw tables](qualifying-draws-2026-12-01.md) give playing orders for 14 more cases between 20 and 40 bowlers. All reach the bounds on meetings and ordered follows, and 9 reach all ten scoring bounds.

### Ten-block draw for 32 bowlers

**Every bowler meets 30 different opponents.** Each visits six lane pairs once and two twice, with at least two intervening blocks before a return. The draw also works as two five-block sessions. Within each session everyone visits five distinct lane pairs and plays each position once or twice.

Number bowlers 1–32 by their seats in block 1. Each cell lists the playing order on one lane pair. Positions 1 and 3 start on the left. Everyone starts once on each side in blocks 1–2, again in 3–4, and so on. Over ten blocks each bowler plays each position two or three times.

| Block | Pair 1 | Pair 2 | Pair 3 | Pair 4 | Pair 5 | Pair 6 | Pair 7 | Pair 8 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 2 3 4 | 5 6 7 8 | 9 10 11 12 | 13 14 15 16 | 17 18 19 20 | 21 22 23 24 | 25 26 27 28 | 29 30 31 32 |
| 2 | 30 17 12 13 | 26 29 14 3 | 4 5 28 21 | 20 9 22 7 | 10 23 16 27 | 32 25 8 11 | 6 1 18 31 | 24 19 2 15 |
| 3 | 31 7 10 26 | 11 24 13 28 | 23 20 1 14 | 2 32 5 17 | 15 30 4 25 | 18 16 9 29 | 12 8 21 19 | 3 27 6 22 |
| 4 | 20 11 29 5 | 27 15 32 9 | 22 13 26 2 | 8 3 24 18 | 28 31 14 12 | 19 10 30 6 | 7 4 17 23 | 16 21 25 1 |
| 5 | 22 28 16 32 | 23 18 2 25 | 29 6 17 24 | 27 31 19 11 | 21 7 3 13 | 1 12 26 15 | 14 9 5 30 | 4 8 20 10 |
| 6 | 9 19 25 3 | 28 17 10 1 | 30 21 18 27 | 12 16 6 4 | 32 26 24 20 | 11 14 7 2 | 8 29 15 22 | 13 5 31 23 |
| 7 | 1 24 5 27 | 4 22 14 19 | 2 31 16 8 | 21 26 17 9 | 15 11 23 6 | 20 3 28 30 | 18 32 13 10 | 7 12 25 29 |
| 8 | 32 14 6 21 | 24 16 30 7 | 3 15 10 5 | 29 28 19 23 | 8 13 9 1 | 22 25 31 17 | 27 20 12 2 | 26 4 11 18 |
| 9 | 28 18 7 15 | 12 23 32 3 | 25 6 20 13 | 11 1 30 22 | 10 2 29 21 | 5 19 26 16 | 31 4 9 24 | 17 8 27 14 |
| 10 | 23 30 8 26 | 15 20 21 31 | 19 7 1 32 | 14 10 24 25 | 18 5 22 12 | 13 27 4 29 | 16 17 3 11 | 6 9 2 28 |

**Optional blocks 11 and 12** use the same bowler numbers and leave the first ten blocks unchanged. Block 11 brings together all 16 couples who have yet to meet. No two bowlers share a lane pair in both extra blocks. Across all twelve blocks, no couple repeats a follow, even with the direction reversed. Everyone plays each position exactly three times.

| Block | Pair 1 | Pair 2 | Pair 3 | Pair 4 | Pair 5 | Pair 6 | Pair 7 | Pair 8 |
|---|---|---|---|---|---|---|---|---|
| 11 | 24 13 12 19 | 10 25 22 5 | 14 23 18 9 | 6 32 4 26 | 7 28 27 8 | 17 3 15 31 | 2 29 1 30 | 16 11 21 20 |
| 12 | 25 21 29 6 | 26 12 8 16 | 31 22 28 4 | 5 27 13 18 | 3 1 11 14 | 9 2 32 10 | 19 15 20 7 | 30 24 23 17 |

All three lengths reach all ten scoring bounds. Ten blocks give 480 meetings, all distinct. Eleven and twelve give 528 and 576 meetings among only 496 possible couples, so at least 32 and 80 repeats respectively are unavoidable. The draw attains both counts, with no couple meeting more than twice.

**Construction.** Before renumbering by seat, arrange the bowlers in four rows of eight. Number the columns 0–7. The [checker](check_draw32.py) lists ten starting foursomes. Translate each through all eight column shifts. For each pair of different rows, the starters use every column difference once. Within each row they use the three circular distances 1, 2 and 3 once each. The translated groups therefore cover every couple once except the 16 at distance 4 in the same row.

The search partitioned these 80 groups into ten blocks, then chose eight disjoint lists of groups for the lane pairs. Each list takes one group per block and contains each bowler once or twice. On 13 December 2026 the block order and lane pairs were chosen again to cut walking, keeping both sessions, the two-block gap before a return and the side pattern, and the playing orders were chosen again to keep the position, side and follow properties above.

Run `python3 qualifying/check_draw32.py` to verify the construction, both five-block sessions and all three published draws.

### Ten-block draw for 36 bowlers

Each bowler meets 30 distinct opponents, visits eight lane pairs once and the ninth twice, and starts five times on each side. Each playing position occurs two or three times per bowler. This reaches all ten lower bounds.

Number bowlers 1–36 in first-block seating order. Each cell gives the playing order on one lane pair.

| Block | Pair 1 | Pair 2 | Pair 3 | Pair 4 | Pair 5 | Pair 6 | Pair 7 | Pair 8 | Pair 9 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 2 3 4 | 5 6 7 8 | 9 10 11 12 | 13 14 15 16 | 17 18 19 20 | 21 22 23 24 | 25 26 27 28 | 29 30 31 32 | 33 34 35 36 |
| 2 | 34 5 21 10 | 30 36 12 13 | 14 20 23 1 | 8 35 24 18 | 25 16 4 11 | 9 31 26 2 | 7 15 29 22 | 3 27 19 33 | 17 6 28 32 |
| 3 | 6 26 18 22 | 35 25 20 29 | 13 8 3 28 | 32 23 27 11 | 31 14 36 7 | 19 1 12 5 | 16 10 17 33 | 9 4 34 24 | 30 2 15 21 |
| 4 | 17 13 29 23 | 4 19 14 26 | 31 6 21 33 | 12 34 2 7 | 22 27 5 35 | 16 32 36 3 | 20 30 9 8 | 28 18 11 15 | 10 1 24 25 |
| 5 | 32 9 35 19 | 18 23 31 10 | 2 29 36 27 | 28 21 4 20 | 24 12 33 15 | 25 17 7 30 | 6 3 14 34 | 8 16 22 1 | 5 11 13 26 |
| 6 | 15 36 25 8 | 16 21 27 9 | 24 7 26 32 | 10 29 6 19 | 23 28 30 34 | 18 33 13 4 | 35 11 1 31 | 2 5 14 17 | 22 20 12 3 |
| 7 | 14 24 30 27 | 33 28 2 22 | 15 35 4 17 | 31 3 5 25 | 1 9 6 13 | 11 8 34 29 | 21 18 32 12 | 36 10 20 26 | 19 7 23 16 |
| 8 | 12 31 16 28 | 3 24 11 17 | 34 19 22 25 | 26 33 30 1 | 8 32 10 2 | 20 27 15 6 | 4 36 5 23 | 7 21 13 35 | 29 9 18 14 |
| 9 | 33 20 7 11 | 1 34 32 15 | 18 30 16 5 | 36 22 17 9 | 26 3 29 21 | 10 35 28 14 | 19 13 2 24 | 23 12 25 6 | 27 4 8 31 |
| 10 | 27 7 1 18 | 20 13 34 31 | 3 15 9 23 | 11 19 21 36 | 32 25 33 14 | 35 16 6 2 | 26 17 8 12 | 22 4 10 30 | 28 5 24 29 |

The [construction](constructions.py) labels bowlers by a row and a pair of base-three digits. Lane pairs also have two digits. In the first nine blocks, add the same offset to each bowler’s digits and the lane digits, working modulo three without carries. Use each of the nine offsets once. In block ten, translate one foursome across the nine lane pairs. Two bowlers from fixed rows keep the same digit difference under translation, so avoiding duplicate differences within each row combination prevents repeat meetings.

The eleven-block case remains open. Any new foursome contains couples who met in at least two different blocks of this draw. Even with free lane assignments, a repeat-free eleven-block draw can therefore retain at most eight of these blocks. Run `python3 qualifying/check_draw36.py` to [check the draw and all possible foursomes](check_draw36.py).

### Ten-block draw for 40 bowlers

Every bowler visits all ten lane pairs once, meets 30 distinct opponents, starts five times on each side, and plays each position two or three times. This draw reaches all ten scoring bounds. The groups come from Leonard Soicher’s ten-by-ten array. Each row gives one block and each column one lane pair. Each bowler occurs once per row and column, and any two share at most one cell. [Soicher’s original SOMA(4,10)](https://webspace.maths.qmul.ac.uk/l.h.soicher/soma/#SOMA(4,10))

Number the bowlers by their seats in the first block. Each cell lists playing order.

| Block | Pair 1 | Pair 2 | Pair 3 | Pair 4 | Pair 5 | Pair 6 | Pair 7 | Pair 8 | Pair 9 | Pair 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 2 3 4 | 5 6 7 8 | 9 10 11 12 | 13 14 15 16 | 17 18 19 20 | 21 22 23 24 | 25 26 27 28 | 29 30 31 32 | 33 34 35 36 | 37 38 39 40 |
| 2 | 25 19 12 8 | 2 29 14 40 | 32 18 21 1 | 23 11 20 5 | 7 35 3 9 | 15 27 31 37 | 13 38 33 24 | 28 17 36 22 | 6 26 4 39 | 34 10 16 30 |
| 3 | 14 9 34 27 | 26 12 23 17 | 8 37 28 20 | 24 36 2 19 | 38 21 25 29 | 30 1 5 35 | 16 4 32 7 | 3 39 11 13 | 40 31 22 10 | 33 15 6 18 |
| 4 | 35 37 24 17 | 19 4 9 30 | 7 23 29 33 | 6 32 25 22 | 36 11 1 14 | 34 12 38 3 | 10 39 21 15 | 8 40 16 27 | 18 28 5 13 | 31 20 26 2 |
| 5 | 36 21 16 6 | 25 33 3 37 | 14 31 4 17 | 28 29 9 39 | 40 5 34 15 | 26 8 32 11 | 22 12 2 35 | 7 24 10 18 | 30 20 27 38 | 13 1 19 23 |
| 6 | 33 30 11 28 | 21 13 31 34 | 5 16 38 2 | 12 40 18 4 | 24 27 39 32 | 20 14 6 10 | 37 36 23 9 | 35 26 15 19 | 1 7 17 25 | 8 22 29 3 |
| 7 | 26 29 10 5 | 24 15 28 1 | 22 19 34 39 | 38 35 8 31 | 2 13 30 37 | 16 9 18 25 | 40 17 6 11 | 20 33 4 21 | 14 3 32 23 | 12 27 36 7 |
| 8 | 15 7 22 38 | 39 16 20 35 | 3 24 40 26 | 27 1 33 10 | 28 31 12 6 | 4 36 13 29 | 30 8 14 18 | 23 25 2 34 | 11 21 37 19 | 32 5 17 9 |
| 9 | 18 23 39 31 | 10 32 38 36 | 35 13 27 6 | 17 3 30 21 | 22 16 26 33 | 19 7 40 28 | 29 20 1 34 | 5 14 37 12 | 9 2 8 15 | 11 25 24 4 |
| 10 | 20 40 13 32 | 27 22 18 11 | 36 30 15 25 | 37 34 7 26 | 4 8 10 23 | 39 33 17 2 | 31 5 19 3 | 1 6 9 38 | 12 24 29 16 | 21 28 35 14 |

### Eleven-block draw for 40 bowlers

The first ten blocks use the same groups and lane assignments as the ten-block draw, with playing positions chosen for the longer event. The eleventh block has ten repeated meetings, one per foursome. Twenty bowlers meet 32 distinct opponents and the other twenty meet 33. Everyone visits nine lane pairs once and one twice, starts on each side five or six times, and plays each position two or three times. Nobody follows the same opponent twice in either direction.

Number bowlers by their seats in block 1 of this table. Each cell lists playing order.

| Block | Pair 1 | Pair 2 | Pair 3 | Pair 4 | Pair 5 | Pair 6 | Pair 7 | Pair 8 | Pair 9 | Pair 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 2 3 4 | 5 6 7 8 | 9 10 11 12 | 13 14 15 16 | 17 18 19 20 | 21 22 23 24 | 25 26 27 28 | 29 30 31 32 | 33 34 35 36 | 37 38 39 40 |
| 2 | 11 7 25 17 | 1 39 14 31 | 4 20 23 29 | 8 19 10 21 | 6 35 9 2 | 32 28 40 13 | 24 15 33 37 | 22 36 18 26 | 27 3 5 38 | 30 16 12 34 |
| 3 | 34 9 14 28 | 18 27 21 11 | 19 7 26 40 | 17 24 36 1 | 23 37 31 25 | 35 8 4 30 | 6 16 29 3 | 10 2 38 15 | 22 39 32 12 | 33 20 5 13 |
| 4 | 35 18 40 24 | 3 17 9 30 | 31 21 6 33 | 5 29 22 25 | 10 4 36 14 | 37 2 34 11 | 38 13 12 23 | 16 28 7 39 | 20 26 8 15 | 19 1 27 32 |
| 5 | 36 23 16 5 | 33 25 40 2 | 14 32 18 3 | 26 31 38 9 | 39 8 13 34 | 7 27 10 29 | 11 22 35 1 | 24 6 20 12 | 30 19 28 37 | 15 4 17 21 |
| 6 | 30 33 10 26 | 15 23 32 34 | 8 16 1 37 | 39 11 20 3 | 24 28 29 38 | 14 19 12 5 | 36 40 21 9 | 27 35 13 17 | 4 6 25 18 | 7 22 2 31 |
| 7 | 12 31 8 27 | 13 26 24 4 | 34 38 17 22 | 35 32 37 7 | 40 1 15 30 | 9 25 16 20 | 18 5 39 10 | 3 33 23 19 | 2 21 29 14 | 28 11 36 6 |
| 8 | 37 13 6 22 | 38 35 16 19 | 2 39 24 27 | 28 12 4 33 | 26 5 11 32 | 31 3 15 36 | 20 14 30 7 | 21 34 1 25 | 10 40 17 23 | 29 9 18 8 |
| 9 | 32 20 38 21 | 12 36 37 29 | 28 15 5 35 | 23 30 2 18 | 27 33 22 16 | 6 17 26 39 | 19 4 34 31 | 11 8 14 40 | 13 7 9 1 | 25 24 3 10 |
| 10 | 29 15 19 39 | 22 10 28 20 | 25 36 30 13 | 40 27 34 6 | 12 21 3 7 | 18 38 1 33 | 17 32 2 8 | 5 9 37 4 | 16 24 31 11 | 23 14 26 35 |
| 11 | 8 3 22 28 | 4 30 11 38 | 32 1 6 10 | 39 12 25 35 | 36 13 19 2 | 15 23 27 9 | 16 37 21 26 | 7 34 24 18 | 14 29 33 17 | 40 31 20 5 |

Ten repeats is optimal for this opening. After the first ten blocks, every possible foursome contains at least one pair that has already met, and the last block needs ten foursomes. A repeat-free eleven-block draw would need to change at least three of the ten original blocks. For each of the 45 ways to retain eight, enumerating all partitions into previously unmet foursomes yields no three partitions that can coexist without a repeat. [Extension checker](check_soma40.py)

A separate search ruled out deleting one block from the published twelve-block qualifying groups, even with arbitrary lane reassignment. It also ruled out all eleven-block subsets of the 176 archived thirteen-block schedules from PG(3,3). For each subset, the checker enumerates every choice of one foursome per block that puts all 40 bowlers on one lane pair over the season. It then asks whether ten such choices can use every foursome exactly once. A simultaneous rotation reduces the 13,728 geometry cases to 3,168 representatives. The unrestricted eleven-block problem remains open. [Lane checker](check_lanes40.py)

### Seven and eight blocks for 50 bowlers

Use the first seven blocks for 28 distinct opponents per bowler, or all eight for 32. Nobody visits a lane pair twice. Each bowler plays each position once or twice and starts on the left four or five times. Both lengths attain all ten scoring bounds.

Number bowlers 1–50 in first-block seating order. Each cell gives the playing order on one lane pair.

| Block | Pair 1 | Pair 2 | Pair 3 | Pair 4 | Pair 5 | Pair 6 | Pair 7 | Pair 8 | Pair 9 | Pair 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 2 3 4 5 | 6 7 8 9 10 | 11 12 13 14 15 | 16 17 18 19 20 | 21 22 23 24 25 | 26 27 28 29 30 | 31 32 33 34 35 | 36 37 38 39 40 | 41 42 43 44 45 | 46 47 48 49 50 |
| 2 | 34 17 24 13 29 | 40 19 30 15 22 | 6 39 4 50 32 | 2 45 9 35 37 | 14 10 5 48 44 | 18 46 41 1 7 | 49 25 20 42 12 | 27 43 16 47 11 | 33 26 36 23 3 | 8 21 31 38 28 |
| 3 | 50 38 35 15 44 | 39 46 33 17 45 | 41 27 37 22 49 | 25 29 32 43 48 | 31 16 7 40 13 | 36 34 12 5 19 | 47 8 23 30 4 | 28 42 3 9 24 | 20 6 21 1 14 | 26 11 18 2 10 |
| 4 | 32 28 22 45 12 | 16 50 29 37 23 | 38 1 47 25 9 | 4 33 27 10 42 | 43 15 6 46 34 | 17 49 44 40 2 | 21 19 11 3 48 | 8 41 26 20 13 | 24 18 5 31 39 | 7 36 14 30 35 |
| 5 | 42 23 40 6 11 | 2 20 34 47 28 | 45 10 21 36 16 | 12 31 1 26 50 | 30 9 49 18 32 | 37 43 14 24 4 | 13 5 46 27 38 | 7 44 19 33 25 | 35 48 22 8 17 | 29 3 15 41 39 |
| 6 | 47 14 19 41 31 | 48 13 42 18 36 | 40 35 46 26 24 | 30 44 34 39 21 | 37 11 1 33 8 | 20 3 10 32 38 | 22 2 50 7 43 | 29 5 45 49 6 | 15 4 25 28 16 | 9 23 17 12 27 |
| 7 | 48 20 39 7 27 | 5 35 25 11 41 | 3 30 17 31 43 | 15 24 49 8 36 | 19 45 4 38 26 | 9 13 50 21 33 | 44 37 6 28 18 | 23 14 2 32 46 | 10 40 29 12 47 | 22 34 42 16 1 |
| 8 | 10 30 37 25 46 | 44 24 32 27 1 | 19 29 2 42 8 | 3 22 13 6 47 | 17 50 28 36 41 | 23 48 15 45 31 | 14 9 39 16 26 | 35 4 12 21 18 | 34 49 38 11 7 | 5 40 20 43 33 |

The [construction](constructions.py) puts the ten bowlers who start in the same position into one row. Each row moves around the ten lane pairs using its own list of eight distinct offsets. Two bowlers meet when the difference between their initial lane indices equals the difference between their rows’ offsets modulo ten. For every pair of rows, those differences are all distinct. Rotating the playing order one seat per block balances positions.

**Nine blocks remain open.** Even if the lanes are reassigned, each lane must see eight different bowlers from each row in the first eight blocks. That leaves room for only two more from each row. Every repeat-free group of five containing one particular bowler would need at least three from that bowler’s row.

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
| 3×4 | 1/1 R | 2/1 r | 3/1 r | 2/1 D | 2/1 D | 2/1 D | 3/1 D | 3/1 D | 3/1 D | 3/1 D | 4/1 D | 4/2 D |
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

### Walking: worst bowler's total / longest single move (pairs, no wrap-around)

? = above the walking lower bound, so not proven best on walking.

| M×K | B=2 | B=3 | B=4 | B=5 | B=6 | B=7 | B=8 | B=9 | B=10 | B=11 | B=12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 3×2 | 2/2 | 3/2 | 4/2? | 6/2? | 7/2? | 7/2? | 8/2? | 11/2? | 10/2? | 10/2? | 12/2? |
| 4×2 | 3/3? | 4/3? | 5/3? | 6/3? | 7/3? | 10/3? | 12/3? | 13/3? | 13/3? | 14/3? | 18/3? |
| 5×2 | 4/4? | 5/4? | 6/4? | 9/4? | 10/4? | 12/4? | 15/4? | 16/4? | 19/4? | 20/4? | 23/4? |
| 6×2 | 4/4? | 6/5? | 9/4? | 11/5? | 12/5? | 14/5? | 17/5? | 18/5? | 22/5? | 25/5? | 25/5? |
| 7×2 | 4/4? | 7/6? | 9/6? | 12/6? | 12/4? | 15/4? | 18/6? | 22/6? | 26/6? | 28/6? | 30/6? |
| 8×2 | 4/4? | 7/5? | 11/6? | 12/7? | 15/6? | 17/7? | 21/7? | 26/7? | 25/7? | 30/7? | 31/7? |
| 9×2 | 4/4? | 8/6? | 12/8? | 15/8? | 16/8? | 19/7? | 16/6? | 20/6? | 33/8? | 32/8? | 39/8? |
| 10×2 | 4/4? | 9/7? | 13/9? | 16/8? | 20/9? | 24/9? | 27/8? | 27/9? | 35/9? | 37/9? | 41/9? |
| 3×3 | 2/2 | 3/2 | 4/2 | 6/2? | 7/2? | 8/2? | 9/2? | 10/2? | 12/2? | 12/2? | 13/2? |
| 4×3 | 3/3? | 5/3? | 6/3? | 7/3? | 9/3? | 11/3? | 12/3? | 13/3? | 16/3? | 17/3? | 16/3? |
| 5×3 | 4/4? | 6/4? | 7/4? | 10/4? | 11/4? | 12/4? | 16/4? | 17/4? | 20/4? | 21/4? | 23/4? |
| 6×3 | 5/5? | 8/5? | 7/4? | 11/5? | 13/5? | 15/5? | 17/5? | 21/5? | 23/5? | 25/5? | 27/5? |
| 7×3 | 6/6? | 7/6? | 9/6? | 13/6? | 15/6? | 19/6? | 21/6? | 23/6? | 26/6? | 27/6? | 32/6? |
| 8×3 | 6/6? | 8/7? | 10/7? | 15/7? | 18/7? | 21/7? | 20/6? | 25/7? | 30/7? | 32/7? | 35/7? |
| 9×3 | 6/6? | 8/7? | 18/8? | 17/8? | 19/8? | 24/8? | 25/8? | 31/8? | 31/8? | 37/8? | 40/8? |
| 10×3 | 6/6? | 9/8? | 13/8? | 19/9? | 20/9? | 25/9? | 28/9? | 33/9? | 35/9? | 39/9? | 44/9? |
| 3×4 | 2/2 | 3/2 | 5/2? | 6/2? | 8/2? | 8/2? | 10/2? | 10/2? | 12/2? | 12/2? | 14/2? |
| 4×4 | 3/3? | 4/3? | 6/3? | 8/3? | 9/3? | 11/3? | 11/3? | 14/3? | 15/3? | 17/3? | 19/3? |
| 5×4 | 4/4? | 5/4? | 7/4? | 10/4? | 11/4? | 13/4? | 15/4? | 17/4? | 20/4? | 21/4? | 24/4? |
| 6×4 | 5/5? | 7/5? | 12/5? | 12/5? | 14/5? | 16/5? | 19/5? | 20/5? | 24/5? | 25/5? | 27/5? |
| 7×4 | 6/6? | 7/6? | 9/6? | 14/6? | 14/6? | 17/6? | 21/6? | 24/6? | 27/6? | 29/6? | 31/6? |
| 8×4 | 7/7? | 10/7? | 12/7? | 15/7? | 17/7? | 19/7? | 20/7? | 22/7? | 31/7? | 35/7? | 37/7? |
| 9×4 | 8/8? | 9/8? | 13/8? | 17/8? | 20/8? | 25/8? | 25/8? | 31/8? | 32/8? | 37/8? | 40/8? |
| 10×4 | 8/8? | 10/9? | 15/9? | 19/9? | 23/9? | 26/9? | 30/9? | 35/9? | 35/9? | 38/9? | 44/9? |
| 3×5 | 2/2 | 3/2 | 4/2? | 6/2? | 7/2? | 8/2? | 9/2? | 10/2? | 11/2? | 13/2? | 15/2? |
| 4×5 | 3/3? | 5/3? | 6/3? | 8/3? | 10/3? | 11/3? | 12/3? | 15/3? | 16/3? | 17/3? | 17/3? |
| 5×5 | 4/4? | 6/4? | 8/4? | 10/4? | 11/4? | 13/4? | 16/4? | 17/4? | 20/4? | 21/4? | 22/4? |
| 6×5 | 5/5? | 7/5? | 9/5? | 12/5? | 15/5? | 16/5? | 19/5? | 22/5? | 23/5? | 26/5? | 29/5? |
| 7×5 | 6/6? | 7/6? | 11/6? | 14/6? | 16/6? | 18/6? | 20/6? | 24/6? | 26/6? | 31/6? | 33/6? |
| 8×5 | 7/7? | 9/7? | 10/6? | 15/7? | 18/7? | 19/7? | 22/7? | 27/7? | 31/7? | 33/7? | 37/7? |
| 9×5 | 8/8? | 10/8? | 13/8? | 18/8? | 21/8? | 25/8? | 27/8? | 31/8? | 34/8? | 37/8? | 41/8? |
| 10×5 | 9/9? | 11/9? | 14/9? | 19/9? | 23/9? | 23/9? | 30/9? | 34/9? | 38/9? | 42/9? | 45/9? |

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
| 5×5 | 3/3/40 | 2/1/15 | 4/4/60 | 2/1/30 | 5/5/80 | 2/1/80 | 6/6/130 | 2/1/52 |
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
- 3×4 B=11: balanced [4, 1, 132, 0, 2, 66, -2] vs unconstrained [3, 2, 132, 8, 3, 66, -3]
- 3×4 B=12: balanced [4, 2, 150, 12, 3, 78, -2] vs unconstrained [4, 2, 150, 12, 3, 78, -3]
- 4×4 B=2: balanced [2, 1, 4, 0, 1, 0, 0] vs unconstrained [1, 1, 0, 0, 1, 0, 0]
- 4×4 B=3: balanced [2, 1, 12, 0, 1, 0, 0] vs unconstrained [1, 1, 0, 0, 1, 0, 0]
- 4×4 B=4: balanced [2, 1, 24, 0, 2, 8, 0] vs unconstrained [1, 1, 0, 0, 1, 0, 0]
- 4×4 B=5: balanced [2, 1, 24, 0, 1, 0, 0] vs unconstrained [1, 1, 0, 0, 1, 0, -1]
- 4×4 B=6: balanced [2, 1, 29, 0, 1, 0, 0] vs unconstrained [2, 1, 24, 0, 2, 2, -1]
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
- 5×5 B=5: balanced [2, 1, 80, 0, 1, 0, 0] vs unconstrained [1, 1, 0, 0, 1, 0, 0]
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
- 7×5 B=11: balanced [2, 1, 280, 0, 2, 39, 0] vs unconstrained [2, 1, 180, 0, 1, 0, 0]
- 7×5 B=12: balanced [2, 1, 350, 0, 2, 59, 0] vs unconstrained [2, 1, 247, 0, 1, 0, 0]
- 8×5 B=9: balanced [2, 1, 96, 0, 1, 0, 0] vs unconstrained [2, 1, 46, 0, 1, 0, 0]
- 8×5 B=10: balanced [2, 1, 121, 0, 1, 0, 0] vs unconstrained [2, 1, 84, 0, 1, 0, 0]
- 8×5 B=11: balanced [2, 1, 169, 0, 1, 0, 0] vs unconstrained [2, 1, 133, 0, 1, 0, 0]
- 8×5 B=12: balanced [2, 1, 228, 0, 1, 0, 0] vs unconstrained [2, 1, 194, 0, 1, 0, 0]
- 9×5 B=10: balanced [2, 1, 119, 0, 1, 0, 0] vs unconstrained [2, 1, 52, 0, 1, 0, 0]
- 9×5 B=11: balanced [2, 1, 130, 0, 1, 0, 0] vs unconstrained [2, 1, 92, 0, 1, 0, 0]
- 9×5 B=12: balanced [2, 1, 186, 0, 1, 0, 0] vs unconstrained [2, 1, 141, 0, 1, 0, 0]
- 10×5 B=9: balanced [2, 1, 80, 0, 1, 0, 0] vs unconstrained [2, 1, 10, 0, 1, 0, 0]
- 10×5 B=10: balanced [2, 1, 139, 0, 1, 0, 0] vs unconstrained [2, 1, 30, 0, 1, 0, 0]
- 10×5 B=11: balanced [2, 1, 145, 0, 1, 0, 0] vs unconstrained [2, 1, 59, 0, 1, 0, 0]
- 10×5 B=12: balanced [2, 1, 168, 0, 1, 0, 0] vs unconstrained [2, 1, 101, 0, 1, 0, 0]

### Open: max meetings or max follows not proven optimal

Tuple = (pair_spread, max_meet, max_follow, repeats, follow_repeats, max_ufollow, ufollow_repeats, -min_meet); bound = simple counting bound, or z3 where run.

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
- 10×5 B=9: best [1, 2, 1, 80, 0, 1, 0, 0] vs bound [1, 1, 1, 0, 0, 1, 0, 0] (first gap: max_meet)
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
* `build_options.py` writes `options.json`: second versions of draws where the choice is a real trade-off, from `results/options/`.
  The page offers both. So far there is one, 8 × 4 at 6 blocks: evener takeovers (recommended) or evener links.
* `build_schemes.py` writes `schemes.json` (the recommended scheme for every
  (M, K, B) with explicit draw, rule parameters if it is a rule, score, lower
  bounds and the NZ score). `report.py` writes the tables above
  (`results/tables.md`).
* `verify.py` re-scores every scheme in `schemes.json` from its draw alone
  (ten fields, takeovers, sharing and walking), checks rule draws against the rule, and checks the
  stored bounds.
* `walk_bounds.py`: lower bounds on walking (needs OR-Tools; cached in
  `results/walk_bounds.json`). `test_walk.py`: pair 1 to pair 10 is 9 pairs.
* `results/walk/`: the low-walking draws of 13 December 2026, read by
  `build_schemes.py` as further candidates. The search code is in
  [contrib/qualifying-walk-2026-12-13](../contrib/qualifying-walk-2026-12-13/README.md).
* `results/succession/`: the draws re-laid for takeover balance on 14 December
  2026, read by `build_schemes.py` as further candidates. The search code is in
  [contrib/succession-2026-12-14](../contrib/succession-2026-12-14/README.md).
* `results/sharing/`: the draws re-laid for sharing a pair on 15 December 2026,
  read by `build_schemes.py` as further candidates. The search code is in
  [contrib/sharing-2026-12-15](../contrib/sharing-2026-12-15/README.md).
* `check_walk.py`: an independent check (it does not use `model.py`) of every
  scheme's ten fields, lane-pair balance, takeovers, sharing and walking, against the
  archived library, and of the nested 32-, 40- and 50-bowler draws.
* `archive/`: earlier libraries, with what changed
  ([archive/README.md](archive/README.md)).

`schemes.json` conventions: `succession` holds the takeover fields of the draw
(`succ_max`, `succ_sum`, `succ_odd`), `sharing` the sharing fields
(`share_max`, `share_over`, `share_target`), `walk` the walking fields,
`walk_lower_bound` the walking bounds, and `walk_optimal` whether the draw meets the
bound on the comparison. Bowlers are numbered 1..MK by their block-1 seat
((pair − 1)·K + position), and pairs are numbered 1..M.
`draw[block][pair]` lists the bowlers in bowling order. A rule
`{d, pi}` means the bowler in (pair p, position t) moves to
(pair p + d[t] mod M, position pi[t]), with 0-based t and pi. `rule` is set
when a rule scores the same as the recommended draw on all ten fields. For one
block the rule is the draw (`type` "rule"); otherwise `type` is "draw" and
`rule.draw` and `rule.walk` give the rule's own draw and walking.

## Reproducing

```sh
cc -O2 -o rulesearch rulesearch.c && cc -O2 -o anneal anneal.c -lm
for K in 2 3 4 5; do for M in 3 4 5 6 7 8 9 10; do ./rulesearch $M $K 12 > results/rules/M${M}_K${K}.jsonl; done; done
python3 baselines.py
python3 optimum.py --from-rule --secs 20      # then --construct, plain, --from-free, --soft
python3 exact.py 3,3,3 4,4,4 ... --timeout 90  # z3 bounds + designs for small / hard cases
# low-walking draws: see contrib/qualifying-walk-2026-12-13/README.md (writes results/walk/)
# takeover-balanced draws: see contrib/succession-2026-12-14/README.md (writes results/succession/)
# sharing a pair: see contrib/sharing-2026-12-15/README.md (writes results/sharing/)
# links, no separate subgroups: see contrib/qualifying-subgroups-2026-12-20/README.md (writes results/links/)
uv run --with ortools python build_schemes.py && python3 verify.py && uv run --with numpy python build_options.py && python3 verify.py options.json && python3 report.py > results/tables.md && python3 sync_readme.py
python3 test_walk.py && python3 check_walk.py
```

Sources: CDE Software KB "Lane Assignments" (lane-change methods), IESA bowling
state-finals lane assignments, and Miller–Valkov–Abel arXiv:2507.23376
(social golfer tables).
