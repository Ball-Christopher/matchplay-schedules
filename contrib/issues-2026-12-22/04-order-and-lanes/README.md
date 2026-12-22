# Week order and lanes chosen together

22 December 2026. Issue: "Prefix order searched jointly with lanes" in OPEN_ISSUES.md. The groups are unchanged in every file.

## Result

**40 files improve, and none is worse on any of the measures below.** They are in [draws/](draws/) as JSON and TOML. The biggest gains are in the main trios rounds: with the week order free, 24, 30 and 36 bowlers spend 13, 17 and 23 weeks at meeting spread 2 instead of 19, 23 and 30. Their two-round files also need fewer oil patterns (15 → 12, 20 → 16 and 20 → 17).

- **Meeting spread:** most minus fewest meetings of any two bowlers. The table gives the worst value and the number of weeks at 2 or more.
- **Lane gap:** a bowler's most-used lane pair minus their least-used. The table gives the worst value and the number of bowler-weeks at it. A bigger count at a smaller worst value is an improvement (3w12: 8 at gap 3 became 38 at gap 2).
- **Same lane:** bowlers on the same lane pair two weeks running. **Consecutive:** couples who meet in both of two weeks running. **Walking:** lane pairs moved, added up over the season.

One value in a cell means no change.

| File | spread: worst, weeks | lane gap: worst, bowler-weeks | same lane | consecutive | walking | patterns |
|---|---|---|---|---|---|---|
| `3way/v12` | 2, 3 | 3, 8 → 2, 38 | 8 | 0 | 182 | 3 |
| `3way/v12_x2` | 2, 6 | 3, 9 → 3, 2 | 11 | 5 → 4 | 392 | 6 |
| `3way/v15` | 1, 0 | 2, 26 → 2, 24 | 1 | 0 | 174 → 168 |  |
| `3way/v15_vacant` | 1, 0 | 2, 23 → 2, 19 | 0 | 0 | 166 → 155 |  |
| `3way/v18` | 2, 9 → 2, 8 | 3, 42 → 3, 35 | 12 | 3 | 620 → 612 |  |
| `3way/v18_oil` | 2, 4 | 2, 51 → 2, 42 | 1 | 0 | 650 → 630 | 3 |
| `3way/v18_oil_x2` | 2, 8 | 2, 203 → 2, 168 | 2 | 0 | 1328 | 6 |
| `3way/v18_oil_x2_5pat` | 2, 9 | 3, 11 | 19 | 0 | 1312 → 1288 | 5 |
| `3way/v18_vacant` | 2, 9 → 2, 8 | 3, 16 → 3, 12 | 11 → 8 | 3 | 597 → 586 |  |
| `3way/v18_x2` | 2, 11 → 2, 10 | 3, 76 → 3, 69 | 30 | 4 | 1270 | 8 |
| `3way/v21` | 1, 0 | 2, 64 → 2, 51 | 1 → 0 | 0 | 490 → 482 |  |
| `3way/v21_vacant` | 1, 0 | 2, 67 → 2, 45 | 1 → 0 | 0 | 461 → 457 |  |
| `3way/v24` | 2, 19 → 2, 13 | 3, 62 → 3, 12 | 3 → 0 | 9 → 3 | 1510 |  |
| `3way/v24_vacant` | 2, 20 → 2, 13 | 3, 41 → 3, 12 | 1 → 0 | 17 → 2 | 1485 → 1439 |  |
| `3way/v24_x2` | 2, 24 → 2, 18 | 4, 10 → 4, 1 | 15 → 13 | 11 → 5 | 3118 → 3108 | 15 → 12 |
| `3way/v27` | 1, 0 | 2, 156 → 2, 99 | 0 | 0 | 1112 → 1008 |  |
| `3way/v27_vacant` | 1, 0 | 2, 132 → 2, 92 | 0 | 0 | 1035 → 968 |  |
| `3way/v30` | 2, 23 → 2, 17 | 3, 122 → 3, 58 | 1 | 24 → 5 | 2930 → 2904 |  |
| `3way/v30_vacant` | 2, 26 → 2, 17 | 3, 158 → 3, 57 | 0 | 23 → 5 | 2876 → 2813 |  |
| `3way/v30_x2` | 2, 24 → 2, 18 | 4, 2 → 3, 212 | 7 → 5 | 24 → 5 | 5910 → 5902 | 20 → 16 |
| `3way/v33` | 1, 0 | 2, 251 → 2, 154 | 1 | 0 | 1870 → 1796 |  |
| `3way/v33_vacant` | 1, 0 | 2, 241 → 2, 152 | 1 → 0 | 0 | 1813 → 1734 |  |
| `3way/v36` | 2, 30 → 2, 23 | 3, 275 → 3, 14 | 0 | 24 → 4 | 5182 → 5058 |  |
| `3way/v36_vacant` | 2, 30 → 2, 23 | 3, 254 → 3, 9 | 2 → 0 | 18 → 3 | 5036 → 4907 |  |
| `3way/v36_x2` | 2, 45 → 2, 38 | 4, 39 → 4, 33 | 26 | 25 → 5 | 10198 → 10182 | 20 → 17 |
| `3way/v39` | 1, 0 | 2, 442 → 2, 250 | 0 | 0 | 3082 → 2876 |  |
| `3way/v39_vacant` | 1, 0 | 2, 363 → 2, 213 | 0 | 0 | 2959 → 2887 |  |
| `4way/v20` | 2, 7 | 4, 2 → 3, 34 | 21 | 11 | 660 → 656 |  |
| `4way/v20_oil` | 2, 7 | 4, 2 → 3, 34 | 21 | 11 | 660 → 656 | 4 |
| `4way/v20_oil_lanes` | 2, 7 | 4, 6 → 3, 40 | 14 → 10 | 11 | 704 → 698 | 4 |
| `4way/v20_oil_x2` | 2, 14 | 4, 6 → 4, 3 | 36 | 22 | 1382 → 1378 | 8 |
| `4way/v20_x2` | 2, 14 | 4, 6 → 4, 3 | 36 | 22 | 1382 → 1378 | 8 |
| `4way/v28_vacant` | 1, 0 | 2, 87 → 2, 50 | 6 | 0 | 522 → 512 |  |
| `4way/v32` | 2, 13 | 3, 98 → 3, 48 | 20 | 7 | 2698 → 2634 |  |
| `4way/v32_oil` | 2, 13 | 3, 98 → 3, 48 | 20 | 7 | 2698 → 2634 | 4 |
| `4way/v32_oil_x2` | 2, 26 | 3, 152 → 3, 112 | 29 | 11 | 5554 → 5524 | 8 |
| `4way/v32_vacant` | 2, 13 | 3, 97 → 3, 44 | 18 → 17 | 6 → 5 | 2628 → 2540 | 4 |
| `4way/v32_x2` | 2, 26 | 3, 152 → 3, 112 | 29 | 11 | 5554 → 5524 | 8 |
| `4way/v40` | 1, 0 | 2, 144 → 2, 113 | 0 | 0 | 1620 → 1574 |  |
| `4way/v40_vacant` | 1, 0 | 2, 184 → 2, 106 | 0 | 0 | 1564 → 1524 |  |

