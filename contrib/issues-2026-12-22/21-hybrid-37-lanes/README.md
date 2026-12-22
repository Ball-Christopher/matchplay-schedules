# 37 bowlers in 14 weeks: exact lanes (23 December 2026)

**Solved.** The same weekly groups as before now have exact season lanes: every bowler is on each of the 11 lane pairs once or twice. 14 weeks was already the shortest possible.

| Measure | Original | In the library (6ddc08b) | [`v37_14w_0-6-8_exact.json`](v37_14w_0-6-8_exact.json) |
|---|---:|---:|---:|
| Bowlers off season lanes | 3 | 1 | **0** |
| Same lane pair two weeks running | 1 | 0 | 0 |
| Mean lane change | 4.08 | 3.80 | **3.56** |
| Position spread within trios, within fours | 0 | 0 | 0 |
| Lane pairs, groups sharing one | 11, none | 11, none | 11, none |

The two-meeting season is rebuilt from it:

| Measure | Original | In the library (6ddc08b) | [`v37_28w_0-12-16_exact.json`](v37_28w_0-12-16_exact.json) |
|---|---:|---:|---:|
| Bowlers off over 28 weeks | 0 | 0 | 0 |
| Bowlers off within each round | 3, 3 | 1, 1 | **0, 0** |
| Same lane pair two weeks running | 3 | 0 | 0 |
| Couples meeting two weeks running | 2 | 0 | 0 |
| Mean lane change | 3.98 | 3.86 | **3.66** |
| Position spread, repeated groups | 0, 0 | 0, 0 | 0, 0 |

Nothing measured got worse in either. `v37_14w_0-6-8.json` and `v37_28w_0-12-16.json` here are the earlier one-off versions.

## The run that found it

Four seeds of `ptf.c` (601 to 604), one core each, up to four hours each:

| Seed | CPU seconds | Visits to one off | Exact |
|---|---:|---:|---|
| 601 | 3,721 | 20 | **yes** |
| 602 | 4,398 | 20 | **yes** |
| 603 | about 9,800 | 32 | stopped by hand |
| 604 | about 9,200 | 35 | stopped by hand |

Two earlier seeds (401, 402) were stopped after 845 s each with none.

So about 7.5 CPU hours on the four gave two exact lanings and 107 visits to one bowler off. The two exact lanings are unrelated: they agree on 38 of 154 places after matching up the lane pairs. Both are in `exact.txt`. The one with less walking was used, after `walk.c` renamed the lane pairs and re-ordered the weeks together. The walking figure is the best found, not proved least.

## Controls

`plant.c` makes groups of the same shape (week sizes, everyone on 6 trios and 8 fours), but 36 to 76 couples meet twice instead of none.

| Control | CPU seconds | Visits to one off | Exact |
|---|---:|---:|---|
| Hidden exact laning, 1 | 240 | 4 | yes |
| Hidden exact laning, 2 | 401 | 4 | no |
| No laning built in, 1 | 400 | 5 | no |

A fourth was stopped early. The laning found in the first is not the hidden one (41 of 154 places agree, about what unrelated ones do). One bowler off came up about once in 80 CPU seconds, against once in 250 for the real groups, so the real groups are about three times harder. A few hundred seconds without an exact laning therefore meant little, which is why the first day's runs were inconclusive. This is a small control: three instances, one success.

## Repairing the one-off lanings a few weeks at a time

`weeks.cpp` keeps the lanes of the other weeks and searches the freed ones completely. From each of the 15 lanings in `one_off.txt`:

| Weeks freed | Choices tried | Can't be exact | Not settled |
|---|---:|---:|---:|
| 4 | 15,015 (all) | 15,015 | 0 |
| 5 | 30,030 (all) | 30,030 | 0 |
| 6 | 45,045 (all) | 45,019 | 26 (3 million node limit) |

Control: with 5 or 6 weeks freed from a hidden exact laning it solved 100 of 100. Following every low state of the tempering with this repair (5 weeks) didn't help either: none solved from over 10,000 states on a control that has exact lanes. The exact lanings are not close to the one-off ones.

## Checks (23 December)

- `hybrid/verify.py` and `hybrid/seasons/verify.py`: both new files valid, 0 off lanes, 0 off positions.
- `check.py`, written separately, gives the tables above. It reports a copy with two groups' lane pairs swapped in one week as 5 bowlers off.
- The weekly groups are the same as the library file's.

