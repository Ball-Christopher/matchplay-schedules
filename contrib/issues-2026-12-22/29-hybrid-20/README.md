# 20 bowlers in 8 weeks with no wraps: not found; two better draws (22 December 2026)

A wrap is two doubles sharing a lane pair in one week. The mix is 1/3/4 (one doubles, three trios and four fours weeks each), the only one possible in eight weeks.

| Draw | Lane pairs | Wraps | Bowlers off lanes | Off positions | Same lane pair two weeks running |
|---|---:|---:|---:|---:|---:|
| current `v20_1-3-4_mixed` | 6 | 2 | 0 | 0 | 1 |
| [`v20_8w_1-3-4_6lanes_2wraps.json`](v20_8w_1-3-4_6lanes_2wraps.json) | 6 | 2 (the minimum) | 0 | 0 | **0** |
| [`v20_8w_1-3-4_7lanes_1wrap.json`](v20_8w_1-3-4_7lanes_1wrap.json) | 7 | **1** | 0 | 0 | **0** |

The first beats the current file with nothing worse. The second needs one more lane pair. The goal, no wraps with exact lanes on seven lane pairs, is **still open**, but it can't be done with the groups we have.

## Every draw we have is the same 50 groups

The "dozen groupings" tested before were one set of 50 groups with the weeks arranged differently, up to renaming the bowlers. So were 13,230 draws listed at the start of this work.

Those 50 groups can be sorted into eight weeks in 46 ways, 10 of them really different (`ten.txt`). Complete lane answers (`lanes7.cpp`):

| Lane pairs | Wraps | Result over the 10 arrangements |
|---:|---:|---|
| 7 | 0 | 6 arrangements have at most 7 groups a week. None is exact. The fewest bowlers off is **3** (3, 3, 3, 3, 4, 4) |
| 7 | 1 | exact for 1 arrangement (number 10, the draw above) |
| 6 | 2 | exact for 2 arrangements (3 and 10) |
| 8 | 0 | none exact (each bowler would visit every lane pair once) |

So a no-wrap draw needs **new groups**.

## Counting

- a2 + 2·a3 + 3·a4 = 19 over 8 weeks gives 0/5/3, 1/3/4 or 2/1/5. Trios weeks must be a multiple of 3, so 1/3/4 is the only mix: 10 doubles, 20 trios, 20 fours.
- 50 groups need more than 6 lane pairs without wraps, so seven is the fewest. No week can then have more than 7 groups, and there are two more 7-group weeks than 5-group weeks.
- On seven lane pairs each bowler visits six once and one twice. I found no counting obstruction.

## Are there other groups?

`grp.cpp` lists every season (at most 7 groups a week) kept by a given symmetry of bowlers and weeks. It is an exact cover on orbits: the first choices are made breadth first, keeping one partial season of each kind up to relabelling (nauty), and a bitset search finishes each. A case that took 14 million nodes the ordinary way takes 2.

| Symmetry | Cases | Status | Seasons found |
|---|---|---|---|
| Order 3 | 6 layouts | complete | 2, both from the known groups |
| Order 5, 7 | 8 layouts | complete | none |
| Order 11 and over | | impossible by counting | |
| Order 4 (Z4) | 17 actions | complete | none |
| Order 4 (Z2 x Z2) | 193 actions | complete | 1, from the known groups |
| Order 2, 0 fixed bowlers, 2 fixed weeks | 3,345,318 kinds, 2.9 x 10^8 nodes | complete | 1, from the known groups |
| Order 2, 4 fixed bowlers, 4 fixed weeks | 1,595,517 kinds | complete | none |
| Order 2, 6 other layouts with 2, 4 or 6 fixed bowlers | | complete, no kind survives | none |
| Order 2, 2 fixed bowlers, 2 fixed weeks | 2,002,363 kinds | **cut off, about 10% done** | none so far |
| Order 2, 2 fixed bowlers, 4 fixed weeks | 5,741,572 kinds | **cut off, 18% done** | none so far |
| Order 2, 0 fixed bowlers, 4 fixed weeks | 7,303,563 kinds | **cut off by its time limit, 54% done** (3,910,094 kinds, 2.3 x 10^9 nodes) | 2 so far, both from the known groups |
| Order 2, 0 fixed bowlers, 6 or 8 fixed weeks | | **not started** | |
| No symmetry | | **not searched** | |

**So any season with at most 7 groups a week and a symmetry group of more than two elements uses the known 50 groups, and has no exact lanes without a wrap.** New groups, if there are any, have one symmetry of order two or none.

A rough count (`expect.py`, weeks drawn at random) expects about 10^-9 seasons with no symmetry. It is only an order of magnitude and ignores structured seasons (the known groups are one), but blind search is a poor bet.

### Layouts left out by hand

- *Order two, f fixed bowlers, r fixed weeks.* A fixed bowler's double must be in a fixed week with another fixed bowler, so f is even. In any other week fixed bowlers are in different groups, none a double, so 3f <= 20. A bowler and its image meet in a fixed week, so r >= 2, and r is even. With r = 8 a fixed bowler meets each swapped couple in one group, which forces f = 0.
- *Order three.* f is even in the same way, and f = 8 or more needs 8 or more groups in a moving week. That leaves f = 2; f = 5 was run as well.
- *Order five with ten or more fixed bowlers.* With three fixed weeks it was run for ten. If every week is fixed, moved bowlers could only be in doubles or trios made of whole cycles in every week, which breaks the mix; fifteen leaves one cycle with no partners.
- *Order seven and over.* A group moved in a fixed week has at least 7 separate images, too many for 7 groups.

