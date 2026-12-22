# Even lanes within each round, two- and three-meeting seasons (22 December 2026)

**Result: 23 of the library's 116 season files get better, with nothing worse that ranks above it.** Visits out within rounds fall from 723 to 428 over the two-meeting files and from 747 to 413 over the three-meeting ones.
[TABLE.md](TABLE.md) has every file and measure. New files are in `draws/`, with the library's names.

"Out" = visits outside floor to ceiling of weeks / lane pairs. "Off" = bowlers with such a visit. Old values are the library's files after issue 17's.

| Season (bowlers, weeks, mix) | Lane pairs | Bowlers off, season | Visits out within rounds | Same lane pair two weeks running |
|---|---:|---|---|---|
| 36 24w 0-2-22 | 12 | 22 → **17** | 272 → **174** | 2 → **0** |
| 33 36w 0-12-24 | 10 | 0 | 99 → **19** | 3 → **0** |
| 18 24w 3-15-6 | 6 | 6 → **0** | 82 → **0** | 32 → **5** |
| 24 16w 0-2-14 | 8 | 8 → **7** | 80 → **72** | 2 |
| 34 36w 0-9-27 asymmetric | 10 | 0 | 72 → **27** | 6 → **0** |
| 24 17w 0-5-12 | 8 | 0 | 67 → **36** | 1 → **0** |
| 14 18w 3-9-6 asymmetric | 4 | 0 | 63 → **0** | 42 → **7** |
| 16 15w 0-0-15 | 4 | 0 | 63 | 50 → **48** |
| 18 18w 2-16-0 | 6 | 2 → **0** | 54 → **0** | 18 → **3** |
| 34 24w 0-6-18 asymmetric | 10 | 0 | 48 → **17** | 4 → **0** |
| 24 24w 0-3-21 7lanes | 7 | 0 | 45 → **42** | 2 → **0** |
| 15 15w 0-3-12 | 4 | 0 | 42 → **40** | 38 → **36** |
| 36 26w 4-0-22 | 9 | 8 → **0** | 42 → **0** | 21 → **7** |
| 33 24w 0-8-16 | 10 | 0 | 36 → **12** | 4 → **0** |
| 22 27w 9-0-18 | 6 | 0 | 32 → **0** | 28 → **5** |
| 18 27w 3-24-0 | 6 | 0 | 21 → **0** | 12 → **1** |
| 14 11w 1-5-5 asymmetric | 4 | 0 | 18 → **17** | 16 → **13** |
| 13 11w 2-5-4 asymmetric | 4 | 0 | 13 | 17 → **12** |
| 24 16w 0-2-14 asymmetric | 6 | 0 | 12 → **6** | 15 → 18, worse |
| 20 24w 3-9-12 | 6 | 0 | 11 → **5** | 7 → **4** |
| 23 16w 0-4-12 asymmetric | 6 | 0 | 10 | 14 → **8** |
| 24 24w 0-3-21 asymmetric | 6 | 0 | 9 | 27 |
| 14 12w 2-6-4 asymmetric | 4 | 1 → **0** | 0 | 10 → **4** |

- **Exact season lanes for four more seasons:** 18 bowlers in 24 weeks (6 off), 18 in 18 (2 off), 14 asymmetric in 12 (1 off) and 36 in 26 (8 off).
  These rounds are also even on their own. 14 in 12 also loses its one repeated 2-way match.
- 24 in 16 goes from 8 bowlers off to 7, and 36 in 24 from 22 to 17. Neither can be exact on its lane pairs.
- Wraps, repeated groups, position spread, couples that share a lane pair again without scoring and the season mix are never worse.

24 asymmetric in 24 weeks changes only in the most same-lane moves for one bowler, 3 to 2.

