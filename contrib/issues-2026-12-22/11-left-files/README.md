# Files left as they were on 13 December (22 December 2026)

**Settled for 12, 16 and 24 bowlers. All three 36s are better, but no minimum number of bowlers off is proved for them.** Every file except `4w12-oil`, which is already the best possible,
has a new draw that is no worse on any scored measure. The biggest change is `hy36-1-2-10-mixed`, where same-lane moves drop from 17 to 0.

| File | Present | New | Status |
|---|---|---|---|
| `4w16` | 12 off, 16 same-lane moves | same counts, longest stay 3 weeks → 2: [file](v16_12off.json) | **Settled.** Best while nobody goes to a pair more than 3 times. 4 or 9 off is possible without that rule |
| `4w12-oil` | 1 off, 27 same-lane moves | no change | **Settled** earlier today by [10-same-lane-12](../10-same-lane-12/README.md) |
| `hy24-0-1-7` | 12 off, 7 same-lane moves | [12 off, 2 moves](v24_0-1-7_12off.json), or [11 off, 3 moves](v24_0-1-7_11off.json) | **Settled** for every possible set of groups |
| `hy36-0-1-11` | 19 off, 13 same-lane moves | [15 off, 0 moves](v36_0-1-11_15off.json), or [18 off, 0 moves](v36_0-1-11_18off.json) | Improved, not proved best |
| `hy36-0-1-11-mixed` | 5 off, 3 same-lane moves | [5 off, 0 moves](v36_0-1-11_mixed_5off.json), or [3 off, 1 move](v36_0-1-11_mixed_3off.json) | Improved, not proved best |
| `hy36-1-2-10-mixed` | 3 off by 8 visits, 17 same-lane moves | [3 off by 6 visits, 0 moves](v36_1-2-10_mixed_newgroups.json), or [0 moves on the present groups](v36_1-2-10_mixed_samegroups.json) | Improved, not proved best |

`as24-0-1-7` was left to [38-asym-lanes](../38-asym-lanes/README.md). `as24-1-2-6`, `as24-2-0-7`, `hy36-3-1-10` and `hy24-0-1-7-mixed` weren't touched.

## Every scored measure

"Visits out" adds up how far each bowler's visits to each lane pair fall outside the allowed range. Position spread over the season is 1 in every file.

| File | Off | Visits out | Worst bowler | Most visits to one pair | Wraps | Same-lane moves | Longest stay (weeks) | Walk per move |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `4w16` now | 12 | 24 | 3 | 3 | 0 | 16 | 3 | 1.25 |
| [v16_12off](v16_12off.json) | 12 | 24 | 3 | 3 | 0 | 16 | **2** | 1.25 |
| [v16_9off](v16_9off.json) | **9** | **21** | 4 (worse) | 4 (worse) | 0 | 16 | 3 | 1.25 |
| [v16_4off](v16_4off.json) | **4** | **18** | 6 (worse) | 5 (worse) | 0 | 16 | 5 (worse) | 1.25 |
| `hy24-0-1-7` now | 12 | 66 | 6 | 3 | 0 | 7 | 2 | 2.99 |
| [v24_0-1-7_12off](v24_0-1-7_12off.json) | 12 | **60** | 6 | 3 | 0 | **2** | 2 | **2.74** |
| [v24_0-1-7_11off](v24_0-1-7_11off.json) | **11** | 74 (worse) | 8 (worse) | 3 | 0 | **3** | 2 | **2.55** |
| `hy36-0-1-11` now | 19 | 96 | 8 | 4 | 0 | 13 | 3 | 4.19 |
| [v36_0-1-11_15off](v36_0-1-11_15off.json) | **15** | 98 (worse) | 8 | 4 | 0 | **0** | **1** | **3.93** |
| [v36_0-1-11_18off](v36_0-1-11_18off.json) | **18** | **92** | 8 | 4 | 0 | **0** | **1** | **3.90** |
| `hy36-0-1-11-mixed` now | 5 | 7 | 3 | 4 | 0 | 3 | 2 | 3.59 |
| [v36_0-1-11_mixed_5off](v36_0-1-11_mixed_5off.json) | 5 | 7 | 3 | 4 | 0 | **0** | **1** | **3.35** |
| [v36_0-1-11_mixed_3off](v36_0-1-11_mixed_3off.json) | **3** | 12 (worse) | 4 (worse) | 4 | 0 | **1** | 2 | **3.37** |
| `hy36-1-2-10-mixed` now | 3 | 8 | 3 | 3 | 7 | 17 | 2 | 4.00 |
| [v36_1-2-10_mixed_newgroups](v36_1-2-10_mixed_newgroups.json) | 3 | **6** | **2** | **2** | 7 | **0** | **1** | **3.63** |
| [v36_1-2-10_mixed_samegroups](v36_1-2-10_mixed_samegroups.json) | 3 | 8 | 3 | 3 | 7 | **0** | **1** | **3.72** |

