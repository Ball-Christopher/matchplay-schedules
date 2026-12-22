# 37 bowlers in 14 weeks: one bowler off, was three (22 December 2026)

**Improved, not closed.** Same groups, new lanes and week order. Bowler 6 never visits lane pair 11; every other visit count is right. Whether these groups can have exact lanes is **undecided**.

| Measure | Now (`v37_0-6-8_mixed`) | New (`v37_14w_0-6-8.json`) |
|---|---:|---:|
| Bowlers off season lanes (visits off) | 3 (3) | **1 (1)** |
| Same lane pair two weeks running | 1 | **0** |
| Mean lane change | 4.08 | **3.80** |
| Position spread within trios, within fours | 0 | 0 |
| Couples meeting exactly once | all 666 | all 666 |
| Lane pairs, groups sharing one | 11, none | 11, none |

Nothing measured got worse.

**The two-meeting season gains too.** `v37_28w_0-12-16.json` plays the new round twice, with bowlers and lane pairs renamed in round 2:

| Measure | Now (`seasons/v37_28w_0-12-16`) | New |
|---|---:|---:|
| Bowlers off over 28 weeks | 0 | 0 |
| Bowlers off within each round | 3, 3 | **1, 1** |
| Same lane pair two weeks running | 3 | **0** |
| Couples meeting two weeks running | 2 | **0** |
| Mean lane change | 3.98 | **3.86** |
| Position spread, repeated groups | 0, 0 | 0, 0 |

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

## What is not settled

- **Exact lanes for these groups.** No proof either way. No counting obstruction was found: one bowler off is reached, and a rough count assuming independent visits expects many exact lanings. That count is a heuristic.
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

## Next

Run `ptf` for longer, one seed a core. One bowler off came up about once in five CPU minutes over the last runs, in clusters. Each step down has been 10 to 20 times rarer than the one before, so an exact one might take one to several CPU hours, if it exists.

    cc -O3 -march=native -o ptf ptf.c -lm && ./ptf SEED 14400 .38 .47 4 1 1 .96 < g37.txt > sols.txt
    cc -O3 -o order order.c && grep SOL sols.txt > s && ./order g37.txt < s | paste -d# - s | python3 finish.py g37.txt out.json

`sols.txt` also holds states with one off, so keep only the last line if it reports cost 0.
