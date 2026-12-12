# Symmetry restrictions for 24 bowlers

The [unrestricted search](README.md) now excludes both mixes. This note records the earlier restricted checks.

A symmetry permutes the bowlers and carries the set of weeks to itself. We ignore lane assignments, positions, week order and group order. A fixed week may have its groups permuted. The numbers in a mix count doubles, trio and fours weeks respectively.

**Both of the following objects must have trivial symmetry group if they exist.**

* An exact uniform 1/2/6 season, covering each of the 276 couples once.
* Seven clash-free fours weeks whose unmet couples form only even cycles.

After seven fours weeks the unmet graph (the leave) has degree two. Alternating edges around each cycle gives two doubles weeks exactly when all cycles are even. Thus the second result applies to 2/0/7 even if the symmetry ignores the doubles. It also applies to the opening seven weeks needed for spread 1 in fours. There can be no repeat in those weeks, and week eight must give each bowler both unmet opponents. Each quartet in week eight therefore contains a whole 4-cycle of unmet couples.

## Reproducing the enumeration

From the schedules repository root run these commands with Python 3.10 or newer, assertions enabled, and a C++20 compiler with 128-bit unsigned integers (Clang or GCC).

```sh
python3 hybrid/tools/uniform/check017/packing24/symmetry.py
python3 hybrid/tools/uniform/check017/packing24/check_draw.py
```

The first command builds temporary executables. For each row, [finish.hpp](finish.hpp) checks every starting week and every pair for clashes. It uses [completions.cpp](../completions.cpp) to try all additional fours weeks, in increasing order among the new weeks only. **The remaining weeks need no symmetry.** Each partition branches on the least unused bowler and tries every mutually compatible set of partners.

| Prescribed fours weeks | Starts | Six weeks | Seven weeks | Exact 0/1/7 controls |
|---|---:|---:|---:|---:|
| Three cycled by an order-three permutation | 232 | 1,464 | 39 | 39 |
| Two pairs exchanged by an involution | 58,401 | 936 | 3 | 3 |
| Two starting weeks and four individually fixed weeks | 177,470 | 177,470 | 40 | 40 |

Counts include multiplicities across starts. After six weeks the leave has degree five. The program tries every trio partition and then a second edge-disjoint one, which would leave a forced doubles week. None succeeds. It also tries a seventh fours week. Every seven-week result leaves eight triangles. As a positive control, the checker completes those triangles to a trio week and independently recounts appearances and all 276 couples. It stops with an error if either target is found.

## Why these cases suffice