The largest gap in a bowler's lane visits at any point in the season is the same or smaller in every file except `v16_9off` (4, was 3) and `v16_4off` (5).

**What to use.** `v16_12off`, `v24_0-1-7_12off`, `v36_0-1-11_mixed_5off` and `v36_1-2-10_mixed_newgroups` are no worse than the present files on anything in the table. For the uniform 36, `v36_0-1-11_18off`
is also no worse on anything, but `v36_0-1-11_15off` has three fewer off for 6 more visits out. The rest are choices: `v24_0-1-7_11off`, `v36_0-1-11_mixed_3off`, `v16_4off` and `v16_9off` leave
fewer bowlers off, but each of those is further off. In `v16_4off` at least one bowler stays on one lane pair all five weeks.

## Proofs

**16 in fours: every layout was listed.**
1. The groups are the affine plane of order 4, and its weeks are forced. That is known, and `mols.py` checks it: any two weeks make a 4 × 4 board, and only two sets of three weeks complete it. Both give the same table of results.
2. A group from one week shares exactly one bowler with any group from another, so 4 of 16 stay put every week. **16 same-lane moves is forced** for any lanes and any order.
3. `all16.cpp` tries all 331,776 layouts. The fewest off is 12 if nobody goes to a pair more than 3 times, 9 if four visits are allowed and 4 if five are. `METHODS.md` calls 12 the best possible, which is true only with the limit of 3.
4. `ord16.cpp` tries every order of weeks and every naming of lane pairs. The longest stay can't be under 2 weeks, and walking can't be under 1.25.

**12 in fours, oil.** Exact lanes are impossible (Chee, Kiah and Wang 2013), so one off is the fewest. Same-lane moves plus couples meeting in consecutive weeks is at least 60, and the library file has 27 + 33. I recounted both.

**24 in 8 with uniform weeks.** [packing24](../../../hybrid/tools/uniform/check017/packing24/README.md) shows there are only three possible sets of groups, and that 11 off is the fewest. `all24u.cpp` lists every layout with at least 12 bowlers exact, for all three:

| Set of groups | 13 exact | Best with 12 exact (visits out / same-lane moves / most visits) |
|---|---|---|
| 1 (72 symmetries) | one way, 3 layouts: 74 / 3 / 3 | 64 / 2 / 4, 66 / 4 / 3 or 70 / 1 / 3 |
| 2 (504) | none | 62 / 3 / 3 |
| 3 (168) | none | **60 / 2 / 3** |

So 11 off comes with 74 visits out, and with 12 off no draw has fewer than 60. Mixed weeks on eight lane pairs don't help: the two possible seasons came to 12 off by annealing (not a proof).

## How the 36s were done

**Fixed groups, fewer same-lane moves.** `polish2.cpp` anneals lanes and week order together, with the present bowlers off and visits out as limits. Both mixed files reached 0 from the published lanes. Zero can't be beaten.

