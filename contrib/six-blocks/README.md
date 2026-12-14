# Four bowlers per pair, six blocks

Scores below compare the largest absolute takeover gap first, then the sum
over unordered couples. Keep the published ten scores and do not increase
stays or quick returns relative to the 15 December starting draws.

| Pairs | Original (peak, sum) | Current (peak, sum) | Walking (worst, total), before → after | What is proved |
|---:|---:|---:|---|---|
| 3 | 2, 60 | 2, 60 | 8, 72 unchanged | Both optimal |
| 4 | 4, 114 | 4, 114 | 9, 120 unchanged | Peak ≥ 3, best for these groups |
| 5 | 2, 120 | 2, 120 | 11, 184 unchanged | Peak optimal, sum best for these groups |
| 6 | 3, 264 | **3, 258** | 14, 268 → 13, 266 | Peak ≥ 2, best for these groups |
| 7 | 2, 308 | 2, 308 | 14, 328 unchanged | Peak optimal, sum best for these groups and cyclic construction |
| 8 | 3, 416 | **2, 320** | 16, 440 → 17, 448 | Best in the translation families below |
| 9 | 4, 612 | **1, 324** | 19, 568 → 20, 552 | Peak optimal, sum open across groups |
| 10 | 3, 780 | **2, 380** | 21, 672 → 21, 692 | Best in the translation families below |

The eight sums fall from 2674 to 1884. No longest move changes. For 8
and 10 pairs it remains open whether a different design can reach one.
These results keep the ten fields fixed and cap stays and quick returns at
the starting values unless the proof explicitly relaxes those conditions.

## Three pairs — (2, 60) is optimal under these conditions

Every bowler visits each pair twice. Each couple has twelve shared visits
including meetings, so the gap is even when they meet zero or two times.
There are 108 meetings and 54 repeats, with at most two meetings per couple.
Thus every meeting is doubled. A better peak would have to be zero.

Run `python3 small.py`. It chooses twelve distinct words from the 90 permutations
of 001122. It rejects agreements other than zero or two, gaps over two, or more
than four occupants on any pair in a block.
Among all lane relabellings choose the lexicographically least sorted list.
Its first word introduces the labels in order, since otherwise renaming them
would lower the first word. The running gap sum cannot decrease. Even ignoring
seating, stays and quick returns, the minimum sum is 60. The library attains it with seats.

## Three to ten pairs — why a zero gap is impossible

Let A have one row per bowler and one column per (block, pair), with a one
for each visit. Subtract 1/M from every entry to get X. Let J compare times
on the same lane pair (entry sign(t−u) on the same pair, zero otherwise).
Then X J Xᵀ = A J Aᵀ is the signed gap matrix, since the constant terms
cancel. Rows of X lie in the space of vectors summing to zero within each
block, of dimension 6(M−1). On this space J is nonsingular. Indeed it acts
on each pair contrast by the six-by-six time comparison matrix. In its
kernel, consecutive equations force consecutive entries to negate each
other, and the first equation then forces the first entry to vanish.

If all gaps vanish, the row space is orthogonal to its image under J, so
its rank is at most 3(M−1). But G = XXᵀ is the meeting matrix AAᵀ minus
6/M in every entry. Before centring each row has diagonal six and off-diagonal
sum eighteen. A doubled meeting contributes two extra to the sum of squares
at each of its two endpoints. With R repeats and no triples, tr(G) =
24(M−1) and tr(G²) = 216M + 4R − 576 (centring removes eigenvalue 24).
Cauchy–Schwarz gives rank ≥ tr(G)²/tr(G²) > 3(M−1) whenever R < 6(16−M).
This holds for all eight draws (R = 54, 29, 6, 17, 0, 0, 0, 0).
Consequently the nine-pair peak of one is optimal across **all** groups.
All 324 odd couples in this draw have gap one and everyone else is level.
The number of odd couples may change with the design.

## Targets for a peak of one

At peak one the sum equals the count of odd couples. To count them,
take the dot product of their lane visit counts and subtract meetings.
This counts all shared visits in different blocks.

* **Five pairs.** Four bowlers double up on each pair. There are 160
  couples with different doubled pairs (dot product 7) and 30 with the
  same one (8). Of the 168 single meetings let s be between bowlers
  doubling up on the same pair. Exactly 160 − (168 − s) + s = 2s − 8
  couples are odd. A peak-one draw must have sum at most 52.
