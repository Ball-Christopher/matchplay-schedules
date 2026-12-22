# Two-round and vacancy files for the new 36 and 24 oil rounds

22 December 2026. Round 1 everywhere is `../v36_oil` or `../v24_oil`, unchanged seat for seat.

**All four files are ready: `v36_oil_x2`, `v24_oil_x2`, `v36_vacant` and `v24_vacant` (JSON and TOML).**
`v24_vacant` goes with the oil round. It should not overwrite the library's `4way/v24_vacant` while plain `v24` stays (see below).

Bold is worse than the library file. "Visits off" counts lane-pair visits outside an even share within one oil pattern.

## Two rounds

| | 36 library | 36 library, 7 patterns | 36 new | 24 library | 24 new |
|---|---|---|---|---|---|
| Oil patterns | 8 | 7 | 7 | 8 | 8 |
| Visits off | 432 | 162 | 0 | 596 | 426 |
| Same lane pair next week | 10 | 10 | 0 | 65 | 44 |
| Couples in consecutive weeks | 17 | 14 | 0 | 6 | 0 |
| Repeated foursomes, whole season | 0 | 0 | 0 | 6 | 0 |
| Round-1 foursomes again in round 2 | 0 | 0 | 0 | 0 | 0 |
| Weeks at spread 2 (worst spread is 2) | 32 | 38 | **38** | 18 | **20** |
| Sum of weekly spreads | 100 | 106 | **106** | 62 | **64** |
| Lane pairs walked | 7614 | 7972 | **8176** | 2340 | **2386** |
| Mean lane change | 3.07 | 3.21 | **3.29** | 2.17 | **2.21** |
| Worst running lane gap | 3 | 3 | 3 | 4 | 4 |
| Bowler-weeks with a lane gap of 3 or more | 100 | 167 | 22 | 311 | 129 |
| Worst running position gap | 1 | 1 | 1 | 2 | 1 |

Season lanes and positions are exact and no couple meets twice on a pattern in any of them.
Patterns: 36 is 11+11+11+4+11+11+11; 24 is 5+6+6+6+6+6+6+5 with 27+62+62+62+62+62+62+27 visits off.

## One slot empty

| | 35 library | 35 new | 23 library `v24_vacant` | 23 library `v24_even_vacant` | 23 new |
|---|---|---|---|---|---|
| Bowler removed | | 7 | | | 4 |
| Worst spread | 2 | 2 | 3 | 2 | 2 |
| Weeks at spread 2 / 3 | 16 / 0 | **19** / 0 | 5 / 12 | 15 / 0 | 10 / 0 |
| Sum of weekly spreads | 50 | **53** | 51 | 37 | 32 |
| Same lane pair next week | 5 | 0 | 12 | 8 | **19** |
| Couples in consecutive weeks | 8 | 0 | 36 | 26 | 0 |
| Worst running lane gap | 3 | 2 | 4 | 2 | **4** (equal to `v24_vacant`) |
| Bowler-weeks with a lane gap of 3 or more | 22 | 0 | 35 | 0 | **71** |
| Lane pairs walked | 3632 | **3843** | 1154 | 1119 | 1115 |
| Fewest oil patterns in this order | 4 | 4 | 18 | 14 | 4 |
| Visits off within patterns | none stored | 0 | none stored | none stored | 204 |
| Empty slot on the same pair next week | 0 | 0 | 3 | 3 | 3 |

Season lanes and positions are exact, no foursome repeats, and the empty slot visits each lane pair 3 or 4 times in all five.
All 36 and all 24 choices of empty slot were compared (`src/vac.py`). Lanes were not re-laid. The files store their
oil patterns in `blocks`, which the library's 35 and 23 files do not have.

## Does the 24 oil round beat plain `v24` or `v24_even`?

No, neither. It is better on spread, consecutive couples, walking and patterns, but worse on lanes.

| | `v24` | `v24_even` | `v24_oil` new |
|---|---|---|---|
| Worst spread | 3 | 2 | 2 |
| Sum of weekly spreads | 48 | 38 | 32 |
| Weeks at spread 2 / 3 | 8 / 9 | 16 / 0 | 10 / 0 |
| Couples in consecutive weeks | 42 | 31 | 0 |
| Same lane pair next week | 14 | 10 | **22** |
| Worst running lane gap | 4 | 2 | **4** (equal to `v24`) |
| Bowler-weeks with a lane gap of 3 or more | 70 | 0 | **78** |
| Lane pairs walked | 1186 | 1180 | 1162 |
| Fewest oil patterns in this order | 18 | 16 | 4 |

Season lanes and positions are exact and no foursome repeats in all three.

## Method

Round 2 is round 1 with its weeks in reverse order and its bowlers and lane pairs renamed (`src/two.cpp`, annealing).
Reversing and renaming change no same-lane, consecutive-week, spread or visits-off figure inside the round. The search
only has to choose names so that season lanes are exact, no foursome returns, the join is clean, and positions carry on
evenly from round 1. At 36 the two short ends must also share no couple, and give every bowler four different lane pairs.
All six runs met every hard condition at once; the chosen names are in `data/`. More walking weight or other seeds could
save a little walking. Nothing here is claimed to be the least possible, except zeros.

## Checks

`python3 src/check.py` (output in `data/check_output.txt`): the library's `verify.py` on a temporary copy passes all four;
a damaged copy of each fails. It confirms round 1 seat for seat, that each vacancy file is the round with two numbers
swapped, and recounts every figure above from the weeks. Visits off were also recounted by separate code.
`build_pages.py` was not run.

`src/build.py` writes the files: `build.py vac`, `build.py x2 36 data/v36_round2.txt rev`, `build.py x2 24 data/v24_round2.txt rev`.
