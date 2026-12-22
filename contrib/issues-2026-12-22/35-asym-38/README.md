# 38 bowlers in 13 weeks, asymmetric, mix 1/0/12: solved (22 December 2026)

**[`v38_13w_1-0-12.json`](v38_13w_1-0-12.json)**: every couple scores exactly once, and every bowler has one night scoring one opponent and twelve scoring three. Thirteen weeks is the shortest possible, since 37 opponents at three a night need at least 13 nights. The best before was 14.

| 38-bowler asymmetric | Weeks | Mix 1/2/3 | Lane pairs | Bowlers off lanes | Same lane pair two weeks running | Average move | Couples sharing a lane pair twice |
|---|---:|---|---:|---:|---:|---:|---:|
| **new** | **13** | **1/0/12** | **10** | **0** | **1** | **3.32** | **12** |
| `v38_14w_1-3-10` | 14 | 1/3/10 | 10 | 0 | 0 | 3.38 | 55 |

The one measure that got worse is the same-lane count: one bowler stays put between weeks 11 and 12 (out of 456 moves). That is the minimum over all week orders for these lanes. None of the 56 exact lane sets from this symmetry did better, but a clean one hasn't been ruled out. Positions are balanced within each group size.

Ten weeks have nine fours and one pair. The other three have eight fours and three doubles matches, so in those weeks two doubles matches share a lane pair and bowl as a foursome with only their own couples scoring.

**It is also a regular hybrid.** Nothing scores less than its whole group, so [`v38_13w_1-0-12_hybrid.json`](v38_13w_1-0-12_hybrid.json) is the same season in the hybrid format: mix 1/0/12, 10 lane pairs, exact lanes, three wraps. That is two weeks shorter than the 15-week 1/6/8 found [the same day](../22-hybrid-38/README.md). It doesn't settle the 14-week 1/3/10 mix there. On 11 lane pairs it would need no wraps, but only a short run was made (first draw below), and its best was 12 visits out.

## Method

1. **Counting** ([`counts.py`](counts.py)). With no stars there are 114 full fours and 19 doubles, one doubles match in most weeks. With four stars there are 113 fours and 13 doubles, exactly one a week.
2. **Symmetry of order three, no stars.** Two bowlers are fixed and they are doubles partners. Counting doubles leaves three cases: one fixed week, with either one or seven doubles in it; or four fixed weeks.
3. **Order nine.** Every element of order three has to look like that, which leaves two layouts for Z9 and six for Z3 × Z3 ([`actions.py`](actions.py), a copy of the one in `../22-hybrid-38` with new counting rules). The 36 moving bowlers form four orbits of nine, and the weeks form orbits of 9, 3 and 1.
4. [`exact.cpp`](exact.cpp) searches a layout as an exact cover with bitmasks: couple orbits, bowlers in each base week, and each bowler's doubles night, with the number of doubles in each week fixed in advance. It ran at about 640,000 nodes a second and hit a draw after 1.04 million nodes (3 seconds) in layout `13_z3z3_5`. That was lucky: fourteen shuffled reruns of 25 seconds, on this layout and Z9, found nothing. Runs of several minutes on it gave draws of two different kinds.
5. **Lanes.** Annealing lanes freely left at least 4 bowlers off on the first draw. [`z3lanes.cpp`](z3lanes.cpp) makes the lane pairs follow one order-three symmetry, as three orbits of three and one fixed. That shrinks the problem to four weeks. The second draw, `base_weeks_b.txt`, then got exact lanes within seconds (56 exact results in about 3,700 runs of varied length). The first draw got no nearer than 2 visits out.
6. An exact dynamic program over all week orders picks the order. [`finish.py`](finish.py) renumbers lane pairs to shorten moves and sets positions with `tools/positions.py`.

To repeat the last part: `python3 actions.py 13 z3z3`, `python3 expand.py 13_z3z3_5 base_weeks_b.txt weeks_b.json`, then `finish.py weeks_b.json lanes_best.txt 10 OUT OUT_HYBRID METHOD`. For new lanes, `sub.py` writes the order-three subgroups and `z3lanes.py` the input. The C++ files build with `c++ -std=c++17 -O3 -march=native`.

## Checks

- [`check.py`](check.py), which shares no code with the searches: couples, mix, lanes, positions, wraps.
- `contrib/asymmetric-2026-12-02/check_asym.py`: ok, 0 off lanes, position spread 1.
- The site's own `analyse_asym` from `tools/build_pages.py`, run on this file without writing anything: passes.
- `hybrid/verify.py` on the hybrid version: valid, format-fair, 0 off lanes, 0 off positions.

## Four stars: no symmetry of order three

This settles the other open half of the order-three question. Here a symmetry takes weeks to weeks and keeps the scored groups. It was worked out by hand and hasn't had a second reader.

With four stars every week has exactly one doubles match, every bowler has one one-opponent night, and that night is either a doubles match or a leaf of a star.

1. A symmetry of order three permutes the four stars, so it fixes at least one. That star's centre is fixed, and so is its week.
2. A fixed week's doubles match is fixed, so both its bowlers are fixed. With w fixed weeks and p stars fixed bowler by bowler, the number of fixed bowlers is f = 2w + 3p, and w is 1 more than a multiple of 3.
3. In a moved week no two fixed bowlers share a group, and each has three moving opponents. The doubles match is two movers. So 4f ≤ 36 and f is 2, 5 or 8. (If no week moved, f would be at least 26. A mover would have to meet each of them with its own two images in the group, repeating a couple.)
4. f = 5 (w = 1, p = 1) and f = 8 with w = 1: the fixed bowlers would all have to meet each other in one week. Impossible.
5. f = 8 with w = 4: 24 of their 28 couples would need four full fours on four partner pairs, a design that doesn't exist (see the [13 December bounds](../../asymmetric-2026-12-13/README.md)).
6. f = 2, w = 1: the two fixed bowlers play each other in the only fixed week. But the fixed star is in that week with one of them as its centre. Contradiction.

Orders of five or more were already ruled out, so a four-star draw can only have symmetries of order a power of two. Whether one exists is open, but the season no longer needs it.

## Layouts searched

| Group | Layouts | Result |
|---|---:|---|
| Z9 | 2 | one impossible, one undecided (the annealer's best cost was 2, where 0 is a draw) |
| Z3 × Z3 | 6 | two impossible; the other four (`13_z3z3_2` to `_5`) are the same layout with the subgroups renamed, and it has draws |
| order 3 alone, Z6, S3, A4 | 2, 16, 43, 22 | listed by `actions.py`, not searched |

## Would this suit 26 in 9 weeks (1/0/8)?

The scoring structure is the same: with no stars, full fours plus a set of doubles that pairs everyone up once. The **order-nine route is closed**, though. The 13 December work rules out every odd-prime symmetry at 26, even when the weeks are left free. What carries over is the program. `exact.cpp` takes any group and would search layouts of order 2, 4 and 8 at 26, where a complete answer looks more realistic than at 38 because there are far fewer couples (325 against 703). `actions.py` needs an entry for 26 and 9 in `NB`, `MIX` and `T3`. I haven't run it; that row has its own folder, `../33-asym-26`.

## Left

- One same-lane week. Freeing three to five weeks at a time with CP-SAT (384 steps) didn't remove it.
- 11 lane pairs with no wraps, using the second draw.

## Seasons

The two- and three-meeting seasons built from this round (26 and 39 weeks) are in [`season/`](season/README.md). A longer lane search for this round gave 41 more exact lane sets, all with exactly one same-lane move.