## Checks

- `hybrid/verify.py`: both draws valid, format-fair, 0 off lanes, 0 off positions. `check.py` (separate code, copied from `25-wraps-26-30`) agrees and counts wraps and same-lane moves.
- Lanes, 0 wraps on seven: `lanes7`, `filt.cpp` and CP-SAT (`closest.py`) all say impossible for the six arrangements. CP-SAT also found 3 bowlers off for some, but did not prove 3 the fewest; that rests on `lanes7`. The 1-wrap, 2-wrap and eight-lane answers rest on `lanes7` alone. Positive control: it finds exact lanes on six lane pairs with two wraps, as the library has.
- Order three: `z3cases.py`, a separate program built on hand-made cases, also finished (8 of 8 cases, 4.0 x 10^7 nodes) with the same 2 seasons.
- Z2 x Z2: the plain search of the action that has a season gave the same single season from 49,152 copies.
- Order two: `invol.py` predicts which known seasons each case must find. For 0 fixed bowlers and 2 fixed weeks that is arrangement 1 only, and that is what came out. The complete order-two, Z4 and order 5 and 7 results have no second program.
- Changing 3 or 4 weeks of any of the 9 arrangements then known, in every way (1,134 holes, all finished), gave no new groups (`walk.cpp`). Changing 5 weeks was too slow.

**Interrupted runs.** Another agent killed processes by name between about 18:53 and 19:41. One order-three run and some shell wrappers of mine were lost at about 19:12. Everything the conclusions use either printed its own final line with all cases covered, or was rerun with its exit code (`audit.txt`, `sweep4.log`, `runs.txt`). Runs that ended early are listed above as cut off or not used.

## The two-meeting season, rebuilt

| `v20_16w_2-6-8` | Lane pairs | Wraps | Bowlers off, season | Visits out within rounds | Same lane pair two weeks running | Repeated groups | Position spread | Lane pairs walked per move |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| library before | 6 | 8 | 0 | 0 | 14 | 0 | 0 | 2.17 |
| [`season/v20_16w_2-6-8.json`](season/v20_16w_2-6-8.json) | 6 | **4** | 0 | 0 | **0** | 0 | 0 | 2.17 |
| [`season/v20_16w_2-6-8_7lanes.json`](season/v20_16w_2-6-8_7lanes.json) | 7 | **2** | 0 | 0 | **0** | 0 | 0 | 2.41 |

- **Four is the minimum on six lane pairs:** 100 groups for 96 places. On seven, 2 is the minimum with the known groups if each round has even lanes, since none of their arrangements is exact without a wrap. New groups might do better.
- Each season is two copies of a round above. The second has new names and lane pairs, so that nobody is on the same lane pair twice in both rounds (that makes 16 weeks exact as well) and no group comes back.
- Week order is exact over both rounds and the join: fewest same-lane moves, then least walking. The best of 3,000 random joins is kept, so least walking overall is not proved.
- Checked with `f-multi-round/check_multi.py` and `season/check2.py` (written separately; it rejects a copy with two bowlers swapped).
- To repeat: `python3 season/build.py ROUND.json OUT.json 3000 2`.

The three-meeting season `v20_24w_3-9-12` is already at 6 wraps, the fewest on six lane pairs. Only its 4 same-lane moves could improve, or its wraps on seven lane pairs (to 3). The asymmetric 20-bowler seasons don't use this round.

## Tried without success

- Annealing the groups directly (`joint.cpp`), with or without order two or three: best cost 11 without symmetry and 18 with (0 is a season). Exact cover is far better here.

## Left

Finish order two: roughly 10^9 to 4 x 10^9 nodes a layout, at 0.2 to 0.7 million a second. Start with 0 fixed bowlers and 4 fixed weeks (about 2 x 10^9 nodes left), which must find arrangements 1, 6 and 8; it has found two of the three.

## To repeat

Needs nauty 2.8 (the pynauty source has it) in `nauty/`: compile `nauty.c nautil.c naugraph.c schreier.c naurng.c` with `-O3 -DMAXN=192 -c`, then

```
c++ -std=c++17 -O3 -march=native -DMAXN=192 -o grpb grp.cpp nauty/*.o
c++ -std=c++17 -O3 -march=native -o lanes7 lanes7.cpp
python3 G.py Z3 0,0,0,0,0,0,1,1 0,0,1,1 | ./grpb 300000 run 0 1 900 out.txt     # order three
echo "0 4" | bash z2.sh 1500000 run 0 1 20000 out.txt                          # order two: fixed bowlers, fixed weeks
python3 sweep4.py 600 out.txt                                                  # Z4 and Z2 x Z2
./lanes7 4 2 < ten.txt                                                         # lanes: most off, most wraps, [lane pairs]
python3 best.py 10 7 1 out.json "method" < ten.txt                             # best week order and positions
```

`best.py` tries every exact laying with an exact search over week orders. `gscan.py`, `orbgrp.py` and `fx.cpp` are copies from `b-hybrid-12-24`.