A nonidentity permutation has a power of prime order. The [arguments for primes at least five](../../six_week_orbits/README.md#prime-order-symmetries) exclude those primes. Briefly, order five would give incompatible fixed-player counts in the trio and doubles weeks of 1/2/6, or repeat a fixed quartet in two fixed weeks out of seven. Order seven cannot fix a fours week. If it cycles all seven, at least three fixed players must remain mutually unmet, impossible in a union of even cycles. Larger primes fix every fours week and every player.

### Order three

If the permutation σ cycles three fours weeks, label the six groups of the first week. Represent a bowler x by the directed arc from the group of x to the group of σx, both in week one. Two equal arcs would make the same pair meet in week one and in its inverse image. Each vertex has four incoming and four outgoing arcs. Fixed players use distinct loops, so their number f is 0, 3 or 6.

Each moving orbit uses the arcs of a closed walk a → b → c → a. Two vertices may coincide, since a loop can also come from moving players. [triples.cpp](triples.cpp) places the fixed loops first, enumerates arc-disjoint walks in increasing order using the least cyclic rotation of each and checks the degrees. It identifies group renamings preserving the fixed loops and reversal of all walks (replace σ by its inverse). Cyclic shifts reconstruct the other two weeks. For f = 0, 3 and 6 there are 69, 159 and 4 representatives respectively.

If every fours week is fixed, a group containing a fixed bowler has either four fixed members or one fixed member and a whole moving orbit. A moving player can meet at most one fixed player across all fours weeks, since another such meeting would repeat the orbit mates. There are only five further opponents in 1/2/6 or two after seven fours weeks. Thus f ≤ 6 or f ≤ 3 respectively. With three fixed players each week needs three moving orbits in fixed groups. With six it needs at least two. Neither supply of orbits (seven or six respectively) lasts six weeks without a repeated pair.

With no fixed players no quartet is invariant, so orbit mates never meet in fours. After seven weeks they would leave eight triangles. In 1/2/6 the doubles and both trio weeks are fixed individually. The matching cannot include an orbit-internal edge, as its images would form a triangle. Each moving orbit must therefore meet as an invariant trio exactly once. Each trio week has 2, 5 or 8 invariant trios, since the others move in threes. No two of these numbers sum to eight.

### Order two

For a pair of exchanged weeks label the groups of the second by the images of the first. Each bowler occupies one cell of a symmetric 6×6 board according to their two groups. Cells hold at most one player, row and column sums are four and the involution acts by transpose. The diagonal holds the f fixed players, with f = 0, 2, 4 or 6. [symmetry.py](symmetry.py) enumerates all off-diagonal edge sets up to simultaneous relabelling of the rows and columns. There are eight boards.

If at least two pairs of weeks are exchanged, [swaps.cpp](swaps.cpp) adds a third week and its transpose. It checks clashes with the board and between the two new weeks, choosing the least uncovered player first. It retains the least third week under simultaneous board relabellings and transpose.

Otherwise at least four fours weeks are individually fixed. With one exchanged pair, f ≤ 6 by the board. With none, a moving player meets fixed players only in a group containing its mate, at most once and then at most two fixed players. Hence f ≤ 2 + 5 for 1/2/6 or f ≤ 2 + 2 for seven fours weeks. In either case f is even and at most six. Every fixed player meets at least one other fixed player per fixed week, so a positive f requires f ≥ 5 and hence f = 6. At most one quartet can consist entirely of fixed players, since two four-subsets of six overlap in at least two players. Four fixed weeks would then require at least 3 + 3 + 3 + 1 distinct moving pairs in invariant quartets. There are only nine. Thus f = 0.

With one exchanged pair the loopless board is unique, the complete graph on six labels minus a perfect matching. Otherwise choose any two fixed weeks as rows and columns. The missing cells form a 2-regular bipartite graph with cycle lengths 12, 8+4, 6+6 or 4+4+4. For each board, [symmetry.py](symmetry.py) enumerates all row permutations and compatible column permutations. It takes the fixed-point-free involutions up to conjugacy by those board automorphisms. There are 24 cases in addition to the exchanged pair.

[fixed.cpp](fixed.cpp) adds four individually fixed fours weeks to each starting board. In each week it chooses a quartet containing the least unused player and adds its image, which must be identical or disjoint. Each week uses entire orbits of opponent pairs. Encoding these as bits, the program tries all decreasing quadruples of weeks with disjoint masks. This covers both cases and permits an arbitrary seventh week.

## Triples with a symmetry

Even a symmetry of just three fours weeks was enough to exclude any completion. Run `python3 hybrid/tools/uniform/check017/packing24/scan.py --symmetric --workers 4` for this separate check.

A prime-order permutation of a triple either fixes all three weeks, exchanges two and fixes the other, or cycles all three. Primes of at least five cannot act, since two individually fixed weeks would force a repeated fixed quartet or the identity. The cycling case uses [triples.cpp](triples.cpp). In the other cases, [symmetric_starts.py](symmetric_starts.py) places the first two weeks on a board. It tries every involution exchanging them via the eight boards above, or every side-preserving action of order two or three up to conjugacy, including those with fixed players. The remaining week is a union of disjoint quartet orbits. The program enumerates these by choosing the orbit covering the least unused player at each step.

Reducing by [relabelling](canonical.cpp) gives 14,163 triples. The unrestricted completion check finds 13,637 six-week packings and 23 seven-week packings counting multiplicities, all 23 with triangle leaves. The separate [batch counts](symmetric_results.json) use different starts from the monochromatic search, so their totals overlap.

## The two-repeat draw

The second command checks the [nine-week 1/2/6 draw](../v24_1-2-6_two_repeats.json) including lanes and positions. The search allowed two repeated meetings in the last three weeks after six clash-free fours weeks from the fixed-week enumeration.

After those six weeks the only possible clash-free trios containing 24 are (3, 14, 24) and (7, 14, 24). Both require 14. More generally, [check_draw.py](check_draw.py) keeps each of the 20 triples of fours weeks in turn and allows arbitrary replacements for all the other weeks. Across the 20 starts, 855 six-week packings admit neither two edge-disjoint trio weeks nor even a seventh clash-free fours week. Any exact solution to either mix, or a spread-1 opening, would have to replace at least four of these six weeks.
