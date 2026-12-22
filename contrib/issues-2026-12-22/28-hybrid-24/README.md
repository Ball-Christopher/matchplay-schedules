# 24 bowlers in nine weeks on 1/2/6: solved (22 December 2026)

**[`v24_9w_1-2-6.json`](v24_9w_1-2-6.json)**: every couple meets exactly once in nine weeks, everyone in a group scores, and every bowler has one 2-way, two 3-way and six 4-way weeks. It uses seven lane pairs. One bowler (number 7) is off lane balance, by one visit, and positions are balanced.

Four weeks have four trios and three fours, four have six fours, and one week is all doubles (12 matches). So the mix that is impossible with uniform weeks is possible with mixed ones.

| 24 bowlers, nine weeks | Lane pairs | Bowlers off lanes | Shared lane pairs | Same-lane moves (of 192) | Positions off |
|---|---:|---:|---:|---:|---:|
| **1/2/6, new** | 7 | **1** | 5 | 2 | 0 |
| 2/0/7 (`v24_2-0-7_mixed`) | 7 | 0 | 6 | 1 | 0 |
| 2/0/7 (`v24_2-0-7_mixed_6lanes`) | 6 | 0 | 12 | 0 | 0 |
| 0/4/5 (`v24_0-4-5`) | 8 | 0 | 0 | 0 | 0 |

It has one doubles week a bowler instead of the two in 2/0/7, and one shared lane pair fewer. Its lanes are slightly worse than all three. Seven lane pairs is the fewest possible: the 52 trios and fours each need a pair to themselves and the 12 doubles at least six more places, which is 58, and six pairs give 54.

## How it was found

A symmetry that moves the bowlers and weeks together, as in `../22-hybrid-38/` and `../23-hybrid-25-31/`.

1. [`counts.py`](counts.py) works out which symmetries of prime order the counting allows (below).
2. [`actions.py`](actions.py) lists every action of a group on 24 bowlers and nine weeks whose elements of order 2 and 3 pass, and writes one layout file for each.
3. [`exact.cpp`](exact.cpp) searches a layout completely: a bitmask exact cover on orbits, 0.3 to 0.6 million nodes a second.

The first seasons came from Z8 (bowlers in three 8-cycles, weeks in 4 + 4 + 1) in 0.6 seconds. The earlier work had ruled out the Z8 action with weeks in 8 + 1, which this search confirms. The delivered groups come from Z6 (bowlers in four 6-cycles, weeks in 3 + 3 + 1 + 1 + 1), found in 35 seconds. Annealing (`gan.c`) never got below a cost of 4 on Z6 and 8 on Z4, so the complete search mattered here.

## Which symmetries are possible

Two fixed bowlers' group is fixed, and so is its week. A fixed bowler's group in a fixed week is fixed.

- **Order 5 or more (prime): impossible.**
- **Order 3:** no fixed bowlers, and 3 or 6 fixed weeks. So no group of order 9 is possible, because it would have to act freely on 24 bowlers. The program also keeps 6 fixed bowlers with 3 fixed weeks, which fails by hand: the six would meet in 3 doubles and 4 trios, every two of those trios share a bowler, so the trios alone need four fixed weeks.
- **Order 2:** no fixed bowlers and an odd number of fixed weeks, or 2 fixed with 1 or 3 weeks, or 4 or 6 fixed with 3 weeks.

| Group | Layouts | With a season | Ruled out | Undecided |
|---|---:|---:|---:|---:|
| Z8 | 10 | 1 | 9 | 0 |
| Z4 x Z2 | 84 | 10 | 74 | 0 |
| Z6 | 10 | 2 | 8 | 0 |
| S3 | 19 | 0 | 19 | 0 |
| Q8, D4, Z2 x Z2 x Z2 | 47, 169, 2,487 | 0 | all | 0 |
| A4, Z12, D6, Dic3, Z6 x Z2 (order 12) | 6, 10, 149, 10, 49 | 0 | all | 0 |
| S4, SL(2,3) (order 24) | 26, 7 | 0 | all | 0 |
| Z2 x Z2 | 199 | 0 | 99 | 100 |
| Z4 | 9 | 0 | 0 | 9 |
| Order 3, order 2 alone | 2, 9 | | | not settled |

