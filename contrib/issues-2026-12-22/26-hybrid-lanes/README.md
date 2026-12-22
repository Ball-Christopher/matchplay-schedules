# Better lanes for one-meeting hybrid seasons (22 December 2026)

**Three of the seven seasons now have exact lanes, two are proved unable to improve, and two 36-bowler seasons are still open.** For 36 in 14 weeks, both mixes
also drop from 12 lane pairs to 11, the fewest possible.

| Season | Published | New | Status |
|---|---|---|---|
| 36 in 14, 0/7/7 | 6 off on 12 lane pairs | **0 off on 11** | Solved: [file](v36_14w_0-7-7_11lanes.json) |
| 36 in 14, 1/5/8 | 4 off on 12 | **0 off on 11** | Solved: [file](v36_14w_1-5-8_11lanes.json) |
| 24 in 10, 0/7/3 | 1 off on 8 | **0 off on 8** | Solved: [file](v24_10w_0-7-3.json) |
| 24 in 8, 0/1/7 | 6 off on 7 | 6 off on 7 | **Proved the fewest for any draw.** An evener option is [here](v24_8w_0-1-7_8off_evener.json) |
| 16 in 7, 3/0/4 | 2 off on 4 | no change | **Proved the fewest for any draw** |
| 36 in 13, 1/2/10 | 3 off on 11 | no change | Open. Order nine gives groups, but no exact lanes yet |
| 36 in 12, 0/1/11 | 5 off on 10 | no change | Open. Order nine gave no groups |

## Every scored measure

| File | Lane pairs | Bowlers off | Visits out of place | Most visits to one pair | Wraps | Same-lane moves | Position spread |
|---|---:|---:|---:|---:|---:|---:|---:|
| 36 in 14, 0/7/7 | 12 → **11** | 6 → **0** | 11 → **0** | 3 → 2 | 0 → 0 | 1 → **0** | 1 → 1 |
| 36 in 14, 1/5/8 | 12 → **11** | 4 → **0** | 10 → **0** | 3 → 2 | 6 → **7** (worse) | 2 → **0** | 1 → 1 |
| 24 in 10, 0/7/3 | 8 → 8 | 1 → **0** | 4 → **0** | 4 → 2 | 0 → 0 | 6 → **3** | 1 → 1 |
| 24 in 8, same count off ([file](v24_8w_0-1-7_6off.json)) | 7 → 7 | 6 → 6 | 30 → 30 | 8 → 8 | 0 → 0 | 19 → **14** | 1 → 1 |
| 24 in 8, evener option | 7 → 7 | 6 → 8 (worse) | 30 → **19** | 8 → **3** | 0 → 0 | 19 → **2** | 1 → 1 |

"Visits out of place" adds up how far each bowler's visits to each lane pair fall outside the allowed range. A same-lane move is a bowler staying on
the same lane pair for two weeks running.

- **1/5/8 has one more wrap.** Its doubles week has 18 matches, so 11 lane pairs need at least 7 wraps, and 12 need 6. Seven is the fewest possible on 11.
- **11 lane pairs is the fewest** for both 14-week mixes (147 groups for 0/7/7 and 282 half-lanes for 1/5/8, against 140 and 280 on ten).
- **The published 24 in 8 has one bowler on the same lane pair all eight weeks.** So did the three new 6-off layouts I looked at. The evener option has 8 off, but nobody goes to a pair more than
  3 times. It uses the other of the two possible seasons (see Proofs) and is annealed, not proved the best.

## How the new seasons were found

Annealing the lanes of fixed groups gets stuck a few bowlers short. A symmetry that moves bowlers, weeks and lane pairs together makes the problem much smaller,
because exact lanes for one bowler give exact lanes for everyone he is moved to.

**36 bowlers: a symmetry of order nine (`z9.cpp`).** Four cycles of nine bowlers, and nine lane pairs moving with the other two fixed.
The weeks fall into nine that move, three that move among themselves, and fixed weeks:

| Season | Nine weeks | Three weeks | Fixed weeks |
|---|---|---|---|
| 0/7/7 | 3 fours + 8 trios | 6 fours + 4 trios | two of 9 fours |
| 1/5/8 | 6 fours + 4 trios | 3 fours + 8 trios | one of 9 fours, one of 18 doubles |
| 1/2/10 | 9 fours | 3 fours + 8 trios | one of 18 doubles |
| 0/1/11 (ten lane pairs, one fixed) | 9 fours | 6 fours + 4 trios | none |

Only 70 kinds of couple have to be covered instead of 630 couples. The groups are annealed first, then the lanes. The counts work out exactly for all four seasons, but only the first two were solved.