**What got worse**
- 24 asymmetric in 16 weeks: same-lane moves 15 → 18, for 12 → 6 visits out within rounds. It uses another published round (`e-lanes/v24_8w_0-1-7_asym`, the one in the three-meeting file).
  With its own groups it can only go from 15 to 12 same-lane moves, at 12 out: `options/v24_16w_0-2-14_asym_published-groups.json`.
- 15 in 15: same-lane moves 38 → 36, but the most for one bowler goes from 5 to 6.
- The bowlers with a visit out inside the rounds rise by one in 13 in 11 weeks and in 24 on 7 lane pairs.
- Mean distance walked is up in most files, by at most 0.25 lane pairs a week. It isn't ranked, and fewer same-lane moves push it up.

## Two options on fewer lane pairs

Same weeks and season mix, but the round has mixed weeks (`hybrid/files/*_mixed.json`), not uniform ones.

| Season | Library | Option |
|---|---|---|
| 24 in 16, 0/2/14 | 8 lane pairs, 8 off, 80 out within rounds | **7 lane pairs, 0 off, 28 out**, no same-lane moves |
| 36 in 24, 0/2/22 | 12 lane pairs, 22 off, 272 out within rounds | **10 lane pairs, 0 off, 12 out**, 1 same-lane move |

`options/v24_16w_0-2-14_7lanes.json` and `options/v36_24w_0-2-22_10lanes.json`.

## Why some files can't reach 0

Lowest possible visits out within the rounds. All are for the groups in the new file, under any renaming of bowlers and any lanes, except the week-shape line.

| Season | New | Proved minimum | How |
|---|---:|---:|---|
| 24 in 17 (0/5/12) | 36 | **36** | `minover.cpp`: the 0/1/7 round needs 36 on 8 lane pairs |
| 24 in 16 (0/2/14), 8 lane pairs | 72 | **72** | same round twice |
| 24 in 24 (0/3/21), 8 lane pairs | 108 (library) | **108** | same round three times |
| 36 in 24 (0/2/22), 12 lane pairs | 174 | 92 | same program: 46 a round. The gap is open |
| 16 in 15 | 63 | **63** with exact season lanes (54 without) | `join3.cpp`, all layouts and joins |
| 15 in 15 | 40 | 36 | `join3.cpp`. 36 is reached with exact lanes, but every draw found repeats groups |
| 14 asymmetric in 11 | 17 | **17** with exact season lanes | `pol.sh`, `list.txt` | polishing from the best solution so far, and the files searched first |
| `join2.cpp`, all layouts and joins |
| 13 asymmetric in 11 | 13 | **13** with exact season lanes | same |
| 14 regular in 11 | 22 (library) | **22** with exact season lanes | issue 16 |
| 23 asymmetric in 16 and 24 | 10 and 15 | **10 and 15** | `colpart.cpp`: 5 a round |
| 24 asymmetric in 16 and 24 | 6 and 9 | **6 and 9** | same: 3 a round. The two-meeting file's old groups need 6 a round |

- **Week shapes alone** (`bound.py`) forbid 0 only for the uniform 0/1/7 round (at least 12) and the uniform 0/1/11 round (at least 18): a trio week fills every lane pair, so lane totals are 3 + 4x and
  never a multiple of the bowlers. `minover.cpp` sharpens that: it finds the fewest bowlers a lane pair can miss when it gets a trio and q foursomes, then shares the foursomes out in the best way.
- **No proof** for 33 and 34 bowlers, 20 in 24, 24 on 7 lane pairs, and 13 and 14 in 16. Their figures are the best found.

## Method

`rounds.cpp` takes any season file (through `prep.py`). It keeps each round's groups, and chooses lanes, week order inside a round and the bowlers' names in later rounds.
Names only change inside classes with the same round mix, so couple counts and the season mix can't move.

1. **Pool.** Anneal each round alone many times from random lanes and keep the most even layouts.
2. **Match.** Pick layouts whose lane totals can add up to an even season, then anneal the names and whole-round lane renamings until the season is even.
3. **Polish.** Anneal everything together at low temperature, with season lanes first, then repeats, lanes within rounds and same-lane moves.

