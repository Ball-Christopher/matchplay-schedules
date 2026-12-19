# Check of Astra's asymmetric 25 work, 15–18 December 2026

What was checked in [asymmetric-2026-12-15](../asymmetric-2026-12-15/README.md), and how.

## Recounted with separate code

[`check_draws.py`](check_draws.py) was written without reading Astra's checkers. For each of the 16 saved nine-week draws in the usual layout it checks that every bowler plays once a week, groups have two to four bowlers on different lane pairs, and scored pairs sit inside their group. It then recounts the distinct pairs, the pairs after eight weeks, opponents per bowler, the 1/2/3 mix, positions within each group size, lane pairs missed or visited three times and consecutive returns, and compares them with the fields stored in each file.

```sh
python3 check_draws.py
```

Every figure in the README's draw table, the lane-assignment table and the individual-mix table matched: 294 for the four stars, paw and the lane variants, 296 and 297 for the comparisons (one and two bowlers on 0/3/6), 293, 292 and the 291 star. Positions are balanced within each group size in every draw. `lane_bowlers_off` in the files counts bowlers outside one-or-two visits per lane pair (misses and third visits together), which is how the README's table counts them too.

Astra's own `check_frame.py`, `check_comparisons.py` and `finish.py` were also rerun and give the stated figures.

## Not reproduced independently

The bounds (the conditional 294 ceiling for the 12/13 split, the distance from 294 to 300, the 38-of-43 and 37-of-43 foursome exclusions, the five-week and rotation ceilings, the lane-visit minimums) depend on Astra's C++ searches and CP-SAT models. They were not rerun or re-derived here. The same goes for the 13 December extension in `../asymmetric-2026-12-13/unordered.md` that removes the last involution of the scored groups (six of 115,374,524 projections pass the first test, each then fails). Treat these as Astra's results until a separate check is done.