* **Six pairs.** Every dot product is 6. Exactly 216 − 2 × 17 = 182
  single meetings would give a sum of 182.
* **Seven pairs.** Four bowlers miss each pair. Of 378 couples, 42 miss
  the same pair (dot product 6), the rest different pairs (5). If s of
  the 252 meetings are between bowlers missing the same pair, the sum
  at peak one must be 336 − (252 − s) + s = 84 + 2s, from 84 to 168.

## Keeping the groups

Build `c++ -O3 -std=c++17 fixed.cpp -o fixed` and run `python3 fixed.py`.
Fix the first block's lane labels, then try every permutation for each
remaining block subject to the floor and ceiling on visits. Try each time
order up to reversal (which negates all signed gaps and preserves the
movement limits). Seats travel with groups. For M = 3 through 7 the numbers
of layouts are 2, 1, 120, 1 and 3 respectively. Counting admissible time
orders across those layouts gives 48, 1, 4112, 360 and 1080. The six-pair
replacement uses blocks 4, 2, 3, 1, 6, 5 of the walking archive, then
renumbers pairs.

## Changing the groups

`cyclic.cpp` searches four offset words starting at the identity, each
visiting six different pairs. Take every left translate of each word in a
group of order M. Between classes, six distinct relative translations
mapping one coordinate to the other prevent repeated meetings. Score each
relative translation once and scale the ordered sum by M/2. Within each
class there are no meetings. Cycle the classes through seating positions,
giving each bowler three starts on either side and one or two turns at
each position. Every class contributes one bowler per pair in every block.

Build with `c++ -O3 -std=c++17 cyclic.cpp -o cyclic` and run
`./cyclic M 2` for M = 7, 8, 9, 10. The best cyclic keys are
(2,308), (2,344), (1,324), (2,410). The optional third argument selects
another group. These searches enumerate only designs with that symmetry.

| M | Mode | Group | Best at peak ≤ 2 |
|---:|---:|---|---|
| 8 | 1 | binary triples under XOR | 2, 320 |
| 8 | 2 | symmetries of a square | 2, 336 |
| 8 | 3 | C₂ × C₄ | 2, 336 |
| 8 | 5 | quaternion | 2, 528 |
| 9 | 4 | C₃ × C₃ | no peak one (run with cap 1) |
| 10 | 2 | symmetries of a pentagon | 2, 380 |

Build `c++ -O3 -std=c++17 label.cpp -o label` and run `python3 make.py`
to reproduce all four replacements. Pair numbering is optimised for walking
for each chosen set of words. From `qualifying/` run `python3 build_schemes.py`,
`python3 verify.py` and `python3 ../tools/build_pages.py` to refresh the library
and picker.

## Smaller rotations with repeats

Build `c++ -O3 -std=c++17 orbit.cpp -o orbit`. Here `./orbit M h cap`
partitions the M labels into sets of size h and rotates all sets one step
at once. Keep all h translates of each chosen history. Each translate
starts on a different pair in its set, so choose four representatives
per starting set. Reject overfull pairs, excess stays or quick returns,
triple meetings, excess repeats and gaps above the cap. Even before seating,
the following searches give no design.

| M | h | Peak cap | Repeat limit |
|---:|---:|---:|---:|
| 4 | 2, 4 | 4 | 29 |
| 5 | 5 | 2 | 6 |
| 6 | 3, 6 | 2 | 17 |
| 6 | 2 | 2 | 17 |

These symmetries are restrictive. Within an orbit there are no meetings.
Between two orbits every repeated meeting is replicated h times. Consequently
the number of repeats must be divisible by h, so matching the published
repeat count exactly is impossible in these families. The searches also
allow fewer repeats. They exclude no asymmetric designs.

## Unrestricted peak-one search, 4–7 pairs

Build `c++ -O3 -std=c++17 exact.cpp -o exact` and run
`for m in 4 5 6 7; do ./exact "$m" 1; done`. No run fills the draw.
This rules out a peak of one **even with arbitrary new groups and no seating
constraints**. Five and seven pairs therefore attain their optimal peak.

