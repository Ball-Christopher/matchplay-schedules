# Lane gap 2 all season: solved at 20, open at 36

**20 bowlers: solved, as an alternative to the main file.** [v20.json](v20.json) / [v20.toml](v20.toml) keeps every bowler's most- and least-used lane pairs within 2 visits after every week. Opponent spread is at most 2, season lanes are exact and no foursome repeats. It needs five oil patterns (weeks 1–4, 5–9, 10, 11–15, 16–19), not four, so it does not replace the main oil round.

**36 bowlers: not solved.** With the four patterns kept, nothing beat the 10 bowler-weeks at gap 3 already in `contrib/prefix-2026-12-13/v36`. Mixing the patterns gave 8.

| 20 bowlers | `4way/v20` (main, oil) | `prefix-2026-12-12/v20_revised` | **new v20** |
|---|---:|---:|---:|
| Peak lane gap | 4 | 3 | **2** |
| Weeks / bowler-weeks at gap 3 or more | 12 / 36 | 8 / 25 | **0 / 0** |
| Peak opponent spread | 2 | 2 | 2 |
| Weeks at spread 2 | 7 | 7 | 9 (worse) |
| Oil patterns | 4 (5, 5, 4, 5) | 4 | 5 (4, 5, 1, 5, 4) (worse) |
| Lane excess within patterns (each file's own patterns) | 120 | 240 | 120 |
| Same lane pair next week | 21 | 66 | 23 (worse) |
| Couples meeting in consecutive weeks | 11 | 13 | 13 (worse) |
| Mean walk, lane pairs | 1.833 | 1.644 | 1.794 |
| Repeated foursomes / bowlers off exact lanes | 0 / 0 | 0 / 0 | 0 / 0 |
| Peak position gap | 1 | 1 | 1 |

The issue row's gaps of 3 belong to the `contrib/prefix-*` files. The current main 20 peaks at 4. The current main 36 peaks at 3, in 5 weeks and 22 bowler-weeks.

There are no `_vacant` or two-round files for the new 20.

## 20: a complete search of one family

The family is that of `contrib/pattern-lanes-2026-12-13/fours`: three base weeks developed modulo 5, each giving a clash-free five-week block with all same-layer couples, plus the four slope weeks. It has 1,256 rounds, 544 without a repeated foursome. Multiplying columns by 1–4 and reversing the four layers reduces these to 68 classes (`classes20.py` checks each image is another member).

For each class, `order20.cpp` lists every season-exact lane assignment (the method of `prefix-2026-12-12/lanes.cpp`) and searches all week orders. Both gaps depend only on which weeks have been played, so the search runs over subsets of weeks.

- **All 68 classes completed**, 8,198 lane assignments. Two classes have orders with both gaps at most 2, with 30 assignments each (`results20.txt`, classes 43 and 44).
- **Four oil patterns are impossible in this family** with both gaps at most 2. `patterns20.py` searches every order of the 60 assignments, and the fewest is five in all of them. Other families are open.
- `pick20.py` finds, for each of the 60 with five patterns, the order minimising same-lane repeats plus consecutive-week couples (couples weighted 1 or 2). The best sum is 36, against 32 in the main file. `write20.py` renames the lane pairs for least walking and adds playing positions.

**Checks.** `measure.py` recounts everything in the table from the seats and shares no code with the search. The library's `verify.py`, run on a copy, passes the file. Controls: with the cap at 3, `order20` finds 137 assignments and 60 orderable for the revised groups, as published on 12 December; with the cap at 2 it finds none for either old set. The impossibility statements rest on this one program and those controls.

## 36: what was ruled out

Notation: a bowler is (layer, x) with x in GF(9), lanes are GF(9) too. T is the eight-week transversal pattern.

1. **T cannot skip each bowler's doubled lane.** The published 9-week blocks double lane a and skip b, then double b and skip c, then double c and skip a, in every layer. If T came second and everyone skipped lane a in it, no order constraint would be left. But suppose everybody visits a lane at most once in T. On one lane pair, the groups in week s are {c + js}, so the eight coordinates sum to the same value in every layer (the slopes s sum to 0). The missing coordinate is therefore the same in all four layers. In the published blocks a differs by layer. So this is impossible, however T's lanes are chosen. (`solve36.py` also reports it infeasible; its relaxed control solves.)
2. **Lanes that move with the full translation.** In all 1,912 random starters with near-even lanes (`starters.cpp`), the doubled lane of one layer is the skipped lane of the opposite layer and vice versa. This is an observation, not a proof. If it always holds, the clean chains that start with or use T's common skipped lane cannot be built. A subset search over every block arrangement of 53 such rounds never got below 10.
3. **A common doubled lane with free weekly lanes.** Asking each block-1 bowler (layer, x) to double lane x and visit the rest at most once was infeasible for the 3 published blocks and for all 108 starter and shift combinations tried (`blocklanes.py`, `t2.py`). The control, the published doubled lanes, solves in 0.2 s.
4. **Re-laying only the second block** of two such 10-violation orders, everything else fixed: infeasible. Windows of 12 to 18 weeks: undecided at 25 s each.
5. **Repairs and annealing, no proof.** CP-SAT repair of a few weeks at a time from the published round never improved on 10. CP-SAT with lanes moving under an order-3 subgroup was undecided and barely started (65 conflicts, `sub36.py`). Annealing with that symmetry (`annealh.cpp`) starts from random orders, reaches exact lanes, and stops at exactly 10 in its best runs, with four patterns kept.
6. **Weeks mixed across patterns.** Annealing the order alone (`order36.cpp`) gives 8 bowler-weeks at gap 3 with spread 2: `mixed36_8.json`, a record of the search only. It has no balanced positions, 14 patterns, 60 same-lane repeats and 50 consecutive-week couples, so it is not worth publishing. CP-SAT repair from it did not improve in about 5 minutes.

## What is left

At 36, the 20 result suggests a shape: two halves around a central week, with weeks from different base blocks mixed. The next step is new groups built for that shape, as the 24 was, not more lane searches on the present groups. At 20, a four-pattern round with gap 2 needs groups outside this family.

## Reproduce

```sh
python3 designs20.py; python3 classes20.py                       # designs20.txt, reps20.txt, control20.txt
c++ -std=c++17 -O3 order20.cpp -o order20
./order20 3 < control20.txt; ./order20 2 < control20.txt         # controls
./order20 2 < reps20.txt > results20.txt                         # about 8 CPU-minutes
python3 patterns20.py results20.txt; python3 pick20.py; python3 write20.py
python3 measure.py ../../../4way/v20.json v20.json
```

`results20.txt` was assembled from runs that covered some classes more than once, so its line order differs from a fresh run. For 36, `./starters 1 5000 20000 > lib.txt` rebuilds the starter library, then `chain36.py` makes candidate rounds for `order36` and `annealh`.