Season lanes, repeated groups, positions over the season, clashes in patterns, and lane visits off within the patterns of the oil files (and 3w12, 4w32-vacant) are all as before. In-season positions improve from within 2 to within 1 in `3w18-x2`, `3w24-x2` and `3w30-x2`.

**One figure does rise.** The main two-round files at 18, 24 and 36 list their fewest clash-free runs as patterns. Lane visits off within those runs go 90 → 126, 108 → 115 and 301 → 319 (175 → 98 at 30). The runs are different weeks now, so the figures aren't like for like, but the web page shows them.

## Every one-round file

| Files | State |
|---|---|
| In the table above | Improved. Which parts are proved best is below |
| 3w12-vacant, 3w24-oil, 3w30-oil, 3w36-oil, 4w20-even-lanes, 4w20-vacant, 4w28 | Searched: only walking improved (by 1 to 128), so no file was written |
| 4w12, 4w12-moves, 4w12-vacant, 4w16-vacant | Not searched. Settled for same-lane moves by [issue 10](../10-same-lane-12/README.md) and earlier work |
| 4w12-oil, 4w16, all 24 and 36 in fours | Left to issues 11 and 12, as asked |

### What is proved best for its groups

"Best" here means for any week order and any lanes.

| Measure | Proved best | Not at the bound |
|---|---|---|
| Weeks at the worst spread | 3w24 (13), 3w18-oil (4), 3w30-oil (8), 3w36-oil (10), 4w20, 4w20-oil and 4w20-oil-lanes (7), 4w20-vacant (7), 4w32 and 4w32-oil (13), 4w32-vacant (13); every round with one meeting | 3w12 and 3w12-vacant 3 against 2; 3w18 and 3w18-vacant 8 against 6; 3w24-vacant 13 against 12; 3w24-oil 7 against 6; 3w30 and 3w30-vacant 17 against 15; 3w36 23 against 22; 3w36-vacant 23 against 20; 4w20-even-lanes 9 against 7 |
| Same-lane moves | Every file at 0 | The rest: searched only |
| Consecutive meetings | Every file at 0; 4w20, 4w20-oil and 4w20-oil-lanes: 11 is the least with 7 weeks at spread 2; 4w20-vacant: 8, likewise | The rest: searched only |
| Lane gap, walking | None | All searched only |

No file is proved best on everything at once.

## Which files need rebuilding

