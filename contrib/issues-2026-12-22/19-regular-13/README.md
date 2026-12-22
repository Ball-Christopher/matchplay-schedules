# Regular 13 in 19 weeks, three meetings (22 December 2026)

**Solved, and 19 weeks is the shortest possible.** Thirteen bowlers, three one-meeting rounds of 6 + 6 + 7 weeks, every couple once in each round.
Every bowler has six 2-way, nine 3-way and four 4-way weeks (6/9/4). Lanes are exact over the season in all three versions.

| Measure | **5 lane pairs** | 4 lane pairs | 6 lane pairs |
|---|--:|--:|--:|
| Bowlers off over the season | 0 | 0 | 0 |
| Visits out of place within rounds | 0 | 6 | 26 |
| Same lane pair two weeks running (most for one bowler) | 0 (0) | 8 (2) | 0 (0) |
| Lane pairs shared by two 2-way matches | 2 | 15 (forced) | 0 |
| Repeated groups | 0 | 0 | 0 |
| Position spread, season / after a round | 0 / 1 | 0 / 1 | 0 / 1 |
| File | [v13_19w_6-9-4](v13_19w_6-9-4.json) | [_4lanes](v13_19w_6-9-4_4lanes.json) | [_6lanes](v13_19w_6-9-4_6lanes.json) |

The 5-lane file is the one to use. The 4-lane file has the fewest lane pairs: 19 weeks hold 91 groups, so 4 × 19 = 76 places leave exactly 15 to share.

**Against the library.** `hybrid/seasons/` has no regular three-meeting season for 13. The only regular way was the 9-week round
`v13_6-3-0_mixed` three times: 27 weeks, 18/9/0, 104 repeated groups. The asymmetric files are shorter, 16 and 18 weeks, because not every couple on a lane pair
scores. They have 19 to 29 same-lane moves on 4 lane pairs.

**The catch.** The mix is equal over the season, not inside a round. In the 5-lane file bowlers have 1 to 3 4-way weeks in round 1, 0 to 2 in rounds 2 and 3.
No 19-week season can have three rounds that are each fair (nobody can have the same whole number of fours when 13 bowlers share 3, 6 or 4 foursomes).

## Why it was easy in the end

In a round of w weeks a bowler meets 12 opponents. If they have k foursome weeks, they must have 12 − w − 2k trio weeks and 2w − 12 + k pair weeks.
So **one number per bowler, k, fixes the whole mix**. Three rounds make a fair season exactly when bowlers can be renamed so that the three k's
add up to 4 for everyone. Each round can be found alone, which takes well under a second of annealing. The earlier search annealed all 19 weeks together.

## Counting (`counts.py`, `shorter.py`)

- 19 weeks: 6/9/4 is the only mix that makes whole groups. That is 39 pairs, 39 trios and 13 foursomes.
- Week shapes (pairs/trios/fours): 0/3/1, 1/1/2, 2/3/0, 3/1/1, 5/1/0. Every week has at least one trio.
- Rounds need at least 5 weeks. The splits of 19 and the foursomes in each round that survive counting:

| Split | Foursomes per round | Result |
|---|---|---|
| 5 + 5 + 9 | none: two 5-week rounds need 16 foursomes, there are 13 | impossible |
| 6 + 6 + 7 | 3, 6, 4 | **solved**; three combinations of k-lists fit |
| 5 + 6 + 8 | 8, 3, 2 | rounds of all three kinds found and their k-lists fit, so seasons exist; none laid out |
| 6 + 6 + 7 | 6, 6, 1 | undecided: no 7-week round with 1 foursome found |
| 5 + 7 + 7 | 8, 1, 4 | undecided for the same reason |

- **Shorter than 19 is impossible**, with or without one-meeting rounds. A bowler needs 36 meetings, so at least 12 weeks. For 12 to 18 weeks, either no mix gives
  whole groups (13, 15) or the one mix that does (0/0/12, 0/6/8, 0/12/4, 6/3/8, 0/18/0) can't be split into legal weeks. For example 6/3/8 in 17 weeks has 13 trios,
  and 17 weeks need 17. Positive control: the same program allows 19 weeks, with 42 sets of week shapes.

## Rounds found (`one.cpp`, `sweep.py`)

About 55 million proposed moves per processor second. "Found" is successes out of restarts at 1 million moves (4 million where marked).

| Weeks, foursomes | Sets of shapes with a round | Found | Fours per bowler (13 values, sorted) |
|---|---|---|---|
| 5, 8 | the only one | 1000 of 1000 (4M) | 2222222333333 |
| 6, 3 | the only one | 577 of 1000 (4M) | 0000111111222 |
| 6, 6 | 1 of 7: 1/1/2 ×2, 2/3/0 ×2, 3/1/1 ×2 | 175 of 1000 | 0222222222222 or 1112222222223 |
| 7, 4 | 3 of 7 | 26, 5 and 1 of 1000 | 0011111122222 or 0111111112222 |
| 7, 1 | 0 of 2 | 0 of 1000 each | |
| 8, 2 | 1 of 4 | 4 of 1000 | 0000011111111 |

Sets with no round found are undecided, not ruled out. Four of the 6-week, 6-foursome sets had 1,000 longer runs and never got below an error of 4; two had 100 runs only.

## Lanes (`lay.py`, `polish.py`)

`lay.py` picks three rounds at random, renames them so the k's add to 4, and runs issue 17's `lanes3` on lanes, week order and names together (names only
move between bowlers with the same k in that round). Exact season lanes came on the first try. `polish.py` is a copy of issue 17's `run3.py`, for restarts from the best file.
For 5 lane pairs I kept to the 7-week round with only two 5/1/0 weeks, since each such week forces one shared lane pair there.

## Checks

- The library's `check_multi.py`: ALL VALID for the three files.
- Issue 17's `measure.py`, which shares no code with `check_multi.py` or `lanes3`, agrees on validity and gives the measures above.
- Negative control: swapping two bowlers in week 1 makes both checkers report faults.
- Not checked: the website build, and whether 4 lane pairs can do better than 6 and 8.

## Rerun

    mkdir tmp; c++ -O3 -march=native -std=c++17 one.cpp -o tmp/one; c++ -O3 -march=native -std=c++17 ../17-lanes-three-meeting/lanes3.cpp -o tmp/lanes3
    python3 counts.py; python3 sweep.py 1000 1000000 2
    RELABEL=1 SPLIT=6+6+7 DIST=0111111112222 python3 lay.py 5 5 60 10000000 2 out.json
