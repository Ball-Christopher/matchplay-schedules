# 36 bowlers in 13 weeks, 1/2/10: exact lanes (23 December 2026)

**Solved.** A new season on 11 lane pairs has nobody off, and is no worse than the library file on anything measured. There is also an exact season on 10 lane pairs, which is the fewest possible.

| Measure | Library, 11 lane pairs | [New, 11](v36_1-2-10_mixed_11lanes.json) | [New, 10](v36_1-2-10_mixed_10lanes.json) | Library, uniform, 12 |
|---|---:|---:|---:|---:|
| Bowlers off | 3 | **0** | **0** | 11 |
| Visits out of place | 6 | **0** | **0** | 25 |
| Most visits to one pair | 2 | 2 | 2 | 3 |
| Wrapped lane pairs | 7 | **3** | **2** | 7 |
| Same-lane weeks | 0 | 0 | 0 | 2 |
| Couples meeting two weeks running | 0 | 0 | 0 | 0 |
| Position spread | 1 | 1 | 1 | 1 |
| Mean lane change | 3.63 | **3.17** | **3.12** | 4.13 |
| Largest gap in lane visits during the season | 2 | 2 | 2 | 3 |

- **The 11-pair file can replace `hybrid/files/v36_1-2-10_mixed.json`.**
- **The 10-pair file is an extra option**, for a centre with ten lane pairs.
- **The weeks look different.** The library season has nine weeks of fours, three of fours and trios, and one of 2-way matches only. The new ones have twelve weeks of 7 fours, 2 trios and one 2-way match,
  and one week of 6 fours and 6 matches. So in each of the twelve ordinary weeks two bowlers play a 2-way match, and six bowlers are in trios.
- **Ten is the fewest lane pairs.** On nine, every pair would need four bowlers every week, which leaves no room for trios.
- **Two wraps is the fewest on ten.** The season has 90 fours, 24 trios and 18 matches, 132 groups for 130 places.
- **Three wraps on 11 isn't proved the fewest.** See below.

## What changed

The groups were the problem, not the lane search. The earlier searches fixed nine weeks of fours, three of trios and fours and one of doubles, found groups, then looked for lanes.
`pt.cpp` can estimate how many lane layouts there are at each cost. For the library groups the count falls so fast that an exact one is unlikely to exist: of the order of one chance in a thousand.
That is a rough estimate, extending a curve from cost 5 down to 0, not a proof. It says longer runs on those groups weren't worth it, so I ran none.

Changing the kinds of week makes a symmetry of order 12 possible:

- **Bowlers:** three sets of 12. **Weeks:** twelve that move round and one that stays. **Lane pairs:** orbits of 6 + 3 + 2, 6 + 3 + 1 + 1, or 6 + 3 + 1 on ten.
- The counts force the kinds of week. If twelve weeks are alike and one is different, only 7 fours + 2 trios + 1 match, and 6 fours + 6 matches, add up to 90 fours, 24 trios and 18 matches.
- Each element of order two puts 18 couples in the kept week, which has only 42. That leaves two groups of order 12, the cyclic and the dicyclic, with one such element each. The others have three or seven.
- Only one base week has to be found, covering 49 kinds of couple once each. `g12.cpp` anneals it. Then it tries every lane layout with the symmetry, which takes well under a second.
- A lane layout is exact when 33 numbers are right (30 on ten lane pairs), instead of 396.

With the dicyclic group, one core finds a set of groups about every three minutes. The 23 sets whose layouts were all counted, at least 20 of them different after renaming:

| Lane pairs | Sets with exact lanes | Exact layouts with the symmetry |
|---|---:|---:|
| 10 | 23 of 23 | 346 |
| 11 | 9 of 23 | 62 |

Five earlier sets came from a version that stopped at the first exact layout on 11 lane pairs. Four of them had one.

## Polishing

- **Week order and lane-pair names:** `walk.c` from issue 21, fewest same-lane weeks first, then least walking. The order is exact for given names; the names are the best found.
- **Wraps:** the symmetry gives three. `kept.py` lays the week of 6 fours and 6 matches again in every way that stays exact. On ten lane pairs that reached two.
- **On 11 lane pairs, one or two wraps are possible** with exact lanes, but the best I found then has one bowler on the same lane pair two weeks running. The library file has none, so that would be a trade and I didn't write a file.
  Freeing up to six of the 13 weeks at once doesn't fix it in the two one-wrap seasons tried (`lns.py`, every choice infeasible).
- **Positions:** `tools/positions.py`.

## A second route to ten lane pairs

`z12.cpp` keeps all the 2-way matches in one week: six weeks of 6 fours + 4 trios, six of 9 fours, one of 18 matches. It finds groups in a few seconds, also with a symmetry of order 12.
Lanes without any symmetry were then exact for all 12 sets tried, in 1 to 26 seconds each (`pt.cpp`). These seasons need at least 8 wraps, so the file above is better.
An example is in `keep/doubles_week_*`.

## Checks

- Both files pass `hybrid/verify.py`, `check.py` (written for this, no shared code) and `score.py` from issue 11. All three agree.
- `check.py --damage` swaps two groups' lane pairs, and two bowlers. Both are caught in every file.
- `count.py` counts the exact layouts of one set of groups in a different way and gets the same 0, 10 and 17 (6+3+2, 6+3+1+1, and ten lane pairs) as `g12.cpp`.
- `pt.cpp`'s estimate was checked on 15 bowlers in five weeks, where all 7,962,624 layouts can be counted: every figure agrees to 0.01 (natural log).
- **A planted control wasn't needed**, because the lane search is complete for each set of groups and finds real exact layouts.
- **Not checked:** the website build, `tools/polish/metrics.py`, and whether the estimate for the library groups holds at cost 0.

## Tried without success

In `failed/`. All three aimed at ten lane pairs with all the matches in one week.

- `lab10.cpp`: groups with a symmetry of order three that keeps every week. No design on 12 points in about 11,400 runs; the best missed by 4.
- `des.cpp`: symmetries of order three and six. One minute each, best costs 16 and 8.
- `resplit.py`: the library's groups, and the uniform file's, can't be split into weeks that fit ten lane pairs (CP-SAT, infeasible in under a second).

## Speed

`g12.cpp` 25 million moves a second, about 1,400 runs a set of groups. `pt.cpp` about 25 million moves a second.

## Files

- `keep/`: the two seasons with lanes, the 23 base weeks, the library groups used for the estimate, and the second route's example. `run.txt` has the commands and the text formats.