**24 in 10: a symmetry of order three (`z3x10.cpp`).** Eight cycles of three bowlers, weeks 3 + 3 + 3 + 1, lane pairs 3 + 3 + 1 + 1. The second set of groups in the last run had exact lanes.

`polish.cpp` then cuts wraps and same-lane moves with the lanes kept exact, and `finish.py` picks the best order of weeks and evens the positions.

## Proofs

**16 in 7 (3/0/4) on four lane pairs: two off is the minimum for every draw.**
1. The 16 fours put every bowler in four fours with no couple twice, which is a 16_4 configuration. `conf.py` lists all 19 of them. It also gives 1, 1 and 4 for 13, 14 and 15 bowlers, the published counts.
2. Only one splits into seven weeks at all, the published one (`res16.py`, plain backtracking). CP-SAT (`j16.py`) also ruled out the other 18.
3. That one has 372 splits into weeks. `col16.cpp` checks every lane layout of each: none has 0 or 1 off.

**24 in 8 (0/1/7) on seven lane pairs: six off is the minimum for every draw.**
1. On seven lane pairs the trios must sit in two weeks of 4 trios + 3 fours, so the other six weeks are all fours.
2. All six-week packings of fours for 24 are already listed in [packing24-check](../../packing24-check-2026-12-13/README.md) (25,607 rows, 3,331 classes). `leave24.py` tries to finish each one. Only two seasons exist, up to renaming, and the published one is among them.
3. `col.h` shows that neither can have 5 or fewer off. It lists everything one lane pair could hold over the season, then fits seven of those together.
4. Partial second check: the 16 Steiner systems S(2,4,25) with a symmetry, minus a bowler (109 cases), give 35 splits, all from one system. `all24.cpp` rules out 5 or fewer off for all 35. The two systems with no symmetry were not rebuilt, so this check is not complete by itself.

**24 in 10, published weeks: one off was the minimum** (`col`, 440,284 nodes). So were 60 other splits of the same groups and 142 seasons made by regrouping three to five weeks (`walk10.cpp`).
New groups were needed.

## Still open: 36 in 13 and 36 in 12

No minimum is proved for either.

- **Published groups, new weeks and lanes.** 40 splits into weeks for 36 in 13 and 30 for 36 in 12 were annealed for lanes, four runs of 40 million moves each. The best were then given a run of
  1.5 billion moves: two for 36 in 13, all ending at 3 off, and three for 36 in 12, all ending at 5 off. That matches the published files and never beats them.
- **Order nine, 36 in 13 on 11 lane pairs.** Three sets of groups turned up (one of them twice). The best lanes for them left one visit out for a whole cycle of nine bowlers in two sets and two in the third, so they are
  worse than the published file. Each set takes several minutes of one core. An exact set would have 9 wraps before polishing, against 7 published.
- **Order nine, 36 in 12 on ten lane pairs.** No groups in about 13,500 short runs, and the nearest misses were further off than for the other mixes. Groups with this symmetry may not exist.
- `z9.cpp` runs both groups of order nine: Z9, and Z3 × Z3 with `GRP=1`.

## Checks

- Every new file passes `hybrid/verify.py` and `measure.py`, which was written separately and makes the table above.
- `col.h` agrees with plain brute force on 92 small random seasons (`check_lanes.py`). It finds the published 6-off layout of 24 in 8, and exact lanes for the new 24 in 10.
- The annealers recount from scratch after every run and stop on a difference. There was none.
- Not checked: the website build and `tools/polish/metrics.py`. The list of six-week packings was taken from the earlier study, not rebuilt. `leave24.py` has no second implementation.

## Speed

| Program | Work |
|---|---|
| `lan.cpp` | 23 to 30 million moves a second. The first version scored moves by making and undoing them. |
| `z9.cpp`, `z3x10.cpp` | 21 to 25 million moves a second |
| `col.h` | 5 or fewer off for 24 in 8 ruled out in 15 to 18 seconds a season; exact lanes for 24 in 10 decided in about 2 seconds |

## Tried without success

- Symmetries of order three for the library's own 36-bowler groups. No split into weeks fits them for 0/1/11 on ten lane pairs or 1/2/10 on eleven, in the arrangement of weeks and lanes that the counts allow (`symres.py`, infeasible). 1/5/8 was undecided.
- A symmetry of order seven for 0/7/7 (`z7.cpp`), stopped without a result when order nine looked better.
- Random Steiner systems on 37 with a symmetry of order three: the four tried had no week of nine fours at all.

## Files

`run.txt` has the commands and seeds. Seasons as text with their lanes are in `z/`.