"Undecided" means the time limit was reached (3 seconds for Z2 x Z2, 40 for Z4; 32 of the most advanced had about 30 more and none finished). Two runs of 25 seconds on order 3 got through a millionth of the tree or less. Order 2 was not run. Z4 and Z2 x Z2 seasons do exist (the Z8 and Z4 x Z2 seasons have those symmetries, and some of the 21 have nothing larger). Groups of order 16 were not run.

## All the seasons found

Every solution of the Z8, Z4 x Z2 and Z6 layouts was listed, then random parts of each season were kept and the rest solved exactly with only a symmetry of order 2, 3 or 4, or none. Together they give 8 different sets of 64 groups. [`reweek.py`](reweek.py) lists every way to sort each set into weeks: **21 different seasons**. A last 12-minute neighbourhood search (`bfs.py`) (146 tries) found no more.

## Lanes: one bowler off is the best for these 21

[`lanecover.cpp`](lanecover.cpp) settles this completely. It lists every season a single lane pair could have (about 670 to 3,530 here), then looks for seven or eight that don't overlap.

- **Exact lanes are impossible for all 21**, on seven lane pairs (10 of them don't fit on seven at all) and on eight.
- **Only the delivered season can have one bowler off.** On seven pairs it can be any bowler. On eight pairs no season can.
- All 138 such lane plans were listed, and the best week order for each found exactly ([`finish.py`](finish.py)). The one delivered has the fewest visits off (1), then the fewest same-lane moves (2). One same-lane move is possible with the bowler 2 visits off.
- Five shared lane pairs is the minimum for these weeks: all of them are in the doubles week.

A season with exact lanes would need new groups.

## Checks

- `hybrid/verify.py`: valid, format-fair, 1 bowler off lanes, 0 off positions.
- [`check.py`](check.py), written separately, agrees, and rejects a copy with two bowlers swapped.
- Control for `exact.cpp` on the known 2/0/7 season: run on all 18 Z3 x Z3 layouts that pass the 2/0/7 counts, it finds seasons in 12, the same number as the earlier program (`b-hybrid-12-24/raw`), and rules out 6.
- Second control: the neighbourhood search turned up seasons with Z4 x Z2 symmetry before that group had been run, and the complete search then found them on its own. [`groups.py`](groups.py) confirms every symmetry of all 21 seasons is one the counts and searches allow.
- Control for `lanecover.cpp`: it finds exact lanes for both published 2/0/7 draws. CP-SAT separately proved four of the 21 seasons impossible on eight lane pairs and three of those on seven (the fourth ran out of time).
- `exact.cpp` without its symmetry shortcuts: of the first 58 S3, Z6, Z8 and Q8 layouts, 19 finished at 4 seconds, all ruled out as before. The other 39 ran out of time, so most of the ruled-out layouts rest on the version with shortcuts.
- **Runs that may have been interrupted.** Another agent stopped processes by name between 18:53 and 19:41. Every layout in every sweep has its own normal final line, and every ruled-out one shows its whole tree searched. All the sweeps for S3, Z6 and orders 8, 12 and 24 were then rerun in full, with exit codes and an end marker, after 19:48: same results. So were the lane checks. The Z2 x Z2 and Z4 sweeps and the annealing were not repeated from the start.
- Not checked a second way: the counting for order 2 and 3 beyond the seasons found.

## To repeat

```
c++ -std=c++17 -O3 -march=native -o exact exact.cpp && c++ -std=c++17 -O3 -march=native -o lanecover lanecover.cpp
python3 actions.py z6 > l_z6.txt                      # layouts in cfgs/
./exact cfgs/z6_6.txt 400 all_z6_6 all                # 24 seasons, one up to relabelling
uv run --with pynauty python classes.py z6_6 all_z6_6 # one of each kind in seasons/
python3 lin.py raw_v24_9w_1-2-6.json 7 > in7          # then lanecover with each bowler excused, and finish.py
```

`raw_v24_9w_1-2-6.json` holds the groups before lanes, `seasons21.json` all 21 seasons. `results.txt` has the verdict for every layout.

## Left

Exact lanes. The Z4, Z2 x Z2, order-3 and order-2 searches could give new groups. The known seasons have far fewer possible lane-pair seasons (about 1,000 against 85,000 for 2/0/7), so exact lanes look unlikely without many more seasons to try.
