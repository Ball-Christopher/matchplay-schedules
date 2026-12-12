# Lane balance from mixed weeks (Claude, 13 December 2026)

Same season lengths as the library, with group sizes spread differently over the weeks. Regular hybrids pass `hybrid/verify.py`; files ending `_asym` pass `contrib/asymmetric-2026-12-02/check_asym.py`. Positions are balanced in every file.

## Results

| File | Bowlers | Weeks | Mix | Lane pairs | Off | Wrapped | Library |
|---|---:|---:|---|---:|---:|---:|---|
| `v21_9w_2-3-4` | 21 | 9 | 2/3/4 | 7 | **0** | 0 | 7 lane pairs, 4 off |
| `v18_12w_7-5-0` | 18 | 12 | 7/5/0 | 6 | **0** | 21 | 6 lane pairs, 1 off, 22 wrapped |
| `v36_14w_2-3-9` | 36 | 14 | 2/3/9 | **11** | **0** | 15 | 12 lane pairs, 3 off, 12 wrapped |
| `v36_12w_0-1-11` | 36 | 12 | 0/1/11 | **10** | 5 | 0 | 12 lane pairs, 19 off |
| `v36_13w_1-2-10` | 36 | 13 | 1/2/10 | **11** | 3 | 7 | 12 lane pairs, 11 off, 7 wrapped |
| `v36_14w_1-5-8` | 36 | 14 | 1/5/8 | 12 | 4 | 6 | 12 lane pairs, 5 off, 7 wrapped (same weeks, new lanes) |
| `v36_14w_0-7-7` | 36 | 14 | 0/7/7 | 12 | 6 | 0 | 12 lane pairs, 7 off (same weeks, new lanes) |
| `v24_8w_0-1-7` | 24 | 8 | 0/1/7 | **7** | 6 | 0 | 8 lane pairs, 12 off |
| `v16_7w_3-0-4` | 16 | 7 | 3/0/4 | 4 | 2 | 12 | 4 lane pairs, 3 off, 12 wrapped |
| `v24_8w_0-1-7_asym` | 24 | 8 | 0/1/7 asymmetric | 6 | 3 | 0 | 6 lane pairs, 4 off |
| `v23_8w_0-2-6_asym` | 23 | 8 | 0/2/6 asymmetric | 6 | 2 | 0 | 6 lane pairs, 3 off |

## Proofs and bounds

A lane pair holds one trio, one foursome or two 2-way matches.

- **24 in 8, 0/1/7: seven lane pairs is the minimum.** 24 = 4f + 3t makes t a multiple of 4 each week, and there are 8 trios, so some week has at least 4 trios and 7 groups.
- **36 in 12, 0/1/11: ten is the minimum**, by the same argument (4 trios + 6 foursomes).
- **36 in 13, 1/2/10: at least ten.** On nine lane pairs no week could hold a trio.
- **36 in 14: 0/7/7 needs at least 11** (147 groups in 14 weeks). **1/5/8 needs at least 11** (282 half-lanes, and ten lane pairs give 280). **2/3/9 needs at least 10** (270 half-lanes).
- **18 in 12, 7/5/0 on six lane pairs: 21 wrapped is the minimum** (93 groups, 72 lane-pair slots).
- **15 in 5: 3 off is optimal for every possible draw.** Each week must be 3 foursomes + 1 trio. Adding a 16th bowler to each trio gives the affine plane of order 4, which is unique with unique weeks. CP-SAT gives 3 off as the optimum for those groups.
- **16 in 7: 2 off is optimal for this set of groups over every way of arranging them into weeks** (`joint.py`, OPTIMAL). The groups are the 16 foursomes of a TD(4,4) and the couples inside its four groups. Not proven for other sets of groups: 64 others were tried and none could be arranged into seven weeks on four lane pairs.
- **24 in 8 asymmetric: 3 off is optimal for both known coverings** (Gordon-Stinson and Lamken-Mills-Rees) over every arrangement into weeks. The earlier bound of 4 kept the published weeks.
- **23 in 8 asymmetric: 2 off is optimal for any draw made by removing one bowler from those coverings.** Putting the bowler back adds at most one bowler off.
- **20 in 7 asymmetric, 0/2/5: 4 off is optimal for the published groups** over every arrangement into weeks, not only the published one.
- **The library groups for 36 can't be rearranged onto fewer lane pairs** in these cases (CP-SAT infeasible): 0/7/7 on 11, 1/5/8 on 11, 1/2/10 on 10, 2/3/9 on 10. Other groups might.

The counts for 24 in 8 (regular) and for 36 bowlers are the best found, not proven optimal.

## Not found

- **24 in 10, 0/7/3 with exact lanes.** About 100 rearrangements of the library groups all gave 1 or 2 off. Three Z_3 templates with lanes timed out at 400 s.
- **36 in 14, 0/7/7 and 1/5/8 on 11 lane pairs.** No groups found. Z_12 and Z_6 templates were either ruled out or timed out (`runs/jobs*.log`). The two saved 12-lane draws keep the library's uniform weeks.
- **24 in 8, 0/1/7 with exact lanes.** 71 further 4-GDDs of type 3^8 with a Z_3 symmetry gave nothing at 5 off or better with a matching symmetry on weeks and lane pairs.
- **36 in 12, 0/1/11 with exact lanes.** No symmetric solution from 11 Z_9 designs.
- **24 and 20 asymmetric with new coverings.** Z_3, Z_5 and Z_6 templates timed out at 160 s.

## Scripts

Needs OR-tools, python-sat and pynauty.

| Script | Use |
|---|---|
| `orb.py` | Orbit SAT for groups, optionally with exact lanes (found 18, 21 and the 24-bowler groups) |
| `reres.py` | Rearranges existing groups into weeks that fit G lane pairs, usually in seconds |
| `joint.py` | Weeks and lanes together for a fixed set of groups, with a bound |
| `loop.py`, `lsa.c`, `lsa.py` | Many random rearrangements, each annealed for lanes |
| `lanes.py` | CP-SAT lanes for fixed weeks, with a bound |
| `symj.py`, `gddloop.py` | Weeks and lanes sharing a symmetry of the groups |
| `asym.py`, `fin.py` | Scoring for asymmetric draws; positions and saving |
| `cyc.py`, `cycl.py`, `batch.py`, `obatch.py`, `lns.py`, `lab.py`, `conf16.py`, `leave.py` | Trials that gave no saved draw |

The main finding: the block designs already in the library often rearrange into mixed weeks, so no new design was needed for the 36-bowler draws.
