# Fewer wrapped lanes at 26 and 30: solved for the stated targets (22 December 2026)

A wrap is two doubles sharing a lane pair. All three draws pass `hybrid/verify.py` and `check.py`.

| Bowlers, weeks, mix 2/3/4 | Lane pairs | Draw | Wraps | Bowlers off lanes | Off positions | Same lane pair two weeks running |
|---|---:|---|---:|---:|---:|---:|
| 26, 10, 1/3/6 | 8 | current `v26_1-3-6_mixed_8lanes` | 1 | 0 | 0 | 1 |
| | 8 | **[`v26_10w_1-3-6_8lanes_0wraps.json`](v26_10w_1-3-6_8lanes_0wraps.json)** | **0** | 0 | 0 | **0** |
| 30, 11, 1/2/8 | 9 | current `v30_1-2-8_mixed_9lanes` | 3 | 2 | 0 | 4 |
| | 9 | **[`v30_11w_1-2-8_9lanes_3wraps.json`](v30_11w_1-2-8_9lanes_3wraps.json)** | 3 | **0** | 0 | **0** |
| | 9 | trade-off: [`v30_11w_1-2-8_9lanes_2wraps_1off.json`](v30_11w_1-2-8_9lanes_2wraps_1off.json) | **2** | 1 | 0 | 1 |

Nothing got worse in the two main draws. At 26 the result is the best possible: eight lane pairs is the fewest for this mix, with no wraps and exact lanes. At 30 on nine lane pairs, 3 wraps is not proved to be the minimum.

## What counting forces

- **26:** 13 doubles, 26 trios and 39 foursomes are 78 groups for 80 lane-pair slots, so nothing forces a wrap. With no week over 8 groups, two weeks have 7 groups and eight have 8. The old wrap came from its particular groups.
- **30:** 95 groups for 99 slots on nine lane pairs, so counting forces no wrap here either. With no wraps, four weeks would have 8 groups and seven would have 9.
- **30, using the groups of `v32_1-0-10` minus a matched pair** (where every 30-bowler draw here comes from): complete SAT listing (`enum30.py`) of the ways to sort the 95 groups into weeks, over all 16 pairs:

| Wraps allowed | Sortings |
|---:|---:|
| 0 | 0 |
| at most 1 | 34 |
| at most 2 | 214 |

So one wrap is the minimum for these groups, and fewer needs new groups. The listing allows a week of 11 groups with two wraps. As a check, 172 random sortings from a separate program (`gen30.py`), at least 86 of them different, all appear in the list. The listing had no second solver.

## Method

**26.** `gdes.py` (copied from the 13 December work) builds groups with a symmetry on the bowlers, then SAT sorts them into weeks of at most 8. The earlier search used cyclic symmetries of order 13 and 6. The new case was the non-cyclic group S3 with four orbits of six bowlers and one of two (`S3:6x4+2`): the 21st set of groups worked, after 9 seconds. Exact lanes took milliseconds. The sorting into weeks is not symmetric.

To repeat: `MAXG=8 python gdes.py 26 1 3 6 S3:6x4+2 60 1 out.json 15`, then `fmt.py`, `lanefast`, `tojson.py`, `finish.py`.

**30.** Lanes were the hard part. `lanefast.cpp` replaces `lanean.c`:

- Score changes come from tables. It ran at about 46 million moves a second in total when the machine was quiet, about 18 million on a busy core.
- Most moves (250 in 256) aim at a bowler and lane pair that is off. On 12 sortings with 3 restarts of 20 million moves, the mean of the best violations fell from 3.8 to 3.0. Longer runs helped little; more restarts and better sortings helped more.
- Controls: it finds the known exact lanes for 26 on 8 and 9 lane pairs and 30 on 8 in about a second or less.

`climb.py` then searches the week sortings. It re-sorts 3 to 7 weeks by SAT, or swaps clumps between two weeks, and scores each by the mean of six short lane runs. With 3 wraps allowed it reached exact lanes after 455 seconds on one core.

With 2 wraps or fewer, all 214 sortings had 16 restarts of 10 million moves, and the best seven had up to 25 of 60 million. The best were one bowler off with 2 wraps, and 3 violations with 1 wrap. This is a search, not a proof. The one-bowler-off sorting then had 400 more restarts of 60 million moves and stayed at one off.

`finish.py` balances positions and picks the week order with the fewest same-lane moves (exact over all orders).

## Checks

- `hybrid/verify.py`: all three valid and format-fair, 0 off positions, lanes as in the table.
- `check.py` was written separately and counts everything from the raw weeks. It also gives the current files' known wraps and bowlers off.

## Tried without success

- **26, symmetry of order three acting on weeks too** (`symanneal.c` case 26; week shapes by hand counting: 2 fixed bowlers, 4 fixed weeks, one of them 1/0/6 and one 0/2/5). About 190 runs of 10 million moves never got below cost 10 (0 is a draw). A sweep with larger groups (`auto.py`, at most 8 groups a week) finished with no draw for A4, D6, Z12 and Dic3. Z6 had 9 cases time out, and S3 was stopped with most cases undecided. These sweeps assume the hand count.
- **30 with one wrap, symmetry of order five acting on weeks** (one week of 5 doubles and 5 fours, two base weeks). `symanneal.c` case 305 stopped at cost 6. Order 20 (F20): none. Order ten (Z10): none; five cases by SAT and one by hand (that week already uses all 15 couples the involution swaps, but the base week with five fours needs more). Order ten (D5) with three regular orbits: none, six cases by SAT (`d5sat.py`, taking the ten-group week as unique up to relabelling, by hand). One D5 case with other orbits timed out, so D5 is not closed.
- **30, new groups** with symmetry on the bowlers, at most two weeks of ten (`gdes.py`, `g30.sh`): about 700 sets of groups under Z3, Z4, Z5, Z6, Z8, Z10, Z15, S3 and A4, some possibly repeated. SAT proved that none can be sorted.
- Sorting the old 30-bowler groups with their order-two symmetry kept, and nine lane pairs: every case tried was impossible. Repairing lanes first and then re-sorting weeks (`repair.py`), or freeing four weeks at a time in CP-SAT (`lns.py`): no gain.

## Left

30 on nine lane pairs with 2 wraps and exact lanes, or fewer wraps still. The best start is `climb.py`-style scoring on **new** 30-bowler groups, since the current ones have only 214 sortings to offer.

## Files

Build with `c++ -std=c++17 -O3 -march=native -o lanefast lanefast.cpp` and `cc -O3 -march=native -o sa symanneal.c -lm`. Python needs `python-sat[pb]` (plus `ortools` for `lns.py`, `pynauty` for `symweeks.py` and `aut.py`). `k2.in` holds the 214 sortings; `h3.in` and `h3.txt` are the starts for `climb.py` (`python climb.py h3.in h3.txt 3 2400 1 1e7 6 des/c3`). `raw_v26_S3.json` has the 26-bowler groups and weeks before lanes. `ptwin.py` has its own weighted-sum encoding because PySAT's current one fails (`pbtest.py` checks it). Several scripts write to a `des/` folder.
