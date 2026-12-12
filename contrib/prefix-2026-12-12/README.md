# A 19-week round for 20 bowlers in fours

[Play the revised round (TOML)](v20_revised.toml) · [JSON with counts](v20_revised.json) · [Independent check](check.py)

The revised round reduces the number of bowler-weeks with a lane gap of three from **39 to 25**. Each bowler visits each lane pair three or four times over the season and plays each position four or five times. Position counts differ by at most one after every week. All 95 foursomes are distinct and each of the 190 couples meets three times.

For four oil patterns, use **weeks 1–5, 6–10, 11–14 and 15–19**. Nobody meets the same opponent twice within a block.

| Round | Peak opponent spread | Peak lane gap | Weeks with anyone at gap ≥ 3 | Bowler-weeks at gap ≥ 3 |
|---|---:|---:|---:|---:|
| [Main](../../4way/v20.json) | 3 | 4 | 12 | 89 |
| [Oil](../../4way/v20_oil.json) | 2 | 4 | 13 | 106 |
| [Reordered oil](v20.json) | 2 | 3 | 9 | 39 |
| [Revised groups](v20_revised.json) | 2 | 3 | 8 | 25 |

After each week, opponent spread is the largest couple meeting count minus the smallest. A bowler’s lane gap is the difference between their most and least visited lane pairs. The last column counts each bowler once for each week they finish with a gap of at least three, out of 380 possible bowler-weeks.

The revised draw improves the season totals. For a league stopping after week 9, the [reordered oil round](v20.toml) has opponent spread 1 and lane gap 2, compared with 2 and 3 for the revised draw. At week 10 the revised round has spread 1 and gap 2. Both are standalone alternatives. The library’s vacancy and two-round files still use the original main round.

## What the search establishes

For **each of these two sets of 95 foursomes**, no order and exact final lane assignment can keep both gaps at most two throughout. This holds even without the repeat-free opening and closing requirements. A different set of foursomes might achieve both. The [five-week limit](../../METHODS.md#8-short-seasons-prefix-spread) forces peak opponent spread at least two.

| Foursomes | Possible individual weeks | Ways to partition all groups into weeks | Exact lane assignments | Assignments admitting the stricter order below | Best score |
|---|---:|---:|---:|---:|---|
| Oil | 19 | 1 | 100 | 21 | (7, 39, 9) |
| Revised | 42 | 1 | 137 | 60 | (7, 25, 8) |

For the stricter order, cap opponent spread at two and lane gap at three. Require the first five weeks and the last five weeks each to be clash-free. Minimise, in order, the number of weeks at opponent spread two, bowler-weeks at lane gap three, then weeks with anyone at that gap. Only those end blocks are required in the search. The winning orders also support four clash-free oil patterns.

## Construction and checks

1. [The original search](search.py) checked ten cyclic lane assignments for the oil groups. Its winner kept the oil lane assignments and changed the order.
2. [The expanded search](exhaustive.py) also builds a second design. Number the bowlers in four rows of five. Add the same offset modulo five within each row to every member of a starter week. Three starters give fifteen weeks. For each of the four remaining weeks, take one player per row with column equal to the group index plus the row index times the week’s slope, modulo five. Use slopes 1 through 4. The starters were selected by searching for complementary sets of opponent differences.
3. Enumerate every way to cover the 20 bowlers with five of the 95 foursomes. Then enumerate every way to cover the foursomes with nineteen such weeks. Choosing the first uncovered element at each step removes order duplicates.
4. [The lane enumerator](lanes.cpp) takes one group from each week for a single lane pair. It rejects fifth visits and branches with too few seats remaining to reach three visits each. Every completed lane has four bowlers with three visits. Combine five lanes without reusing a group or giving any bowler three visits on two lanes. Naming lanes by their groups in the first input week removes only global lane renamings.
5. For each assignment, the subset of weeks already played determines all meeting counts and lane totals. Try each next week, reject prefixes exceeding the caps and cache the best continuation for each subset. Reassign playing positions after choosing an order.

## Reproduce

Use Python 3.11 or later from the repository root. The independent check reads all four rounds directly from JSON and TOML. The expanded search also needs a C++17 compiler named `c++`. It compiles in a temporary directory and regenerates the revised files.

```sh
python3 contrib/prefix-2026-12-12/check.py
python3 contrib/prefix-2026-12-12/search.py
python3 contrib/prefix-2026-12-12/exhaustive.py
```
