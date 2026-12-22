# Exact season lanes and even lanes within patterns, rounds in fours · 22 December 2026

"Visits off" counts visits to a lane pair above the ceiling or below the floor of weeks / lane pairs inside a pattern, summed over bowlers, lane pairs and patterns (`tools/polish/metrics.py`).

## Result

- **36: solved.** `v36_oil` has exact season lanes and **no visits off within patterns**, so the trade is gone. It also has no same-lane weeks and no couple meeting two weeks running. The patterns are 11+11+11+2 weeks, not 9+9+9+8.
- **24: improved, not solved.** `v24_oil` has 213 visits off (306 in the library, 246 in folder 06), exact season lanes and no repeated foursome (3 before). Folder 02 could not find exact season lanes for any round without repeats; all four tried here have them.
- **20: not worked on.** It stays at 120. An earlier proof shows 0 is impossible there.

| | 36 library | 36 folder 15 `even/` | **36 here** | 24 library | 24 folder 06 | **24 here** |
|---|---|---|---|---|---|---|
| Patterns | 9+9+9+8 | 11+11+11+2 | 11+11+11+2 | 6+5+6+6 | 6+6+6+5 | 5+6+6+6 |
| Bowlers off exact season lanes | 0 | 0 | **0** | 0 | 0 | **0** |
| Visits off within patterns | 216 | 63 | **0** | 306 | 246 | **213** |
| Same lane pair next week | 5 | 7 | **0** | 32 | 38 | **22** |
| Couples meeting in consecutive weeks | 9 | 9 | **0** | 4 | 2 | **0** |
| Repeated foursomes | 0 | 0 | 0 | 3 | 3 | **0** |
| Largest running lane gap | 3 | 3 | **2** | 4 | 4 | 4 |
| Worst meeting spread | 2 | 2 | 2 | 2 | 2 | 2 |
| Weeks at spread 2 / sum of spreads | 16 / 50 | 20 / 54 | 19 / 53 (worse than library) | 9 / 31 | 10 / 32 | 10 / 32 (worse than library) |
| Mean walk, lane pairs | 3.05 | 3.26 | 3.25 (worse than library) | 2.18 | 2.11 | 2.20 (worse) |
| Positions, season and running gap | 1, 1 | 1, 1 | 1, 1 | 1, 1 | 1, 1 | 1, 1 |

The last pattern of the 36 has only two weeks. Someone who wants four patterns of similar length still needs 9+9+9+8, where the best is folder 06's 198 visits off with exact season lanes.

## 36: how it works

- Bowlers are four layers of Z3 x Z3, lane pairs are Z3 x Z3, and everything moves with the nine translations. A bowler's visits in a pattern depend only on "lane minus bowler", so even lanes become a rule on 11 numbers per layer: all nine values appear, none three times.
- Earlier work built a long pattern from one base week moved nine ways plus two transversal weeks (one bowler per layer in every foursome). Here the nine weeks are **three sets of three**, each base week being kept by three of the translations. That is a different family, and it allows perfect lanes.
- `pat11.cpp` anneals such patterns (about 10 million moves a second on the busy machine). `lanes11.cpp` then lists every lane rule of a design that follows the translations. Of 194 designs, 41 have a perfect one and the other 153 have one fault (9 visits off).
- `join11.cpp` joins three patterns and two last weeks: the couples the three patterns leave out must be the ones met in the last two weeks, and season lanes must come out exact. It wrote 1,760 different rounds with 0 visits off, 1,614 of them without a repeated foursome.
- `dp.cpp` (from folder 15) finds the week order with the fewest same-lane moves and consecutive meetings exactly. Forty of the 1,479 rounds tried reach 0 of both. `order36.cpp` then keeps spread at 2 and lowers the number of weeks at 2; that last count is not proved least.

## 24: how it works

