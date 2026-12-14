# Takeovers on three- and four-bowler pairs

This extends the [four-bowler six-block search](../six-blocks/README.md) to
48 draws. Compare the largest absolute takeover gap first, then the sum
over unordered couples. Hold all ten earlier scores fixed and allow no more
stays or quick returns than in each starting draw. The starting point here
includes the four improvements in the six-block search.

Thirty-one draws improve. Twenty-two reduce the peak, nine reduce the sum at
the same peak. The combined gap falls from 14,308 to 11,798. Total walking
rises from 19,318 to 19,466 pair lengths. The two linked ten-block draws
on eight and ten pairs of four keep their published session structure.
Seventeen peaks are proved optimal, eight of them with the optimal total too.

**Bold** means the peak is proved optimal. A star means the total is also optimal at that peak. Each cell gives peak / total. Arrows mark changes in this pass.

### 3 bowlers per pair

| Pairs | 6 blocks | 8 blocks | 10 blocks |
|---:|---:|---:|---:|
| 3 | **2 / 30** ★ | 5 / 57 → **3 / 51** ★ | 4 / 45 → **1 / 17** |
| 4 | **2 / 40** ★ | 3 / 66 → **2 / 42** ★ | 4 / 80 → 3 / 68 |
| 5 | 3 / 110 → **3 / 90** ★ | 4 / 115 → 3 / 115 | 4 / 128 → 4 / 124 |
| 6 | 3 / 152 → **2 / 156** ★ | 4 / 196 → 4 / 174 | 5 / 232 → 3 / 192 |
| 7 | 2 / 175 → **2 / 147** | 4 / 225 | 5 / 296 → 3 / 292 |
| 8 | 3 / 248 → **1 / 120** | 3 / 256 → **1 / 192** ★ | 5 / 420 → 4 / 344 |
| 9 | 3 / 333 → 1 / 189 | 3 / 486 → 2 / 180 | 2 / 180 |
| 10 | 3 / 372 → 1 / 130 | 4 / 458 → **1 / 160** | 4 / 546 → 2 / 420 |

### 4 bowlers per pair

| Pairs | 6 blocks | 8 blocks | 10 blocks |
|---:|---:|---:|---:|
| 3 | **2 / 60** ★ | 5 / 80 → **2 / 32** | 5 / 84 → 3 / 96 |
| 4 | 4 / 114 | **3 / 80** | 5 / 202 → 4 / 198 |
| 5 | **2 / 120** | 4 / 240 → 4 / 218 | 4 / 212 → 4 / 192 |
| 6 | 3 / 258 | 5 / 372 → 4 / 366 | 5 / 406 |
| 7 | **2 / 308** | 4 / 458 → 4 / 454 | 5 / 602 → 5 / 534 |
| 8 | 2 / 320 | 3 / 512 → 3 / 448 | 5 / 696 |
| 9 | **1 / 324** | 3 / 756 → 2 / 288 | 4 / 668 |
| 10 | 2 / 380 | 3 / 750 → 2 / 500 | 5 / 1060 |

## Exact results for three bowlers per pair

* Three pairs, six blocks. The existing (2, 30) is optimal. All 54
  meetings are doubled since there are 27 repeats and at most two meetings
  per couple. Exhaustion gives 30 even without seating.
* Three pairs, eight blocks. Every couple meets twice. No draw reaches
  two. At peak three the minimum total is 51, down from (5, 57).
* Four pairs, six blocks. The existing (2, 40) is optimal. The 72
  meetings include seven repeats, so exactly one of the 66 couples
  never meets. Start with that couple, naming pairs in the first
  bowler's order of use and putting the bowler with fewer stays plus
  quick returns first. Both meet eight opponents once and two twice.
  Every other bowler meets all eleven opponents. Exhausting
  balanced words at peak two, allowing up to seven stays and five
  quick returns and ignoring seats, rules out any total below 40.
  Run `c++ -O3 -std=c++17 totals.cpp -o totals && ./totals 4`.
* Four pairs, eight blocks. The peak-one test below fails. At peak two,
  every couple has visit-count dot product 16. Of 66 couples, 30 meet
  twice, leaving 36 mandatory odd gaps. To beat 42, at most two doubled
  couples could have gap two. At least eight bowlers avoid both of those
  couples, and at most 13 stays and quick returns are available. Pick one
  of the eight incurring at most one movement penalty as the first bowler.
  Add the number of still missing single meetings to the running gap sum
  as a lower bound. Exhaustion rules out a total below 42.
