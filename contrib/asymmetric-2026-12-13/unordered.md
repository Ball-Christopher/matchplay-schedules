# Symmetric scored groups with arbitrary weeks at 25

**An exact nine-week 1/1/7 draw at 25 must have trivial symmetry even on its collection of scored groups.** No permutation of the bowlers except the identity can preserve the 63 groups with their scores, even if it can break up every week. Whether a fully asymmetric draw exists remains open.

The [odd-prime argument](README.md#symmetry-restrictions) and Cauchy's theorem reduce the proof to excluding involutions. Any involution fixes an odd number of players, at least three since a fixed player's sole opponent on their degree-one night must be fixed too. The [inventory bounds](involution.md#five-or-more-fixed-players) exclude nine or more fixed players without assumptions on the weeks. The searches below cover all three remaining fixed counts.

| Fixed players | Inputs searched | Complete projections | Every orbit fits some week | Pass both tests |
|---:|---:|---:|---:|---:|
| [7](#completion-counts) | 166,978 | 14,762,376 | 0 | 0 |
| [5](#completion-counts) | 8,558 | 64,892,363 | 0 | 0 |
| [3](#three-fixed-players) | 800 | 115,374,524 | 6 | 0 |

These 195,029,263 projections include equivalent lists. In all but six, some group orbit cannot be used in any week. In the [six exceptions](#six-lists-that-pass-the-first-test), two different groups would need the same invariant group in two different weeks. The contradiction holds before choosing which member of each exchanged pair of players takes each seat. See [reproduction](#reproduction) for the code and checks.

## Two collections scoring all 300 pairs

[v25_groups.json](v25_groups.json) gives 63 scored groups. Within a group every pair scores except those listed under `unscored`. Players 1, 2 and 3 are fixed. The involution exchanges 4 with 5, 6 with 7, and so on through 24 with 25. Every opponent pair scores once, and each player has one appearance of degree one, one of degree two and seven of degree three.

This example came from completing a projection from the [three fixed weeks search](involution.md#three-fixed-players). To choose actual players, give each end of a swapped pair a binary label. For each exchanged pair of groups choose a label at each participating axis for one group, then flip all its labels for the other. Whenever two projections score the same two axes, the two XORs of the endpoint labels must differ. These are linear equations modulo two.

[check_groups.py](check_groups.py) checks the explicit scores, degrees and involution, then enumerates all weeks without symmetry conditions. It covers the least remaining player first and permits one pair, one trio and five foursomes. These are the only possible weeks, numbering groups from 1 in file order.

| Week | Group numbers | Image |
|---:|---|---:|
| 1 | 1, 7, 9, 10, 11, 12, 13 | 1 |
| 2 | 2, 4, 8, 16, 17, 18, 19 | 2 |
| 3 | 3, 5, 6, 14, 15, 20, 21 | 3 |
| 4 | 19, 22, 34, 44, 49, 53, 58 | 5 |
| 5 | 18, 23, 35, 45, 48, 52, 59 | 4 |

Weeks 1, 3, 4 and 5 use disjoint groups. Week 2 conflicts with weeks 4 and 5 through groups 19 and 18 respectively. **Four compatible weeks is the maximum for this collection.**

A separate [five-fixed example](v25_groups_f5.json) fixes 1–5 and exchanges consecutive pairs starting at 6–7. It also scores all 300 pairs and gives everyone the correct mix. There are exactly **three possible weeks**, all compatible. One uses groups 3–9, and two exchanged weeks use groups 14, 19, 27, 32, 40, 51, 56 and groups 15, 18, 26, 33, 41, 50, 57. This example comes from the four invariant mover-only foursomes case below.

Changing the binary labels cannot improve either result. [lift_groups.py](lift_groups.py) discards the choices of axis ends in the exchanged groups and solves the XOR equations for every orientation. In the bipartite graph joining axes to group orbits, flipping the labels incident to an axis renames its players. Flipping them at a group orbit just exchanges its two copies. Starting at a root in each component, use these flips to set all labels on a spanning forest to zero. The three-fixed projection has one normalised orientation. The five-fixed projection has four, one supporting three compatible weeks and the other three supporting only one each. These maxima apply to the two example projections only.

## Excluding seven and five fixed players

Each week has one pair, one trio and five foursomes. There are 43 full foursomes, a diamond and either a star with two path trios or a paw with three path trios. The remaining trios are triangles. See [scoring patterns](README.md#scoring-patterns-at-25-and-37) and the [involution setup](involution.md#setting).

An **axis** is a pair of players exchanged by the involution. An **invariant group** maps to itself, with its scores preserved. Every other group belongs to an orbit of size two. Write `f` for the number of fixed players, `N` for the number of full foursomes containing a single fixed player, `U` for the number of invariant foursomes on movers, and `L` for the number of exchanged pairs of full foursomes on movers. Count both copies in `N`. The total number of foursomes on movers is `U + 2L`.

### Starting cases

1. [fixed_counts.py](fixed_counts.py) supplies all inventories **before** its earlier tests on invariant weeks. [stationary.py](stationary.py) checks that their numbers of fixed seats can fit in nine weeks. Per week it allows zero or two fixed players in the pair, zero, one or three in the trio and zero, one, two or four in each foursome. A group containing just one fixed player among four must be exchanged. This first check ignores identities.
2. Assign fixed players to the invariant groups. The assignment records each fixed player's degree, including scores against movers. Require every fixed player to use each low degree exactly once, no repeated score among fixed players and an odd number of invariant high groups per fixed player. Once the other groups are chosen, each unscored pair of fixed players forces one full foursome with that pair and two movers. Assignments equivalent under permutations of the fixed players are merged. The first group is the unique star or paw. At subsequent steps use permutations stabilising all earlier choices, taking equal types in increasing order. Equivalently, the lexicographically least ordered representative always survives. The final comparison allows reordering within equal group types.
3. Each axis scores its internal match in a unique invariant group. Name the axes by those slots. Fill every slot where the internal match is omitted in all possible ways. These slots can occur in a path, star or diamond. Reject repeated degrees one or two, repeated fixed opponents and impossible quotas for the remaining full foursomes.
4. At five or three fixed players, [reduce_groups.py](reduce_groups.py) selects the desired range of `U` and merges equivalent residual problems. It uses pynauty to propose permutations of fixed players and axes. It checks the permutations and compares **all** relabelled input data used by the search, including the multiset of invariant groups, the low-degree masks, the axes met by each fixed player and the remaining counts. A star and a paw can merge if these data agree. The first encountered input determines the output label.

| Fixed | Type | Inventories fitting seats | With a fixed assignment | Inequivalent fixed assignments | Before filtering by U or merging |
|---:|---|---:|---:|---:|---:|
| 7 | Star | 37 | 18 | 1,071 | 72,591 |
| 7 | Paw | 37 | 19 | 1,308 | 94,387 |
| 5 | Star | 81 | 60 | 389 | 35,789 |
| 5 | Paw | 64 | 46 | 362 | 18,835 |
| 3 | Star | 15 | 13 | 31 | 58,444 |
| 3 | Paw | 19 | 13 | 27 | 17,356 |

At five the raw counts for `U = 0, 1, 2, 3, 4` are 20,661, 6,329, 4,703, 18,665 and 4,266 respectively. No larger value occurs. The reduction leaves 5,484, 1,612, 544, 749 and 169 inputs respectively. The completion test covers **all 8,558 reduced inputs at five**.

### Completing and checking the groups

[unordered.cpp](unordered.cpp) projects each exchanged pair of groups to a single row using the axes of its movers. Such a group cannot contain both members of an axis, since their score would repeat or the two path endpoints would repeat degree one. The two partial foursomes are invariant. A fixed player in an exchanged group must have degree three, by uniqueness of both low degrees, and consequently occupies a full foursome with three movers.

Between any two axes the four scores fall into two orbits, the two perfect matchings. A row scoring these axes consumes one orbit. An invariant group containing both axes consumes both. Two projected cliques cannot contain the same triple of axes, since the edge XORs around each triangle sum to zero modulo two, and reversing all three would change this sum.

- First choose the exchanged full foursomes with no fixed players. If one axis has met `S` fixed opponents and used `H` high appearances in invariant groups, it needs `7 − H − (f − S)` such rows. Indeed, each of the other `f − S` opponents requires one high appearance. Exhaust one axis at a time in increasing order of the chosen sets.
- For each fixed player, partition the axes still to meet into triples. These are the exchanged full foursomes containing that player. The largest split, of nine axes, has 280 partitions. A lookup table filters out partitions that use saturated edges.
- At most one exchanged orbit of paths remains. If present, choose its centre and two endpoints still needing degree one. Partition the remaining axes needing degree two into triangles. Each axis has at most three scores left, so it suffices to try pairs of unsaturated neighbours at the path centre and at the first remaining triangle vertex. The remaining edge orbits must form a matching on exactly the axes still needing degree one.
- Test each group orbit for membership in at least one projected week. Start with that orbit, cover each fixed player, the pair slot and the trio slot exactly once, then finish with mover-only foursomes. Each axis must contribute exactly two seats. An invariant group takes both seats of each axis it uses. Two exchanged copies of a mover-only full foursome may occur in one week. This test ignores the actual binary labels and allows the witness weeks for different orbits to conflict.

### Sharing work between equivalent choices

For `U = 0, L ≤ 7` and `U = 1, L = 6` at five fixed players, use `--twins`. Initially two axes are interchangeable if transposing them preserves both low masks, each fixed player's mask of opponents and the entire multiset of invariant groups. After each mover-only four, refine each class by membership in that four.

The search keeps only choices using the smallest available labels within each class. To see why this suffices, take a solution with lexicographically least sequence of chosen four masks among all relabellings allowed by these transpositions. The axis being exhausted is the first in its class because its quota and number of saturated incident edges tie within the class. If a choice omits a smaller equivalent axis, swapping it with the larger chosen one preserves the pivot and all earlier choices. Sorting the remaining fours at that pivot again can only make the first improvement occur sooner. This contradicts minimality.

At three fixed players the same option handles isolated invariant foursomes on movers. Here an isolated foursome contains two whole axes with no other invariant appearances, low degrees or fixed opponents in the input. Such foursomes can be permuted freely. Each is first touched at its smaller axis, since its axes are interchangeable and cannot occur together in a projected four. Require these first touches to use an initial segment of the still untouched foursomes, ordered by smaller axis. If one is skipped, exchange the two untouched foursomes to improve the mask just as above. A pivot in an untouched foursome already comes from the earliest such foursome by the tie rule.

For `U = 0, L = 8` at five fixed players, [batch_groups.py](batch_groups.py) relabels the axes in decreasing order of quota and orders the fixed players to put shorter partitions first. It keeps every input. There are just four quota vectors and no initially saturated edges. In `--batch` mode, the program checks equality of the starting edge capacities, quotas and number of mover-only fours, then enumerates those fours once per batch. It also shares the triple partitions for common prefixes of the fixed players' opponent masks. Each input retains its own low masks, remaining group counts and invariant groups for the completion and week tests.

### Completion counts

**At five and seven fixed players, every completed projection has a group orbit that cannot appear in even one projected week.** Thus these cases fail before the orientation and nine-week compatibility tests. Counts include equivalent lists and apply to this search order.

| Fixed | U and L | Label | Inputs | After mover fours | After all high groups | Complete lists | Survive |
|---:|---:|---|---:|---:|---:|---:|---:|
| 7 | Any | Star | 72,591 | 9,290,930 | 472,354,218 | 7,410,104 | 0 |
| 7 | Any | Paw | 94,387 | 11,272,858 | 388,306,926 | 7,352,272 | 0 |
| 5 | 4, 4 | Star | 123 | 13,678 | 63,176,192 | 480,576 | 0 |
| 5 | 4, 4 | Paw | 46 | 7,486 | 34,402,688 | 278,976 | 0 |
| 5 | 3, 5 | Star | 560 | 2,741,598 | 349,959,726 | 1,718,036 | 0 |
| 5 | 3, 5 | Paw | 189 | 939,978 | 91,079,022 | 1,109,024 | 0 |
| 5 | 2, 5 | Star | 128 | 1,917,720 | 3,357,510,336 | 11,148,096 | 0 |
| 5 | 2, 5 | Paw | 53 | 974,916 | 1,726,356,720 | 8,652,672 | 0 |
| 5 | 2, 6 | Star | 286 | 21,502,680 | 216,091,582 | 1,566,232 | 0 |
| 5 | 2, 6 | Paw | 77 | 5,438,664 | 18,007,308 | 2,171,518 | 0 |
| 5 | 1, 6 | Star | 141 | 2,504,346 | 100,618,185 | 1,625,244 | 0 |
| 5 | 1, 6 | Paw | 86 | 5,078,609 | 165,204,062 | 4,269,897 | 0 |
| 5 | 1, 7 | Star | 932 | 2,571,982,680 | 694,860,669 | 4,100,457 | 0 |
| 5 | 1, 7 | Paw | 453 | 1,371,581,760 | 308,144,492 | 2,215,462 | 0 |
| 5 | 0, 6 | Star | 29 | 128,359 | 73,784,792 | 2,058,526 | 0 |
| 5 | 0, 6 | Paw | 10 | 170,453 | 68,748,924 | 1,059,732 | 0 |
| 5 | 0, 7 | Star | 25 | 44,284,286 | 113,489,476 | 668,313 | 0 |
| 5 | 0, 7 | Paw | 24 | 45,822,797 | 128,663,545 | 801,944 | 0 |
| 5 | 0, 8 | Batch 0 | 3,978 | 68,212,080 | 2,294,964,352 | 11,522,784 | 0 |
| 5 | 0, 8 | Batch 1 | 14 | 57,138,480 | 6,295,448 | 6,583,512 | 0 |
| 5 | 0, 8 | Batch 2 | 1,283 | 7,730,340 | 365,362,246 | 2,462,746 | 0 |
| 5 | 0, 8 | Batch 3 | 121 | 183,960 | 19,233,900 | 398,616 | 0 |

The four batches have quotas `4443333332`, `5333333333`, `5443333322` and `6433333322`, respectively. The “After mover fours” column counts shared choices once per batch. The later counts include every input. Multiple low completions of one high assignment are possible.

The seven-fixed search excludes **14,762,376** complete projections. The five-fixed search excludes **64,892,363**, including 20,967,658 in the four batches. This settles both fixed counts without any assumption about where the groups are played.

## Three fixed players

With three fixed players the 75,800 raw inputs reduce to 800. Each fixed player has a single invariant high group. Indeed, each invariant high group supplies at least one fixed opponent, the degree-one group already supplies one, and there are only two other fixed players. The number of invariant high groups per fixed player must be odd. Thus each fixed player has three invariant appearances and six exchanged appearances, so `N = 18`.

The three fixed players use the [AB, BC and AC groups](involution.md#three-fixed-players) even without any fixed weeks. Each has to score one fixed opponent in a degree-one group and one in a degree-three group. Both degree-two opponents must therefore be movers. In particular no all-fixed trio is possible. The star or paw has a fixed centre A and a fixed leaf B. This forces a pair AC and a full foursome or diamond BC. The only additional group that can contain two fixed players is a diamond omitting their score.

Let `D = 1` if the diamond omits a score between fixed players and zero otherwise. The 45 foursomes give

```text
45 = 18 + (2 + D) + U + 2L.
```

Thus **even U means the diamond omits the score between two fixed players**. These two use their degree-two appearances in the diamond. Only one invariant trio remains, so at most one week can be fixed. The trio must be a triangle with the star and a path with the paw, by parity of the path total. In either case the star or paw and this trio supply one internal axis match between them. The BC group and diamond supply one each. The `U` invariant mover-only foursomes are full and supply two each. Of the eleven internal matches, that leaves `8 − 2U` invariant pairs of movers. There is also the AC pair. The other `2U` two-player groups therefore occur in `U` exchanged pairs. If `U = 0`, no two weeks can be exchanged because their pair groups would have to be exchanged.

For odd `U` the fixed players all use their degree-two appearances in trios, so there are three invariant trios. Let `r` be zero for the star and one for the paw. The number of invariant paths is `r + 2k` with `k = 0` or `1`. The AB group and three trios supply `r + 3 − (r + 2k) = 3 − 2k` internal axis matches. The BC group and the invariant mover-only foursomes supply `2U` between them, since the diamond removes one internal match in total. This leaves `8 − 2U + 2k` invariant pairs of movers. In particular, `U = 5` forces `k = 1`, so every path is invariant.

| U | L | All paths invariant | Two paths exchanged | Reduced inputs |
|---:|---:|---:|---:|---:|
| 0 | 12 | 0 | 7 | 7 |
| 1 | 12 | 15 | 31 | 46 |
| 2 | 11 | 0 | 13 | 13 |
| 3 | 11 | 360 | 58 | 418 |
| 4 | 10 | 0 | 13 | 13 |
| 5 | 10 | 303 | 0 | 303 |

As a check on coverage, [check_three.py](check_three.py) starts directly with the AB, BC and AC groups and the formulas above. It chooses the diamond and invariant paths, assigns axes by their internal matches and fills every omitted match. It bypasses the inventory generator, fixed-seat check and fixed-player assignment search. Using the same explicit relabelling key, it reproduces all 75,800 inputs with their multiplicities and exactly the 800 representatives.

### Even values of U

**All even values of U are excluded.** Across the 33 reduced inputs, every complete projection contains at least one group orbit that cannot occur in any projected week. The counts include equivalent projections as above.

| U | Search | Raw | Inputs | After mover fours | After all high groups | Complete lists | Survive |
|---:|---|---:|---:|---:|---:|---:|---:|
| 0 | Batch | 12 | 7 | 2,279,712,390 | 2,865,084,168 | 4,329,232 | 0 |
| 2 | Separate | 12 | 7 | 1,074,161,172 | 876,828,294 | 5,919,096 | 0 |
| 2 | Batch | 24 | 6 | 1,587,592,585 | 1,756,170,312 | 9,011,868 | 0 |
| 4 | Separate | 60 | 13 | 435,759,955 | 705,473,400 | 44,981,764 | 0 |

The separate searches use `--twins`. At `U = 4` the seven star inputs account for 24,618,032 complete lists and the six paw inputs for 20,363,732. At `U = 2` the separate searches have two isolated invariant foursomes on movers. The batch has only one.

For each batch, [batch_groups.py](batch_groups.py) reorders the axes by decreasing quota and the fixed players by opponent mask. At `U = 2` it tries the permutations of the three leading axes to align those masks. The batches have quota vectors `65544444444` and `55544444333`, respectively. The `--batch-twins` option combines [the two reductions](#sharing-work-between-equivalent-choices). It only orders interchangeable axes when that transposition preserves **every input** in the batch. The same rule applies to permutations of isolated foursomes as units. They must be isolated in every input, with the same partners by equality of the saturated edges. The mover-only counts are shared, while the high and complete counts include each separate input.

This excludes **64,241,960 complete projections**. The diamond is invariant and its two degree-two players form a distinguished pair. The involution must either fix both players or exchange them. Fixing both would force even `U`, so **it must exchange them**. The diamond may be the BC group or consist entirely of movers. In either case all three fixed players must receive their degree-two scores in three different invariant trios.

### Two axes with quota six

Recall that the quota of an axis is the number of exchanged pairs of full foursomes on movers in which it occurs. Each of its players appears in exactly one group of each such pair. The quota is `4 + S − H`, where `S` counts fixed opponents already scored and `H` counts high appearances in invariant groups. The three-fixed input generator gives no quota above six and at most two axes at six. The checks in [batch_groups.py](batch_groups.py) verify these bounds before splitting the reduced inputs. The quota multiset is preserved by the relabellings used in reduction.

For odd `U`, exhaust all 95 inputs with two axes at six using `--twins`. Again a group orbit fails the week test in every completed list. The path column counts exchanged **pairs** of path trios, so zero means all paths are invariant.

| U | Path pairs | Raw | Inputs | After mover fours | After all high groups | Complete lists | Survive |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 0 | 292 | 15 | 824,635,155 | 39,007,346 | 485,816 | 0 |
| 1 | 1 | 60 | 5 | 1,333,314,140 | 22,991,420 | 385,824 | 0 |
| 3 | 0 | 2,100 | 45 | 581,614,575 | 94,057,370 | 227,174 | 0 |
| 3 | 1 | 20 | 5 | 27,117,520 | 3,059,008 | 721,568 | 0 |
| 5 | 0 | 2,052 | 25 | 13,311,385 | 24,692,050 | 201,130 | 0 |

Thus **at most one axis may have quota six**. With the even cases, these searches exclude 128 of the 800 reduced inputs at three fixed players, covering 66,263,472 complete projections.

### Five invariant foursomes on movers

**All cases with `U = 5` fail.** The preceding table covers the 25 inputs with two axes at six. For the other 278 inputs the following search tests another 2,080,836 complete projections. Every one has a group orbit that fails the week test.

To group inputs for `--batch-twins`, draw a graph on the eleven axes with an edge for each invariant foursome on movers. Each edge saturates both score orbits between its endpoints. Each axis has only one internal match. Only the diamond can omit such a match in one of these foursomes, and it can omit just one. Consequently at most one axis can have degree two and none can have higher degree. Each component is a singleton, an edge or a path of length two.

[batch_groups.py](batch_groups.py) labels each component by its quotas, putting a path centre first and otherwise sorting by decreasing quota. It sorts components by size and then quota sequence. It uses fixed opponents and low masks to break ties, trying each order of the three fixed players. Each distinct sequence of component labels gives one batch. For example, the suffix `5-5-33-33-43-443` records two singletons, three disjoint edges and a two-edge path with centre quota four. The C++ search checks the quotas and saturated edge set on every input before sharing the mover-only search. In particular it still tests each separate set of invariant groups.

| Axes at six | Batches | Raw | Inputs | After mover fours | After all high groups | Complete lists | Survive |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 13 | 38,304 | 152 | 233,150,045 | 501,597,342 | 1,438,964 | 0 |
| 1 | 12 | 21,888 | 126 | 16,851,961 | 142,701,877 | 641,872 | 0 |

### One and three invariant foursomes on movers

After the preceding exclusions, 394 inputs remain. The number of invariant two-player groups is one for AC plus `8 − 2U + 2k` for movers, giving three, five or seven. The same component labelling as at five invariant foursomes gives 39 batches. Within each batch the number of exchanged path pairs is constant.

For the 214 inputs with one axis at quota six use `--batch-twins`. For the other 180 use `--expand`. This option takes the singleton components with quota five, excluding the initial pivot. Permuting them preserves all the mover quotas and saturated edges, but can change fixed opponents, low masks and invariant groups. Before reducing the mover search, attach **every permutation** of those data to each input, including the identity. The expanded batch is therefore closed under all these permutations, so the same smallest-label rule applies to this whole class. Ordinary transpositions outside the class must still preserve every input. Isolated invariant foursomes are disjoint from the new class. The input counts are before expansion. The high-group and complete-list counts include every image tested, so equivalent lists can contribute more than once.

For speed, the three-fixed search can finish the last two mover fours together. Their union must equal the axes with a positive quota and their intersection must equal those still needed twice. A larger quota is impossible. They share at most two axes by the triple test. Precompute every unordered pair of fours for each such union and intersection. Reject saturated edges in either four and previously used edges in their intersection. Put the four containing the current pivot first, using increasing order if both contain it. The usual ordering and symmetry tests apply to the first choice. The second is then forced.

| U | Path pairs | Axes at six | Batches | Raw | Inputs | After mover fours | After all high groups | Complete lists | Pass first test | Survive |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1 | 1 | 3 | 156 | 18 | 832,028,417 | 90,847,664 | 733,162 | 0 | 0 |
| 3 | 0 | 1 | 13 | 6,720 | 171 | 663,902,194 | 867,856,623 | 1,055,560 | 0 | 0 |
| 3 | 1 | 1 | 4 | 204 | 25 | 265,539,086 | 126,543,120 | 10,972,152 | 0 | 0 |
| 1 | 1 | 0 | 2 | 36 | 8 | 1,822,143,569 | 239,062,104 | 852,256 | 0 | 0 |
| 3 | 1 | 0 | 7 | 260 | 28 | 1,392,569,079 | 785,710,888 | 32,179,760 | 6 | 0 |
| 3 | 0 | 0 | 10 | 3,600 | 144 | 3,739,924,194 | 1,525,195,336 | 1,237,326 | 0 | 0 |

Together the four three-fixed tables account for all 75,800 raw cases, 800 representatives and **115,374,524 complete projections**. The [per-file counts](unordered_counts.tsv) identify where the six exceptions occur.

### Six lists that pass the first test

In [these six lists](blocked.txt), **every group orbit belongs to some possible projected week**. A second test is needed. Consider an orbit with two groups. If the groups cannot play together, they need two different weeks. No invariant group can be compulsory in both weeks, since it occurs only once in the season.

For each exchanged orbit, [unordered.cpp](unordered.cpp) first tries to form a week containing both copies. This is possible only for a mover-only four because the other types would repeat a fixed player, the pair slot or the trio slot. If the two copies must play separately, remove one invariant group at a time and try to form a week with one copy. Failure proves that the removed group is compulsory.

[check_blocked.py](check_blocked.py) independently lists **all** projected weeks for the six cases. It enumerates a pair, a trio and the first two of five sorted foursomes, then looks up every possible last three foursomes giving the required seat totals. All six certificates are especially simple. The indicated orbit fits just one projected week. That week takes only one copy and requires the indicated invariant group.

| List | Possible weeks | Exchanged orbit | Required invariant group | Only week using the orbit |
|---:|---:|---:|---:|---|
| 1 | 7 | 13 | 10 | 36, 10, 13, 17, 23, 29, 31 |
| 2 | 7 | 13 | 10 | 36, 10, 13, 17, 25, 29, 31 |
| 3 | 9 | 13 | 2 | 2, 32, 13, 23, 28, 29, 30 |
| 4 | 9 | 13 | 2 | 2, 32, 13, 23, 28, 29, 31 |
| 5 | 7 | 13 | 7 | 7, 10, 13, 15, 21, 28, 29 |
| 6 | 8 | 21 | 2 | 2, 10, 21, 25, 26, 28, 31 |

In each line of `blocked.txt` the two numbers after `blocked` identify the exchanged orbit and compulsory group. Number the following fields from 1. The first 11 are invariant and the other 26 occur twice. In each field the first mask uses bits 0–2 for the fixed players and bits 3 and 4 for the pair and trio slots. The second mask specifies the axes. The tests ignore binary labels, so choosing different players at the ends of the axes cannot remove these contradictions.

## At most one involution

The next two bounds are independent checks from before the three-fixed search was complete. Neither is needed for the full exclusion.

By the [order restrictions](involution.md#excluding-order-four), two different nonidentity symmetries would generate a Klein four-group. Count pairs consisting of a player and a group element fixing that player. The identity contributes 25 and the three involutions contribute three each, giving 34. Every player orbit contributes exactly four such pairs by orbit-stabiliser. Since four does not divide 34, there is **at most one nonidentity symmetry**.

### Alternative check using only the seven-fixed exclusion

The following earlier argument can still be used independently of the full five-fixed search.

By the [order restrictions](involution.md#excluding-order-four), two different nonidentity symmetries would generate a Klein four-group. Its three involutions each fix three or five players by the seven-player exclusion above. Call players fixed by all three *common*. Every orbit has size one, two or four. Each two-player orbit is fixed pointwise by exactly one involution. A four-player orbit is regular, so each involution moves all its members.

The number of common players is odd. A common player needs a common opponent on their degree-one night, so there are at least three. If there were five, no two-player orbits could exist. A common player could then meet movers only in full foursomes with three movers, since any invariant group containing that player is too small to accommodate a whole four-player orbit. Twenty is indivisible by three.

There are therefore three common players. Each one's degree-two group is invariant under the whole group. Its two opponents cannot both be common, since the degree-one group already supplies one of the two common opponents. They must form a two-player orbit. The other common opponent is met in an invariant high group, so the other two seats in that group give a **different** two-player orbit. No further high group of this player can be invariant under the whole group, as its three opponents would have to include a common player.

There must be at least two two-player orbits and at most three, since each involution fixes at most two players beyond the common three. The other 22 players split into twos and fours, so the number of twos is odd. Hence there are exactly three two-player orbits and four regular orbits. Each involution fixes five players.

Choose one common player. Their six high groups outside their sole invariant high group split into orbits of size two or four. At least one orbit has size two. Choose an involution `h` stabilising both groups of that orbit. This player now has at least three invariant high groups under `h`, and each of the other four fixed players has at least one. Thus the number of full foursomes with one fixed player is `N ≤ 35 − 3 − 4 = 28`.

Project by `h`. A second involution acts as a single transposition on the five fixed players. On the ten axes it interchanges four pairs and preserves two axes individually. On one of those two it fixes both members, and on the other it exchanges them.

A projected mover-only full foursome preserved by the second involution cannot contain either individually preserved axis. Its four axes would have to include **both** by parity. But on the two actual foursomes in this orbit, the second involution would have to preserve each one because of the pointwise fixed axis, and exchange them because of the other axis. Consequently the mover-only full foursome quotas at those two axes must be even.

[klein.py](klein.py) uses all five-fixed starting cases with `N ≤ 28`, without the restriction on `U` or any input merging. It tries all the indicated actions preserving the projected invariant groups, low-degree masks and fixed opponents. It requires the mover-only foursomes and the triple partitions for fixed players to be preserved by the second action. It checks the remaining groups without imposing this extra symmetry.

| Stage | Count |
|---|---:|
| Candidate actions on starting cases | 1,262 |
| Even quotas on both preserved axes | 1,088 |
| After mover-only full foursomes | 76,240 |
| After all high groups | 837,840 |
| Complete projections | 0 |

The program checks that no exchanged path remains after the parity filter. Every way to add the remaining triangles leaves an invalid matching. This excludes the Klein four-group, so **the scored groups have symmetry group of order one or two** in any solution.

## At most two pairs of exchanged weeks

Suppose three pairs of weeks are exchanged. All groups in those six weeks are exchanged, since an invariant group would have to occur in both weeks of a pair. Each fixed player is in a separate full foursome in each of those weeks. Five fixed players are impossible by the [seven requirements argument](involution.md#five-fixed-players), which only needs those six weeks.

With three fixed players, each has two invariant low groups and an odd number of invariant high groups. All three appearances in the remaining weeks must therefore be in invariant groups. Each of those weeks needs an invariant trio containing a fixed player by parity. The [AB, BC and AC argument](involution.md#three-fixed-players) uses only these facts about the fixed players. Hence the AB and BC weeks each have a pair and four further foursomes on movers, and the AC week has five foursomes on movers.

In one week call a group *split* if its image is a different group outside that week. Every axis used by a split group must also occur in a second split group of the week, to seat its other member. Two split groups in an AB or BC week cannot share two axes. Both score all their edges, so the image of one would repeat the other's score on those axes. Consequently a split foursome requires four different other split groups. In an AB or BC week that would force all four mover foursomes and the pair to split. Each of the four foursomes would then need to share an axis with the pair, which has only two seats. The pair cannot split alone either.

Thus the AB and BC weeks are invariant. The AC week must also be invariant since the collection of all other groups is preserved. This contradicts the earlier exclusion of [three invariant weeks](involution.md). In particular at least three weeks in a solution with symmetric groups must have images that are **not weeks**.

## Reproduction

Use Python 3.10 or later with assertions enabled and a C++17 compiler. The input reduction for three and five fixed players needs pynauty. These commands run from this directory. The larger completion searches can take hours of processor time. Set `--jobs` to suit the machine. Outside batch mode, each line is independent and the counters can be added by label. The C++ executable returns failure on a survivor.

```sh
set -e
work=$(mktemp -d)
python3 check_groups.py
python3 lift_groups.py
python3 fixed_counts.py
python3 stationary.py 7 > "$work/seven"
python3 stationary.py 5 > "$work/five"
python3 stationary.py 3 > "$work/three"
c++ -O3 -std=c++17 unordered.cpp -o "$work/search"
"$work/search" < "$work/seven"
for u in 0 1 2 3 4; do
  uv run --with pynauty==2.8.8.1 python reduce_groups.py --minimum "$u" --maximum "$u" \
    < "$work/five" > "$work/u$u"
done
"$work/search" < "$work/u4"
"$work/search" < "$work/u3"
for l in 5 6; do
  awk -v l="$l" '$4 == l' "$work/u2" | "$work/search"
done
awk '$4 == 6' "$work/u1" | "$work/search" --twins
awk '$4 == 7' "$work/u1" | "$work/search"
for l in 6 7; do
  awk -v l="$l" '$4 == l' "$work/u0" | "$work/search" --twins
done
python3 batch_groups.py "$work" < "$work/u0"
for file in "$work"/eight-*.in; do
  "$work/search" --batch < "$file"
done
uv run --with pynauty==2.8.8.1 python reduce_groups.py < "$work/three" > "$work/three-reduced"
uv run --with pynauty==2.8.8.1 python check_three.py "$work/three" "$work/three-reduced"
python3 batch_groups.py --three "$work/batches" < "$work/three-reduced"
python3 check_blocked.py
python3 check_batches.py "$work/search" "$work/batches" --jobs 8
# Optional independent Klein four-group test
python3 klein.py < "$work/five"
```

[check_batches.py](check_batches.py) compares all three-fixed inputs and completion counts with [unordered_counts.tsv](unordered_counts.tsv) and checks the full multiset of blocked lists. Use `--only 'batch-u5-*.in'` for a smaller run. To reproduce the raw column run `batch_groups.py --three` on `"$work/three"` in another directory and count the lines per file. For manual completion runs use `--twins` on the single and sixes files, `--batch-twins` on batch files and `--expand` on expand files. Sum the star and paw counters for each separate search file.

For parallel batch runs append `i k` after the mode for every `i` from zero to `k − 1` on the same input file. The prefix number modulo `k` determines the shard at the second choice of a mover-only four for `--batch`, the seventh choice for three fixed players with even `U` and the fourth choice for odd `U`. Count the input lines once per file and add all other counters across shards. The reported batches used 64 shards each at five fixed players and for even `U`, 32 each at `U = 5` and 128 each at `U = 1, 3`.

The first nine fields of a starting case are the fixed count, paw flag, `N`, `L`, the numbers of exchanged orbits of pairs, paths and triangles, and the degree-one and degree-two masks already used on movers. Then come one mask per fixed player of axes already met, the number of invariant groups and their triples of size, fixed-player mask and axis mask.