- Folder 02's rounds without a repeated foursome have a symmetry of order 3 that turns three patterns into each other. If the lane pairs follow it (1→2→3 and 4→5→6), the search splits: first which three foursomes of each week lie on lane pairs 1-3, then the two halves on their own. `sym24.cpp` runs this **to completion** in about 15 seconds a round.
- Fewest visits off with exact season lanes and such lanes, all complete: 210, 213, 234 and 219 for the four rounds without repeats that have the symmetry; 228, 234, 240 and 237 for the four with 3 repeats. 12 of the 72 rounds with 12 repeats were run too; their best is 216. These are least for these groups and this symmetry only, not for the size.
- The file uses the 213 round because it has fewer same-lane weeks than the 210 (22 against 26) and no consecutive meetings (6). 22 is the fewest possible for its lanes over all week orders inside patterns (`bestorder.py`). The 210 is in `data/`.
- The proved lower bound stays at 36 for patterns 6+6+6+5.

## Checks

- `src/compare.py`: the library's `verify.py` passes both files in a temporary copy and fails a damaged one; the table above comes from the weeks alone, with the library's `metrics.py` for the pattern measure.
- `contrib/pattern-lanes-2026-12-13/fours/check.py`, written before this work, agrees on couples, clashes, season lanes, visits off per pattern, repeats, spread, same-lane and consecutive counts.
- `src/check36.py` recounted all 1,760 perfect rounds from the weeks.
- Control for `sym24`: annealing with folder 06's `eqv` found exact lanes only for two of the 3-repeat rounds (279 and 258), both above the complete search's 228 and 234.

## Tried and failed

- **36 on 9+9+9+8 with every pattern perfect**, same translations: none found. Perfect 9-week patterns fall into only 9 kinds by the couples they leave out, in over 1,000 hits (a sample, so the list is probably complete but not proved so). All 123,627 ways to fit three of them together were tried (`triples36.cpp`, complete), with the last 8 weeks limited to weeks kept by all nine translations or by three.
  In 48 of them the last 8 weeks exist without a clash, but no foursomes, one from each week, avoid using a bowler twice, so they have no perfect lanes of any kind (`p4lanes.py`; the same count finds lanes in the library's perfect 8-week block).
- **36, one base week moved nine ways plus two transversal weeks:** about 230,000 base weeks sampled, 399 usable, no perfect lanes.
- **24 on 7+7+5+4.** One of the three clash-free seven-week packings of 24 has perfect lanes on six lane pairs (14 layouts, `lane7.py`, complete), and 7+7+7+2 is impossible because the couples left over form 24 triangles that 12 foursomes can't hold. So 7+7+5+4 is the split that might reach 0. SAT with a symmetry group of order 8 or 12 (`sat24.py`) was cut off by its time limits; with a group of order 6, 177 of 180 week layouts are impossible and 3 are undecided. So the split is open.
- **24, groups and lanes together under a group of order 12** (`g24.py`): the solver reports none for 6+6+6+5, 7+6+5+5 and 7+7+5+4 with every pattern kept by the whole group. This model never had a positive control, so don't rely on it.
- **24, exchanging pairs of lane pairs** (`pairx.cpp`, every exact exchange listed): the exact seasons are isolated, with no exact exchange available. Allowing one visit of slack on the way (seven runs, about 14,700 steps) gave nothing below 210 or 213.

## What is left

- 24: a round on 7+7+5+4, or groups outside folder 02's family.
- 36: a two-round file on 7 patterns from two such rounds, as in folder 15 (the short weeks of both rounds share a pattern). Adopting this round 1 means rebuilding `v36`, `v36_x2`, `v36_oil_x2` and `v36_vacant`.
- 20: untouched here.

## Files

`v36_oil`, `v24_oil` (`.json`, `.toml`) are the draws. `src/` has the programs, with usage at the top of each. `data/` has the perfect 11-week patterns, the 9-week patterns, spare 36 rounds with nothing off, and lanes for the 24s.

Rebuild 36: `NOLANES=1 pat11 3 2 SEED 60 0.35 3000000 1 0 > runs`, `lanes11 0 < runs > perfect`, `join11 0 SEED 4000 50 < perfect`, `dp` with `ROUND=1`, `order36`, `finish36.py`. Rebuild 24: `mk24.py`, `sym24` (cut each input after the first lane cycle), `orderg`, `finish24.py`. Compile with `c++ -O3 -march=native -std=c++17`.