* Five pairs, six blocks. Both scores (3, 90) are optimal. The single repeat
  identifies a unique couple who meet twice. Start with their two
  histories, then require at most one meeting for every other couple.
  Each bowler visits all five pairs and doubles one. Each pair has 18
  visits from 15 bowlers so three bowlers must double it. Fill the
  30 block/pair cells and these five extra quotas, each of capacity
  three, choosing the one with fewest candidates. A word can incur
  at most one stay or quick return. Enforce the limits of four stays
  and three quick returns. No completion at peak two exists, even
  ignoring seats. Pair names can be assigned in order of use, the
  first two players exchanged and time reversed without affecting
  feasibility. Run `c++ -O3 -std=c++17 five.cpp -o five` and
  `./five 2 999`. A final bound of 999 means no solution.
  At peak three, `./five 3 90` rules out any total below 90.
  With an exclusive bound of 91 the search finds 90. The seated
  draw attains that bound.
* Six pairs, six blocks. No repeated meetings. Peak one is impossible
  and the minimum at peak two is 156. This improves (3, 152) under the
  peak-first comparison.
* Eight pairs, eight blocks. Every bowler visits every pair once. Each
  couple has eight shared visits. A meeting removes one, leaving seven
  comparisons, hence an odd gap. The 192 meetings are all distinct. The
  new (1, 192) achieves both bounds.

The exhaustive tests use a relaxed problem without seats. Every balanced
history is a word. Choose the next occupant of the unfinished (time, pair)
cell with fewest candidates, discarding words incompatible in meetings or
gap and words using full cells. Each branch tries the first remaining
occupant in word order. The very first selection is special. The cell
is (0, 0) by symmetry, and we can name the pairs in order of first use
by this bowler. Do not discard earlier words on this first choice.
Cumulative repeats, stays, quick returns and gap totals cannot decrease.
Whenever a complete draw improves the total, tighten the bound. The
library witnesses meet the seat constraints too.

Build with `c++ -O3 -std=c++17 small.cpp -o small`. Arguments are M K B,
minimum and maximum meetings, repeat budget, stay and quick-return budgets,
gap cap and exclusive total bound. An unchanged 999 means no solution in
these tests.

```sh
./small 3 3 6 0 2 27 9 6 2 31
./small 3 3 8 2 2 36 16 4 2 999
./small 3 3 8 2 2 36 16 4 3 999
./small 4 3 8 1 2 30 7 6 2 42
./small 6 3 6 0 1 0 0 0 1 999
./small 6 3 6 0 1 0 0 0 2 999
```

## Further optimal peaks

For eight pairs at six blocks and ten at eight blocks, each bowler misses
two pairs. Each pair is missed by six bowlers at K = 3. Two bowlers share
an odd number of visited pairs only when their missed sets overlap in
exactly one place. For a given bowler at most ten others can do this
(five per missed pair). If every gap were zero, every meeting would need
odd overlap. Each bowler meets 12 or 16 different opponents. Therefore
zero is impossible and the new peaks of one are optimal.

For three pairs of three at ten blocks, each bowler visits one pair four
times and the others three times. Three bowlers have each possible extra
pair. There are 27 couples with different extra pairs, with visit-count
dot product 33. Only 18 of the 36 couples can meet three times as all
others meet twice. At least nine gaps must therefore be odd. The new
peak of one is optimal.

The following peak-one tests all fail, even without seating. This proves
the optimal peak of two at four pairs of three for six and eight blocks,
seven pairs of three for six blocks, and three pairs of four for eight
blocks. The five-pair six-block test here is superseded by the stronger proof above.
The final test rules out peak two for four pairs of four at eight
blocks, proving the existing peak of three optimal.

```sh
./small 4 3 6 0 2 7 7 5 1 999
./small 4 3 8 1 2 30 7 6 1 999
./small 7 3 6 0 1 0 0 0 1 999
./small 3 4 8 1 3 78 16 16 1 999
./small 5 3 6 0 2 1 4 3 1 999
./small 4 4 8 1 2 72 9 11 2 999
```

For four pairs of three at six blocks, 72 meetings with at most seven
repeats leave at most one couple that never meets. At least ten bowlers
meet everyone. With at most twelve stays and quick returns combined,
one of those ten incurs at most one. Choose that bowler first. For five
pairs of three, at least thirteen bowlers have no repeated opponent.
At most seven incur a stay or quick return, so choose a first bowler
with neither a movement penalty nor a repeated opponent.

