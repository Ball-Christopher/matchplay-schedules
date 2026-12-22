# Exact lanes for two-meeting seasons: 22, 29 and 14 bowlers (22 December 2026)

**Result: all three can be exact, with the published groups and the same number of lane pairs.** Each round keeps its published groups.
Only the bowlers' names in round 2, the lane pairs and the order of weeks inside a round change.

| Measure | 22 regular, 18 weeks, 6 lane pairs | 29 regular, 28 weeks, 10 lane pairs | 14 regular, 11 weeks, 4 lane pairs |
|---|---|---|---|
| Bowlers off over the season | 8 → **0** | 2 → **0** | 1 → **0** |
| Visits out of place over the season | 16 → **0** | 2 → **0** | 1 → **0** |
| Bowlers off within each round | 5 + 5 → **0 + 0** | 15 + 15 → **0 + 0** | 6 + 7 → 8 + 8 (worse) |
| Visits out of place within the rounds | 16 → **0** | 36 → **0** | 21 → 22 (worse; 22 is the proved minimum for exact seasons) |
| Same lane pair two weeks running | 16 → **2** | 17 → **0** | 23 → **17** |
| Most such weeks for one bowler | 3 → 1 | 2 → 0 | 3 → 3 |
| Repeated groups | 0 → 0 | 0 → 0 | one 2-way match → the same (proved unavoidable) |
| Wraps (two matches on a lane pair) | 24 → 24 | 18 → 18 | 5 → 5 |
| Position spread | 0 → 0 | 0 → 0 | 1 → 1 |

Files: [v22_18w_6-0-12.json](v22_18w_6-0-12.json), [v29_28w_8-12-8.json](v29_28w_8-12-8.json), [v14_11w_2-3-6.json](v14_11w_2-3-6.json), named after
the files in `hybrid/seasons/` they would replace. For 14 there is an alternative, [v14_11w_2-3-6_fewer-stays.json](v14_11w_2-3-6_fewer-stays.json):
23 visits out within the rounds (8 + 7 bowlers) instead of 22, 16 same-lane moves instead of 17, and at most 2 for any one bowler instead of 3.

## Method

**22 (`match22.cpp`).** A nine-week round with even lanes gives each bowler three lane pairs visited twice and three visited once. The season
needs exactly three visits everywhere, so each bowler's double-visit set in round 2 must be the other three lane pairs. Round 2's bowlers and
lane pairs can be renamed freely, so only the list of 22 sets matters. The program collects even layouts of the published round and hashes them by that list, up to the 720
lane renamings, to find complementary pairs. 100,000 layouts gave 22,605 matches, 3,720 of them different layouts. The earlier
annealing had to meet all 132 season counts at once; here each round is easy by itself.

**29 (`match29.cpp`).** A 14-week round with even lanes gives each bowler four double-visit lane pairs. The season is exact when each bowler's
two sets are disjoint. For one lane renaming that is a perfect matching in a 29 × 29 graph, and the program climbs on its size.
3,000 of 9,797 climbs reached 29.

**22 and 29, last step (`fast.cpp`).** Many short annealing runs from those exact seasons choose week order, lanes and names, with season exactness first, then
lanes within rounds and repeated groups, then same-lane moves. The 22 file has 2 same-lane moves, reached 4 times in 6,700 runs and never beaten. That is not a proof.

**14 (`exact14.cpp`, `class14.cpp`): complete searches.**
- *The groups are the only ones.* A regular 14 in 11 weeks must be rounds of 5 + 6 weeks with mix 2/3/6. In round 1 either two bowlers (class B) or all fourteen
  have nights 1/0/4, and the rest have 0/2/3. The search covers every set of week shapes that fits four lane pairs: all fourteen is impossible, and
  every round found for either half (2 and 5, over 1 and 19 sets of week shapes) is a renaming of the published one.
- *The repeated match is forced.* In both rounds the two B bowlers share a 2-way match, so one repeat is the minimum.
- *Exact seasons.* All lane layouts of both rounds, reduced to types, were joined under every allowed renaming. With an exact season,
  21 or fewer visits out within the rounds is impossible and 22 is possible.
- *Same-lane moves.* Over every such layout, renaming and week order, with no repeated three or four, the fewest are:

| Visits out within the rounds | 22 | 23 | 24 | 25 |
|---|---|---|---|---|
| Fewest same-lane moves | 17 | 16 | 16 | 15 |

  Totals above 25 were not searched.

## Bowlers' names fixed as published, only lanes free

- 14: one off is the minimum (CP-SAT, `cp_lanes.py`). The published note "best for these groups" is true only in this sense.
- 29: annealing (`lanesonly.cpp`) improves 2 off to 1 off. Exact is undecided after 10 minutes of CP-SAT.
- 22: annealing (20 runs of 20 million moves) got no better than 8 off. Exact is undecided after 15 minutes of CP-SAT.

These no longer matter for the library, since renaming round 2 is allowed.

## Speed

| Program | Work |
|---|---|
| `class14` | 19 sets of week shapes, 1 to 3 million nodes each, 2.3 seconds in all. CP-SAT had left single sets undecided after 240 seconds. |
| `exact14` | 1.1 million nodes and up to 1.9 million layouts for round 2, then 110 million joins in 1.5 seconds; 11 seconds in all |
| `fast` | 3.5 million moves a second at 22 and 2.2 million at 29. The first version, which recounted everything, managed very roughly a tenth of that. |

## Checks

- `measure.py` was written separately from the searches and from `check_multi.py`. It checks every bowler once a week, every couple once per round, one mix,
  group sizes and wraps, and computes the table for old and new files.
- The library's `check_multi.py` says ALL VALID with 0 bowlers off for all four files.
- `same_groups.py` finds an explicit renaming from each round to the published one; it says False for a 14-bowler round against a 22-bowler one.
- `slow14.py`, a plain Python enumeration, reproduces `exact14`'s table of round 1 types exactly. The random annealing also reached 22 for 14 and never less, and
  found the same least counts for round 2 alone (3).
- `class14` finds the published rounds, which is its positive control.
- `fast` compares its running score with a full recount after every run and stops on a difference; there was none.
- Checker controls: swapping two lane pairs in one week showed 6 bowlers off, and swapping two bowlers between groups showed an invalid file.
- Not checked: the website build and `tools/polish/metrics.py`, which read the built site file. The complete search for round 2 of 14 has no second implementation.

## Tried without success

- Annealing the lanes of the published seasons as they stand, and annealing both 14-bowler rounds together.
- Making new groups for 14: all 33 rounds found by annealing turned out to be the published one renamed, which led to the complete search.

## Next

Use the same idea on the three-meeting seasons that are still off (issue "Exact lanes, three meetings"): collect even layouts of each round, then
match three lists instead of two. `fast.cpp` would need a third round.

`run.sh` rebuilds everything into `out/`; a rerun gave the same four draws.