The old files were annealed for season lanes and then re-laid for same-lane moves, so their rounds were never aimed at. Taken alone, a round that can reach 0 usually does so in most restarts.

`match2.cpp` is for two-meeting seasons with little slack (36 in 26). Each bowler's extra visits in a round are a set of lane pairs, and the season is exact when both sets are disjoint
(or complementary). For one lane renaming that is a perfect matching of bowlers. It climbs over renamings with random kicks. This generalises issue 16's `match22` and `match29`.

`finish.py` picks the best season found that is worse than the library on nothing ranked above lanes within rounds. `write.py` assigns positions, as even as possible after every week.

## Speed

On a machine with a load of 60 to 150: `rounds` makes 5 to 8 million moves a CPU second. Every score is incremental. `join2` tests 433,000 joins for one total in seconds.
With kicks, `match2` solves 1,375 of 1,776 starts for 29 bowlers, against 1,349 of 25,257 without. For 36 it found exact seasons at a rate of roughly one a CPU minute.

## Checks

- `measure.py` was written separately from the search, and the library's `check_multi.py` separately from both. Both pass all 26 files, and they agree on bowlers off, wraps and positions.
- `rounds` compares its running score with a full recount after every restart, and stops on a difference. There was none.
- Positive controls: `match2` finds exact seasons for the already solved 29-bowler season. `minover`, `colpart` and `join2` give the same least values as the annealing wherever both reached them (24 regular: 36; 24 asymmetric: 6 and 3; 23: 5).
- `small.cpp`, which tries every layout with no pruning, gives 18 and 12 for one round of 16 and 15, as `join3` does.
- Issue 16's `same_groups.py` confirms the published groups for 36 in 26 and 18 in 18. The others keep them by construction.
- Two bowlers swapped in a finished file: `measure.py` rejects it.
- Not checked: the website build, and the exact programs have no second implementation.

## Not improved, or left out

- 14 regular in 11 and 23 in 24 are already at their proved minimum within rounds, with no fewer same-lane moves found. 13 and 14 in 16 weeks stay at 33 and 52: runs with fewer lost exact season lanes.
- 24 in 24 on 8 lane pairs was not searched: 108 is the minimum, and issue 17 has a version with 2 bowlers off.
- Files already at 0 were not searched, except 14 in 12 for its season lanes. 37 and 38 bowlers with two meetings belong to issue 18.

## Left to try

- 202 of the two-meeting total is 37 in 34 weeks, which was left to issue 18.
- **36 in 24 on 12 lane pairs** holds most of what is left that is not proved (174 against a bound of 92). The option on 10 lane pairs avoids it.
- The same tool on the files already at 0, for same-lane moves only.

## Files

| File | Use |
|---|---|
| `rounds.cpp`, `prep.py`, `wave.sh` | the general tool, its input, and the settings used. Pool, names and polish; `SOL=` restarts from a solution, `LAYS=` from `match2` |
| `match2.cpp` | exact two-meeting seasons by matching. Needs `../16-lanes-two-meeting/lay.h` and its `season_in.py` for input |
| `join2.cpp`, `join3.cpp`, `small.cpp` | complete searches on 4 lane pairs |
| `minover.cpp`, `colpart.cpp`, `bound.py` | bounds for one round (`bound.py` needs OR-Tools) |
| `join.py`, `write.py`, `finish.py`, `measure.py`, `table.py` | join rounds, write, choose, check, compare. `old.jsonl` holds the library's values |

To rerun one file: `mkdir tmp`, `c++ -O3 -march=native -std=c++17 rounds.cpp -o tmp/rounds`, `python3 prep.py SEASON.json tmp/NAME.txt`,
`sh wave.sh NAME 150 15 1`, `python3 finish.py NAME`.
