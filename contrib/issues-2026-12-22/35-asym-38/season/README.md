# Two- and three-meeting seasons from the 13-week round for 38 bowlers (22 December 2026)

Copies of the [13-week round](../README.md) with bowlers and lane pairs renamed. All six files are valid: every couple once a round, exact season lanes, positions within 1, no group repeated.

**Two meetings**

| File | Weeks | Mix 1/2/3 | Lane pairs | Shared lane pairs | Visits out within rounds | Same lane pair two weeks running | Average move |
|---|---:|---|---:|---:|---:|---:|---:|
| [**`v38_26w_2-0-24`**](v38_26w_2-0-24.json), [asymmetric](v38_26w_2-0-24_asym.json) | **26** | 2/0/24 | 10 | 6 | 0 | 2 | 3.37 |
| [**`v38_26w_2-0-24_11lanes`**](v38_26w_2-0-24_11lanes.json) | **26** | 2/0/24 | 11 | **0** | 29 | 0 | 3.76 |
| library `v38_27w_1-5-21_asym` | 27 | 1/5/21 | 10 | 7 | 0 | 7 | 3.53 |
| library `v38_28w_2-6-20_asym` | 28 | 2/6/20 | 10 | 14 | 0 | 8 | 3.45 |
| library `v38_30w_2-12-16` | 30 | 2/12/16 | 11 | 12 | 0 | 10 | 3.91 |
| library `v38_32w_2-18-12` | 32 | 2/18/12 | 13 | 0 | 0 | 2 | 4.53 |

**Three meetings**

| File | Weeks | Mix 1/2/3 | Lane pairs | Shared lane pairs | Visits out within rounds | Same lane pair two weeks running | Average move |
|---|---:|---|---:|---:|---:|---:|---:|
| [**`v38_39w_3-0-36`**](v38_39w_3-0-36.json), [asymmetric](v38_39w_3-0-36_asym.json) | **39** | 3/0/36 | 10 | 9 | 0 | 3 | 3.43 |
| [**`v38_39w_3-0-36_11lanes`**](v38_39w_3-0-36_11lanes.json) | **39** | 3/0/36 | 11 | **0** | 54 | 0 | 3.81 |
| library `v38_40w_1-7-32_asym` | 40 | 1/7/32 | 10 | 2 | 0 | 7 | 3.68 |
| library `v38_42w_3-9-30_asym` | 42 | 3/9/30 | 10 | 21 | 0 | 15 | 3.47 |

"Out" = visits outside 1 or 2 a lane pair in a round, added over the rounds. 26 weeks on ten lane pairs is the fewest weeks for two rounds, and 39 for three, since one round can't take fewer than 13.

**What is worse than the present files**
- More one-opponent nights than the two shortest asymmetric files: 2 against 1 in 27 weeks, and 3 against 1 in 40.
- 39 weeks shares a lane pair 9 times on ten lane pairs, against 2 in the 40-week file.
- The 11-lane-pair seasons aren't even within each round, and the 32- and 30-week seasons are.
- The regular hybrid has fewer kinds of night than the 30- and 32-week files: no three-bowler groups at all.

In the asymmetric files, couples share a lane pair again without scoring 24 times (two meetings) and 36 times (three). The library's four have 27 to 81.

## Shared lane pairs

- **Ten lane pairs: three a round is the fewest.** A round has 114 fours and 19 doubles matches in 13 × 10 = 130 places. The fours leave 16 places for 19 matches.
- **Eleven lane pairs: none are needed**, and both 11-lane-pair files have none. The week with three doubles matches fills all eleven. Season lanes are exact (26 weeks: 2 or 3 visits; 39 weeks: 3 or 4).
- A single round that is exact on eleven lane pairs with no sharing wasn't found, and isn't ruled out. The rounds here are 13 to 19 visits out. Lanes that follow the order-three symmetry can't do it: the symmetry's two fixed bowlers would each miss a lane pair.

## Method

1. **Exact round lanes.** `../z3lanes.cpp` gave 41 exact lane sets for the round. Every one has at best one same-lane move, so they may all be the same up to renaming.
2. **Joining** ([`join.cpp`](join.cpp)). In an exact round each bowler has three of the ten lane pairs twice. A season of exact rounds is exact when no bowler has the same lane pair twice in two rounds. Names and lane pairs of the later rounds are annealed until that holds; draws that repeat a group are dropped.
3. **Week order.** For each round, a dynamic program over subsets of weeks gives the cheapest path between every first and last week, and the rounds are joined exactly. Fewest same-lane moves first, then distance. The joins add none, so the totals of 2 and 3 are the fewest possible for exact lane sets like these.
4. **Eleven lane pairs.** `../../13-round-lanes/rounds.cpp`, with [`rounds_in.py`](rounds_in.py) to write its input and read its result. It anneals lanes, names and week order together. [`reorder.py`](reorder.py) then finds the exact best week order for those lanes, across the joins too: no same-lane moves in either season (the annealer had left 5 in the 26-week one).
5. [`build.py`](build.py) renumbers lane pairs to shorten moves, sets positions and writes both formats.

Joining took 14,210 tries for two rounds (all even, half repeating a group) and about 18,000 for three (4% even).

For three meetings on eleven lane pairs, one annealing run reached 45 visits out, with 23 same-lane moves. It wasn't put through the exact week order before its file was deleted, so 54 can probably be beaten: rerun `rounds.cpp` with seed 7, three restarts of 700 million moves, `WM=0.5 WR=1.5 WS=5 WX=5 T0=1.1 T1=0.18`. Two later runs got no lower than 54, and 32 for two meetings.

To repeat: `python3 build.py lanes10_2.txt 2 10 HYBRID ASYM`, and the same with `lanes10_3.txt 3 10`, `lanes11_2.txt 2 11` and `lanes11_3.txt 3 11`.

## Checks

- `check_multi.py` from the 13 December multi-round folder: ALL VALID on all six.
- [`measure.py`](measure.py), written separately: gives every number in the tables, for these and the library's files. It rejects a copy with two bowlers swapped.
- The hybrid and asymmetric files of each season hold the same weeks and scored couples.