- **Two-round files** that start with a changed round 1 were all rebuilt: `3w12`, `3w18`, `3w24`, `3w30`, `3w36`, `4w20` and `4w32` (`-x2`), and `3w18-oil`, `4w20-oil` and `4w32-oil` (`-oil-x2`, and `3w18-oil-x2-5pat`). Take each with its one-round file: round 1 is identical in both, positions included.
- `4w20` = `4w20-oil` and `4w32` = `4w32-oil`, as before, and the same for their two-round files.
- **Vacancy files** stand alone. Those in the table were improved too. In `3w18-vacant`, `3w21-vacant`, `3w24-vacant`, `3w27-vacant`, `3w30-vacant`, `3w33-vacant`, `3w36-vacant`, `3w39-vacant`, `4w40-vacant` another bowler is now the empty slot, so the bowlers are numbered differently. `3w12-vacant` and `4w20-vacant` stay as they are: they no longer match the new week order of `3w12` and `4w20`, but remain valid.
- The two-round files at 15, 21, 27, 33, 39, 28 and 40 don't start with the one-round file, so nothing else changes there.
- Text to revise: `3w12`'s method says it has the best week order for its lanes. It was only the best on the measures weighed then.

## How

1. **Weeks at spread 2, exactly.** In a two-meeting round the spread is 1 only while the weeks so far have no repeat, or the weeks still to come have none. So the fewest weeks at 2 comes from the two largest clash-free sets of weeks with none in common (`bound3.py`). Rounds with three meetings can also be at spread 1 in the middle (`bound4.py`). `dp.cpp` finds the same minimum over all week orders up to 23 weeks.
2. **Order and lanes together** (`joint.cpp`). Annealing over week order, lane swaps and lane names, 0.4 to 5 million moves a second, with every measure held at or below the present file's.
3. **Exact season lanes are the hard part.** Swapping lanes freely almost never gets back to exact for 18 or more bowlers in a two-meeting round. The groups at 24, 30 and 36 have a symmetry of order 8, 5 and 12, so lanes that move with it were used: random exact lanes are drawn first, then the week order is annealed on each. 24 was exact in every try, 36 in 44% and 30 in about 8%.
4. **Two-round files** (`x2.py`, `names.cpp`, `turn18.py`). Round 2 keeps its groups and order. Its bowlers and lane pairs are renamed so the two rounds together have exact lanes and no more groups come back.

## Checks

- [check.py](check.py) was written apart from the search. It recounts every measure for the old and new files, checks the groups are the same (up to renaming in vacancy files and round 2), and runs the library's `verify.py` on a copy with all 40 in place: [all pass](check.txt). Swapping two groups in one file made it fail, as it should.
- `measure.py` counts again, separately from `joint.cpp`.
- `dp.cpp` agrees with the bounds in all ten cases where both were run (12, 18 and 24 in trios with their vacancy files, `3w18-oil`, `3w24-oil`, `4w20` and `4w20-even-lanes`).
- Not checked: a second program for the bounds at 30 and 36, where CP-SAT's answer stands alone.

## Tried without success

- **3w18.** Free lane moves reach 6 weeks at spread 2 with 3 to 10 same-lane moves, but 3 to 6 season visits stay off even. CP-SAT gave no answer on four such orders in 60 s each, which proves nothing. The other exact lanes in the library and its archive gave the same best result as the present ones. Alone, 3w18 can have 15 bowler-weeks at gap 3 rather than 35; this version was taken so that `3w18-x2` is no worse on anything.
- **Lane gap 1 in the one-meeting rounds** (27, 33 and 39). Impossible with the long run of weeks first and lanes that follow the symmetry (`perfect.py`, complete). Not ruled out for other lanes.

## Choices that trade one measure for another (not written)

- `3w30-oil` with its patterns as 10 + 10 + 9: lane gap 1 all season instead of 2, for 9 weeks at spread 2 (now 8), 2 same-lane moves (1) and 1 consecutive meeting (0). `3w36-oil` as 12 + 12 + 11: the same, for 11 weeks (10) and 2 same-lane moves (1).
- `3w24` with lane gap 2 all season: 15 weeks at spread 2 instead of 13, 3 same-lane moves instead of 0 and 5 consecutive meetings instead of 3.

## What is left

- `3w30` and `3w36` are 2 and 1 weeks from their bounds. More random exact lanes would probably close some of that.
- `3w18` at 6 weeks needs new exact lanes.

## Running it again

    c++ -std=c++17 -O3 -march=native -o joint5 joint.cpp        # also dp.cpp, names.cpp
    mkdir -p in out; uv run --with pynauty python symlib.py 3way/v36
    ./sweep.sh                                                  # random exact lanes, order annealed on each
    python3 refine.py 3w36L H; python3 pick.py 3way/v36
    NAMES="400 3e5 4" uv run --with numpy python x2.py 3way/v36 3way/v36_x2
    uv run --with pynauty python check.py

`prep.py` writes the search input for the library's own lanes, `sym.py` and `vacsym.py` for lanes that follow a symmetry. `follow.py`, `five.py` and `twin.py` make the files that share a round 1. `x2write.py` is the library's, limited to one core.