**Uniform weeks on 12 lane pairs.** Annealing lanes for fixed groups got to 19 off on each of the four sets of groups I tried. A symmetry of order three on bowlers, weeks and lane pairs does better, because the problem becomes small enough to search completely.
- `lab.cpp` finds groups: a resolvable (12,4,3) design with labels, as in the present file. It gave 8 different sets, and `z9u.cpp` gave a ninth with a symmetry of order nine.
- `sex3.cpp` takes each set of bowlers that could all be exact, lists what each lane pair could hold, and fits those together. It takes about a second.
- **15 off is the fewest with such a symmetry, for all nine sets of groups.** Fewer may be possible with other groups or no symmetry.
- A symmetry of order 11 would leave just one bowler off. There is only one such set of groups up to renaming, and it has no such lanes (`z11.cpp`, complete).
- An order-nine symmetry with 9 off has no lanes for the one set of groups found (`lan9.cpp`).

**Mixed weeks on ten lane pairs.** `z33.cpp` found groups with a symmetry Z3 × Z3, which the order-nine search in [26-hybrid-lanes](../26-hybrid-lanes/README.md) had missed. All 42 hits are the same set, so it may be the only one.
- With a symmetry of order three keeping four or seven lane pairs, exact lanes are impossible for these groups (`fix4.cpp`, complete). Keeping four, 3 off is reached.
- Keeping one lane pair is **undecided**: annealing got no lower than 6 off, and the complete search was stopped.

**36 in 13 on 11 lane pairs.** `z9g.cpp` is the order-nine search from 26-hybrid-lanes, changed to save every set of groups. It found one set twice, about 400 seconds of one core each time.
- The full symmetry leaves nine bowlers off. Keeping only its order-three part, and annealing the lanes of cycles of three bowlers, gives 3 off, each by two visits (`slan.cpp`).
- Annealing without symmetry from there gives 3 off by 6 visits or 4 off by 5, never fewer. That was more than 150 starts.
- `polish2.cpp` then cut the wraps from 9 to 7, the fewest possible on 11 lane pairs.
- The nine weeks of fours can't be split another way with that symmetry (`split13.py`).

## Checks

- Every file passes `verify.py` or `hybrid/verify.py`, and `score.py`, which was written separately and made the table above.
- `all24u.cpp` finds the known 11-off draw. Annealing reaches 12 off with 64, 62 and 60 visits out on the three sets, the same as the complete lists.
- `aut24.py` finds the published numbers of symmetries (72, 504, 168) by a separate search.
- `sex3.cpp` agrees with an earlier, simpler version (`sex.cpp`) and finds the 15 off that annealing had found first. `fix4.cpp` finds a layout when one cycle of bowlers is excused, matching the 3 off from annealing.
- Not checked: the website build and `tools/polish/metrics.py`. `z11.cpp`, `lan9.cpp` and `split.cpp` have no second implementation, and the first two never found a solution, so they lack a positive control.

## Tried without success

- Keeping S fixed on the fours weeks of 36 in 13 (`z33.cpp B`): 24 near misses in 11,600 runs, no groups. Two more arrangements for 36 in 12 (`N`, `O`) came no closer.
- Lanes with the full Z3 × Z3 for a differently arranged 36 in 12 (`z9m.cpp`): no groups.
- Annealing without symmetry from the symmetric layouts: never fewer off.
- `split.cpp`: other splits of the same groups into weeks. Each symmetry gives only the one already known.

## Speed

`slan.cpp` 8 to 19 million moves a second, `lanp.cpp` 38, `z33.cpp` 29, `z9u.cpp` 35. `sex3.cpp` settles 330 to 990 sets of bowlers in under two seconds. `fix4.cpp` takes about a second a case, `all24u.cpp` 5 to 7.

## Files

Build with `clang++ -O3 -march=native -std=c++17`. Scratch goes in `tmp/` (make it first). `run.txt` has the commands. `keep/` holds the sets of groups as season text.