For three pairs of four at ten blocks, the peak lies between two and
three. With 19 stays and 25 quick returns available among 12 bowlers,
at least one has at most three of these penalties. Choosing such a
bowler first, `./small 3 4 10 2 3 114 19 25 1 999` rules out peak one
without seating. Whether peak two is attainable remains open.

## Reproducing the other searches

The stored draws are the witnesses. From this directory build the search
and numbering tools with the following commands.

```sh
for f in translate label reorder; do c++ -O3 -std=c++17 "$f.cpp" -o "$f"; done
python3 make.py
uv run --no-project --with z3-solver python seats.py
uv run --no-project --with z3-solver python four.py
python3 order.py
```

* `translate.cpp` extends the [translation search](../six-blocks/README.md)
  to K classes and B blocks. Arguments are M K B, group mode, peak cap
  and optionally a limit on first rows. For example, `./translate 10 3 8 2 2 3000`
  tries the first 3,000 eligible starting words over the pentagon symmetry
  group. Modes 0, 1, 2, 3 and 4 use cyclic, XOR, dihedral, C₂ × C₄ and
  C₃ × C₃ respectively. The chosen words are in `make.py`. The class
  index plus block index modulo K gives the seat. Numbering is optimised
  for each selected design by `label.cpp`. These searches are restricted
  to particular families. The ten-pair eight-block runs also limit first rows.
* `seats.py` and `four.py` seat the selected small-search histories.
  With three bowlers every couple follows in one direction per meeting.
  Require both directions on repeats. With four bowlers in the three-pair
  eight-block draw all couples must be consecutive at least once and
  no directed follow may occur twice. Check seat and side spreads and
  verify the entire draw with the standard evaluator before saving.
* `order.py` tests the recommended and archived layouts matching the ten
  fields. For each, `reorder.cpp` tests all block orders up to reversal.
  Renaming pairs is free for takeover scores. Keep the two linked draws
  intact. Rerunning starts from the current library. The improvement
  scripts write only better witnesses to qualifying/results/succession.
* From qualifying run `uv run --no-project --with ortools python build_schemes.py`,
  `python3 verify.py`, `python3 ../contrib/succession-2026-12-14/check.py`
  and `python3 ../tools/build_pages.py`. Run `python3 report.py` from here
  for the tables. The starting values in `before.json` are peak, sum,
  worst walk, longest move, total walk, stays and quick returns.

## Reassigning intact groups

The follow-up search improved six draws, all with three per pair.
Compared with the preceding recommendations, the combined gap fell
from 12,010 to 11,900 and total walking rose from 19,356 to 19,450.
Quick returns increased by one on four pairs at ten blocks, six pairs
at eight blocks and seven pairs at ten blocks. All remain within the
original caps.

For each starting draw keep the groups and seats in each block. Try
assigning the groups to pairs afresh in every block. With at most five
pairs, fix the first block and permute the remaining blocks' pair labels
independently. On larger draws, first enumerate legal choices for one
pair, one group from each block. Choose disjoint sets of these groups
until every group is used, numbering pairs by the first block. These
searches enforce balanced visits. For each layout try all orders up
to reversal under the stay and quick-return limits. If the incumbent
peak is one, skip layouts whose odd gaps already force its total or
more. Renumber physical pairs for walking after improving the gap.

The following searches exhausted the layouts of the **given groups**.
The counts include layouts rejected by parity. These are conditional
results. Other groupings may improve any unstarred total.

| Bowlers | Blocks | Pairs in order | Layout counts in the same order |
|---:|---:|---|---|
| 3 | 6 | 7 | 4 |
| 3 | 8 | 5, 6, 7, 9, 10 | 11, 13, 1, 6, 283 |
| 4 | 8 | 3 through 10 | 2, 24, 1, 1, 8, 4, 5, 33 |
| 3 | 10 | 3, 4, 5, 6, 8 | 4, 283, 1, 994, 192 |
| 4 | 10 | 3 through 7 | 1, 1, 1, 1, 1 |

Build `reorder` and `label` as above, then run

```sh
c++ -O3 -std=c++17 layouts.cpp -o layouts
python3 layouts.py M4_K3_B10 M5_K3_B8 M6_K3_B8 M6_K3_B10 M8_K3_B10
python3 layouts.py --limit 3500 M7_K3_B10
python3 layouts.py --limit 1500 M9_K4_B10 M9_K3_B10
```

The last two commands sample the start of the enumeration. Seven pairs
of three improved to (3, 292) after testing 15,676,140 admissible
orders across 3,500 layouts. On nine pairs the first 1,500 layouts
each gave 123,652,080 orders with four per pair and 1,098,720 with
three. Neither nine-pair draw improved. These limited runs do not
establish optimality. The script starts with the current library
and saves improvements as it finds them. Reordering a draw changes the
enumeration order, so a limited rerun may search a different subset.

