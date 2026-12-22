# Two rounds for 36 in fours on 7 oil patterns (issue 15)

22 December 2026.

## Result

**Solved: 7 patterns over 70 weeks (was 8), and 7 is the fewest possible.** The pattern lengths are 11+11+11+4+11+11+11.
This needs a new round 1 (11+11+11+2, still four patterns). With the published `4way/v36_oil` as round 1, 8 is the fewest: proved below.

- `v36_oil_x2` (`.json`, `.toml`): the two-round file.
- `v36_oil`: its first 35 weeks, as a one-round file.
- `even/`: a second version of both, with lanes more even within patterns but more same-lane weeks.

Two rounds:

| | Library `v36_oil_x2` | `v36_oil_x2` here | `even/` |
|---|---|---|---|
| Oil patterns | 8 | **7** | **7** |
| Season lanes, positions | exact | exact | exact |
| Repeated foursomes, all season | 0 | 0 | 0 |
| Visits off even within patterns | 432 | 162 | 126 |
| Same lane pair next week | 10 | 10 | 14 (worse) |
| Couples in consecutive weeks | 17 | 14 | 18 (worse) |
| Worst spread | 2 | 2 | 2 |
| Weeks at spread 2 / sum of spreads | 32 / 100 | 38 / 106 (worse) | 40 / 108 (worse) |
| Lane pairs walked | 7614 | 7972 (worse) | 8042 (worse) |
| Worst running lane gap / position gap | 3 / 1 | 3 / 1 | 3 / 1 |

Round 1 on its own:

| | Library `v36_oil` | `v36_oil` here | `even/` |
|---|---|---|---|
| Oil patterns | 9+9+9+8 | 11+11+11+2 | 11+11+11+2 |
| Visits off even within patterns | 216 | 81 | 63 |
| Same lane pair next week | 5 | 4 | 7 (worse) |
| Couples in consecutive weeks | 9 | 10 (worse) | 9 |
| Weeks at spread 2 / sum of spreads | 16 / 50 | 20 / 54 (worse) | 20 / 54 (worse) |
| Mean walk, lane pairs | 3.05 | 3.15 (worse) | 3.26 (worse) |
| Season lanes, spread, repeats, lane gap, position gap | exact, 2, 0, 3, 1 | same | same |

The last pattern of the new round 1 lasts only two weeks. Someone playing one round sees three long patterns and a short one, not four of similar length.

## Why the published round 1 cannot do it

- Seven patterns over 70 weeks, at most 11 weeks each. Round 1 already uses four, and the fourth cannot start before week 28 (the runs start at weeks 1, 10, 19 and 28).
- So round 2 has three patterns of its own (at most 33 weeks), and at least 2 of its weeks must join round 1's last eight.
- After weeks 28-35 the couples still free are: every couple inside four sets of nine bowlers ("layers"), and the couples in nine disjoint foursomes with one bowler per layer. The only free foursomes are those nine and the 504 inside layers.
- A week made of these uses 1, 5 or 9 of the nine cross foursomes. Two such weeks can never avoid a common couple (all 442 x 442 options for one layer checked).
- A solver model confirms it separately. Controls: allowing foursomes to share two bowlers gives 75,600 valid pairs in the first check, and the solver does find two more weeks after the new round 1.
- Moving another of the published patterns to the end doesn't help: after each 9-week pattern no foursome at all is free.
- Program: `src/bound.py`.

## How the new design works

- An 11-week run leaves each bowler with two unmet opponents. If a round is three such runs plus two weeks, the couples met in the two weeks must be exactly those left by the three runs. Nothing else ties the runs together.
- Bowlers are four layers of Z3 x Z3. A run is one base week moved by the nine translations, plus two "transversal" weeks (one bowler per layer in every foursome). The unmet couples form a cycle through the four layers.
- The two short weeks are also transversal. Between them they use two differences on each pair of layers, and the three cycles through four layers use each pair exactly twice, so they fit.
- Round 2 is a symmetric image of another such round with its two short weeks first. The four short weeks share no couple, so they make one pattern.
- `src/base9.cpp` finds the runs with an extra symmetry of order 2: 1,944 of the needed kind, 3 up to renaming. The other symmetries that gave runs (Z9) were not used, because three of them can't be fitted together under one Z9.
- Lanes follow the translations too, so exact season lanes come down to a condition on four bowlers. `lay9.py` lists the lane layouts, `round.cpp` joins three runs and two weeks, `join2.py` joins two rounds, `dp.cpp` finds the week order with the fewest same-lane and consecutive-week meetings exactly, `order.cpp` polishes it, `walk.py` renames lane pairs, and `finish.py` sets positions (each bowler has each position once in every four weeks).

## Checks

- `src/verify_copy.py`: the library's `verify.py` passes all four files in a temporary copy, and reports a damaged one.
- `src/cmp.py`: the two-round table, counted by the 09 folder's `compare.py` from the weeks alone. Round 1's pattern, same-lane and walk figures come from `tools/polish/metrics.py`.
- `src/runsym.log`: all 13 symmetry cases, run to the end (exit codes and node counts). This is a rerun: the first sweep was cut off, at a time when another agent was stopping processes by name. The random samplers were not affected in a way that matters, since every draw is checked on its own.
- Nothing here claims the lane figures are the best possible: rounds and seasons were sampled.

## What was tried and failed

- Runs with an elevenfold symmetry and threefold layer symmetry (`base11.py`): 60, all leaving twelve triangles. Three of those can't be combined, because two weeks contain at most 18 disjoint triangles and 36 are needed.
- Perfectly even lanes in an 11-week run, with lanes following the translations: none for the 3 kinds of run (complete). The fewest is 18 visits off per run.
- Freeing 6 to 10 weeks' lanes at a time with exact season lanes kept (`lns.py`, three starts, about 1,700 steps): no gain.
- Round 1s with 54 visits off exist, but have at least 12 same-lane weeks among those found.

## If adopted

`4way/v36`, `v36_oil`, `v36_x2` and `v36_oil_x2` change together, and `v36_vacant` would need rebuilding. The new round 1 also beats the 198 visits off of `../06-pattern-lanes-fours/v36_oil`. That folder's other figures: same lane 4, consecutive 8, walk 3.22.

## Left

Fewer weeks at spread 2, and rounds from runs without the order-2 symmetry, which could allow perfectly even lanes.

## Rebuilding

Compile the C++ with `c++ -O3 -march=native -std=c++17`. Run in `src/`: `base9 z33 2 2 1 0 3 1000000 > ham.txt`, `classes.py`, `lay9.py 5`, `stay.py 6`,
`round SEED TRIES MAXOFF lay9s.txt`, `join2.py`, `dp`, `order` (with `LANES=0`), `walk.py`, `finish.py`. `data/rounds_81.txt` and `rounds_63.txt` hold the rounds
the two versions came from (`expand.py` reads them); `data/classes.txt` holds the three kinds of run.
