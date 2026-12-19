# Asymmetric 25 in nine weeks · 15–18 December 2026

**The best verified draw covers 294 of 300 distinct pairs.** The [nine-week schedule and construction by hand](294.md) give 17 players all 24 opponents, four players 23 and four players 22. Everyone has the 1/1/7 mix and balanced positions. Four players each miss one lane pair. One player returns to the same lane pair the following week. The [paw draw](v25_294b.json) reaches 266 after eight weeks.

The improvement comes from [splitting the players into 12 and 13](#changing-the-split). The 12 meet everyone once. The other 13 fill vacancies in the first eight weeks and play among themselves in the ninth. They cover 72 of their 78 pairs. This construction gave six scored draws at 294, up to relabelling. This is optimal for the [paired starting weeks](#the-conditional-294-bound) with all pairs involving the 12 scored exactly once.

**The [evolutionary search](#evolving-complete-nine-week-draws) found [two more stars](294.md#two-further-star-draws).** All eight 294 draws share the same 43 fully scored foursomes in their weeks up to relabelling. Reaching 295 requires [replacing at least six foursomes](#reassigning-every-week) even with free week assignments. Counting a change of week as well, [at least seven must change](#changing-the-full-foursomes). Selection raised the frequency of 294 about ninefold, but independent mutation found the same eight designs.

**The [search starting from compatible weeks](#five-weeks-including-partially-scored-foursomes) rules out 295 if any five weeks use only the scored foursomes from the eight known designs.** The groups can move between weeks and all pairs and trios can change. A separate search from scratch gives [at most 297](#allowing-two-repeats-in-the-rotation) if five ordinary weeks of full groups develop under a permutation of order five. Neither restriction is required by the problem.

**[Which constraints matter?](#18-december--separating-the-constraints)** The search already leaves lanes free. Any improvement needs at least four weeks of different physical groups and five weeks of different foursome membership or scoring. Allowing one player a different mix yields 296 and allowing two yields 297. Both comparison draws still give everyone 24 scores. [Three new lane options](#lane-visits-on-fixed-draws) keep the score and mix of the 294 star with 14–23 unscored.

**Where randomisation helped.** Across 65,373 alternatives from sampled starting layouts, 26 could seat the other 13 within the repeat budget. [Ranking by the number of individual routes](#random-versus-ranked-changes) found 25 in 9,472 attempts. The same number of random attempts found eight. In [632,192 fresh starts](#fresh-random-starts-without-paired-weeks), all four survivors had relatively few routes. Neither search improved the final score.

| Nine-week draw | Distinct pairs | After eight | Players facing all 24 | Fewest opponents | Players missing a lane | Consecutive lane returns |
|---|---:|---:|---:|---:|---:|---:|
| [Three rows, star](v25_294.json) | 294 | 263 | 17 | 22 | 4 | 1 |
| [Three rows, paw](v25_294b.json) | 294 | 266 | 16 | 22 | 4 | 2 |
| [Star with 14–23 unscored](v25_294c.json) | 294 | 263 | 16 | 22 | 4 | 3 |
| [Star with 16–25 unscored](v25_294d.json) | 294 | 263 | 16 | 22 | 4 | 3 |
| [14–23 unscored, alternate lanes](v25_294_lanes.json) | 294 | 265 | 16 | 22 | 3 | 2 |
| [Four rows](v25_293.json) | 293 | 262 | 15 | 22 | 4 | 0 |
| [Four rows, alternate finish](v25_293b.json) | 293 | 264 | 14 | 22 | 4 | 1 |
| [Two rows of eight](v25_292c.json) | 292 | 261 | 18 | 21 | 4 | 0 |
| [Two rows with some repeats between sets](v25_292d.json) | 292 | 263 | 13 | 22 | 3 | 1 |
| [Earlier 26-player deletion](v25_292b.json) | 292 | 263 | 13 | 22 | 2 | 2 |

Check the [original eight draws](check_frame.py) and the [new comparisons](check_comparisons.py) directly with Python. One pair scores three times in the draw with 18 complete records. In the others no pair scores more than twice.

**The unrestricted maximum is between 294 and 300.** Exactly 299 is impossible by degree balance. The bounds below depend on what is retained. For all four saved 294 draws, reaching 300 requires [changing at least five physical weeks, six scored weeks and eleven full foursomes](#distance-from-294-to-300). The same thresholds hold for the original, rotated and first two 292 and 293 draws.

| What stays fixed | Distinct opponent pairs |
|---|---:|
| [Six scores among the 12 per week](#a-ceiling-for-zero-through-four-triple-weeks) in the first eight weeks, at most four triple weeks, all meetings involving the 12 scored exactly once and three separate final foursomes | 294 maximum |
| [Any swap pairing the eight partitions](#paired-weeks-with-fixed-players), allowing fixed players under the same exact scoring assumptions | 294 maximum |
| [Four starts on six rows of two](#one-cross-set-repeat-across-all-61210-paired-layouts), with every meeting involving the 12 scored, all 66 mutual pairs covered and at most one cross-set repeat | 294 maximum |
| [Five weeks](#five-weeks-including-partially-scored-foursomes) using only the scored foursomes of the eight known 294 draws, all pairs and trios free | 294 maximum |
| [Any 38 of the 43 full foursomes](#reassigning-every-week) of any of the eight 294 draws, in any weeks | 294 maximum |
| [Any 37 of the 43 full foursomes in their weeks](#changing-the-full-foursomes) of any of the eight 294 draws | 294 maximum |
| [Only nine people exchanging seats](#how-many-players-must-move) in the original star or paw | 294 maximum |
| Any six scored weeks of any of the eight 294 draws | 294 maximum |
| [Any six physical weeks](#rebuilding-physical-weeks) of any known 294 design or either individual-mix comparison, with all scoring free | 294 maximum |
| [Any five physical weeks](#rebuilding-physical-weeks) of those designs, with all scoring free | At most 295 |
| [Four starts on eight rows of two](#parity-search-result), all 120 row-player pairs covered and all meetings involving the 16 scored | 293 maximum |
| [Two starting weeks on four rows](#two-starting-weeks-on-four-rows), with every meeting involving the 16 scored | 293 maximum |
| Any six scored weeks of any of the 16 new 293 draws | 293 maximum |
| [Four starting foursomes](#completing-the-screen-of-32-foursomes) translated for eight weeks on three rows | At most 290 |
| [Any seven physical weeks](#seven-physical-weeks) of the original or first 292 trial, with all scoring free | 292 maximum |
| Any seven physical weeks of the rotated trial | 291 maximum |
| [Any six scored weeks](#three-free-weeks) of the first two 292 trials or the original trial | 292 maximum |
| Six scored weeks of the rotated trial | 291 maximum |
| [Six rotated weeks scored fully](#varying-the-opening-too) after deletion from any of the 27 parents | 291 maximum |
| [Any of 564 seven-week openings](#all-parents-in-the-threefold-template) from those parents, with all scoring free | 292 maximum across the family |
| [Three full foursomes per week](#top-down-from-nine-weeks) rotating under one permutation of order nine | At most 295 |
| [Five full groups per week](#allowing-two-repeats-in-the-rotation) rotating over five weeks under an order-five permutation | At most 297 |
| [Six sets of foursomes](#a-construction-on-the-affine-plane-of-order-five) made by omitting one player from every line of a five-by-five grid | At most 298 |

The sections below record the searches in order. Later bounds supersede earlier ones.

## Starting point

At 5a007ae and f902e5d the [brief](../../hybrid/asymmetric/brief-2026-12-03.md#couples-who-share-a-group-without-scoring-at-25-in-nine-weeks) allows one couple to share three groups. The unordered collections invalidate several stronger deductions. The searches keep the weeks explicit and allow repeated physical meetings, including a scored meeting in another quad. The target is all 300 scored pairs and a 1/1/7 mix for everyone.

The [291-pair trial](../asymmetric-2026-12-13/v25_trial.json) starts with seven weeks scoring 237 different pairs. First investigate whether a better two-week finish exists. A bound for this prefix alone would leave the general question open.

## First search

A mixed integer model of the paw finish gave a minimum of nine repeat scores. Its fractional relaxation gave about 7.884. This suggests a short proof by pricing each candidate group and discarding any group too costly for eight repeats. The star finish also needs checking, including when both incomplete foursomes occur in the same week.

## 16 December · Two-week bound

**291 is optimal for the saved first seven scored weeks.** The paw cannot reach 292 even as a list of groups. The star can, but no such list splits into two weeks. The integer check considers 17,225 paw and 16,257 star group choices, reduced to 183 and 1,944 respectively. The later tests release week seven.

### Why the bound works

The first six weeks have six triangles. The seventh has a path. Either finish requires two pairs, eight full foursomes and a diamond. The paw needs two paths. The star needs one path and one triangle. These follow from the [two scoring profiles](../asymmetric-2026-12-13/README.md#scoring-patterns-at-25-and-37). Digits give sorted scoring degrees, so 1223 is the paw and 1113 the star.

Each group consumes a quota for its shape and one for each player and degree. Attach integer prices to those quotas. Write U = 1,000,000 and give each pair e missing from the prefix a discount d(e) between zero and U. For group g compute

    s(g) = U × scores already in prefix − quota prices used + discounts on new scores
    c    = min(0, smallest s(g))
    B    = total quota prices required − sum of all discounts + 14c

For any completion, its repeat count multiplied by U equals B plus the following nonnegative terms.

- Every selected group contributes s(g) − c.
- Each missing pair never covered contributes d(e).
- Each occurrence of a missing pair after its first contributes U − d(e).

Collect terms for each pair separately to see the identity. Thus a group with s(g) − c above 8U − B cannot appear in any improvement. The same budget applies cumulatively. The search branches on a remaining quota with the fewest options. It counts distinct new scores at the end, requiring at least 55 of the 63 outstanding pairs.

Join two chosen groups when they share a player, both need the pair slot or both need the trio slot. An odd cycle rules out two weeks immediately. Conversely a two-colouring of a complete list puts every player in both weeks, with a pair and trio in each. The remaining 20 seats per week force five foursomes.

| Finish | B / U | Search nodes with weeks | 292 possible without weeks? |
|---|---:|---:|---|
| Paw | 7.799994 | 30 | No |
| Star | 6.049988 | 6,672 | Yes |

Run `python3 finish.py` here with assertions enabled. The [checker](finish.py) uses the standard library and saved integer prices. It verifies the 291 witness too. To replace prices, run `uv run --with scipy python finish.py --regenerate`. Different optimal prices can change the search size.

### A visible conflict in the 292-pair list

The star example printed by the checker contains the full foursome {1, 6, 12, 18}, path {6, 9, 11} and diamond {1, 5, 11, 15}. The three intersections are players 6, 11 and 1. They require three different weeks. This explains the failure of this particular list. The search excludes every other list reaching 292 for that prefix.

## Changing the opening

I also tested the [26-player construction](../asymmetric-2026-12-13/README.md#nine-week-trials) with the following freedoms. Remove one player from weeks 3–8, retaining all scores among survivors. Keep each surviving full foursome of weeks 1 and 2 in its own week, releasing all other seats. Rebuild those seats and the whole ninth week together. **The maximum is still 291.**

Deleting a player from 13–24 strands their doubles partner in one of the retained weeks. Deleting 25 or 26 forces the other to score three opponents eight times. The simultaneous rotation of the triples 1–3, 4–6, …, 22–24 leaves four deletions to test. Weeks 1 and 2 retain only their intact full groups, so the old placement of independent doubles is immaterial.

| Deleted player | Star lower bound on repeats, rounded | Paw lower bound, rounded |
|---|---:|---:|
| 1 or 7 | 7.714 | 9.000 |
| 4 or 10 | 8.000 | 8.500 |

The [parent search](parent.py) uses the same pricing identity with one correction per remaining group and extra quotas for each seat and group size per week. CP-SAT checks the remaining choices for at most eight repeats. All eight cases are infeasible. The trial attains 291 by deleting player 4.

## Releasing another foursome

**291 remains optimal even if one additional intact foursome in week 1 or 2 can change.** For each of the four moving representatives there are nine choices of group and two scoring patterns. Deletions 25 and 26 pass the appearance count, provided the extra group contains the other fixed player. Each has two choices of group and two patterns. All 72 + 8 additional models exclude 292. In total the checker runs 88 models after rejecting excess three-opponent nights.

Run `uv run --with scipy --with ortools==9.15.6755 python parent.py`. The script checks the rotation and doubles classes before searching. It counts repeats of an already fixed score in full and charges each previously missing score only after the first occurrence. Both incomplete foursomes may occur in the same week.

## Keeping only six weeks

Keep just the rotated weeks 3–8 of the 26-player trial after deleting a player who never plays doubles there. All three other weeks are free. The six weeks score 204 distinct pairs. Price the remaining 21 groups without week labels first. The resulting upper bounds on coverage, rounded down after correcting the prices, are as follows.

| Deleted player, up to rotation | Star | Paw |
|---|---:|---:|
| 1, 4, 7 or 10 | 297 | 296 |
| 25 | 294 | 292 |
| 26 | 295 | 293 |

To tighten these numbers, give each affordable group a choice of three weeks. Fix the diamond in the first of those weeks. Put the other partial foursome in the first or second. This only chooses names for the weeks. The weekly seat, pair and trio constraints now apply to all three weeks.

Run `uv run --with scipy --with ortools==9.15.6755 python parent.py --six`. For each representative, the star search excludes three or fewer repeats and the paw search excludes four or fewer. Thus **the six-week family reaches at most 296 in the star case and 295 in the paw case**. The last two rows of the table already have lower ceilings. The 291 witness gives a lower bound for the family as a whole.

The stronger test for 296 in the star case remained inconclusive. No timeout counts as an exclusion. Within this construction, a search for 292 should release at least two intact foursomes from the fixed weeks. To reach 300 one must also change the six-week opening or use a different construction.

## New openings on 25 players

The earlier tests inherited six weeks from one 26-player draw. Here the first test builds six ordinary weeks directly on 25 players. Choose a permutation of order three and two starting weeks. Rotate each twice, then allow any three weeks to finish. An ordinary week scores every pair within each group.

A fixed player must occupy a full foursome in both starting weeks, as rotating a pair or trio would repeat a low night. Fixed players cannot share a group. Their count is 1 modulo 3 and at most five, so it is one or four. Each fixed player meets three different moving triples in each orbit of weeks, six triples altogether.

### Enumerating the two starting weeks

Number the seven groups of the first starting week from zero. Groups 0 and 1 are the pair and trio. Groups from 2 onward receive one fixed player each until those players run out. For each moving triple record its three group numbers in cyclic order, beginning at the least cyclic shift. These words can be sorted by renaming the triples. Keep the least list under simultaneous reversal and permutations of the foursomes that preserve the two classes (with or without a fixed player). Simultaneous reversal changes the generator to its inverse.

Every meeting in a starting week represents an orbit of three different pairs. All 68 such orbits across both starting weeks must be distinct. In the second starting week rotate the whole week so that the lowest numbered moving triple in the first fixed player's group contributes its member zero. That triple occurs only once in this group, since two members would repeat a meeting with the fixed player. When both starting weeks are ordinary, the pair and trio must each avoid the triples used in that same role in the first starting week.

For four fixed players the generator gives 2,552 first starters and 184,519 ordered choices of starters. None passes even the individual test. For one fixed player there are 18,879 first starters. Counts include equivalent choices of second starter.

### Six ordinary weeks are excluded

For each player count the three-opponent nights still owed. Each remaining full foursome through that player needs a triangle of unmet opponents. Find the largest number of disjoint such triangles up to the quota. The sum of the shortfalls over the roster cannot exceed three, the high seats supplied by the two partial foursomes. Since the residual graph and quotas are constant up to the rotation, one test per moving triple suffices if its shortfall is counted three times.

Of 136,482,361 choices with one fixed player, 74 pass. For 35 of them the graph admits 13 further full foursomes without repeating a pair or exceeding an individual quota. There are 37 such packings in total. **None of the 37 splits over three weeks.** This rules out the two ordinary orbits with an arbitrary ending. It uses week compatibility even for the full foursomes alone.

### Allowing a partial trio

A rotation of six scored weeks cannot move a partial foursome, since there is only one of each type. The only remaining possibility is one orbit of three paths, which forces the paw inventory. Take the ordinary week first. In the other starter the two path endpoints must come from distinct moving triples that supplied no pair in either starting week. The path centre must avoid the first trio's triples. It can belong to an endpoint's triple, as those players are using different low nights. Only the two scored edges enter the pair-orbit test. The four-fixed case gives 2,415,102 choices, 23 passing the individual test and none packing the required 13 full foursomes.

### The last groups cannot be chosen even without week labels

**Neither kind of rotation works, even with the last three weeks relaxed to an unordered list of groups.** For the path case with one fixed player, 1,683 openings pass the individual test. The table separates the number of openings from the number of different packings they admit. These are search counts, including equivalent openings.

| Fixed players | Rotated paths | Starter pairs | Pass individual test | Admit 13 full foursomes | Packings | Packings allowing a diamond |
|---:|---:|---:|---:|---:|---:|---:|
| 4 | 0 | 184,519 | 0 | 0 | 0 | 0 |
| 1 | 0 | 136,482,361 | 74 | 35 | 37 | 0 |
| 4 | 3 | 2,415,102 | 23 | 0 | 0 | 0 |
| 1 | 3 | 1,468,727,420 | 1,683 | 688 | 793 | 18 |

The [checker](check_rotation.py) reconstructs all six weeks. It finds every four-player clique of unscored pairs. Select 13 of these cliques with no shared edge, respecting each player's remaining three-opponent quota. This would bring the total from 30 to 43 full foursomes. At each step choose a player and either spend their remaining quota on the partial foursomes or take the first full foursome through them in the branch order. The total quota available for partial foursomes is three. As a separate check, assigning the selected foursomes to three weeks gives just 63 splits up to week order, across 18 openings, all in the last row.

After choosing 13 full foursomes, the diamond needs two players still owing three opponents in a night. They must have an unscored pair between them. They also need two different common unscored neighbours who still owe a two-opponent night. The two neighbours need no edge between them. Only 10 ordinary packings and 161 path packings pass the first test. Just 18 path packings pass both.

The path orbit uses all three paths of the paw profile. There must be three new fully scored trios. Remove the five diamond scores and the two players who took their two-opponent night in the diamond from consideration for those trios. In **every** surviving case fewer than three candidate triangles remain, even counting overlapping triangles. This ends the search before having to place a single new group in a week.

### What this means for rotation of the physical groups alone

Suppose all nine weeks form three orbits of size three on the physical groups, with no requirement that scoring rotates. There is at least one fixed player F since 25 is 1 modulo 3. Each pair of fixed players would have to share at least three groups, in a whole orbit. The [multiplicity bound](../../hybrid/asymmetric/brief-2026-12-03.md#couples-who-share-a-group-without-scoring-at-25-in-nine-weeks) permits at most one such pair. As the fixed count is 1 modulo 3, F is alone.

F cannot spend three weeks in pairs or trios. In nine foursomes F has 27 physical opponent appearances and exactly three omissions. In an exact season every pair scores once, so the multiset of omitted pairs is the physical multiplicity minus one, invariant under rotation. The three omissions at F therefore involve the three members of one moving triple X, once each. Each of them meets F exactly twice.

F has to take the degree-one seat of the paw or a leaf of the star, and a degree-two seat of the diamond. On F's degree-one night two members of X sit with F. Rotating this group accounts for all six physical meetings between F and X. The diamond must be in that same orbit.

The star is impossible. Its other two leaves would be in X, making their mutual pair one of the three omissions away from F. By rotation those omissions would be all three internal pairs of X. The two remaining omissions must be in paths and would reuse the degree-one nights of the leaves.

With the paw, the three omissions away from F are the three paths' endpoint pairs. They form one orbit and are disjoint because an endpoint has degree one. Take one of these physical trios and put the path in it and its two images, scoring the other trios fully. This preserves every pair's number of scores and each player's number of path endpoints. Thus each player keeps the same mix. The six weeks outside the partial foursomes' orbit now rotate **with** their scores, whether they contain three paths or none. The six-week exclusion rules out this physical construction as well. This argument concerns three orbits of weeks, with no week individually fixed.

### A rotating trial

[This new draw](v25_rotated.json) scores 291 different pairs. It was found by keeping 12 full foursomes from a packing in a path case and rebuilding the remaining nine groups. It matches the previous best coverage. The nine missing pairs form a matching, as do the nine pairs scored twice. Thus seven players meet all 24 opponents and the other 18 each miss just one. All 25 have the 1/1/7 mix. No rescoring of these physical groups can improve coverage, as the nine missing pairs never share a group.

The trial uses one-based player numbers. Rotate 1–3, 4–6, …, 22–24 in order and fix 25. This cycles physical weeks (1 2 3), (4 5 6), (7 9 8). In the last orbit the rotation takes a full foursome to a paw and then a diamond. The file lists the omitted scores in each week. It is a research trial with no lane or position assignment.

### Reproducing the rotation tests

Run `python3 check_rotation.py` in this directory. This standard-library check uses the [1,780 surviving starts](rotation_survivors.txt) and also verifies the trial. In each survivor line the first number is the fixed count, the next fourteen are two sets of seven player masks, and the last is the path centre or −1 for ordinary weeks. Bit zero denotes player zero, each moving triple uses consecutive bits starting at a multiple of three, and the fixed players occupy the highest bits.

To repeat the larger enumeration use [rotation.cpp](rotation.cpp), a C++17 compiler with 128-bit integer support and assertions enabled. The first two arguments are a zero-based part number and the total number of parts. The last argument selects zero or one orbit of paths. The six independent parts below may also run simultaneously. The program sends counts to standard error and surviving starter pairs to standard output.

```sh
set -e
work=$(mktemp -d)
c++ -std=c++17 -O3 rotation.cpp -o "$work/rotation"
for paths in 0 1; do
    for part in 0 1 2 3 4 5; do
        "$work/rotation" "$part" 6 "$paths" > "$work/rows-$paths-$part"
    done
done
LC_ALL=C sort "$work"/rows-* > "$work/survivors"
cmp rotation_survivors.txt "$work/survivors"
python3 check_rotation.py
```

The one-fixed search precomputes which candidate groups can coexist. Its exact cover columns are the players and the pair and trio slots. It also forbids intersecting sets of score orbits and repeated degree-one roles in the pair and path. As a cross-check, direct enumeration agreed on 16 sample first starters in each case. A separate CP-SAT count of the 13-foursome packings agreed for all 1,780 retained openings.

## Searching for more than 291 pairs

The six-week exclusion still permits a useful starting draw. I tested three physical starters on the 24 moving players and player 25, then allowed separate changes in the nine weeks. The first stage counts orbits of scores under rotation. An improvement in one complete orbit would be worth three opponent pairs. The target in the second stage is the full set of 300, retaining the 1/1/7 mix even when a change breaks the rotation.

### Reopening nine seats in every week

A separate starter search matched 291. To allow asymmetric changes, I used the 136,482,361 ordinary starter pairs with one fixed player as a source of six-week openings. Look for four more rotating full foursomes in each of the three remaining weeks. Require their scores to be new and the total full appearances of each player to stay at most seven. There were 258 choices in this run, counting equivalent ones. For each choice, release one orbit of full foursomes from each of the first two starters and release all pairs and trios. This leaves 36 full foursomes in place, four per week. The nine open seats per week can now be assigned independently, with both partial quads free to move.

There are 6,450 resulting layouts before identifying any equivalent choices. In 828 of them every pair still to score has at least one week with both players free. The next check was to fit all 84 remaining scores, with the two low appearances required for each player.

The exact check on those 828 layouts rejected 679 while generating the weekly choices. For each open set of nine, try each split into a foursome, pair and trio with each permissible scoring. A pair free in just this week must score now. A player with only two open weeks needs both of them for low nights. The other 149 layouts failed when choosing compatible weeks. Run `python3 gaps.py` for this test on [the saved sample](openings42.txt). A separate attempt to reach 292 from these layouts was inconclusive.

I then released all week assignments. Starting from the two ordinary starter orbits, retain only the 30 full groups, with the freedom to move each independently. Reopen every pair and trio and the entire finish. This test covers both one and four fixed players. It includes the nine-seat layouts only when the original 30 full groups are restored. The two searches allow different changes.

### Allowing every group to change weeks

**All 30 full foursomes of an ordinary six-week rotation cannot survive in an exact draw, even after moving to arbitrary weeks.** Take any of the ordinary starter pairs enumerated above with one or four fixed players and no repeated scores or low roles of the same degree. Keep just their 30 full foursomes, forget every week, and build the other 33 groups from scratch. This is a restriction on which full foursomes may occur together in an answer. It does not require the answer itself to have a symmetry.

Each starting set uses 180 scores, leaving 120. Apply the individual disjoint-triangle test, then choose 13 further full foursomes to get to 43. The remaining three high seats must include two players for the diamond who are adjacent in the unused graph and have at least two common neighbours. The unused graph must also have six disjoint triangles for the trios. These tests are independent, so an edge can still be counted in both tests.

| Fixed players in opening | Starter pairs | Pass individual test | Full packings | Admit a diamond | Also have six disjoint triangles |
|---:|---:|---:|---:|---:|---:|
| 1 | 136,482,361 | 11,113,321 | 11,122,028 | 2,027,146 | 47,961 |
| 4 | 184,519 | 106,158 | 164,516 | 74,600 | 1,303 |

At least seven weeks must contain five full foursomes each, since only two foursomes have partial scores. For each surviving packing, try all selections of five disjoint foursomes. The other five players must be able to score a pair and either a triangle or a path, using edges outside the 43 full groups. A path is allowed even if its endpoints have an available edge. When combining weeks, require distinct full groups and no repeated low appearance of either degree, with at most three paths overall. Even allowing repeated scores among the small groups, **no packing reaches seven such weeks**.

| Most compatible weeks under this relaxed test | Packings |
|---:|---:|
| 0 | 20,852 |
| 1 | 15,113 |
| 2 | 6,712 |
| 3 | 6,417 |
| 4 | 161 |
| 5 | 0 |
| 6 | 9 |

For a closer look at forming real weeks, keep all the packings that passed for three or more weeks. This leaves 6,587 cases. Finish the scoring exactly, still ignoring weeks at first. There are 417,102 complete lists in this run across 1,217 of the cases, including equivalent lists. No list supports more than three compatible weeks. In particular none reaches five. A list outside the 6,587 cases could support at most four weeks, since the two partial foursomes can help in at most two weeks. This left the boundary cases to check separately.

The boundary check covered 6,712 packings that reached exactly two relaxed weeks. Of these, 1,065 admitted a full scoring, for a total of 472,536 lists. None of those lists supports more than two compatible weeks. Every remaining packing has at most one relaxed week, plus at most two weeks containing partial foursomes. Thus the maximum for a list of 300 scores containing the 30 full groups of such an ordinary opening is **exactly three compatible weeks**.

### Reproduction for the 30 full groups

Run here with a C++17 compiler supporting 128-bit integers, Python 3.10 or later and assertions enabled. The generation uses the same ordinary starters as before. [The extra packing search](regroup.h) replaces the earlier finish when compiled with `-DREGROUP`. Its input to [the weekly test](week_capacity.cpp) records the fixed count, ten starting masks to develop, and 13 other full groups. The weekly test prints the rows reaching at least two relaxed weeks, preceded by their maximum up to seven. [The exact scoring check](finish43.py) completes those rows. Its two buckets denote a relaxed maximum of two and a relaxed maximum of three or more.

```sh
set -e
work=$(mktemp -d)
c++ -std=c++17 -O3 -DREGROUP rotation.cpp -o "$work/regroup"
c++ -std=c++17 -O3 week_capacity.cpp -o "$work/weeks"
for part in 0 1 2 3 4 5; do
    "$work/regroup" "$part" 6 > "$work/full-$part"
done
cat "$work"/full-* > "$work/full"
"$work/weeks" < "$work/full" > "$work/short"
wc -l "$work/full" "$work/short"   # 49264 and 13299
python3 finish43.py < "$work/short"
```

The exact check chooses the two high players of the diamond, then their two common neighbours. The third high appearance goes to the centre of the star or paw. Enumerate all three neighbours there and, for a paw, which neighbour is the leaf. Choose disjoint triangles on players still needing degree two. All remaining degree-two appearances must now centre paths with endpoints still needing degree one. The remaining edges must be the nine pairs. To build a week, cover the lowest uncovered player first and use each of the two small group sizes once. Finally select compatible weeks by excluding shared groups.

## Repairs of both 291-pair trials

**An exact draw must change at least 11 of the 43 full foursomes of either trial.** Even three compatible weeks in a list scoring all 300 pairs require that much change. A group counts as retained when the same four players score all six matches, in any week. All other seating and scoring can change. The result applies after any global relabelling of the roster.

[The original trial](../asymmetric-2026-12-13/v25_trial.json) and [the rotated trial](v25_rotated.json) both reach exactly two compatible weeks after ten changes. The [original example](repair_original.json) and [rotated example](repair_rotated.json) give the 63 groups and one-based group numbers for the weeks. These are **unordered lists only**. They have the right mix and scores but cannot form a nine-week schedule.

| Trial, through ten changes | Subsets without repeated scores | Full packings | Allow a diamond | Also allow six disjoint triangles | Admit exact scoring | Complete lists |
|---|---:|---:|---:|---:|---:|---:|
| Original | 143,270,203 | 140,788 | 29,471 | 625 | 7 | 658 |
| Rotated | 1,070,853,419 | 3,272,241 | 784,169 | 5,772 | 115 | 11,650 |

| Trial | Full foursomes replaced | Packings with exact scoring | Complete lists | Most compatible weeks |
|---|---:|---:|---:|---:|
| Original | 0–9 | 0 | 0 | — |
| Original | 10 | 7 | 658 | 2 |
| Rotated | 0–6 | 0 | 0 | — |
| Rotated | 7 | 3 | 864 | 0 |
| Rotated | 8 | 3 | 180 | 0 |
| Rotated | 9 | 25 | 1,432 | 1 |
| Rotated | 10 | 84 | 9,174 | 2 |

The search first chooses the full groups to keep. If two share more than one player, at least one must go. A direct check of the subset counts uses the graph joining such groups. In the original it consists of two stars with four and two leaves and 35 isolated vertices. The rotated trial has one edge and 41 isolated vertices. With z marking a dropped group, a star with k leaves contributes z(1+z)^k + z^k. Either delete its centre and any leaves or keep its centre and delete all leaves. An isolated vertex contributes 1+z. Summing coefficients through degree ten gives the first numeric column.

[The packing search](release.cpp) restores all other pairs to the available graph. Choose four-player cliques without sharing a scored pair or exceeding the seven high nights of any player. Do not add back a released full group, since this would be a smaller change. At a player with few remaining choices, either reserve all remaining high nights for the partial groups, using at most three reservations in total, or choose the first new full group through that player. With 43 full groups present, check for a diamond and for six vertex-disjoint triangles independently.

The relaxed weekly test above allowed at most four weeks with five full foursomes for the original and three for the rotated trial. Seven are necessary. The [exact checker](check_releases.py) goes further, reconstructing every remaining scored group, counting every edge and all nine degrees of each player, then finding the maximum number of group-disjoint weeks. It verifies the saved examples as well. Counts include equivalent lists. A second enumeration ordering cliques by index agreed through nine changes.

Run in this directory. For speed use separate zero-based parts of the replacement search, for example `"$work/release" 10 "$part" 10` for each part 0 through 9, then concatenate their outputs before the two checks.

```sh
set -e
work=$(mktemp -d)
c++ -O3 -std=c++17 release.cpp -o "$work/release"
c++ -O3 -std=c++17 week_capacity.cpp -o "$work/weeks"
for trial in original rotated; do
    python3 trial_quads.py "$trial" > "$work/$trial"
    "$work/release" 10 < "$work/$trial" > "$work/$trial-results"
    "$work/weeks" --releases < "$work/$trial-results" > "$work/$trial-weeks"
    python3 check_releases.py "$trial" < "$work/$trial-results"
done
```

### Exchanging players independently each week

**Both trials still have a maximum of 291 when any five players can trade their places in every week.** The other players and all scoring rules at the seats stay put. The permutations in the nine weeks can be completely different. This is a separate test from changing full foursomes. Even one player moving between two seats can change two of the full groups that week.

For a chosen set of five, label its members by their first-week seats. This loses only a global renaming of those five players. For each member list the choices of one seat per week giving the 1/1/7 mix. Charge each repeated opponent outside the five to that member. Choose five disjoint lists of seats and charge their internal repeats by counting the weeks when their seats score together. Scores between two players outside the set never change. The sum of the new charges must be strictly below the old repeat count involving the selected five.

Before constructing lists, an outside player with `m` matches against the five forces at least `max(0, m − 5)` repeats. More than ten matches internal to the five also force repeats. For each set the search rejects the case immediately if those two bounds exhaust the budget. It then rejects an individual list if its outside repeats plus the forced internal repeats already exhaust the budget.

| Trial | Sets of five | Sets requiring lists | Lists before combining |
|---|---:|---:|---:|
| Original | 53,130 | 27,762 | 676,055,288 |
| Rotated | 53,130 | 26,451 | 346,852,123 |

Run [the seat exchange checker](exchange.cpp) on [the trial data](trial_quads.py) with assertions enabled. A better draw would print the selected players and their source seats with a nonzero exit status. A smaller selection can always be enlarged to five with the other selected players staying put.

```sh
set -e
work=$(mktemp -d)
c++ -O3 -std=c++17 exchange.cpp -o "$work/exchange"
for trial in original rotated; do
    python3 trial_quads.py "$trial" --scores > "$work/$trial"
    "$work/exchange" 5 < "$work/$trial"
done
```

## Odd orders for physical weeks

The earlier exclusion for three orbits of three weeks also rules out **every odd prime order symmetry of the physical draw**, including those with fixed weeks. Here a symmetry permutes players and takes the nine partitions to themselves as a set. The omitted scores need not follow the permutation. The nine two-player groups are disjoint because they use each player's only degree-one appearance.

For order three, suppose both fixed and moved weeks occur. A fixed player in a moved week occupies a foursome, since three pairs or three trios would use more than their two low nights. With seven or more fixed players in five foursomes, at least two different fixed pairs would be together throughout the three weeks. The multiplicity bound forbids this. Thus at most six players are fixed, and the fixed count is 1 modulo 3. Every fixed week requires two fixed players for its unique pair. There would have to be four fixed players and at most two fixed weeks, but a positive number of fixed weeks must be a multiple of three.

If all nine weeks are fixed, their pairs fix at least 18 players. The remaining movers are too few to fill an orbit of three foursomes, which needs twelve movers. Every moving triple must therefore stay together in every week, contradicting the multiplicity bound. If no weeks are fixed, the [three-orbit proof](#what-this-means-for-rotation-of-the-physical-groups-alone) applies.

For a prime order of at least five, some week is fixed because the prime does not divide nine. Individual fixed groups are fixed pointwise. The only way for any player to move in that week is a cycle of all five foursomes. This forces order five and exactly five fixed players. There are at least four fixed weeks, requiring eight different fixed players in their pairs. This too is impossible.

Consequently the group of symmetries preserving physical weeks has order a power of two, by Cauchy's theorem. This argument leaves open physical involutions that change the scores.

## Three parallel searches

- **Incremental.** Extend the full-foursome replacement search and test the resulting 300-pair lists against actual weeks. Through nine replacements the rotated trial gives 2,476 such lists, each with at most one usable week.
- **Top down.** Build a new nine-week structure from a player permutation and full foursomes. Leave the remaining seats free to break the symmetry, including the scoring and all low appearances.
- **Upper bound.** Try to disprove improvement by starting at 292. Test every choice of two weeks to replace in each trial and look for an obstruction that applies without retaining any particular weeks. A bound under an extra assumption will be labelled with that assumption.

**First results.** The full-foursome search through ten changes now reaches two compatible weeks in both trials, with no list reaching three. The independent two-week repair bound is 291 for every choice of seven retained weeks. Both figures concern the two trial draws.

The new construction starts from three orbits of nine full foursomes. Its 304 layouts each leave 13 players open every week. The first group-pricing bound excludes 300 throughout this class. The unrestricted test uses 12 scoring templates, with no fixed groups or rotations. For a target of at least 292, at most 16 players can miss an opponent. Since 18 distinct players use the nine two-player groups, at least two of those 18 must meet everyone.

### Incremental changes that keep 291

**Even a sequence of two-week repairs cannot improve either trial if every intermediate draw must score at least 291 distinct pairs.** A step can replace any two weeks, including the scoring. The two weeks chosen can change at every step. Week order, lane assignments and positions are immaterial. Every intermediate draw must still give everyone the 1/1/7 mix.

| Starting draw | New draws at each distance, starting at zero | Total draws | Seven-week sets checked | Different pair multiplicity tables |
|---|---|---:|---:|---:|
| Original | 1, 26, 18, 27, 21, 3 | 96 | 2,365 | 66 |
| Rotated | 1, 2, 2, 1 | 6 | 210 | 1 |

The [checker](two_weeks.py) first removes the chosen weeks. For each scoring profile, subtract all retained groups and each player's degrees. Reject negative quotas. Include any repeats already scored among the seven retained weeks in the [price bound](#why-the-bound-works). With nine repeats allowed, enumerate all affordable finishes. Each group can use either week, subject to the player, pair and trio slots. Only the very first group has a prescribed week, since exchanging the two week names gives the same answer. At 14 groups the remaining quotas force two complete weeks. Recount the actual scores at that point.

Sort the groups and weeks of each draw, retaining the player names. Add every previously unseen result to the next round of the search. A given set of seven weeks only needs to be completed once. The search stops when there are no new draws. Every draw reached has exactly 291 scores and each draw's mix and coverage are checked again. This proves the bound for paths of any length within these rules. The original trial leads to 66 paw and 30 star draws. All six draws from the rotated trial use a paw.

For a shorter check use `--single`, which searches for 292 in one step. Of the original trial's 72 choices of two weeks and profile, 28 fail on the shape counts and 41 on prices, leaving three to enumerate. For the rotated trial those counts are 33, 36 and three.

```sh
for trial in original rotated; do
    uv run --with scipy python two_weeks.py "$trial" --workers 6
done
```

A separate one-step experiment allowed a drop to 290. This gave 257 new 290-pair draws directly from the original and 16 from the rotated trial. The [next step](#crossing-290-to-improve-on-291) reaches 292 through one of these draws. A search that keeps 291 throughout must change at least three weeks in a single step at some point.

### A star trial with lanes and positions

[The new star trial](v25_star.json) is three two-week changes from the original. It keeps the original first six scored weeks, reordered, then closes with two paths and a week containing both the diamond and the star. Player 11 is the centre of the star. The first seven weeks cover 237 distinct pairs, the eighth reaches 264 and the ninth reaches 291. The file lists all nine missed and nine doubled pairs.

| Trial | Meet all 24 | Miss one | Miss two | Outside exact lane balance |
|---|---:|---:|---:|---:|
| Original | 11 | 10 | 4 | 3 |
| Star | 12 | 8 | 5 | 2 |
| Rotated | 7 | 18 | 0 | Lanes unassigned |

To choose lanes, enumerate ways to put one group from each week on the same lane pair. Mark anyone who misses it or visits more than twice. Combine seven such lists with no group in common, keeping at most two players outside the target. An assignment with only two missed player-lane combinations exists. Player 7 misses lane pair 3 and player 14 misses lane pair 7. Nobody visits any lane more than twice. For these fixed groups the existing lane checker excludes even one player off, so **two off is optimal**. The order has just one consecutive return to the same lane, by player 18 in weeks eight and nine. Position counts within each group size differ by at most one for every player.

```sh
python3 check_star.py
python3 ../../hybrid/asymmetric/lane_bound.py v25_star.json --off 1
```

The star example remains an incomplete research trial. It passes [the trial checks](check_star.py) and falls nine pairs short of the exact library requirement.

### Top down from nine weeks

**If three full foursomes per week cycle through all nine weeks under one order-nine player permutation, at most 295 distinct pairs can score.** The three starting groups each develop into a nine-week orbit. The other 13 players in each week are available for a new pair, trio and two foursomes. Neither trial is an input. The remaining 36 groups may differ arbitrarily from week to week.

Suppose the target is 296 or better. The 27 full groups must score 162 different pairs. Any edge on an orbit of length one or three repeats at least six times beyond its first occurrences across that orbit. Using the same length-nine edge orbit twice costs at least nine repeats. The budget is only four.

An order-nine permutation has cycles of length one, three or nine. No fixed player can appear in a rotating full foursome because that would force nine high nights. Each starter must have at least three players on nine-cycles, since any two on shorter cycles give a short edge orbit. A single nine-cycle would need at least 81 high appearances across its nine players, exceeding the 63 available. Thus there are two nine-cycles. The seven others split into at most two triples and fixed players. All unused fixed players except one can be put in triples without changing the rotating foursomes. This justifies using row lengths 9, 9, 3, 3 and 1.

[The generator](from_scratch.py) finds 540 possible orbits of a full foursome. Of their unordered triples, 104,004 have disjoint score orbits. Identify equivalent starts by shifting rows independently, exchanging equal rows and multiplying the coordinates by a common unit modulo nine. Discard any case exceeding seven high nights. This leaves 65 sets of three orbits. Shift the second and third independently through all nine phases relative to the first and require disjoint groups within every week. The result is 304 layouts, including possible equivalents.

[The bound checker](long_orbits.py) tests both profiles for each layout. For 104 layouts more than four missing pairs have no common free week. For the others price groups on the 13 free seats of a representative week. Each of these seats must be used nine times when subsequent weeks are shifted back. Each player row needs its length in one-opponent appearances and again in two-opponent appearances. Give every missing pair in an orbit the same discount, charging its orbit size in the constant term. Each draw still has the [integer pricing identity](#why-the-bound-works), now with 36 groups. These aggregated prices apply equally to asymmetric finishes.

Of the 608 layout and profile combinations, 208 fail on availability and 398 on the first pricing pass. Both remaining profiles use layout 33, numbered from zero. Shift the weeks and player labels together to place the diamond in week zero. Allow the other partial group in each of the nine weeks, including week zero. Restore individual seat, player and pair quotas and price each case again. All nine star cases and the same-week paw fail on prices. CP-SAT excludes the eight remaining paw cases within four repeats.

```sh
uv run --with scipy --with ortools==9.15.6755 python long_orbits.py
```

The run can be split with `--part INDEX COUNT` using indices starting at zero. The default threshold of 296 gives the stated ceiling. For lower thresholds, the generator still insists on distinct scores among the 27 full groups. The first exploratory 292 test left cases unresolved. This construction gives no general upper bound.

### Testing a general upper bound

[The unrestricted model](global_bound.py) asks whether 292 or more pairs can score. On each of the star and paw profiles the diamond and the other partial foursome can be in the same week or separate weeks. In the first case the trio in that week is a path or a triangle. In the second case the two trio types can be chosen independently. The remaining path count fixes all other week types up to reordering. This gives six cases for each profile, twelve in total.

Each player scores 24 opponents counting repetitions. With at most eight missing pairs, at most 16 people can miss anyone. At least nine meet everyone. Because 18 distinct people use the pair slots, at least two of them meet everyone. Choose one as the first player and number the other 24 by the week they score against that player. Full foursomes in each week can then be labelled in order of their least-numbered member. These choices remove equivalent labellings without fixing any trial weeks.

The model assigns each player to a group and degree every week, requiring one low night of each kind. A counted pair must have a witness week in which its two members share a group in roles that score against each other. Each pair can contribute at most one witness. This allows repeated scores and leaves their locations unrestricted. Any returned draw is decoded by its roles and recounted directly.

```sh
uv run --with ortools==9.15.6755 python global_bound.py --check
uv run --with ortools==9.15.6755 python global_bound.py --target 292 --seconds 25
uv run --with ortools==9.15.6755 python global_bound.py --target 300 --seconds 25
```

Each of the original, rotated and star trials was accepted at 291 and rejected at 292 with its scoring positions fixed. With all players free, each of the twelve templates returned `UNKNOWN` at both 292 and 300 after 25 seconds per case and target. These limits are inconclusive. The subsequent construction raises the lower bound to 292. Ruling out 300 by itself would still leave 292 through 298 to check. Exactly 299 is impossible because a single missing edge and a single repeated edge would have to have the same two endpoints to keep all 25 degrees unchanged.

## Crossing 290 to improve on 291

**A nine-week draw reaches 292.** Allow one step down to 290 and then rebuild another two weeks. The first improvement retains six scored weeks of the original trial. Direct counting gives 284 pairs scored once and eight twice. Everyone has the required 1/1/7 mix. This disproves 291 as a general upper bound and shows why the earlier search that kept 291 throughout could not reach this result.

I found 18 distinct draws at 292 after that step down from the original. Each keeps the original physical groups in weeks 1–7 and drops the score between 1 and 9 in week 6. That turns a full group into a diamond and frees a full foursome elsewhere. The earlier exclusion for seven retained **scored** weeks still holds.

The [saved draw](v25_292.json) gives 13 players every opponent, eight players 23 and four players 22. Positions are balanced. Player 6 misses lane pair 4 and player 14 misses lane pair 6. Nobody visits any lane more than twice. The two successive returns are by player 18 in weeks 1–2 and player 11 in weeks 5–6. The lane checker excludes one player off for these groups.

I also tried keeping any seven physical weeks of either starting draw and allowing all scores to change. To test 293, first choose which trios become paths, including their centres. There are 394 cases on the original and 354 on the rotated draw, summed over choices of seven weeks and both profiles. The price bound excludes 386 and 354 respectively. Of the eight left, six failed a direct feasibility check. In the other two, enumerating the placements and roles of the two partial foursomes among the retained groups left 65 and 165 scored openings to test. None reaches 293.

### Seven physical weeks

**292 is optimal with any seven physical weeks of the original or improved draw, even allowing full rescoring.** For the rotated trial the corresponding optimum is 291. Every row below covers all 36 choices of the two free weeks.

| Starting trial | Target excluded | Trio assignments across both profiles | Excluded on prices | By direct solve | Split for further checks |
|---|---:|---:|---:|---:|---:|
| Original | 293 | 394 | 386 | 6 | 2 |
| Improved | 293 | 431 | 419 | 10 | 2 |
| Rotated | 292 | 354 | 351 | 3 | 0 |

[The physical checker](physical.py) assigns the seven trios first. For every retained foursome it prices every scoring allowed by the remaining low appearances. It charges for each player's two free seats and for any required one- and two-opponent nights. All other seats must have degree three. Restore week labels on the affordable choices. For a large or undecided model, enumerate the allowed scorings of the retained foursomes and [solve each two-week problem](two_weeks.py) separately. Each pair of split cases gave 230 individual checks. No timeout is counted as a proof.

```sh
python3 bridge.py
python3 check_star.py
python3 ../../hybrid/asymmetric/lane_bound.py v25_292.json --off 1
uv run --with scipy python bridge.py --search --workers 5
for trial in original 292; do
    uv run --with scipy --with ortools==9.15.6755 python physical.py "$trial"
done
uv run --with scipy --with ortools==9.15.6755 python physical.py rotated --target 292
```

The [bridge search](bridge.py) finds 284 draws on its first step including the starting draw. Of these, 257 score 290. Their 6,214 different sets of seven weeks include 4,889 within the budget of eight repeats. The second step checks those for 292. The default command verifies the two steps for the saved example without running the whole search.

### All parents in the threefold template

I rebuilt the eight-week opening on 26 from scratch. Use the [threefold template](../../hybrid/asymmetric/brief-2026-12-03.md#the-threefold-rotation-search-for-26-in-nine-weeks), leaving week nine unspecified. There are eight moving triples and two fixed players. Match successive triples in pairs by coordinate. The first two matchings supply three doubles each in two fixed weeks. Each fixed player joins a whole triple and the other four triples supply three transverse foursomes by rotation. The other two matchings supply one pair each week in two rotating sets of three weeks.

[The first stage](seeds26.py) gives 29 choices of the two fixed weeks up to exchanges of fixed players, triples within matchings and matchings within each type, shifts of each matching and common coordinate reversal. For each choice [the second stage](extend26.cpp) builds two starters of six full foursomes alongside one pair each. Require 288 distinct matches through week eight. Each starter foursome must give six separate new orbits of pairs. Each fixed player must meet all 24 movers, so the two starters have complementary sets of remaining orbits involving the fixed players. Use this to find possible partners quickly, then check for all other collisions.

There were 25,366,907 first starters and 24,881,316 second starters, with [60 compatible combinations](parents26.txt). Each line gives 5 + 5 fixed groups then 6 + 6 starter groups, as player masks from bit zero. The pairs are implicit. [Checking the openings](genparents.py) and identifying isomorphisms by a graph with separate colours for players, weeks and groups leaves 27 parents. The test includes both previously saved eight-week prefixes.

Delete any player outside the rotating pairs. Keep the six rotating weeks and either fixed week. If deletion leaves a singleton in that fixed week, join it to either remaining pair. Otherwise merge any two of the three pairs into one foursome. Now allow all scores to change and build two free weeks. **The maximum across these 564 seven-week openings is exactly 292.** The improved draw supplies the lower bound.

| Joining rule | Distinct openings | Trio assignments | Excluded on prices | Direct solve | Split |
|---|---:|---:|---:|---:|---:|
| Join singleton to a pair | 188 | 3,633 | 3,609 | 20 | 4 |
| Merge two pairs | 376 | 6,743 | 6,730 | 12 | 1 |

The five undecided cases split into 65, 165, 65, 167 and 57 scored openings. All 519 exclude 293. The script below uses the full price problem and proactively splits large cases. The original run also used prices from a subset of columns checked against every column. Changing prices or the split threshold can change the intermediate counts.

```sh
set -e
work=$(mktemp -d)
python3 seeds26.py > "$work/seeds"
c++ -O3 -std=c++17 extend26.cpp -o "$work/extend"
"$work/extend" < "$work/seeds" > "$work/parents"
cmp parents26.txt "$work/parents"
for trial in singleton merge; do
    uv run --with scipy --with ortools==9.15.6755 --with pynauty==2.8.8.1 python physical.py "$trial"
done
```

### Full foursomes of the parents and the improved trial

I then allowed any deletion from those 27 parents, including a player in a rotating pair. Keep only the intact full foursomes of the six rotating weeks. Forget the weeks, pairs and trios completely and permit up to three further full groups to be dropped. The 270 cases are ten deletion representatives per parent, 162 starting with 30 groups and 108 with 31.

| Further groups dropped | Subsets tested | Packings of 43 | Allow diamond | Also allow six disjoint triangles |
|---:|---:|---:|---:|---:|
| 0 | 270 | 15 | 6 | 0 |
| 1 | 8,208 | 382 | 113 | 0 |
| 2 | 120,690 | 17,676 | 4,452 | 23 |
| 3 | 1,143,180 | 892,548 | 198,526 | 551 |

Across the 574 surviving cases, the [relaxed week test](week_capacity.cpp) gives at most four weeks with five full groups. Seven are needed. Completing the scores also gives 1,098 exact lists, all at three drops. None admits even one complete week. Thus **at least four intact full foursomes of the six rotating weeks must change** to reach 300 by this route. Counts include equivalent completions.

For [the improved trial](v25_292.json) I applied the [ten-replacement test](#repairs-of-both-291-pair-trials) to its own 43 full groups. Of 164,846,939 subsets, there are 295,513 packings of 43, of which 61,449 allow a diamond and 1,181 also allow six disjoint triangles. Only 20 permit a complete scoring. The 206 lists at nine replacements and 1,998 at ten support **at most two compatible weeks**. [An example](repair_292.json) attains two at nine replacements. Just as for the two earlier trials, at least eleven full groups must change for an exact schedule.

```sh
set -e
work=$(mktemp -d)
c++ -O3 -std=c++17 release.cpp -o "$work/release"
c++ -O3 -std=c++17 week_capacity.cpp -o "$work/weeks"
uv run --with pynauty==2.8.8.1 python genparents.py > "$work/cores"
while IFS= read -r row; do
    echo "$row" | "$work/release" 3
done < "$work/cores" > "$work/packs"
"$work/weeks" --releases < "$work/packs" > "$work/caps"
python3 check_releases.py parents < "$work/packs"
python3 trial_quads.py 292 | "$work/release" 10 > "$work/improved"
python3 check_releases.py 292 < "$work/improved"
```

## Three free weeks

**A single three-week change cannot improve on 292 from the original, rotated or either improved trial.** The search allows changes to every seat and scoring choice in the three released weeks, keeping six scored weeks. The bound is attained for the improved trial and also for the original, since the improved draw keeps six original scored weeks.

| Starting draw | Ways to choose six | Profiles filtered by inventory or prices | Profiles needing weekly search | Reach 293 |
|---|---:|---:|---:|---:|
| Original | 84 | 153 | 15 | 0 |
| First 292 | 84 | 140 | 28 | 0 |
| Second 292 | 84 | 146 | 22 | 0 |
| Rotated | 84 | 167 | 1 | 0 |

### Searching the cheapest week first

With seven repeats available and three weeks to go, one of the weeks can repeat at most two scores from the opening. The same averaging argument works with sharper costs. [Price the groups](two_weeks.py) using the [integer identity](#why-the-bound-works) with 21 groups and include any repeats already in the six weeks. Now each candidate week costs the sum of the corrected group costs, plus the repeat charges on pairs already added by earlier free weeks. These charges are nonnegative. Two future weeks using the same new pair may still incur a further charge. Uncovered pairs can also cost extra at the end.

If there are k weeks left, at least one of them costs at most the remaining budget divided by k. [The search](three_weeks.cpp) tries **every** week within this threshold, without preselecting which week has the diamond, the star or paw, or a path. Fill the first uncovered player in a fixed order for that week. Track the two small group slots and subtract the remaining season quotas. Once the week is filled, update the scores and recompute the threshold, now with one fewer week. Finally charge the unused discounts on all pairs still missing. Every feasible finish has at least one ordering surviving the three tests.

Tight prices sometimes assign zero cost to thousands of groups that repeat scores from the opening. After the initial exclusion test, halving all the integer prices and recomputing the correction blends the bound with the raw repeat count. The argument stays valid for either set of prices. In one rotation case the first-week list shrank from 615,438 to 10,731. [The driver](three_weeks.py) decodes and recounts any feasible answer. As a positive test it recovers the coverage of all three trials from their final six weeks.

### Varying the opening too

I used three [sources of six-week openings](six_openings.py). With all three closing weeks free, two openings are interchangeable if a player relabelling matches the scored graph, remaining degree quotas and group inventory. These openings have no repeated scores, so a simple graph with vertex colours suffices. The reduction forgets how scores were assigned to the first six weeks.

| Six weeks kept | Different remaining problems | Cases after removing incompatible profiles | Weekly searches for 293 | Reach 293 |
|---|---:|---:|---:|---:|
| Six rotated weeks of any of the 27 parents after deletion | 139 | 278 | 8 | 0 |
| Two orbits on 25 passing the individual high-seat test | 1,696 | 1,729 | 262 | 0 |
| Five of the original ordinary weeks and a new sixth week | 1,151 | 2,302 | 82 | 0 |

In the first row the deletion is outside the rotating pairs, and every surviving match in these weeks scores. I tightened the target to 292 across all 278 cases. The bound filters out 257 and the weekly search excludes the other 21. **The maximum is 291**, attained by the original trial. This replaces the earlier interval of 291–296. The improved trial keeps the physical groups but changes the scoring in one of these weeks.

The second row is the [1,780 openings](rotation_survivors.txt) selected by a necessary test for **300**. There are 33 remaining problems from ordinary openings and 1,663 from openings with three paths. The latter force the paw. The 293 exclusion in this row applies only to the saved sample. An opening that failed the individual test for 300 might still score 293.

In the third row, keep any five of the six ordinary weeks of the original draw. Build a sixth week with five full foursomes, one pair and a triangle or path. Require no repeated score or excess low role across those six weeks. Enumerate disjoint four-cliques in the graph of available pairs, then all choices for the other five players. This gives 65 distinct remaining problems with a triangle and 1,086 with a path. All three closing weeks can differ from the trial. The 292 witness is included by choosing original week seven as the new sixth and leaving the diamond week free.

Five slow rotation cases were run separately to completion, including two using the half-price calculation. No time limit contributes to the exclusions. The driver uses half prices after the first filter throughout.

```sh
set -e
work=$(mktemp -d)
c++ -O3 -std=c++17 three_weeks.cpp -o "$work/three"
for trial in check original 292 292b rotated; do
    uv run --with scipy python three_weeks.py "$work/three" "$trial"
done
for trial in parents rotations change; do
    uv run --with scipy --with pynauty==2.8.8.1 python three_weeks.py "$work/three" "$trial"
done
```

To check the 291 maximum, repeat the `parents` command with `--target 292`. The driver also accepts `--part INDEX COUNT` with a zero-based index. It will discard the incompatible star profiles of the three-path openings by inventory.

## Keeping five physical weeks

**Reaching 300 requires regrouping at least five weeks of each trial.** The search keeps only five weeks of physical groups, allowing every group to change its scoring. Even an arbitrary reassignment of lanes, positions, week order and player names cannot evade this test.

| Physical draw | Five-week subsets | Scorings tested for packing | Reach 43 full groups | Leave enough disjoint triangles |
|---|---:|---:|---:|---:|
| Original | 126 | 794,308 | 0 | 0 |
| First 292 | 126 | 849,048 | 0 | 0 |
| Second 292 | 126 | 953,539 | 0 | 0 |
| Rotated | 126 | 45,459 | 6 | 0 |

[Generate](trial_quads.py) all four scorings of each trio and 23 of each foursome. [Enumerate](rescore.cpp) the low roles across the five weeks, rejecting a duplicate low role, repeated score, excess path or duplicate partial type. Complete the full foursomes as a packing of four-cliques in the unused scores, without requiring any week assignment. Each additional full group consumes one high seat per member. The only high seats that need no full group are two for an outstanding diamond and one for an outstanding star or paw.

Finally check for enough disjoint triangles among the players still owing a two-opponent night. Require at least six in the whole season, seven if a star was already used. Subtract triangles among the five retained weeks. The rotated trial's six full packings all fail this test. A preliminary search retaining just four physical weeks was inconclusive.

**With scoring fixed in the retained weeks, even four weeks are impossible.** Each trial has 126 selections. The original and the two 292 trials have 45, 46 and 56 selections respectively with no repeated score. None reaches 43 full groups. The rotated trial has 39 such selections and gives 18 packings and none leaves enough triangles. Thus 300 requires changing at least six scored weeks, counting a scoring change alone as a change of week.

```sh
set -e
work=$(mktemp -d)
c++ -O3 -std=c++17 rescore.cpp -o "$work/rescore"
for trial in original 292 292b rotated; do
    python3 trial_quads.py "$trial" --roles | "$work/rescore"
    python3 trial_quads.py "$trial" --fixed | "$work/rescore"
done
```

## A construction on the affine plane of order five

**This construction covers at most 298 pairs, for either profile and with all scores free.** Put the players on a five-by-five grid with coordinates modulo five. Use the five slopes and the vertical direction. Each direction partitions the 25 points into five lines of five, and every pair belongs to exactly one line. In each of the six corresponding weeks, take four players from each line as a foursome and split the five leftover players into a pair and trio. Choose the omitted point on each of the 30 lines independently. The other three weeks are completely free.

Count physical meetings, irrespective of which scores count. The 30 foursomes already cover 180 different pairs. Call any other occurrence of one of these pairs a repeat against the foursomes. All the repeats counted below are of this kind. Write c(x) for the number of lines on which x was the omitted point. These values sum to 30 and each is at most two, since each omission uses one of x's two low nights.

A pair outside those 180 is directed from the omitted point on its unique line to the other member. In an arbitrary group of size at most four, write R for its number of repeats against the foursomes. Then

    number of pairs in the group ≤ sum of c(x) in the group + 2R.

Indeed, at most one outgoing pair per omitted line is paid for by c(x). If x supplies two or three outgoing pairs along the same line, their other ends lie in the same original foursome. They supply one or three repeats respectively, enough to pay for the excess outgoing pairs. A repeated pair cannot be charged by two origins since its line and that line's omitted point are unique. Adding the R repeats themselves proves the inequality.

Each free week has 34 physical pairs and a total of 30 omissions, so it gives at least two repeats. If its pair has two players with c = 0, that pair already repeats. Apply the inequality to the other 33 meetings to get at least two **additional** repeats.

Let b be the number of players with c = 1 whose one small group in the grid weeks gave them degree two. Of the players still eligible for the three free weeks' pair slots, only these b have positive c. A player with c = 2 has used both low nights. Each of the b can use a pair slot just once. So the free weeks give at least 6 + max(0, 3 − b) repeats.

In a grid week's trio the current omission cannot supply an outgoing edge, since the three players come from different lines of that direction. Use the same inequality with c(x) − 1 at each of the 18 trio seats. Each of the b players occupies one such seat and contributes zero. The other seats contribute at most one each. Thus the trios give at least ceil(b / 2) repeats.

In total there are at least 6 + max(0, 3 − b) + ceil(b / 2) ≥ 8 repeats in 306 physical meetings. Scoring choices cannot recover the two or more pairs that never share a group. This proof depends on keeping those six sets of five lines. It leaves other constructions open.

## All 27 finishes from six original scored weeks

I repeated the [three-week search](#three-free-weeks) at 292. Of the original trial's 168 tests, 137 failed the inventory or price check and 30 failed the week search. **Only the star profile with original weeks 6, 8 and 9 released works.** The rotated trial failed all 168 tests, 147 before the weekly search and 21 during it. Its maximum with six scored weeks kept is 291.

Exhausting the successful case gives **27 different draws**, ignoring week and group order but retaining player labels. All 27 make the same change to original week six, turning {1, 9, 16, 24} into a diamond by omitting 1–9. They have 27 different tables of opponent counts. The route via 290 found 18 of these. The remaining nine can be obtained by changing the pair in the star week.

There is a short [construction](family.py) for all 27. Start from [the first improved draw](v25_292.json) in its saved order. Make the following independent choices.

1. In week seven, choose x from {15, 16, 17} and y from {21, 22, 23}. One full group is {9, 10, x, y}. The other consists of the four unchosen players from the two triples.
2. In week eight, on players {6, 7, 8, 9, 10, 11}, make the pair 6–7, 6–9 or 7–10. The other four form a star centred at 11.

Keep all other groups and scores. This gives 3 × 3 × 3 choices. All have the same 1/1/7 mix and 292 different pairs. Their respective totals after week eight are 261 in six draws, 262 in fifteen and 263 in six.

**The [second 292-pair draw](v25_292b.json) reaches 263 after week eight.** It keeps all seven opening weeks exactly, including lanes and positions. In week eight, players 8 and 11 move from lane pair 6 to lane pair 3. This leaves 6–9 as the pair and 11 plays 7, 8 and 10. Week nine keeps the same groups and scores, with position changes on lanes 1 and 2. The two missed lanes and two consecutive returns are the same as in the first draw. Position counts remain balanced. The lane checker again rules out just one player off. Both draws retain the same 43 full foursomes.

```sh
set -e
work=$(mktemp -d)
c++ -O3 -std=c++17 three_weeks.cpp -o "$work/three"
for trial in original rotated; do
    uv run --with scipy python three_weeks.py "$work/three" "$trial" --target 292
done
uv run --with scipy python family.py "$work/three"
python3 check_star.py
python3 ../../hybrid/asymmetric/lane_bound.py v25_292b.json --off 1
```

Without the binary, `python3 family.py` generates and verifies all 27 with the standard library. With it, the program also checks that an exhaustive enumeration of the successful case returns exactly this family.

### Tightening the two-orbit sample

For the 1,696 different problems from the [two-orbit sample](#varying-the-opening-too), I also checked 292. Across both profiles 2,829 tests fail by inventory or prices and 563 fail the weekly search. The maximum across this sample is 291, attained by the rotated trial. Its first six weeks have the same remaining problem as sample row 1,314, numbered from zero. Use `rotations --target 292` in the three-week driver with SciPy and pynauty. This is a bound for the saved starts, since the earlier generator selected for the 300-pair target.


## Moving beyond the 26-player family

Within the 27 finishes, changing the choices of the two foursomes, the pair and the star only moves the deficits. For 293, any direct repair of either saved 292 draw must change at least four scored weeks. For 300, retain at most four physical weeks and three scored weeks. A promising next test is to keep three scored weeks, choose new low roles jointly for the other six and use the disjoint-triangle requirement before committing to full foursomes. The unrestricted question remains open.

## Four starting foursomes on three rows of eight

I am trying a construction independent of the 26-player trial and its descendants. Number three rows of eight players by a group of order eight. Set the 25th player aside. Pick four disjoint foursomes on the rows and translate all four by the same group element, once for each of eight weeks. These 32 foursomes should have no repeated pair. The 25th player and the eight unused row players can make a fresh foursome, pair and trio in each of those weeks. The ninth week is completely free.

There is a reason to leave even the small groups undecided. Suppose the whole physical week were developed in this way. The extra player has to sit in a foursome, and each row can contribute at most one player to the pair. No row can contribute two to the trio either. If it did, all eight in that row would have to play as a path endpoint at least once, with at most six such seats. So the trio takes one from each row. Two rows now have both a pair and a trio for every member. Their trio appearances must score two. There is no room for two path endpoints in any of the eight trios, and one remaining week cannot supply the two or three paths required.

The new test instead restricts just 32 groups. In the graph left after those groups, any row pair that is never simultaneously available in the first eight weeks can score only in week nine. I am using this constraint to screen the choices of four starting groups.

### First screen of the eight-week construction

I used the cyclic group, the quaternion group, the product of cyclic groups of orders four and two, the dihedral group of the square and the elementary abelian group. Require 192 different scores across the 32 foursomes. Choosing representatives for the unused places in each row leaves 4,862, 14,520, 280, 0 and 0 starts respectively. After forgetting the arrangement of the 192 scores but retaining the nine free seats in each week, these give 1,359 different remaining problems.

At 293 pairs the first price screen left one cyclic and one quaternion start. Neither could be completed. The quaternion start was particularly interesting because its fractional bound costs only two repeats. Its starting groups, numbered from zero, are {1, 2, 11, 13}, {3, 6, 12, 20}, {5, 21, 22, 23} and {7, 14, 15, 19}. The next two tests lower the target and separately remove the week restriction on the 32 groups.

### Completing the screen of 32 foursomes

**No completion reaches 291** when the 32 full groups keep their weeks. I tried both scoring profiles for each of the 1,359 remaining problems. Integer prices excluded 2,699 of the 2,718 profile tests. Exhausting the early weeks and the final week excluded the other 19. This leaves a ceiling of 290 for this construction.

[The generator](start8.cpp) numbers pair orbits and picks four disjoint groups using 24 different orbits of length eight. Every row needs at least one vacancy because a player cannot have eight full foursomes. On each row a right translation commutes with all left translations. Minimise the mask of vacant places under right translation and order rows by vacancy count then mask. The [driver](rows8.py) then identifies equivalent remaining problems by the already scored graph with vertices for the eight vacancy sets. For arbitrary regrouping instead use the incidence graph of the 32 foursomes.

For pricing, one early choice fills a pair, trio and foursome on the nine vacant players. One final choice is a single group. Include every scoring and use the group action only to price equivalent choices together. The quotas count eight early fillings, the seven final groups by size, paths, the two partial foursomes, final seats by row and the two low nights by row and for the extra player.

Use U = 100,000. Assign quota prices q and a price y(e) from 0 to U for each of the 108 pairs missing from the 192 starting scores. Already covered pairs have price zero. For a choice compute

    raw = U × number of scores − quota prices used − sum of y over scores

Let c and d be the minima of zero and all raw prices in the early and late choices respectively. Subtract the corresponding minimum to make every choice cost nonnegative. A lower bound on U times the repeat count is

    B = total required quota prices + sum of y over missing pairs − 108U + 8c + 7d

To obtain equality, add the nonnegative costs of the chosen columns, U − y for every missing pair left uncovered and y for each use beyond the first of a previously missing pair. Prices are found numerically but rounded and checked against every choice with integer arithmetic. [The exact search](close8.cpp) spends the remaining budget on early choices while also counting actual repeats. It can pick the cheapest remaining week first, since further choices can only increase the cost in repeats. Translate the first such week to the identity. In the last week all degrees are known. A degree-three player either goes into a full foursome or is reserved for a partial one.

**Even without fixing the weeks, 31 of these 32 groups cannot survive at 300.** The 589 incidence types give the following results with the [existing packing search](release.cpp). Counts are per input, before identifying equivalent completions.

| Retained | Subsets | Packings of 43 | Allow diamond | Also allow six disjoint triangles | Complete lists at 300 | Support one week | Support two |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 32 | 589 | 33,786 | 12,336 | 1,108 | 78,976 | 800 | 0 |
| Exactly 31 | 18,848 | 415,040 | 74,936 | 1,192 | 3,040 | 224 | 0 |

The list checker enumerates the remaining scored groups, verifies all 300 pairs and the low nights, then tests whether the groups can be partitioned into weeks. Even two disjoint weekly partitions are impossible in these lists.

```sh
set -e
work=$(mktemp -d)
for tool in start8 close8 release; do
    c++ -O3 -std=c++17 "$tool.cpp" -o "$work/$tool"
done
for i in 0 1 2 3 4; do "$work/start8" "$i"; done > "$work/raw"
uv run --with pynauty==2.8.8.1 python rows8.py reduce < "$work/raw" > "$work/starts"
uv run --with pynauty==2.8.8.1 --with scipy python rows8.py search --binary "$work/close8" --target 291 < "$work/starts"
uv run --with pynauty==2.8.8.1 python rows8.py blocks < "$work/raw" > "$work/blocks"
uv run --with pynauty==2.8.8.1 python rows8.py regroup --binary "$work/release" < "$work/blocks"
```

## Splitting the players into 16 and nine

A 288-pair completion of the quaternion start gave all 16 players on two rows every opponent. This suggests starting over with just those 16. Give them all 120 of their mutual scores in nine weeks. Leave four full foursomes for their last week. In each earlier week let them occupy seven groups. Choose two of these groups to be the pair and trio, giving each of the 16 both small groups once. They score every meeting, even in a partial group.

For each of the other nine players choose a group to join each week. A route that encounters all 16 exactly once guarantees its 16 scores with them. Fill the available places with a multiset of nine such routes. The last week has a pair, trio and foursome for these nine. All 264 scores touching the first 16 are now settled. Only the 36 scores among the other nine need attention.

**This gives an independent way to reach 292.** In the first search of 33 starting designs I found 40 different scored draws up to relabelling. All have 18 players with all opponents. One pair scores three times and the worst individual deficit is three. The [saved version](v25_292c.json) has no consecutive lane returns. Allowing up to five repeats between sets in this quaternion design gives another 24 draws at 292, all with at most two scores per pair and at least 22 opponents per player. The [alternate](v25_292d.json) reaches 263 after eight weeks. No three-week replacement improves these 64 draws. The 40 original variants gave 4,380 profile tests at 293, of which 3,306 failed before the weekly search and 1,074 during it. The other 24 gave 2,794 tests, with 2,606 and 188 failures respectively.

### Two starting weeks on four rows

**The four-row search reached 293.** Put the 16 players on four rows of four. Start two different weeks instead of one and translate each four times. In the best case the last week on the 16 has two intact rows and two foursomes built from alternate places in the other two rows. Allowing four repeat scores between the 16 and the nine has opened up 33 of the 36 scores within the nine. This gives 120 + 140 + 33 = 293.

### Why two starting weeks work better

The [draw by hand](293.md) starts with these rows of players.

    10 11 12 13
    14 15 16 17
    18 19 20 21
    22 23 24 25

One starting week contains two groups of three and five pairs of row players. It contributes 11 mutual scores per translation. The other has a singleton, four pairs, a trio and a foursome. It contributes 13. The two starts can balance each other. A design obtained by translating a *single* starting week eight times has to give exactly 12 mutual scores every week. This extra freedom matters even though the final schedule has no requirement to repeat a weekly pattern.

The winning set of routes has four repeated scores between the sets. Players 6, 7, 8 and 9 miss 11, 13, 10 and 12 respectively. They score twice against 12, 10, 11 and 13 respectively. These are all the deficits involving players 10 through 25. Only three further pairs are missing. The [first 293 draw](v25_293.json) misses 1–9, 5–8 and 6–7. The [other one](v25_293b.json) misses 1–9, 5–8 and 2–7. Both have three path trios, six full trios, one paw, one diamond and 43 full foursomes. I chose the first for its 15 complete records and zero consecutive lane returns. The alternative gets to 264 after eight weeks. I kept everyone to at most two visits per lane pair in both.

### Exact scope of the four-row bound

**293 is optimal under the following restrictions.** Use a set R of 16 row players and a set A of nine others. In one week the sets play separately, R in four full groups. In the other eight weeks the partitions of R come from two starting partitions developed by a common group of order four acting regularly on each of four rows. Only R needs this pattern. Require all 120 pairs in R to meet once and all meetings involving R to score. The nine A players need not follow any symmetry. Their opponents in R may repeat. Lanes, positions and week order are irrelevant to the upper bound.

1. The four final groups on R use 24 of the 120 pairs. The other 96 form 24 orbits of length four, one orbit per starting pair. Any shorter orbit would repeat a pair, so has to be in the final groups. For the Klein four group this forces the four whole rows. For the cyclic group, each player must finish with the opposite player in their row. A final group pairs two such opposite pairs. The cyclic shift exchanges the two opposite pairs of a row. Thus a row either finishes intact or is matched with another row to form two groups. Up to row order and shifts this gives zero, one or two pairs of mixed rows.
2. Splitting 16 players over seven groups gives at least 11 mutual pairs. With an empty part it gives at least 14, too many for the other start to bring the total to 24. The [generator](frame16.cpp) enumerates nonempty parts with no repeated pair orbit. Match two starting partitions by complementary masks of orbits. Either both use 12 or one uses 11 and the other 13. Each R player needs a pair and a trio to supply their one- and two-opponent nights. Thus every early pair is entirely in R. At least one early trio must be a path, which forces a singleton R part for its centre. Choose the pair and trio parts with each R player in exactly one of each.
3. A route for one A player is a choice of one vacant part in each of eight weeks. If it gives m meetings with u distinct members of R, give it weight (16 − u) + (m − u). There are exactly 144 scores between the sets because every player in R scores 24, including 15 against R. Thus nine routes have weight **twice the number r of repeats between sets**. For 293 or better this is at most 14. [Enumerate routes](routes9.cpp) in increasing weight, breaking ties by their masks. With k players left the next weight is at most the remaining budget divided by k. Precompute the first seven from the routes weighing at most four. In the last two routes each week is either forced or offers a swap. Check each seat is filled and no A player occupies more than two trios, or more than one trio with two R players.
4. The nine players must score at least 29 + r different pairs among themselves. If they meet fewer than 19 + r such pairs in eight weeks, the final pair, trio and foursome cannot make up the difference. For the rest, [try every legal omission](frame16.py) between A players, tracking which low nights they have already spent. In the last week everyone's degree is determined. Try both profiles, including the possibility that the two incomplete foursomes are in the same week.

There were 395,520 matches of starting partitions before the small-group checks and 212,352 after them. Identifying equivalent partitions by a coloured incidence graph of players, weeks and groups leaves 362. With pair and trio choices marked there are 1,069 cases. Each of the following counts is over those representatives, with the nine routes taken as a multiset.

| Cross-set repeats r | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Route sets passing seat and trio tests | 27 | 0 | 58 | 1,819 | 4,007 | 22,433 | 175,987 | 883,288 |

Of 1,087,619 route sets, 18,865 pass the distinct-pair test. Only **one** of the 1,069 cases yields anything at 293. It has 16 scored draws in five different physical arrangements, identifying relabellings of players, groups and weeks. All 16 attain 293 and have r = 4. Six give 15 players every opponent and everyone at least 22. Another six give 14 players every opponent and everyone at least 22. The remaining four have 15 complete records but a worst individual deficit of three.

### How far the 293 draws are from 300

I released any three scored weeks of all 16 draws, with no restrictions on the construction of the replacements. After identifying isomorphic retained weeks this gave 1,041 sets of six scored weeks. At 294 the two profiles give 2,082 tests, of which 2,005 fail before the weekly search and 77 during it. **Any improvement must change at least four scored weeks.**

I also kept any seven physical weeks of each saved draw and allowed every group to change its scoring. Each draw gives 36 choices of weeks and 456 possible assignments of the trio scores across the two profiles. For each draw the [physical checker](physical.py) excludes 452 assignments by prices and the remaining four by direct solution at 294. Thus any improvement requires regrouping at least three weeks of either saved draw.

For 300 the [physical-week and scored-week checks](#keeping-five-physical-weeks) both go further. The two saved draws give 41,832 and 41,090 possible scorings across the 126 choices of five physical weeks. No scoring reaches 43 full foursomes. Keeping scores fixed on just four weeks gives 21 and 20 repeat-free choices of weeks. Again no packing survives. Thus at least five physical weeks and six scored weeks must change for either saved draw.

Even if all groups can move between weeks, **at least 11 of the 43 full foursomes must change** for either saved 293 draw to reach 300. [Replacing at most ten](release.cpp) leaves 352 and 526 packings after the diamond and triangle checks. The [list checker](check_releases.py) finds 414 and 1,156 complete scoring lists respectively. Each list permits at most one complete week.

### Reproducing the new draws and bounds

From this directory, the short runs check the saved JSON, reconstruct the two winning starts and verify membership up to isomorphism. The quaternion run allows up to five cross-set repeats for the two 292 examples. The full four-row run allows all seven repeats at 293.

```sh
set -e
work=$(mktemp -d)
python3 check_frame.py
for tool in frame16 routes9 three_weeks release rescore; do
    c++ -O3 -std=c++17 "$tool.cpp" -o "$work/$tool"
done
for mode in cyclic quaternion; do
    uv run --with pynauty==2.8.8.1 python frame16.py "$mode" "$work/routes9"
done
for i in 0 1 2 3; do "$work/frame16" "$i"; done > "$work/starts"
uv run --with pynauty==2.8.8.1 python frame16.py all "$work/routes9" < "$work/starts"
for mode in cyclic quaternion; do
    uv run --with pynauty==2.8.8.1 --with scipy python frame16.py "$mode" "$work/routes9" --repair "$work/three_weeks"
done
for trial in 293 293b; do
    uv run --with scipy --with ortools==9.15.6755 python physical.py "$trial" --target 294
    python3 trial_quads.py "$trial" --roles | "$work/rescore"
    python3 trial_quads.py "$trial" --fixed | "$work/rescore"
    python3 trial_quads.py "$trial" | "$work/release" 10 > "$work/packs"
    python3 check_releases.py "$trial" < "$work/packs"
done
```

### A proposed change to the four-row search

The four-row ceiling assumes a week of four full foursomes whose 16 players score every physical meeting for the entire season. It also assumes their other eight partitions are translates of two starting partitions. I have no proof that an exact schedule must satisfy either restriction. A concrete next construction would give the 16 players four starting weeks, each paired with its image under an involution. This allows the 96 pair scores outside the separate week to split among four different partitions. The route search can still price repeated meetings and fill the nine remaining players independently of that symmetry.

## Four starting weeks on eight rows

The next search pairs the 16 players into eight rows of two. Swap the two members of every row simultaneously to give each of four starts its second week. Each intra-row pair is fixed by the swap, so it must be scored in the separate week. Label the rows so that this last week joins rows 0 and 1, 2 and 3, 4 and 5, 6 and 7.

Project each start onto the eight row labels. Each row occurs twice. Of the 28 possible row pairs, four are forbidden and each of the other 24 must occur twice over the four starts. For a row pair to give all four actual scores, its two occurrences must use opposite parities of the two players' indices in their rows. This gives a linear system over the field of two elements. Labelling the players by first appearance in the first start and choosing which week to put first in each of the other three pairs of weeks leaves just 21 binary variables.

### Parity search result

**The maximum is still 293** if the involution pairs all 16 players, with every meeting involving them scored and all 120 of their mutual pairs covered. I allowed an empty part on the 16 as well. The four starts gave 55,120 distinct choices of the eight partitions with their pair and trio places marked, including all 1,069 cases of the earlier four-row search. With up to seven repeats across sets I found 27 route sets with zero repeats, the same count as before. Of the 21,885 sets passing the test on pairs within the nine, the only successful ones gave the same 16 scored draws as before.

### Changing the split

The paired-week search added just four route sets with at most two cross-set repeats. To give more players a choice of groups, let 12 set the groups for the other 13. This frees four of the 16 pair places in the first eight weeks. It also allows a whole group to be empty of row players in four successive weeks.

**The 12 and 13 split reaches 294.** All 66 pairs among the 12 and all 156 pairs between the sets score once. The other 13 add 72 of their 78 pairs. The first run gave 144 finishes at 294 before removing isomorphic draws. Both saved versions have balanced positions, four missed lane visits and no lane pair visited more than twice by anyone.

### Six scored draws after removing relabellings

There are three physical arrangements, each with two scorings at 294. The [star draw](v25_294.json) gives 17 people all 24 opponents and everyone at least 22. The [paw alternative](v25_294b.json) gets to 266 pairs after eight weeks. With any six scored weeks retained from any of the six draws, the three-week checker gave 744 tests at 295. It ruled out 678 before the weekly search and the remaining 66 during it. Any improvement must change at least four scored weeks.

### The conditional 294 bound

**Scope.** In one week the 12 players R play in three full foursomes. The 13 players A play separately. All meetings involving R score. Every R player scores against everyone exactly once. Take four other partitions on R and make four more by applying the same swap of six disjoint pairs of R players. The swap acts only on the R parts. Neither the pair and trio designations nor the 13 players' routes need to respect it. Ignore lanes and positions in this upper bound.

**Enumerating the partitions.** As with 16, the two members of each row must finish together. A part in an earlier starting week takes at most one player from each final foursome. Otherwise that pair would score twice. Across four starts the number of R pairs must sum to (66 − 18) / 2 = 24. Seven parts on 12 players give at least five pairs, so the four counts are obtained by adding four units to four fives. The five unordered patterns of increments are 0004, 0013, 0022, 0112 and 1111. Up to two parts can be empty, since 12 players in four parts would use at least 12 pairs. For 16 the minimum is 11 and the total is 48, giving the same increments and at most one empty part.

The [generator](pair_starts.cpp) forms two pairs of starts. After projection, a pair of row labels cannot occur twice in one start. It would use both members of each row, producing the same parity twice. Among the allowed row pairs, the first two starts together use each zero, one or two times. Match their sets of zero and double occurrences to the double and zero occurrences of the other two starts. Permuting the final groups and exchanging rows within them gives 48 permutations on six rows, or 384 on eight. Minimise the pair of masks under these permutations. One minimiser on the first side and every minimiser on the other side cover every relative alignment. Solve the parity equations for each match by binary elimination and back substitution. For six rows there are 15 variables and 12 equations.

**Filling the seats.** On R every player uses a pair and a trio exactly once. [The route search](routes13.cpp) tries both group choices in every early week. A route is a choice of one part per week that encounters all 12 players once. Each player in A can occupy at most two small groups, at most one pair and at most one trio with two R players. Choose a group with the fewest eligible routes, fill a seat and recurse. Allow repeated routes within the available capacities.

There are 306 physical meetings. Of these, 222 involve R and 16 are within A in the separate week. This leaves 68 within A in the other eight weeks. Every time two routes share a group after their first meeting they spend one unit of the physical repeat budget, which is at most 12 for 294. For each surviving multiset [try all legal omissions and finishes](frame16.py). Once the first eight weeks are scored, every player in A has a determined degree for the last week. Try their pair, trio and both foursomes, allowing both incomplete foursomes to occur there.

| Step | Count |
|---|---:|
| Partitions on R up to relabelling, before marking small groups | 61,210 |
| Assignments of pairs and trios across these representatives | 60,407,103 |
| Route multisets passing the seat, small-group and repeat tests | 18,379 |
| Finishes reaching 294 before removing isomorphic draws | 144 |
| Different scored draws | 6 |
| Different physical arrangements | 3 |
| Finishes reaching 295 | 0 |

Only one partition gave the 144 finishes. It has the additional cyclic symmetry shown in the [construction by hand](294.md). The critical change from 293 is that the empty part in the first start can host a full foursome or a path trio on A. The second start has three singletons, making room for mixed pairs and larger groups on A.

**Allowing exactly one repeat between sets.** For the 305 partitions admitting a group of order four acting freely on R and on the eight weeks, I tested 295 with one cross-set repeat. Each R player has 13 scores against A. Thus one R player meets someone twice and misses someone else. The other 11 have no repeats. Select a route missing that R player and one meeting the same player twice. The remaining 11 routes must be perfect. Of 425,656 assignments of the small groups, the route search produced 260 surviving route multisets. None reached 295. This extra test covers only the order-four subfamily.

### Distance from 294 to 300

Without requiring any symmetry or split, retaining any seven physical weeks and freely rescoring them excludes 295 for each saved draw. The [physical search](physical.py) considers all 36 choices of seven weeks. The [packing check](rescore.cpp) goes further at 300.

| Saved draw | Trio assignments for seven weeks | Excluded by prices | Excluded by direct solution | Five-week scorings tested at 300 | Repeat-free four-week scored subsets |
|---|---:|---:|---:|---:|---:|
| Star | 314 | 309 | 5 | 135,899 | 35 |
| Paw | 454 | 448 | 6 | 147,992 | 35 |
| [Two further stars](294.md#two-further-star-draws), each | 328 | 322 | 6 | 117,976 | 39 |

The two further stars share a physical draw up to relabelling, so the seven-week test uses one representative. I ran the five-week and four-week checks on both scorings. The three-week replacement check at 295 on those two stars gives 320 cases after symmetry reduction. Prices or quotas exclude 274, and the remaining 46 fail the direct search.

No five-week physical or four-week scored case permits even a packing of 43 full foursomes. Thus 300 requires regrouping at least five physical weeks or changing at least six scored weeks, counting changes in scoring as well as grouping in the latter test.

The four saved draws have the same set of 43 full foursomes. [Releasing up to ten](release.cpp) and allowing every group to move to any week gives 2,232 packings after the diamond and triangle tests. Of those, 44 extend to complete scoring lists. The [independent list checker](check_releases.py) verifies all 2,650 lists against 300 and the 1/1/7 mix. Each supports at most one complete week. **At least eleven full foursomes have to change** even with arbitrary week assignments.

An exploratory attempt to keep just three scored weeks of the earlier 293 draw was stopped before it finished. It gives no bound. The four-week results above are from completed runs.

### Reproduction for paired starting weeks

Use the commands below from this directory. The first check uses only Python's standard library. The other runs regenerate the starters and the route multisets. They compare the scored draws with the saved JSON up to relabelling. The full 12-player run also checks three-week replacements for all six solutions.

```sh
set -e
work=$(mktemp -d)
python3 check_frame.py
for tool in pair_starts routes9 routes13 three_weeks rescore release; do
    c++ -O3 -std=c++17 "$tool.cpp" -o "$work/$tool"
done
for n in 12 16; do
    for profile in 0 1 2 3 4; do "$work/pair_starts" "$n" "$profile"; done > "$work/starts$n"
done
uv run --with pynauty==2.8.8.1 python paired.py 16 "$work/routes9" < "$work/starts16"
uv run --with pynauty==2.8.8.1 --with scipy python paired.py 12 "$work/routes13" --repair "$work/three_weeks" < "$work/starts12"
uv run --with pynauty==2.8.8.1 python paired.py 12 "$work/routes13" --one < "$work/starts12"
for trial in 294 294b; do
    uv run --with scipy --with ortools==9.15.6755 python physical.py "$trial" --target 295
    python3 trial_quads.py "$trial" --roles | "$work/rescore"
    python3 trial_quads.py "$trial" --fixed | "$work/rescore"
    python3 trial_quads.py "$trial" | "$work/release" 10 > "$work/packs"
    python3 check_releases.py "$trial" < "$work/packs"
done
```

### What remains open after 294

The general maximum is in {294, 295, 296, 297, 298, 300}. A complete draw need not admit a separate week with 12 players who score every physical meeting. Even if it does, its other eight partitions on those players need not occur in pairs. A way to keep the exact routes but change the construction is to develop only six partitions in three pairs. The other two weeks could partition the remaining graph of R pairs into cliques independently. This breaks the common swap while retaining the exact seat and scoring checks.

## 17 December · Random changes to the 12-player partitions

I used the 61,210 paired layouts as a reference set. A *route* takes one part in each of eight weeks and meets each of the 12 exactly once. Count these before choosing pairs and trios. A *surviving layout* has at least one way to seat all 13 remaining players, with the small-group restrictions in the route search and at most 12 repeated meetings among the 13 in the first eight weeks. This is an intermediate test. Legal scoring and the separate week can still fail.

Only 261 reference layouts survived. Of the 15,886 with 40–59 routes, eight survived. Of the 5,831 with 80–99 routes, 107 survived. The layout behind 294 has 175 routes. To test whether this observation generalises, sample parents, repartition three of their weeks and compare random choices with choices ranked by the number of routes. Exclude all reference layouts, including relabellings, before making the comparison.

### Local check on the winning partition

I also freed any four of its eight weeks on the 12. Keep the other four partitions and the three final foursomes fixed. Partition the freed edges afresh into cliques, allowing singletons and empty parts. Order the four replacement weeks by their smallest edge to avoid permutations. The 70 choices gave 72,496 results including duplicates, or 2,888 layouts after relabelling. I refilled all 13 other players from scratch. Just 23 layouts survived and the only finishes at 294 or better were the six already known. One new layout had only four early repeated meetings but failed at the scoring and finishing step. All 23 survivors kept four weeks of six pairs and an empty part and four weeks of a triple, three pairs and three singletons.

### Random versus ranked changes

In each of three groups I sampled 200 parents without replacement. The groups were all reference layouts, reference layouts surviving the seating test, and reference layouts with the winning weekly sizes. A parent can occur in more than one group. After removing the reference set and any earlier layout up to relabelling, each parent supplied up to 16 random changes and the same number ranked by route count, breaking ties randomly. The two samples can overlap.

| Source of parents | Changes per method | Random survivors | Ranked survivors |
|---|---:|---:|---:|
| All paired layouts | 3,200 | 0 | 0 |
| Passed seating | 3,200 | 8 | 20 |
| Same weekly sizes as 294 | 3,072 | 0 | 5 |
| Total | 9,472 | 8 | 25 |

All eight random successes also occurred among the 25 ranked successes. Ranking cost more per layout, with 9,383,077 assignments of the pair and trio places versus 6,564,930. The two samples together covered 17,257 different new layouts. Exactly two of these reached eight or fewer early repeated meetings. No new finish reached 294. This is evidence for choosing where to spend the seating search, with no demonstrated gain in final coverage.

**Check against all alternatives.** I then tested all 65,373 new alternatives from these same sampled parents, including those chosen by neither method. There were 26 survivors from 11 parent selections and 2,109 seatings. Ranking found 25 of those survivors from ten parent selections. Uniform sampling found eight from five parent selections. With n new alternatives and h survivors for a parent, the expected number from a random sample is h × min(16, n) / n. Summing this over parents gives 5.57. The successes cluster heavily, with seven coming from one parent. The result applies to these parents and this type of change. No alternative reached 294.

### Building directly from the survivors

All 25 new survivors had each of the 12 in one triple and one singleton over the eight weeks. So consider four weeks with six pairs and four with one triple, three pairs and three singletons. The four triples partition the players. Label their members by the final foursome they belong to, giving a three by four array. Each row is a final foursome and each column is a triple. Put each singleton into one of the other three triple weeks, with three singletons per week. Pair off the remaining six players of each triple week. Decompose the residual graph into four perfect matchings.

This generates 37,708 layouts up to relabelling. Only 144 are among the paired reference layouts. Of 45 survivors, 26 lack that pairing symmetry. The 6,811 route sets again give 144 finishes at 294, all on the known layout. No week symmetry was required.

**Removing the disjointness condition.** Each player of the 12 has exactly eight mutual opponents to cover outside the final week. Their number of singleton weeks equals their number of triple weeks. Only four weeks contain either, so at most two of those weeks can put a given player in a triple. For each final foursome, its four triple places therefore have multiplicities 1111, 211 or 22. If one row uses the same player in two triple weeks, neither other row may use the same player in those two weeks. Otherwise a pair would score twice.

I enumerated the other triple patterns up to permuting rows, columns and players within each row. For each player, choose as many singleton weeks as triple weeks, avoiding their triple weeks. The rest of the pairing search stays the same. There were 5,674,896 cases before removing remaining relabellings and 3,475,037,326 assignments of pair and trio places. Only 12 cases passed the seating test. They reduce to two more layouts with three route sets and no finish reaching 294.

**Conditional result.** The weekly sizes alone, with all meetings involving the 12 scoring exactly once and the three separate final foursomes as above, give an upper bound of 294. The triples need not be disjoint, and none of the eight weeks needs to be a translate of another.

### Eight triple weeks

Replace all four matching weeks by more weeks with one triple, three pairs and three singletons. Suppose every member of the 12 appears in two triples. The four members of a final foursome now correspond to a perfect matching of eight week labels. The three matchings cannot share an edge, since that would make two players meet in two triples. Up to relabelling there are eight choices of the three matchings. Choose three disjoint pairs per week from the remaining edges. Singletons need not come from different final foursomes.

The search gave 1,463,290 layouts, 912,313,159 choices of pair and trio places, 25 surviving layouts and 328 seatings. None reached 294. Six of the 63 layouts with at least 100 routes passed the seating test, compared with 19 of the 1,463,227 below 100. Using 100 as a fixed cutoff would have lost most of the successes. Use route count to prioritise and leave some effort for exploration.

### Fresh random starts without paired weeks

In a separate experiment I generated triples directly, with five, six, seven or eight triple weeks. The other weeks contain six pairs and an empty part. Here there is no requirement for the triples to cover each player equally. In each triple week I picked a random available triple with one member of each final foursome. No player can take more than half the triple weeks because they need as many singleton weeks. I then tried to fill three pairs in each such week and six in the others. Anyone who would otherwise run out of weeks to meet the rest has priority.

For each number of triple weeks, I took 5,000 starts that gave at least one completion within the search budget, trying for up to 32 completions from each. These are biased samples, with possible repeated layouts. I ran the seating test on every output, including the ones with few routes.

| Triple weeks | Outputs | With 80 or more routes | Distinct survivors | Seatings |
|---:|---:|---:|---:|---:|
| 5 | 159,617 | 45 | 2 | 5 |
| 6 | 153,377 | 156 | 2 | 8 |
| 7 | 159,239 | 203 | 0 | 0 |
| 8 | 159,959 | 269 | 0 | 0 |

The four survivors had **57, 58, 64 and 68 routes**. None of the 673 outputs with 80 or more routes survived. Route count helped to prioritise changes near a known layout, but gave no useful cutoff here. Freeing any four of the first eight weeks on the 12 in each of the four survivors gave 116,846 outputs. They represent 112,121 layouts, including the four inputs. Just one further layout passed the seating test. None of the 14 seatings on the five layouts reached 294.

### A ceiling for zero through four triple weeks

Keep the separate week and all the exact scores involving the 12. Suppose the 12 score six mutual pairs in each of the other weeks. If a week has t triples and e empty parts then it scores 5 + t + e mutual pairs. This follows by eliminating the counts of pairs and singletons from seven parts and twelve seats. Thus every week is one of the two types used in the winning layout.

For at most three triple weeks a player cannot be in two triples. They would need two further singleton weeks. One triple week is impossible. With two or three, label the triples as columns of a three by four array, put the required singletons in the remaining triple weeks, and complete by pairs as before. With zero triples, each matching has exactly two edges between each pair of rows. Fix the first matching and use its 48 relabellings before removing equivalent choices of the first week.

| Triple weeks | Different layouts | Small-group assignments | Surviving layouts | Seatings | Finishes at 294 or higher |
|---:|---:|---:|---:|---:|---:|
| 0 | 16,485 | 35,964,012 | 32 | 102 | 0 |
| 1 | 0 | 0 | 0 | 0 | 0 |
| 2 | 16,244 | 6,594,144 | 0 | 0 | 0 |
| 3 | 89,280 | 58,461,865 | 0 | 0 | 0 |
| 4, disjoint triples | 37,708 | 24,972,661 | 45 | 6,811 | 144 |

The other four-triple cases are counted separately above because their raw counts include relabellings. **With six mutual pairs per week, any increase to 295 requires at least five triple weeks** under these split and scoring assumptions. If there are eight, some player must occur in a number of triples other than two.

### Paired weeks with fixed players

For the 12, remove the assumption that the permutation pairing weeks must move every player. The fixed players of an involution must all be in the same final foursome. A pair of fixed players meeting in one of the eight weeks would meet again in its partner. Likewise the two members of each moving row must finish together. This leaves just two or four fixed players in addition to the case of zero already checked.

In the projected starting weeks give each fixed player their own label, appearing once per start. The edge between a fixed label and a moving row outside the final foursome must occur once across the four starts. Its translate then supplies the other score. When joining two pairs of starts, match an absent edge of this type to a present edge, rejecting a double occurrence on either side. Only edges between moving rows need parity equations.

| Fixed players | Generated cases before final relabelling check | Small-group assignments | Different surviving layouts | Seatings on those layouts | Finishes at 294 or higher |
|---:|---:|---:|---:|---:|---:|
| 2 | 1,429,824 | 977,092,582 | 4 | 24 | 0 |
| 4 | 556,576 | 417,108,086 | 11 | 108 | 0 |

Together with the zero-fixed-player run, this proves the 294 ceiling for **any involution pairing the eight partitions on the 12** under the exact scoring assumptions. The other 13 players, the small-group choices and the omissions need not respect that permutation.

### One cross-set repeat across all 61,210 paired layouts

The earlier one-repeat test covered 305 layouts. I expanded it to all 61,210 layouts in which the involution pairing the weeks moves all 12 players. Retain the exact scores within the 12, score every meeting involving them, and allow exactly one repeated score against the 13. This leaves room for at most ten physical repeats within the 13 at a target of 295. Of 60,407,103 assignments of pair and trio places, 193 layouts gave 1,378 candidate seatings. None reached 295. Under this pairing assumption **an improvement requires at least two cross-set repeats** if the other conditions stay in force. This extension does not cover the two or four fixed player cases. I compared the accelerated route search against the previous version on all 193 survivors and 240 randomly selected rejections. They returned identical route multisets.

### What to try next

Randomisation is most useful here for choosing different starting structures. Near an existing layout, ranking the alternatives by the number of individual routes was effective for finding feasible seatings. Use some random choices too. Where triple weeks are generated from scratch, the route count alone missed the four best leads.

The 12 and 13 construction still concentrates all six missing scores on the 13. A preliminary test allowed one unscored meeting between sets on a selection of 516 layouts. For example, one member of the 12 could have a second trio in place of the pair and take a path endpoint in one of those trios. The test gave no improvement. It was exploratory and gives no bound. A wider search could move the endpoints of two or more unscored meetings onto the 12, allowing different choices of pair and trio places before filling the seats.

### Reproducing the random and unpaired searches

Use the commands below in this directory. Keep assertions enabled. The `pilot` run takes 200 parents per group with seeds 251217 and 170025. Omitting `--audit` checks only the union of the ranked and random selections. The `varied` run uses seed 1725 and a limit of 1,500 search nodes per attempt. It tries up to 64 times per accepted start, stopping at 32 completions, and abandons a start if its first attempt fails. The random draws need not be uniformly distributed over layouts.

```sh
set -eo pipefail
work=$(mktemp -d)
for tool in pair_starts routes13 trades short_triples eight_triples sample_triples; do
    c++ -O3 -std=c++17 "$tool.cpp" -o "$work/$tool"
done
layout_python() {
    uv run --with pynauty==2.8.8.1 --with scipy python "$@"
}
for profile in 0 1 2 3 4; do
    "$work/pair_starts" 12 "$profile"
done > "$work/paired"
layout_python layout_search.py pilot "$work" --audit < "$work/paired"
layout_python layout_search.py varied "$work" --save "$work/fresh"
layout_python layout_search.py follow "$work" < "$work/fresh"

# The 12-player projection of the 294 draw, relabelled by final foursome.
cat > "$work/winner" <<'END'
0 20 65 264 640 1026 2080 0 40 130 516 320 2049 1040 0 24 129 260 576 2050 1056 0 36 66 520 384 1025 2064 1 32 68 256 530 1032 2176 2 16 136 512 289 2052 1088 4 17 128 258 544 1024 2120 8 34 64 513 272 2048 1156 15 240 3840
END
layout_python layout_search.py follow "$work" < "$work/winner"
for n in 0 2 3; do
    "$work/short_triples" "$n" | layout_python layout_search.py unique "$work"
done
"$work/short_triples" 4 1 | layout_python layout_search.py unique "$work"
"$work/short_triples" 4 0 | layout_python layout_search.py stream "$work"
layout_python triple_patterns.py | "$work/eight_triples" | layout_python layout_search.py stream "$work"
for fixed in 2 4; do
    for profile in 0 1 2 3 4; do
        "$work/pair_starts" 12 "$profile" "$fixed"
    done | layout_python layout_search.py stream "$work"
done
layout_python paired.py 12 "$work/routes13" --one-all < "$work/paired"
```

[The driver](layout_search.py) uses [the existing score checker](paired.py) on each distinct survivor. The `unique` mode removes relabellings before seating. The `stream` mode checks every generated layout and removes relabellings only for the final scoring step. [The route search](routes13.cpp) joins two four-week partial routes by complementary sets of opponents. The one-repeat variant has to check two exceptional routes. Any part no perfect route can reach must have all its seats taken by those two.

## Evolving complete nine-week draws

The earlier random search scored 12-player layouts by how easily the other 13 could be seated. Here the population consists of complete draws on 25. Rank them by the actual number of distinct scored pairs. Keep every player's 1/1/7 mix and all seven groups in each week. Let a mutation change the players occupying a seat independently in different weeks. This releases the separation of the 12 and 13, including which people can have unscored meetings.

The first check applied the earlier seat exchange search to the 294 star and paw. Neither improves if any five people can exchange their seats independently in all nine weeks. This motivates using a population with mildly worse intermediates, and checking how far a change has to reach.

### More hits, eight draws

For each of the star and paw, I ran six seeds per method. In each generation I kept the best 32 of 128 new labelled children and allowed the best parents to disappear. There were 400 generations per run. All three methods used the same short local search after a random change. In the independent runs every child started again from the saved draw. In the population runs one proposal in 16 restarted with a larger mutation.

| Method | Proposals | New labelled children | Children scoring 294 | Generations containing 294 out of 4,800 | Different scored draws at 294 |
|---|---:|---:|---:|---:|---:|
| Independent mutations | 1,212,299 | 614,400 | 393 | 381 | 8 |
| Evolving by mutation | 719,744 | 614,400 | 3,577 | 2,404 | 8 |
| Mutation and whole-week crossover | 693,323 | 614,400 | 3,165 | 2,223 | 8 |

Each run found all four scored draws of its own shape, including two previously unseen stars in every star run. Mutation with selection returned to 294 about nine times as often as independent mutation per retained child. Crossover gave no increase here. The population revisited the same designs under different player names. None reached 295. The counts compare equal numbers of retained children, with different numbers of attempts and correlated descendants.

With the original 43 fully scored foursomes fixed in their weeks, there are exactly eight scored completions at 294 up to relabelling and none above. Four physical draws give two scorings apiece. The two new stars let one pair among players 14–25 go unscored. This leaves the family in which those 12 face all opponents once.

A mutation selects two players and a week. When one of the players has their one-opponent night in that week, exchange the other player's one-opponent night too. Do the same for the two-opponent nights and close under both rules. The [local search](evolve.cpp) samples up to 22 player pairs at a step, starting with someone with a repeated opponent. For each pair it compares all legal subsets of weeks. It can take a worsening step, bars the same pair for the next nine steps, and returns the best draw seen in 10–29 steps. For crossover, link corresponding low-role weeks of the two parents for every player. Exchange a union of the resulting components so no role is duplicated or lost. These moves preserve the weekly shapes. The star and paw runs remain separate.

The first three modes use a hash that ignores week order but keeps names. A fourth run of the same size used three rounds of player colour refinement, starting with the number of different opponents and then using the colours of scored neighbours in each week. This filter ignores both week order and player names. Distinct structures may collide. It is only a way of diversifying the search. The [independent check](evolution.py) compares the incidence graphs of the actual results, with players, weeks, groups and partial scores distinguished.

| Score | Hits after the diversity filter | Different scored draws | Physical draws | Arrangements of the 43 full foursomes in weeks |
|---|---:|---:|---:|---:|
| 294 | 36 | 6 | 4 | 1 |
| 293 | 240 | 40 | 18 | 3 |
| 292 | 1,242 | 208 | 100 | 13 |

The two starting draws were already in the filter in their respective runs. The 36 hits at 294 are the three other stars and three other paws, each found in all six runs of its shape. Overall the fourth mode used 738,613 proposals for 614,400 retained children. Even at 293, 228 of the 240 hits used the original full foursomes up to relabelling.

### How many players must move?

Keep the weekly scored seats of the [star](v25_294.json) or [paw](v25_294b.json). A selected set of players can exchange all their seats independently each week. Their individual roles can change between weeks provided everyone still has 1/1/7. The [route enumeration](exchange_routes.cpp) excludes **295 or better with at most nine players** and **300 with at most eleven players**. This is a restriction on exchanging seats within these two templates. It does not apply to a change that rebuilds the scoring pattern itself.

| Draw | Target | Subsets of size two through the limit | Complete individual routes tried across all depths |
|---|---:|---:|---:|
| Star | 295 | 3,850,730 | 13,571,738 |
| Paw | 295 | 3,850,730 | 18,016,296 |
| Star | 300 | 11,576,890 | 8,394,826 |
| Paw | 300 | 11,576,890 | 11,212,142 |

For the proof, fix the players outside the chosen set and subtract any repeats between them from the allowance. A route is one seat per week. Once seated, a route counts as fixed. With k players still to place, suppose F scores join two remaining seats, and a fixed player y has m scores to remaining seats. At least max(0, F − k(k−1)/2) internal repeats and max(0, m − k) repeats against each y are unavoidable. Subtract these lower bounds from the remaining allowance to get the slack.

Charge a route two points per repeat against y when m is less than k, and two per omission of y when m exceeds k. For m equal to k charge one per repeat and one per omission. To see why this works, let u routes meet y. There are m − u repeats and k − u omissions. In all three cases the points total twice the repeats above the lower bound for y. One route must therefore cost at most twice the slack divided by k. The unseated players are interchangeable, so it is sufficient to try every such route as the next one. Count only its actual repeats against fixed players, then recompute the bound.

Two seats with the same scored neighbours outside the two seats can be exchanged freely within a week. Try one available representative. If a route in every week is equivalent to the seat of the same original selected player, give that route the player's name and exchange equivalent seats to restore that player throughout. Such a solution occurs on a smaller subset, so the search only has to find a solution on its smallest possible subset. A positive test damaged each seed in each week by swapping two equal-degree seats. The solver returned a valid repair to at least 294 in all 18 cases, checked independently from the output routes.

### Changing the full foursomes

**Any improvement on these eight draws requires at least seven of the 43 full foursomes to change membership, lose a score or move to another week.** This allows every other seat and score to change. A single global permutation of players or weeks can be applied before comparing the draws. For 300 the [earlier bound of eleven](#distance-from-294-to-300) remains stronger and even allows retained groups to move to arbitrary weeks.

The [enumeration](change_foursomes.cpp) chooses exactly k full groups to remove. To avoid testing a smaller change again, it forbids restoring any of those full groups in their original weeks. In each week try new full groups in increasing order of their player masks, leaving two slots across the nine weeks for the incomplete foursomes. They may be in the same week. No one can take more than seven three-opponent roles.

A useful early test comes from the fact that each player will have 24 scores. For each player count the repeat scores already incurred. Separately count unseen opponents who share no remaining open week with that player. The final number of missed opponents for the player is at least the larger count. If the sum of those lower bounds exceeds twice the total repeat allowance, discard the partial arrangement. This bound remains valid if a pair scores three or more times.

After placing all full groups, exactly three three-opponent roles remain. Try two in the diamond and one in the star or paw. Choose all other seats of those groups. Then try all pairs, path trios and triangles on the five remaining players per week with the required roles and remaining repeat allowance. The [separate Python enumeration](evolution.py) also solves k = 0 directly, considering all possible pairs and each legal scoring of the other groups in each week.

| Full groups changed | Minimum score tested | Subsets | Full arrangements surviving the early test | Labelled solutions |
|---:|---:|---:|---:|---:|
| 0 | 294 | 1 | 1 | 8 |
| 1 | 294 | 43 | 36 | 8 |
| 2 | 294 | 903 | 100 | 0 |
| 3 | 294 | 12,341 | 48 | 0 |
| 4 | 294 | 123,410 | 17 | 0 |
| 5 | 294 | 962,598 | 10 | 0 |
| 6 | 295 | 6,096,454 | 0 | 0 |

All 7,195,750 subsets exclude 295. In the one-change solutions the missing 9–12 score moves between weeks 8 and 6 in the star's playing order, exchanging which foursome is the diamond. Canonicalisation gives the same eight scored designs as at zero changes. Thus a different design even at 294 must change at least six full groups in their weeks. As a positive check I exchanged two high seats in different full groups in week one of each original draw, reducing coverage to 288 and 290. The two-change search restored all eight 294 designs from each damaged input.

The diversity experiment found 13 arrangements of full groups in weeks across the three score levels. For every arrangement, the test at 295 also failed with zero through four full groups changed, covering 136,698 subsets per arrangement. This rules out improving by rebuilding just the small groups around any of those 13 arrangements.

### Starting complete draws from scratch

The seventh lane pair and the 1/1/7 mix determine the weekly sizes. Seven groups of two to four holding 25 players allow either five foursomes, a trio and a pair, or four foursomes and three trios. The season needs 175 three-opponent roles, all in foursomes. Even one week of four foursomes would leave at most 44 foursomes across the season. Their 176 seats cannot supply exactly 175 high roles because omitting any score removes at least two. So there are 45 foursomes. The five missing high roles must split as two in a diamond and three in a star or paw. The 25 one-opponent roles then require two path trios with a star or three with a paw.

This gives **12 week patterns** up to reordering. For each of star and paw, if its week and the diamond week differ, independently choose a path or triangle in each of those weeks. If they coincide there are only two choices. Put the remaining paths in ordinary weeks. The initial generator pairs up the 25 one-opponent seats with a random permutation of the 25 two-opponent seats, rejecting assignments in which a player's two seats coincide in time. Then it shuffles the other players independently into the high seats each week. No original player layout is retained. Every child in the first generation starts afresh, as does one proposal in 16 subsequently. The rest use mutation with the diversity filter.

Three runs per pattern, 400 generations per run, gave 1,843,200 retained children in 1,875,866 proposals. The median best score was **279**. The best run scored **283**, with a path in the star week and a triangle in the separate diamond week. The next best scored 282 with both incomplete groups and a path in one week. With three runs per pattern these scores give little evidence to prefer either pattern.

| Path positions in the exceptional weeks | Best of three, star | Best of three, paw |
|---|---:|---:|
| Neither, separate weeks | 279 | 280 |
| Diamond only | 280 | 279 |
| Star or paw only | 283 | 279 |
| Both, separate weeks | 280 | 280 |
| No path, shared week | 279 | 279 |
| Path, shared week | 282 | 279 |

This comparison leaves a gap between the fully random starts and the 294 constructions. A useful next experiment is to generate many partial arrangements of full foursomes, score each by the repeat and reachability bound above, and evolve those arrangements before filling the other groups. The current exclusions justify skipping arrangements that retain 37 or more of the known full foursomes in their weeks when targeting 295.

### Reproducing the evolution and exchange checks

Run from this directory with assertions enabled. The first command checks the saved schedules, including the lane and position counts. The small test below enumerates the eight completions directly, compares them to the C++ search for zero or one changed group and verifies the damaged seat exchanges.

```sh
set -e
python3 check_frame.py
work=$(mktemp -d)
for tool in evolve exchange_routes change_foursomes three_weeks rescore; do
    c++ -O3 -std=c++17 "$tool.cpp" -o "$work/$tool"
done
for trial in 294 294b; do
    python3 trial_quads.py "$trial" --scores > "$work/$trial"
done
evolution_python() {
    uv run --with pynauty==2.8.8.1 --with scipy python evolution.py "$@"
}
evolution_python --exchange "$work/exchange_routes" --foursomes "$work/change_foursomes" --max-changes 1
```

The longer runs below can be split by seed and mode. Standard output from the evolutionary program records each new best and each new hash reaching 294, or 292 in the diversity runs. Each row starts with coverage and zero-based generation, then nine rows of 25 opponent masks flattened onto the same line. The progress file records generation, attempts, successful week combinations before restarts, accepted children, best score, parent cutoff and worst score.

```sh
for trial in 294 294b; do
    for mode in 0 1 2 3; do
        for i in 0 1 2 3 4 5; do
            tag=$trial.$mode.$i
            "$work/evolve" "$((12345+i))" 400 "$mode" 32 22 < "$work/$trial" > "$work/evo$tag" 2> "$work/m$tag"
        done
    done
done
for pattern in 0 1 2 3 4 5 6 7 8 9 10 11; do
    for i in 0 1 2; do
        tag=$pattern.$i
        "$work/evolve" "$((13480+i))" 400 4 32 22 "$pattern" > "$work/f$tag" 2> "$work/g$tag"
    done
done
evolution_python --logs "$work" --fresh "$work" --foursomes "$work/change_foursomes" --repair "$work/three_weeks" --workers 12
```

To repeat the seat bounds, the final two arguments mean shard number and shard count. Use all shards for every subset size. No witness should be printed to standard output. Add the subsets and route counts on standard error across all shards and sizes. The final commands check the free scoring of the additional physical draw and both saved scorings.

```sh
for trial in 294 294b; do
    for i in 0 1 2 3 4; do
        "$work/exchange_routes" 9 295 "$i" 5 < "$work/$trial"
        "$work/exchange_routes" 11 300 "$i" 5 < "$work/$trial"
    done
done
uv run --with scipy --with ortools==9.15.6755 python physical.py 294c --target 295
for trial in 294c 294d; do
    python3 trial_quads.py "$trial" --roles | "$work/rescore"
    python3 trial_quads.py "$trial" --fixed | "$work/rescore"
done
```

## 17 December · Evolving the full foursomes

I moved the search to the 43 fully scored foursomes. A candidate now leaves every other group unspecified. For each player x let r(x) count repeats already spent on full groups, and u(x) count the unseen opponents who have no free week in common with x. The sum B of max(r(x), u(x)) over players cannot exceed ten for a score of 295 or more. A candidate can pass this test and still have no legal scoring.

An initial population experiment gave 18 hits meeting this necessary condition in 12 runs. After removing relabellings these gave seven arrangements. Three came from the 294 seed. The first representatives had 35, 27 and 13 changed groups under their assigned player labels. A sequence of player renamings restored 41 of the 43 groups in their original weeks in every case. The earlier six-change exclusion applies to all three. This motivated aligning the players during selection and checking alternative week assignments as well.

### Reassigning every week

For the 294 full groups, just 36 choices of five disjoint foursomes can share an ordinary week. Seven allow the remaining pair and path trio to avoid all scores already made in full groups. The minimum cost in repeats is one for 13 further choices, two for 14 and three for two. At least seven weeks must be ordinary. This suggests searching small sets of compatible weeks even when changing the underlying groups.

**Keeping any 38 of the 43 full groups excludes 295, even if they can all change weeks.** The [search](repack.cpp) covers zero through five replacements. It also leaves the placement and scoring of all the other groups free. The earlier result with fixed weeks allows one more change. At 300 the stronger [eleven-group exclusion](#distance-from-294-to-300) still applies.

| Replacements | Removed sets | Full packings | Passing the two tests below | Candidate divisions into weeks | Passing B ≤ 10 |
|---:|---:|---:|---:|---:|---:|
| 0 | 1 | 1 | 1 | 1 | 1 |
| 1 | 43 | 738 | 270 | 43 | 3 |
| 2 | 903 | 87,293 | 14,605 | 197 | 5 |
| 3 | 12,341 | 2,705,169 | 363,621 | 254 | 1 |
| 4 | 123,410 | 54,252,339 | 6,454,648 | 296 | 0 |
| 5 | 962,598 | 935,634,411 | 101,295,115 | 427 | 0 |

**Rebuilding full groups.** For each removed set, choose the next player with the fewest fresh opponents among those still eligible for a full group. Either reserve all of this player's remaining three-opponent roles for the incomplete groups or choose the first new full group through the player. Order multiple groups through this player by increasing mask. Exactly three three-opponent roles must be reserved overall. Do not restore any original group. Those cases occur with fewer replacements. At most five repeats are allowed for 295. Two identical full groups alone would cost six.

**Two quick tests before arranging weeks.** The two three-opponent players in the diamond must score against each other and two common opponents. Charge one repeat if they have scored each other already and at least one for each shortfall below two fresh common opponents. Reject a packing if no pair can do this within the budget. Separately, let D be the players with repeats already in the full groups. Each player x in D must miss at least r(x) people. Subtract the number of unseen opponents of x in D, keeping the result at least zero. Sum these shortfalls. They must be met by omissions at players outside D, who can only miss as many people as they accumulate new repeats. Each further repeated match adds at most two such omissions. The two tests share the same remaining allowance.

**Assigning the weeks.** Enumerate all possible ordinary weeks of five disjoint full groups and charge the cheapest pair and path on the remaining five people, counting repeats against full groups only. This also gives a lower bound for a triangle since it could drop an edge. Choose seven ordinary weeks with disjoint sets of group indices within the budget. Split the other eight groups four and four, or five and three if both incomplete foursomes occur in one week. In the latter case require the eighth ordinary week to come last in enumeration order. Test B on the whole division. The [exact completion routine](fill_small.h) tries the two partial foursomes and every small group from scratch, using the actual repeat costs.

**Independent checks.** Before adding the two quick tests, I also enumerated the replacements through four changes in increasing order of all new group masks. The packing counts before the tests agreed in every row. That version gave 1, 132, 718, 1,109 and 1,131 candidate divisions for zero through four changes and no improvement. I rechecked the shared completion routine against the earlier fixed-week search through three changes. The new search examined 992,679,951 full packings across all six rows of the table. The five-replacement row accounts for 935,634,411 of these.

### Population outcomes

Each [population run](quadpop.cpp) has 24 parents and 300 generations, accepting 96 previously unseen hashes per generation. Start from one of the saved 294, 293, 292c and rotated trials. Mutations exchange two players over a random subset of weeks. They must preserve the number of seats left for each player's remaining roles and leave room for the three high roles in the partial groups. A local search then evaluates all non-equivalent week subsets for sampled player pairs. Each score used to select children is recomputed on the entire frame. The three rankings minimise 4B supplemented by the sum of r and u, three times the sum of r, or three times the sum of u.

| Search | Proposals | Children | B ≤ 10 | B ≤ 12 | Different sets of full groups at B ≤ 12 |
|---|---:|---:|---:|---:|---:|
| Select swaps by the two players, original labels | 353,226 | 345,600 | 18 | 156 | 85 |
| Select swaps by all affected players, align names | 354,740 | 345,600 | 0 | 2 | 2 |

Both searches discard draws with fewer than seven changed full groups in their weeks under the labels used. The second first swaps player names greedily to increase the number of matching full-group scores in the same weeks. This gives a concrete alignment, with no guarantee of finding the best permutation. The search also uses a hash invariant under player and week renaming to encourage diversity. This heuristic can lose candidates. The [verification script](quad_search.py) instead uses graph certificates to remove relabellings of the retained candidates. Both the swap ranking and the alignment changed in this experiment, so their individual effects cannot be separated.

The seven distinct first-run candidates passing B ≤ 10 all admitted alignments within six changes of their respective seeds. Three were two changes from 294, two were four and six changes from 292c, and two were one and four changes from the rotated draw. In the second search I also retained results through B = 15. The two results at B = 12 repeated earlier sets of full groups. The other 16 were new. This yields **101 sets** in the combined sample.

I gave each of the 101 sets the same free-week replacement test at 295. The counts are across starting sets, so a resulting packing can be counted more than once.

| Replacements | Removed sets | Full packings | Candidate divisions into weeks | Passing B ≤ 10 | Reaching 295 |
|---|---:|---:|---:|---:|---:|
| 0 | 101 | 82 | 22 | 4 | 0 |
| 1 | 4,343 | 12,906 | 197 | 36 | 0 |
| 2 | 91,203 | 877,895 | 2,464 | 122 | 0 |
| 3 | 1,246,441 | 34,592,003 | 11,530 | 222 | 0 |

### Distance to another 294

**Any ninth scored design at 294 must replace at least five of the 43 full groups, even after arbitrary reordering of weeks and renaming of players.** When the groups have to stay in their weeks, [the earlier bound](#changing-the-full-foursomes) is six.

A solution at 294 cannot contain duplicate full groups either. Playing the same full foursome twice would spend all six repeats among those four players. Each would have to miss three opponents. Everyone outside the group would miss nobody, so those misses would have to be among the four who already met each other. This justifies using the same distinct-group search at 294.

| Replacements from 294 | Full packings | Candidate divisions | Passing B ≤ 12 | Finishes at 294 |
|---:|---:|---:|---:|---:|
| 0 | 1 | 1 | 1 | 8 |
| 1 | 983 | 118 | 33 | 8 |
| 2 | 270,640 | 1,489 | 75 | 0 |
| 3 | 15,741,358 | 4,091 | 28 | 0 |
| 4 | 461,040,449 | 6,708 | 15 | 0 |

The eight finishes with one replacement were isomorphic to the original eight. As an additional check I tested the 101 population sets at 294 with all weeks free. There were no finishes with zero replacements, 144 with one replacement and 336 with two. The latter counts are across all seeds, before relabelling. Again these gave exactly the same eight designs.

### Reproduction for full groups

Run the short check from this directory. The C++ completion routine is shared with [the fixed-week checker](change_foursomes.cpp). The Python driver regenerates the reference set, verifies the C++ witnesses, checks every shard's subset count and reports the totals. Leave assertions enabled.

```sh
set -e
work=$(mktemp -d)
for tool in quadpop repack change_foursomes; do
    c++ -O3 -std=c++17 "$tool.cpp" -o "$work/$tool"
done
quad_python() {
    uv run --with pynauty==2.8.8.1 python quad_search.py "$work/repack" "$@"
}
quad_python --through 2 --ties
```

I rebuilt the programs from this directory and regenerated all 24 population runs. Both the candidate and progress files matched byte for byte. I also verified the number of removed sets in each shard against the corresponding binomial coefficient.

The full run covers 295 through five replacements and 294 through four, then all 24 population runs and their exact neighbourhoods. Use fewer workers to limit parallel CPU use. To reuse saved populations omit `--generate` and keep the same log directory.

```sh
quad_python --through 5 --ties --workers 12 --generate "$work/quadpop" --logs "$work" --pool-through 3
```

Each evolutionary run uses seed 451, 300 generations, 24 parents, up to 22 sampled player pairs per local step and a minimum of seven changed groups. The modes are 0–2 for scoring the two players and 3–5 for scoring everyone and aligning names. The log files contain each new record and every child through the B cutoff. Each row gives the generation, B, sums of r and u, number of changed groups and nine weeks. A week begins with the free-player mask followed by one mask per full group. The C++ reassembly search takes 43 group masks in any order. For example, this command checks exactly three replacements and all week assignments.

```sh
python3 trial_quads.py 294 | "$work/repack" 3 295 0 1
```

These are local bounds. Scores 295 through 298 and 300 remain open without retention requirements. In particular the population experiments selected for a low necessary bound, and nearly all the best children were close to their seeds. A different construction could start from the ordinary weeks, requiring several compatible five-foursome choices with enough fresh pairs left for the trios before filling the last two weeks.

## 17–18 December · Reserving the pairs and trios first

I started by forming ordinary weeks from five disjoint full groups each. The other five players need one low role apiece in that week. Each player has only two low roles over the season, so no player may be left out of the full groups three times in these weeks. The 43 full groups of the 294 draw give 36 candidate weeks. Without reusing a foursome, there are 116 ways to choose five weeks satisfying this test, eight ways to choose six and one way to choose seven.

The next step is to reserve actual scores for the pair and the trio in each chosen week. Even a trio that drops an edge must leave its endpoints eligible for a one-opponent night. A full trio uses a two-opponent night for each of its members. Once these choices are made, the remaining weeks can use entirely new groups. At most one subsequent full group per remaining repeat can be forced to reuse an edge. This gives a way to discard unpromising choices early by looking for enough edge-disjoint foursomes in the unplayed graph.

### First results from the ordinary weeks

All eight six-week sets from the 294 draw together admitted 122,152 pair and trio assignments with no more than five repeats. None reached 295. Repeating the test at 294 gave 64 outputs before removing duplicates. I then freed one more week. Across the 116 five-week sets, 8,019,275 assignments fit within five repeats and 2,993 had none. No assignment allowed a completion at 295.

**Any improvement on the eight known draws must introduce a new full group in at least three ordinary weeks.** There are at least seven ordinary weeks and at most four may use only the known 43 full groups. For this statement one can align names and weeks however one likes, and move those groups freely. The only restriction is on whole sets of five full groups. A duplicated full group would itself spend six repeats, so cannot appear at 295.

I ran the same [week builder](ordinary.py) with four sources of full groups. Each source is tested separately. The opening count includes every choice of the small groups in the five weeks with at most three paths, at most five repeats and no repeated low roles. At a target of 295 there is no further filtering before this count. The last three columns count search visits, including multiple ways to reach the same packing.

| Source | Five-week sets | Openings | With no repeats | Full packings | Week assignments | Passing the opponent test |
|---|---:|---:|---:|---:|---:|---:|
| 294 | 116 | 8,019,275 | 2,993 | 3,089,083 | 140,334 | 1,552 |
| 293 | 183 | 8,138,082 | 1,827 | 106,705 | 2,964 | 56 |
| 292c | 61 | 2,281,655 | 1,888 | 129,711 | 1,661 | 0 |
| Rotated | 1,231 | 105,540,636 | 64,169 | 25,302,821 | 838,103 | 66 |

No completion reached 295 in any of the 123,979,648 openings. Five of the 61 sets from 292c already exceed five repeats before the pairs and trios. As a positive check at 294 I kept just the first five-week set from the 294 source. The 16 outputs gave all eight known designs, twice each, after identifying relabellings. The 64 outputs from the six-week check likewise gave exactly these eight.

### Checking every finish

The [completion search](reserve.cpp) first lists every four-clique of unused scores after the opening full groups. Reserving a pair or trio removes the cliques using any of its scores. If n more full groups are needed with b repeats left, every completion contains at least n − b new full groups with mutually disjoint fresh scores. To see this, take any maximal collection of such groups **within the proposed completion**. Every unselected group repeats at least one score against the opening or this collection. Charge one distinct repeat occurrence per such group.

To find the fresh groups, put two candidate groups in conflict if they share at least two players. Greedily divide the current candidates into classes in which every pair conflicts. At most one can be chosen from each class. If c classes precede or include a candidate in the list, a selection ending there uses at most c groups. Try last candidates in reverse order while c is at least n − b. Remove conflicts and any groups containing a player who has exhausted their three-opponent nights. When at most b groups are outstanding, also try filling the rest in increasing mask order with groups costing at least one repeat each. Charge every actual repeat. The fresh collection need not be unique.

Assign these groups to weeks, naming new weeks in order of first use. Two groups cannot share a player in one week and a week holds at most five full groups. At this point compute the [opponent test](#17-december--evolving-the-full-foursomes) with the pair and trio scores included. Each player must miss as many opponents as they repeat. Sum the larger of repeats already incurred and unseen opponents with no free week in common, requiring at most twice the overall repeat allowance. Finally the [shared routine](fill_small.h) tries the diamond, the star or paw, and the remaining pairs and trios, respecting the low roles and path trios already used. The two incomplete groups may be in the same week.

I next tested a construction independent of the saved schedules. Develop five full foursomes for five weeks under one permutation of order five. Vary the pairs and trios freely and release the whole of the final four weeks. Even if the full groups rotate, the other scores need not respect the rotation.

### Five rotating weeks on 25

**No 300-pair solution can develop all five full groups in each of five weeks by a single permutation of order five.** Every fixed player has to be in a full group each of those weeks, since nobody can spend five nights in small groups. Two fixed players in one group would score each other five times. Thus there are either no fixed players or exactly five, one per group. The others form rows of length five. A row contributing d players in the starting week gives each of its players d full groups in five weeks. Each row therefore contributes at least three. With five fixed players all moving members of a group must be from different rows, as a fixed player scores each of them.

| Row contributions | Fixed players | Starts | Assignments of five pairs and five trios without repeats | Completions to 43 full groups before assigning weeks |
|---|---:|---:|---:|---:|
| 3 3 4 5 | 5 | 37 | 31,490 | 0 |
| 3 4 4 4 | 5 | 104 | 54,143 | 0 |
| 3 3 4 5 5 | 0 | 4,231 | 408,798 | 0 |
| 3 4 4 4 5 | 0 | 14,663 | 40,123,027 | 40 |
| 4 4 4 4 4 | 0 | 4,663 | 283,071,208 | 0 |
| Total | | 23,698 | 323,688,666 | 40 |

All 40 outcomes come from a single start. Number the five rows 1–5, 6–10, 11–15, 16–20, 21–25. Take the groups below and add one within each row, with wraparound, to make the next week.

    6 11 16 18      1 9 15 21      2 8 12 24      3 7 14 20      4 5 19 23

There are 30 distinct pair and trio assignments among the 40 outcomes, and five different sets of 18 remaining full groups. Within each set there are 18 ways to pick four disjoint groups and **no way to pick five**. At best four weeks of four such groups could hold 16, short of 18. This gives a direct check of the final obstruction even without assigning the special groups.

The [generator](cycle5.cpp) first makes the matrix of row counts per group, up to permuting groups and rows of equal totals. Two players from one row occupy an unordered difference of one or two. Three from a row in one group would reuse a difference. For different rows, each ordered difference modulo five can occur at most once. These tests ensure that developing the groups gives no repeated pair. Choose the five coordinates of each row up to translating that row. Remove equivalent starts under a common nonzero multiplier and permutations preserving the matrix. These symmetries all preserve the possibility of a finish.

### Allowing two repeats in the rotation

**The same construction covers at most 297 distinct pairs.** For a target of 298 the 25 rotating full foursomes still cannot repeat any score. Two fixed players scoring each other would use four repeats. Any other pair lies in an orbit of five. Reusing that orbit spends five repeats. The previous 23,698 starts thus cover the whole case.

For this test I added an early check for enough disjoint fresh foursomes before reserving any small groups and after reserving three weeks of them. The same necessary bound applies to the available scores at either point. If a check reaches its node cap of 5,000 or 120 respectively, continue the search as if it passed. Only a completed exclusion can discard a branch. This makes the count of fully reserved openings smaller than it would be without the checks. It cannot be compared directly with the previous table.

| Row contributions | Fully reserved openings tested | Visits to full packings | Assignments to weeks | Passing the opponent test |
|---|---:|---:|---:|---:|
| 3 3 4 5 | 60,136 | 0 | 0 | 0 |
| 3 4 4 4 | 1,328,098 | 0 | 0 | 0 |
| 3 3 4 5 5 | 607,115 | 0 | 0 | 0 |
| 3 4 4 4 5 | 63,554,188 | 40,334 | 0 | 0 |
| 4 4 4 4 4 | 146,071,771 | 528,517 | 30,900 | 0 |
| Total | 211,621,308 | 568,851 | 30,900 | 0 |

Only the case with one low role per player in the opening five weeks reached the test on actual weeks. The bound for 298 is four across all players. It allows any roles and groupings in the unfilled seats when counting which opponents might still meet. Even this optimistic count excludes every assignment.

I reran all 4,663 starts in this last case in 96 batches. For each assignment I independently counted scores by reading the nine weekly opponent masks for every player and reconstructing who could still meet from the vacant seats. All counts agreed with the first pass. The smallest value of the opponent bound was **17**, against the allowance of four. This minimum applies to full packings and reservations reached within two repeats. It does not give a bound of 17 for openings spending more repeats.

### Releasing a rotating week

For the one start giving 40 outcomes at 300, remove any of its five weeks. Cyclic shifts make the five choices equivalent since all pair and trio scores can change. Keep the other 20 full groups in their four weeks. Reserve pairs and trios again, then rebuild all five missing weeks without symmetry.

There are 5,212 repeat-free ways to reserve the small groups. Only 61 of these yield any set of 23 more full groups without a repeat. The 139 combinations use 22 different sets. **None can fit into five more weeks.** This result concerns the one start shown above.

With 23 groups in five weeks, at least three weeks must hold five groups apiece. Five of the 22 sets can form only one such week and 15 can form only two. In the two remaining sets there are four ways in total to choose three five-group weeks without reusing a group. In one case a player belongs to three of the eight groups left over. In each of the other three cases a player belongs to four. All four cases require that player to play more than once in one of the two remaining weeks.

This suggests a further test during construction. After choosing any three complete weeks of five groups from a proposed 23, reject the choice immediately if anyone still needs three full groups. The same capacity test can be applied after each week. It allows independent, nonrotating starts.

The four-week search uses a different enumeration for the fresh groups. Each player owes at least three further three-opponent roles. Between them only three such roles can be assigned to the incomplete foursomes. Choose a player with the fewest available fresh groups per outstanding role. Either leave all their remaining high roles for the incomplete groups or try the first selected full group through that player, disallowing earlier candidates. Discard a branch if the sum of shortfalls in available groups exceeds the remaining allowance of high roles in the incomplete groups.

### Reproducing the ordinary-week results

Run from this directory with assertions enabled. The short test compares the 294 outputs with independent completions of the original 43 groups. It also recounts the 40 repeat-free outcomes and checks the disjoint-group obstruction for the surviving start.

```sh
set -e
work=$(mktemp -d)
for tool in cycle5 reserve; do
    c++ -O3 -std=c++17 "$tool.cpp" -o "$work/$tool"
done
uv run --with pynauty==2.8.8.1 python ordinary.py "$work/reserve" check
```

The longer tests only use the Python standard library. Reduce the number of workers as needed. The [driver](ordinary.py) prints counts of openings, full packings, assignments to weeks, assignments passing the opponent test, placements of the two special groups and complete finishes. The opening count at 298 includes the two preliminary checks.

```sh
python3 ordinary.py "$work/reserve" perfect --cycle "$work/cycle5" --workers 12
python3 ordinary.py "$work/reserve" two --cycle "$work/cycle5" --workers 12
python3 ordinary.py "$work/reserve" release --workers 12
python3 ordinary.py "$work/reserve" trial --workers 12
```

For a single source, insert its name after the test, for example `trial 294` or `two 44444`. The rotation driver checks every generated start for the indicated rotation, row counts and 150 distinct full-group scores. In a perfect-coverage test the C++ program can emit a trace with `--packings`. Each row contains the input index starting at one, 25 opponent masks per reserved week and the masks of the remaining full groups. The driver checks the weekly scores, role limits, absence of repeats and number of separate five-group weeks independently.

I rebuilt both earlier programs using the shared scoring changes. With zero replacements both returned the original eight completions at 294. I also regenerated all 23,698 starts under the undefined-behaviour sanitizer and compared them byte for byte. The sanitizer checks included the surviving five-week start, the six-week search at 295, a sample at 298 and the first reservation of the four-week search.

## 18 December · Separating the constraints

**Lane balance is already free in the opponent search.** The search retains seven groups each week and seats every player once. It imposes no lane labels, visit counts, position order or consecutive-return limit. These are assigned separately to successful draws. The global maximum remains between 294 and 300 inclusive. Exactly 299 is impossible because the missing and repeated pairs would have to give the same two players a deficit and a surplus, making them the same pair. Improving the lower bound needs one legal 295 or better. Proving 294 optimal needs an exclusion of *all* such draws, without assuming one of the observed constructions.

**What is holding the score down?** We can [cover all 300 with the common mix before organising the groups into weeks](../asymmetric-2026-12-13/unordered.md#two-collections-scoring-all-300-pairs). Those collections cannot be arranged into the nine required weeks. In the opposite direction, keeping the weekly structure and allowing one or two players a different mix gives the 296 and 297 examples below. Together these point to the interaction of weekly availability, avoiding repeats and the per-player mix. They do not give an upper bound for a new construction.

The first comparison holds the nine weekly partitions fixed and changes only which meetings score. The original star has 295 pairs who ever share a group. The paw has 297. Requiring 24 scores per player but allowing individual mixes admits 295 on the star and 296 on the paw. On the paw, three players may each have three two-opponent nights and six three-opponent nights. The remaining 22 retain 1/1/7. Requiring the common mix brings both maxima back to 294. This is a diagnostic comparison and the original target still requires the common mix.

### Five weeks including partially scored foursomes

**At least five weeks need changes to the membership or scoring of a foursome for 295.** This holds against any of the eight known 294 designs, allowing a global renaming of players and weeks. All pairs and trios can change. This is a local exclusion and leaves the global upper bound at 300.

I used the union of the 43 full groups, the common diamond, both stars and both paws from the eight draws. I tried every set of five weeks using only these scored foursomes, even allowing them to change weeks. A repeated full group costs six repeats by itself. There is only one diamond and one star or paw in the season. So each selected group is used at most once. A partial group can share its four players with a *different* scored group. Three masks describe who has one, two or three scores in each selected group. They determine every scored edge for these shapes.

The [generator](five_weeks.py) passes the 25 scored groups to [the week search](reserve.cpp). It reserves a pair and trio in each of the five weeks before completing the last four weeks. The fixed partial groups reduce the number of high roles still required. If the star is already used, there must be two path trios in total. A paw requires three. If only the diamond is used, both choices remain. With neither used, the ordinary-week search applies.

| Partial groups in opening | Five-week sets | Pair and trio assignments | Full packings | Week assignments | Passing opponent test | Placements of remaining partial groups | At least 295 |
|---|---:|---:|---:|---:|---:|---:|---:|
| None | 116 | 8,019,275 | 3,089,083 | 140,334 | 1,552 | 35,876 | 0 |
| Diamond | 110 | 10,701,069 | 1,711,893 | 192,559 | 2,366 | 36,641 | 0 |
| Star | 1,091 | 5,570,491 | 154,729 | 15,348 | 97 | 449 | 0 |
| Paw | 893 | 16,234,152 | 13,524 | 637 | 0 | 0 | 0 |
| Diamond and star | 481 | 3,124,410 | 8,600 | 2,153 | 64 | 64 | 0 |
| Diamond and paw | 494 | 9,720,216 | 1,808 | 930 | 0 | 0 | 0 |
| Total | 3,185 | 53,369,613 | 4,979,637 | 351,961 | 4,079 | 73,030 | 0 |

The first row repeats the [ordinary-week result](#first-results-from-the-ordinary-weeks). Later columns count search visits and a single assignment can have many continuations. Of 351,961 visits to a division of the full groups into weeks, just 4,079 (1.16%) fit the [opponent test](#changing-the-full-foursomes). That test counts forced misses from the lack of a remaining common week and repeats already used. The remaining cases fail when seating the last groups with the exact mix. This fraction describes this experiment only. At 294 I checked an opening with known completions in each row and recovered every expected completion in those six tests.

### Individual mixes

| Comparison | Players on 0/3/6 | Players with 24 opponents | Fewest opponents | Missing pairs | Players outside the lane target |
|---|---|---:|---:|---|---:|
| [296](v25_296_individual.json) | 16 | 18 | 22 | 1–9, 2–8, 3–10, 9–16 | 3 |
| [297](v25_297_individual.json) | 3 and 9 | 19 | 23 | 1–9, 2–8, 3–10 | 4 |

The [296 example](v25_296_individual.json) changes the mix for player 16 alone. The [297 example](v25_297_individual.json) changes it for players 3 and 9. Both are comparisons only. Everyone still scores 24 times. The [alternative lane assignment](v25_294_lanes.json) keeps the common mix and the scores of [the star with 14–23 unscored](v25_294c.json), with three players outside the lane target and two consecutive returns.

With one to three scores each week, nine weeks and 24 scores per player, the counts satisfy 2a₁ + a₂ = 3. Thus every player has either 1/1/7 or 0/3/6. Each comparison keeps weekly group sizes, total scores, one appearance per player per week and balanced positions. Only the requirement to use the same mix changes in the opponent search.

**Holding every physical group fixed.** Starting with all 306 meetings, each player has a known surplus over 24. The [enumeration](constraints.py) takes the smallest player number with a positive surplus and chooses exactly that many scored meetings to delete from that player's remaining meetings. Both endpoints need surplus and each player must keep a score in every week. Meetings on different weeks are separate choices. This tries every possible scoring exactly once.

| Fixed groups | Distinct pairs sharing a group | Best common mix | Best individual mixes | Fewest exceptions at individual best |
|---|---:|---:|---:|---:|
| Original star | 295 | 294 | 295 | 2 |
| Original paw | 297 | 294 | 296 | 3 |
| Stars C and D | 295 | 294 | 294 | 0 |
| Other paw | 295 | 294 | 294 | 0 |
| 296 comparison | 297 | Infeasible | 296 | 1 |
| 297 comparison | 297 | Infeasible | 297 | 2 |

The [eight scored designs](evolution.py) have four different sets of physical groups up to renaming and reordering. Stars C and D have the same physical design. The other paw is the fourth design generated by filling the 43 full groups.

**A short obstruction in both comparisons.** Player 12 is in foursomes every week. Player 9 has eight foursomes and the trio 6, 9, 13. Players 6 and 13 both have a pair elsewhere. Under 1/1/7 each must therefore score two in this trio, forcing all three edges. So both 9 and 12 need a one-opponent night in a foursome.

By the [two scoring profiles](../asymmetric-2026-12-13/README.md#scoring-patterns-at-25-and-37), only one foursome in the season can supply a one-opponent night. A paw supplies one and a star supplies three. We need the star, with both 9 and 12 as leaves. Their only shared foursomes are {5, 9, 12, 14} and {4, 9, 12, 16}. The third leaf must forgo two scores in that group alone. Players 4, 5 and 14 have only 24 physical meetings each. Player 16 has 25 in the 296 example and 24 in the 297 example. None can forgo two. This rules out the common mix at *any* score on these groups.

**Rebuilding the remaining groups.** The [mix search](mix_limits.py) holds a subset of the original star's 43 fully scored foursomes in their weeks. It rebuilds all other groups, including every pair and trio. It considers every simple scoring graph without isolated players, including scores that the two common-mix profiles would exclude. The model covers every open seat once and counts one first occurrence for each distinct pair. Every week still has five foursomes, a trio and a pair. These sizes are held fixed in the comparison even when individual mixes are allowed.

| Full groups retained in their weeks | Allowed exceptions | Maximum distinct pairs |
|---|---:|---:|
| 43 | 0 | 294 |
| 43 | 1 through 25 | 296 |
| At least 41 | 1 | 296 |
| At least 42 | 2 through 25 | 297 |
| At least 40 | 2 through 25 | 297 |

The 296 example retains all 43. The 297 example changes the full foursome {3, 9, 19, 25} into a diamond by omitting 3–9. It also changes some other groups or their scoring. Four of the 43 choices of a single released group allow 297 with two exceptions. None works with one exception, even after releasing a second group in all 903 possible ways. For the upper bound of 297, the opponent test leaves 2,335 of the 12,341 sets of three released groups for a feasibility test at 298. None works. Released groups can be restored, so these tests cover smaller changes as well.

### Lane visits on fixed draws

An affected player visits some lane pair zero times or at least three times. I counted the minimum number of affected players twice, first allowing third visits and then imposing a strict cap of two. I also counted assignments attaining four missed visits under the cap. Each missed visit here means one combination of a player and a lane pair never visited. Counts identify arrangements that differ only by renaming lane pairs.

| Fixed groups | Minimum affected | Minimum affected with cap | Capped assignments with three affected and four misses | Capped assignments with four affected and four misses |
|---|---:|---:|---:|---:|
| Original star | 3 | 3 | 1 | 8 |
| Original paw | 3 | 4 | 0 | 6 |
| Stars C and D | 2 | 3 | 5 | 5 |
| Other paw | 2 | 4 | 0 | 2 |
| 296 comparison | 3 | 3 | 1 | 7 |
| 297 comparison | 3 | 4 | 0 | 6 |

The [lane search](visit_limits.cpp) builds every feasible itinerary for one lane pair by selecting one group per week. It chooses a proposed set of affected players and covers the 63 groups by seven disjoint itineraries. At every step it chooses the uncovered group with the fewest compatible itineraries. Any feasible lane assignment gives exactly such a cover. Under the cap, three or fewer misses would imply three or fewer affected players. Testing zero through three affected with a budget of three misses ruled this out for every row.

No known 294 design admits exact visits. This does not exclude a different one. The [new lane example](v25_294_lanes.json) preserves all scored groups from [C](v25_294c.json). Players 2, 8 and 22 miss lane pairs {5, 7}, {4} and {5} respectively. Player 4 returns after week 2 and player 24 after week 3. The [original star](v25_294.json) spreads the same four misses across four players, has one consecutive return, and gives one more player all 24 opponents.

**What happens if we allow third visits?** To leave at most two player–lane combinations unvisited, at least five lane pairs must see all 25 players. The second lane search selects five such disjoint itineraries, then tries the 256 ways to assign the two remaining groups each week after fixing lane names in the first week. If more than five lanes see everybody, only the first five in numerical order of itinerary masks can be selected. The checker independently counts visits in every output.

No row allows zero or one missed combination even without a visit cap. At two misses the counts in table order are 6, 0, 4, 4, 2 and 0. The two comparison schedules below and the capped alternative keep the scores and groups of C. The order of weeks, positions and lanes may differ. The two goals of minimising the number of people affected and minimising the number of missed combinations lead to different choices.

| Lane assignment for C | Players outside 1–2 | Unvisited player–lane combinations | Players visiting a lane three times | Consecutive returns |
|---|---:|---:|---|---:|
| [Original C](v25_294c.json) | 4 | 4 | None | 3 |
| [Two-visit cap](v25_294_lanes.json) | 3 | 4 | None | 2 |
| [Fewest affected](v25_294_two_off.json) | 2 | 4 | 9 | 4 |
| [Fewest missed](v25_294_two_misses.json) | 3 | 2 | 9 and 10 | 5 |

In the two-player option, 9 misses three lanes and 22 misses one. In the two-miss option, 9 and 18 miss one each. The consecutive returns shown are for the saved orders.

### Rebuilding physical weeks

The [physical search](constraints.py) keeps any five or six entire weekly partitions of any one of the six rows above. It removes duplicate openings up to player and week renaming, then [assigns all scoring from scratch](reserve.cpp). For each selected week the pair must score. Try the full triangle or any of the three paths on its trio. Try every legal scoring of the foursomes under the two profiles. Complete the remaining weeks by the same full-group search as before. There is no lane constraint.

| Weeks kept | Minimum distinct pairs sought | Physical openings | Affordable scorings | Full packings | Week assignments | Passing opponent test | Placements of remaining partial groups | Solutions |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 6 | 295 | 247 | 3,458,928 | 317,483 | 72,546 | 1,617 | 12,834 | 0 |
| 5 | 296 | 317 | 18,148,835 | 921,454 | 123,193 | 1,194 | 9,907 | 0 |
| 5 | 297 | 317 | 13,028,929 | 43,366 | 15,920 | 42 | 556 | 0 |

**Any 295 must change at least four physical weeks, and 296 or better must change at least five.** These conclusions hold against the four known 294 designs as well as the two comparison designs. As a check, at 294 the solver recovered the expected scored design on a six-week opening from each known physical design. The general five-week search at 295 is still open. I split that search according to which of the two partially scored foursomes lie in the retained weeks.

| Five physical weeks at 295 | Affordable scorings | Full packings | Week assignments | Passing opponent test | Placements of remaining partial groups | Solutions |
|---|---:|---:|---:|---:|---:|---:|
| At most one partial foursome | 849,261 | 18,167,145 | 1,084,210 | 4,840 | 61,778 | 0 |
| Both partial foursomes and at least two repeats | 16,461,645 | 170,695 | 13,500 | 80 | 80 | 0 |

The two most expensive cases of the first row were checked again by distributing the affordable scorings over 64 jobs each. Adding the job counts recovered the same packing, division and completion totals for both. The second row includes the earlier test with at least three repeats, in which 12,176,752 scorings gave 4,848 full packings and 12 visits passing the opponent test. In that row no partial group remains to be placed, so each pass contributes one visit to the next column.

**Where to resume.** A 295 keeping five physical weeks from one of these designs must use *both* partial foursomes in those weeks and score at most one repeat there. The four new weeks must therefore supply 20 fully scored foursomes. The opening count gives 222,115 scorings without a repeat and 1,816,262 with one. These are counts before the completion search. A preliminary run tested some of them. The two classes still need a complete check. Their greater repeat allowances make them more expensive to finish. Even excluding all of them would leave every design sharing fewer than five physical weeks with the examples outside this test.

### Reproducing the constraint tests

Run from this directory with assertions enabled. The first two checks use only the Python standard library. The solver checks of individual mixes include both witnessed and infeasible targets. The extra case tests all 903 releases of two groups with one mix exception.

```sh
python3 check_frame.py
python3 check_comparisons.py
uv run --with ortools==9.15.6755 python mix_limits.py
uv run --with ortools==9.15.6755 python mix_limits.py --case 2 297 1
work=$(mktemp -d)
c++ -O3 -std=c++17 visit_limits.cpp -o "$work/visits"
c++ -O3 -std=c++17 reserve.cpp -o "$work/reserve"
check25() {
    uv run --with pynauty==2.8.8.1 python constraints.py "$@"
}
check25 --lanes "$work/visits"
uv run --with pynauty==2.8.8.1 python five_weeks.py "$work/reserve" --check
uv run --with pynauty==2.8.8.1 python five_weeks.py "$work/reserve"
check25 --reserve "$work/reserve" --check
check25 --reserve "$work/reserve" --check --one
check25 --reserve "$work/reserve" --check --both 0
check25 --reserve "$work/reserve" --weeks 6 --target 295
check25 --reserve "$work/reserve" --weeks 5 --target 296
check25 --reserve "$work/reserve" --weeks 5 --target 297
check25 --reserve "$work/reserve" --weeks 5 --target 295 --one --shards 8
check25 --reserve "$work/reserve" --weeks 5 --target 295 --both 2 --shards 3
check25 --reserve "$work/reserve" --weeks 5 --target 295 --count-both
```

The last command counts affordable openings with both partial groups, in order from zero to five repeats **remaining**. The last two entries correspond to one and zero repeats **used**. To extend the second row to all openings with both partial foursomes, use `--both 0` in place of `--both 2` without `--check`. This is a longer search and includes the completed second row. With `--check` the program instead recovers known draws at 294 on four selected six-week openings. The separate scored-week check uses six selected five-week openings.