## Ten pairs of three, ten blocks

The preceding draw scored (4, 522). Reassigning intact groups gave just
one balanced layout up to pair names. None of the 1,814,400 orders up to
reversal improved it. Changing the groups gave (3, 380), then reordering
gave (2, 420). A second design reaches the same takeover scores with the
original worst walk of 35 and longest move of nine. Walking rises from
910 to 934 with no stays or quick returns. The new groups also have just
one layout and no better order.

Split the pairs into two sets of five. Each of six words visits each pair
once. Develop each word into five bowlers by adding a common shift modulo
five within each set. Each block has three words in each set, so every
pair has three bowlers. The ten triples visiting the second set form a
2-(6,3,2) design. Any two words are in the same set four times. Require
four distinct differences modulo five to prevent repeated meetings.
The search uses simulated annealing to change the order of blocks and
swap labels within a set for one word. The saved words are in `orbit.py`.

For each three-block stretch, match the 30 groups to the 30 bowlers,
once for each position. This works because each side of the bipartite
graph has degree three and removing a perfect matching decreases every
degree by one. The last block adds a fourth appearance in one position.

Moving the first block to the end preserves each gap when everyone visits
each pair once. Two bowlers meeting in that block have no other visits
to its pair. Otherwise each has one comparison with the other's first
visit, and the changes cancel. Try all cyclic cuts and physical pair
numbers for walking. This also reduces walking from 440 to 432 on eight
pairs of three at eight blocks while keeping the optimal (1, 192).

Of 435 couples, 300 meet once. Each has nine takeover comparisons and
must have an odd gap. The remaining 135 have even gaps. In this draw
60 of them have gap two and the other 75 split evenly. Peak one would
require exactly (1, 300) and remains open.

With `label`, `layouts` and `reorder` built, run

```sh
c++ -O3 -std=c++17 orbit.cpp -o orbit
./orbit 3 2 999
python3 orbit.py
python3 layouts.py M10_K3_B10
python3 make.py
```

The search arguments are seed, target peak and exclusive sum bound at
that peak. The Python script regenerates the witness independently of
the random search.

## More checks on fixed groups

Use `python3 layouts.py --archive --limit 2000 M3_K3_B10 M3_K4_B8`
to include other saved draws tied on the ten scores. The archived
three-pair, three-bowler ten-block layouts numbered 38 each in opt and
walk, with only one per archive surviving parity. Neither improved the
total. The four-bowler eight-block archives each had one layout and
also gave no improvement. At six blocks with four bowlers, the current
eight- and nine-pair draws have four and 84 layouts respectively. Neither
improved.

### Nine pairs, ten blocks

With four per pair, **(4, 668) is optimal for the current groups**.
Any improvement requires changing who bowls together in at least one
block. With three per pair, (2, 180) survives a more limited search.

Remove the block that leaves every bowler visiting each pair once.
There are 9! ways to reassign the removed groups to pairs. All are
balanced and distinct up to pair names since the other nine blocks
are fixed. The independent layout count is exactly 362,880 with four
per pair, so this covers every layout. With three per pair the count
exceeds 30 million, so the same argument covers only a subset.

Try all orders of the nine blocks up to reversal and every insertion
point for the extra block. For each couple start with the signed gap
on the nine blocks. Each bowler's extra visit compares with one visit
by the other bowler. Together these change the gap by −2, 0 or 2.
An excessive base gap therefore forces both comparisons to reduce it.
Use those conditions to restrict the possible pairs for each group.
Choose a group with fewest options, assigning a different pair to each
group. Check stays and quick returns against the two blocks either
side of the insertion. Accumulate absolute gaps only for couples whose
two groups have been placed. At either end the two changes always cancel,
so skip that insertion if the base scores cannot improve the incumbent.
This covers 658,409,472,000 layout and order combinations by pruning.

```sh
c++ -O3 -std=c++17 layouts.cpp -o layouts
python3 layouts.py --count --limit 30000000 M9_K4_B10 M9_K3_B10
c++ -O3 -std=c++17 extra.cpp -o extra
python3 extra.py
```

## Remaining searches

The runs below were stopped before exhaustion. At three pairs, the seated
witnesses reach (1, 17) and (2, 32) respectively. Their peaks are settled
but neither total is proved minimal.

```sh
./small 3 3 10 2 3 54 18 16 1 999
./small 3 4 8 1 3 78 16 16 2 999
```