Choose as anchor a bowler with at most the average number of doubled
meetings, rounded down. With 2R endpoints among 4M bowlers, this gives
3, 0, 1, 0 respectively. At four pairs everyone has 18 meetings among
15 possible partners, so this anchor meets everyone. Only five couples
in the entire draw can fail to meet (120 − 144 + 29). Rename pairs in
order of first appearance in the anchor's history. All possible balanced
anchors are covered by 45, 15, 1, 1 words respectively.

Each remaining bowler is a balanced six-letter word. No word may occur
twice, as those bowlers would meet six times. Intersect the candidate set
with the words compatible with each choice in both meetings and takeover
gap. Remove words using full cells. Choose a (block, pair) still needing
occupants with the fewest candidates and try the possible first remaining
occupant in word order. Earlier candidates for this cell can then be dropped
in that branch. Stop when any quota is unreachable or a budget is exceeded.
The deepest partial selections reached, counting the anchor, were 10, 10,
15 and 9 bowlers respectively, short of 16, 20, 24 and 28.

## Four pairs — a peak of two is also impossible

Run `./exact 4 2`. Reversing all six blocks preserves the absolute gaps,
stays and quick returns. Taking the smaller of the anchor and its reversal
after renaming leaves 27 cases. At each step count unused candidates that
meet **every** selected bowler. The shortfall from the number of empty
places must fit within the remaining five-couple nonmeeting budget.
Discard candidates that would exceed either movement limit. Across
4,206,877,266 partial selections, only four reached 15 bowlers and none
reached 16. The optimal peak is therefore either three or four.

## How many histories would have to change?

A history is the six pairs one bowler visits. Allow a common permutation of
blocks and a common renaming of pairs for free. Match bowlers however we
like. A change can be as small as one different visit. Even before testing
seats, the following numbers of histories must change to lower the peak.

| Pairs | Peak sought | Changes forced by gaps among retained histories alone | Changes forced after trying to fill the draw |
|---:|---:|---:|---:|
| 4 | 3 | 0 | ≥ 10 of 16 |
| 6 | 2 | 2 | ≥ 10 of 24 |
| 8 | 1 | 16 | ≥ 25 of 32 |
| 10 | 1 | 20 | ≥ 26 of 40 |

Run `python3 retain.py` for the first bound. For each of the 360 time
orders up to reversal, join two old histories if their gap meets the cap.
The retained histories must form a clique. A greedy colouring bounds the
clique size in each branch. The printed counts are for the current order
and for the most favourable order respectively. This test ignores movement
limits, which explains the zero at four pairs.

To reproduce the completion checks and the nine-pair result below, run
these commands in this directory.

```sh
c++ -O3 -std=c++17 exact.cpp -o exact
c++ -O3 -std=c++17 extend.cpp -o extend
c++ -O3 -std=c++17 nine.cpp -o nine
python3 repair.py
```

* On four and six pairs, `exact.cpp` chooses exactly which old histories
  survive, excludes the other old words and tries all balanced replacements
  under the same limits as the unrestricted search. At six pairs, swapping
  the roles of pairs and blocks also preserves meetings. At least ten changes
  are required starting from this transposed draw too.
* On eight and ten pairs, `extend.cpp` tries to keep a subset of the
  specified size. It intersects the sets of compatible histories, then fills
  spare places from all remaining possibilities, including any other old
  histories. Ruling out a subset also rules out keeping any larger set.

These are lower bounds relative to the published draws. They leave open the
possibility of a better peak in a sufficiently different draw.

## Nine pairs — reducing the sum at peak one

At peak one the parity of each gap fixes its magnitude. A common block
permutation preserves every parity, so retaining all 36 histories can
never beat 324. In 352 of 360 orders at most 18 histories are mutually
compatible at peak one. The other eight orders admit all 36.

For each of those eight orders, try each possible first removed history.
Every genuinely new word forces removal of all original words with which
it would repeat a meeting or exceed the gap cap. Keep the union of the
forced removals and the first removal. If they leave an unfilled position
in any (block, pair), a new word must cover it, even if more original words
will be removed later. Try every such word compatible with the selected
new words and within the removal budget. When the budget is exhausted
there cannot be more new occupants of a cell than removals there. The
search would report inconclusive as soon as the new words caught up in
number with the removals, even before checking every quota.

No branch caught up with a budget of twelve. Thus improving the sum
requires changing at least **13 of 36** histories, after any common
renaming of pairs and permutation of blocks.
