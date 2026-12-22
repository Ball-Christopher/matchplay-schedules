# Two rounds and one empty slot for the new 32 in fours · 22 December 2026

## Result

- **`v32_oil_x2`**: visits off even within patterns 1,054 → **420** (two copies of round 1 would give 504), same-lane moves 120 → **40**, consecutive-week meetings 14 → **8**. Round 1 is the new `4way/v32_oil` row for row. Worse: mean walk, 2.71 → 2.85 lane pairs, and prefix spread is 2 (the worst, as before) after 26 weeks instead of 24.
- **`v32_vacant`**: 539 → **242** within patterns, same-lane moves 58 → **27**. Worse: mean walk 2.72 → 2.80, and two foursomes now meet twice (the current file repeats two threesomes instead; the library's count of repeated groups is 2 in both).
- **Against `v32_x2`**: better or equal on everything except mean walk (2.73 → 2.85).
- **Found on the way: a better round 1.** `extra/v32_oil` has **168** within patterns with exact season lanes (252 now), 20 same-lane moves (31) and lane gap 3 (4). Worse: consecutive-week meetings 7 (4) and mean walk 2.81 (2.78). `extra/` also has a two-round file built on it (336) and a file with one slot empty (160).

"Round 2 alone" rows are for information: only the two-round total has to be exact.

| Measure | v32_oil_x2 now | v32_x2 now | new |
|---|---|---|---|
| couples meet | [6] | [6] | [6] |
| season lane visits off | 0 | 0 | 0 |
| season positions off | 0 | 0 | 0 |
| clash-free patterns (greedy) | 8 | 8 | 8 |
| patterns | 8+7+8+8+8+7+8+8 | 8+8+7+8+8+8+7+8 | 8+8+7+8+8+7+8+8 |
| repeat meetings on a pattern | 0 | 0 | 0 |
| lane visits off within patterns | 1054 | 1054 | 420 |
| by pattern | 154+63+140+182+154+63+140+158 | 140+154+63+182+140+154+63+158 | 84+84+0+84+56+0+56+56 |
| bowlers off, summed over patterns | 224 of 256 | 224 of 256 | 147 of 256 |
| same lane pair next week | 120 | 114 | 40 |
| couples in consecutive weeks | 14 | 12 | 8 |
| same lane / couples across the join | 0 / 0 | 0 / 0 | 0 / 0 |
| same lane / couples, round 2 alone | 59 / 7 | 56 / 6 | 9 / 4 |
| lane visits off, round 2 alone | 15 | 15 | 21 |
| groups of round 1 again | 0 | 0 | 0 |
| foursomes repeated, all | 4 | 4 | 4 |
| worst prefix spread | 2 | 2 | 2 |
| sum of prefix spreads | 84 | 86 | 86 |
| weeks at spread 2 | 24 | 26 | 26 |
| worst running lane gap | 5 | 5 | 4 |
| worst running position gap | 1 | 1 | 1 |
| lane pairs walked | 5280 | 5336 | 5558 |
| mean walk | 2.705 | 2.734 | 2.847 |

| Measure | v32_vacant now | new |
|---|---|---|
| couples meet | [3] | [3] |
| season lane visits off | 0 | 0 |
| season positions off | 0 | 0 |
| clash-free patterns (greedy) | 4 | 4 |
| patterns | 8+8+7+8 | 8+8+7+8 |
| repeat meetings on a pattern | 0 | 0 |
| lane visits off within patterns | 539 | 242 |
| by pattern | 140+154+63+182 | 80+82+0+80 |
| bowlers off, summed over patterns | 112 of 124 | 81 of 124 |
| same lane pair next week | 58 | 27 |
| couples in consecutive weeks | 5 | 4 |
| foursomes repeated, all | 0 | 2 |
| threesomes repeated | 2 | 0 |
| threesomes inside a foursome | 7 | 6 |
| worst prefix spread | 2 | 2 |
| sum of prefix spreads | 43 | 43 |
| weeks at spread 2 | 13 | 13 |
| worst running lane gap | 4 | 4 |
| worst running position gap | 1 | 1 |
| lane pairs walked | 2526 | 2603 |
| mean walk | 2.716 | 2.799 |
| empty slot's weeks on each lane pair | [4, 4, 4, 4, 4, 4, 4, 3] | [4, 4, 4, 4, 3, 4, 4, 4] |
| empty slot, same lane next week | 0 | 4 |

| Measure | v32 now | v32_oil now | extra |
|---|---|---|---|
| couples meet | [3] | [3] | [3] |
| season lane visits off | 0 | 0 | 0 |
| season positions off | 0 | 0 | 0 |
| clash-free patterns (greedy) | 4 | 4 | 4 |
| patterns | 8+8+7+8 | 8+8+7+8 | 8+8+7+8 |
| repeat meetings on a pattern | 0 | 0 | 0 |
| lane visits off within patterns | 539 | 252 | 168 |
| by pattern | 140+154+63+182 | 84+84+0+84 | 56+56+0+56 |
| bowlers off, summed over patterns | 112 of 128 | 84 of 128 | 63 of 128 |
| same lane pair next week | 58 | 31 | 20 |
| couples in consecutive weeks | 6 | 4 | 7 |
| foursomes repeated, all | 2 | 2 | 2 |
| worst prefix spread | 2 | 2 | 2 |
| sum of prefix spreads | 43 | 43 | 43 |
| weeks at spread 2 | 13 | 13 | 13 |
| worst running lane gap | 4 | 4 | 3 |
| worst running position gap | 1 | 1 | 1 |
| lane pairs walked | 2626 | 2666 | 2698 |
| mean walk | 2.735 | 2.777 | 2.81 |

| Measure | new | extra |
|---|---|---|
| couples meet | [6] | [6] |
| season lane visits off | 0 | 0 |
| season positions off | 0 | 0 |
| clash-free patterns (greedy) | 8 | 8 |
| patterns | 8+8+7+8+8+7+8+8 | 8+8+7+8+8+8+7+8 |
| repeat meetings on a pattern | 0 | 0 |
| lane visits off within patterns | 420 | 336 |
| by pattern | 84+84+0+84+56+0+56+56 | 56+56+0+56+56+56+0+56 |
| bowlers off, summed over patterns | 147 of 256 | 126 of 256 |
| same lane pair next week | 40 | 29 |
| couples in consecutive weeks | 8 | 11 |
| same lane / couples across the join | 0 / 0 | 0 / 0 |
| same lane / couples, round 2 alone | 9 / 4 | 9 / 4 |
| lane visits off, round 2 alone | 21 | 21 |
| groups of round 1 again | 0 | 0 |
| foursomes repeated, all | 4 | 4 |
| worst prefix spread | 2 | 2 |
| sum of prefix spreads | 86 | 86 |
| weeks at spread 2 | 26 | 26 |
| worst running lane gap | 4 | 3 |
| worst running position gap | 1 | 1 |
| lane pairs walked | 5558 | 5554 |
| mean walk | 2.847 | 2.845 |

| Measure | vacant |
|---|---|
| couples meet | [3] |
| season lane visits off | 0 |
| season positions off | 0 |
| clash-free patterns (greedy) | 4 |
| patterns | 8+8+7+8 |
| repeat meetings on a pattern | 0 |
| lane visits off within patterns | 160 |
| by pattern | 52+54+0+54 |
| bowlers off, summed over patterns | 60 of 124 |
| same lane pair next week | 18 |
| couples in consecutive weeks | 6 |
| foursomes repeated, all | 2 |
| threesomes repeated | 0 |
| threesomes inside a foursome | 9 |
| worst prefix spread | 2 |
| sum of prefix spreads | 43 |
| weeks at spread 2 | 13 |
| worst running lane gap | 3 |
| worst running position gap | 1 |
| lane pairs walked | 2628 |
| mean walk | 2.826 |
| empty slot's weeks on each lane pair | [3, 4, 4, 4, 4, 4, 4, 4] |
| empty slot, same lane next week | 2 |
Columns headed "extra" are the files in `extra/`; "vacant" is `extra/v32_vacant`.

## Method

1. **A new second round, not a renamed copy.** Any clash-free round with couples meeting three times can follow round 1. `f21dfs.cpp` (folder 06) made 1,599 designs of the same family in about 50 CPU minutes, all with a perfect 7-week pattern.
2. **Lanes solved exactly, not annealed** (`exact32.cpp`). With lanes that move with Z_7, a pattern has 4 × 7! placements and 7 shifts. The program lists the visit-count vectors with few visits off and joins the four patterns on the season rule, in milliseconds to seconds a design. In a second round a bowler may visit one lane pair five times, because CP-SAT can give them the name of someone with three visits there in round 1.
   - Fewest visits off in one long pattern: 84 for 961 designs, 70 for 593, 56 for 45, never less. The library's design is one of the 84s, so 252 is the best these lanes can do for it.
   - 34 designs reach 168 = 3 × 56 as a second round, and 11 of them also as a round on their own.
3. **Week order**: `pick.py` runs `order.cpp` (folder 06) on every different lane solution and keeps the best.
4. **Join** (`join.py`): the round forwards or backwards, lane pairs renamed, shortest walk first, until CP-SAT finds bowler names with exact lanes, no foursome of round 1, no same-lane move or repeat meeting across the join, lane gap at most 4 and the owed-position rule of folder 09. `build.py` then sets positions and writes the files.
5. **Empty slot** (`vacant.py`): all 32 choices are scored; bowler 18 is best (every choice has worst spread 2; 18 has the fewest same-lane moves). Bowlers 29 to 32 would repeat no foursome, at 252 within patterns and 30 or 31 same-lane moves.

A second round with 7 same-lane moves and 8 consecutive meetings also fits (38 and 12 over both rounds). I kept 40 and 8 because it beats `v32_x2` on both counts.

## Checks

- A copy of the library's `verify.py` passes all five files. Round 1 of each two-round file equals its one-round file.
- `measure.py` (standard library only) shares no code with the search. Folder 09's `compare.py` and folder 06's `compare.py` give the same figures for the two-round files.
- `exact32` gives 252 for the library's design, as the earlier annealer did; the annealer gives 168 for the design in `extra/`.
- Not proved: that 420 or 168 is the least possible. Lanes that don't move with Z_7, and designs outside this family, weren't searched.

## What is left

The owner's choice is whether `extra/v32_oil` should replace today's `4way/v32_oil`; if so, take all three `extra/` files (their notes and headers point to this folder and need the final names). More designs might give fewer consecutive meetings with 168, or a pattern below 56; 1,599 gave none.

## Running it

From this folder, with `work/` holding `exact32`, `order` and `f21dfs` compiled by `c++ -O3 -march=native -std=c++17`:

```
work/f21dfs 4701 1000000 200000 0 | cut -c2- > work/D.txt      # about 1 design a CPU second; stop when enough
work/exact32 1 24 work/sols < work/D.txt                       # 1 = second-round rule, 0 = exact alone
python3 -B src/pick.py data/designs_168.txt 1 24 300 two       # week orders, in work/ptwo
uv run -q --with ortools python -B src/join.py ../../../4way/v32_oil.json 9 140 work/fin.txt ORDERED...
uv run -q --with ortools python -B src/build.py data/round2_ordered.txt v32_oil_x2 0 0 4 70 NOTE
python3 -B src/vacant.py ../../../4way/v32_oil.json v32_vacant "v32_oil of 22 December 2026"
python3 -B src/compare.py
```

`data/designs_168.txt` has the 34 designs; `round2_ordered.txt` and `extra_round1_ordered.txt` are the rounds used.