To repeat: `cc -O3 -march=native -o ptf ptf.c -lm && ./ptf 601 14400 .38 .47 4 1 1 .96 < g37.txt > p601.txt` (the last line is exact), then `order.c`, `finish.py`, `rename.py`, `twice.py`. The binary `walk` is built from `walk.c`.

---

# First day: one bowler off (22 December 2026)

What follows is the first day's log. Its "undecided" question is settled above.

## How

- `ptf.c`: parallel tempering on lanes only. A move swaps two lane pairs' groups in one week. Most moves (80 to 96%) start from a bowler who is wrong on some lane pair, with the temperature raised to match. In 40 to 60 second trials this reached a cost of 3 about three to six times as often per CPU second as picking moves at random. About 40 million moves a second.
- `order.c`: exact dynamic program over all week orders, fewest same-lane moves, then least walking.
- `finish.py` applies the order and balances positions with `tools/positions.py`. `twice.py` makes the 28-week season by bipartite matching.

About 220 billion tempering moves (roughly 90 CPU minutes, a rounded total) and about 90 billion plain annealing moves (`lanesa.c`) gave 15 different states with one bowler off (`one_off.txt`) and none exact.

## What is ruled out

**Lanes that share the groups' symmetry.** The groups have a symmetry of order six. Any laning that keeps its square or its cube would be much easier to search, but neither can work:

- *Order three.* It fixes bowler 37 and eight weeks. In those weeks 37's group is fixed, so it must be on a fixed lane pair. Six of the eight have one fixed group and an empty lane pair, and two have two fixed groups, so there are exactly two fixed lane pairs. That gives 37 eight visits to two lane pairs, and exact lanes allow four.
- *Order two.* It fixes six weeks, all with 11 groups on 11 lane pairs, so the number of fixed lane pairs must equal the number of fixed groups. Three of those weeks have one fixed group and three have three.

`sym3.py` (CP-SAT) agrees on order three: infeasible with 0, 1 or 2 orbits of bowlers excused. Control: it solves the same model with 12 or 13 of the 13 orbits excused. The order-two argument was done by hand only.

This says nothing about lanes without symmetry.

## The complete column search

- **The complete column search.** `relane.c` is the 25-bowler idea applied to some of the lane pairs: list every season a lane pair could have, then cover the groups with disjoint ones. The lists grow about fivefold per lane pair: about 100 seasons on 5 lane pairs, 600 on 6, 3,200 on 7, 15,000 on 8. That suggests about two million on all 11, too many to cover completely by this program; one try on 9 was stopped unfinished after over five minutes. Freeing 8 lane pairs at a time (3 of the 11 kept) was completed 26 times, from three states two off and four states one off. None had an exact completion. That covers only those choices of kept lane pairs. Control: given the 25-bowler season with its lanes shuffled, `relane.c` lists the same 1,794 lane seasons as issue 23's program and finds exact lanes.

## Other groups tried

Only regular 0/6/8 seasons whose groups would allow lanes with an order-three symmetry: two fixed weeks, twelve bowler 3-cycles and bowler 37. `fam.py` lists which layouts pass the counting filter of `orbit_anneal.py`.

| Bowlers | Weeks | Result |
|---|---|---|
| 6x6 + 1 | 6+3+3+2 | best cost 2 (one couple orbit missed, one met twice), twice; no season. 6 templates, 1,800 s of races plus 60 anneals of 40 CPU s on one template (best 4) |
| 6x5 + 3x2 + 1 | 6+6+2 | best 17 in 300 s |
| 6x5 + 3x2 + 1 | 6+3+3+2 | short runs only (best 10), stopped |
| 6x5 + 3x2 + 1 | 6+6+1+1 and 6+3+3+1+1 | pass the filter, not run |
| 3x12 + 1 | 3x4+1+1 | passes the filter, not run |
| 6x6 + 1 | 6+6+2, 6+6+1+1, 6+3+3+1+1, 3x4+2, 3x4+1+1 | fail the filter |

The published layout (3+3+2+2+2+2) was also rerun for different groups, for about 12 minutes: best cost 2, no new season. None of these failures is a proof.

## Checks

- `hybrid/verify.py` and `hybrid/seasons/verify.py`: both files valid.
- `check.py`, written separately, gives both tables above. It rejects a copy with two bowlers swapped.
- The weekly groups are the same as the published file's.

## Interrupted runs

Another agent stopped processes by name between about 18:53 and 19:41. Every run here from that window either printed its normal ending, was stopped from this folder by process id, or was still alive afterwards, so nothing was rerun. The later usage limit cut off nothing either: the one run then going finished its 60 anneals. The last two `ptf` runs were stopped by hand before their time limits.
