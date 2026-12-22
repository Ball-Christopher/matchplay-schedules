# Exact lanes, three meetings (22 December 2026)

**Result.** Every one of the nine seasons now has exact lanes: in 13, 14, 20, 23, 25, 26, 37 and 38 bowlers, and in the asymmetric 24, each bowler is on every lane pair exactly 4 times. The regular 24 can't be exact on its 8 lane pairs. It goes from 6 bowlers off to 2 there, and is exact on 7 lane pairs. Weeks and season mixes are unchanged.

## Comparison with the library

Library value, then new value. "Within rounds" is visits outside floor/ceil, added over the three rounds. "Same lane" counts moves where a bowler stays on a lane pair two weeks running, in brackets the most for one bowler. "Unscored again" counts couples that share a lane pair a second time in a round without scoring.

| Season | Bowlers off | Within rounds | Same lane | Repeated groups | Shared lane pairs | Positions | Unscored again |
|---|---|---|---|---|---|---|---|
| 13 in 16 | 2 → **0** | 42 → 33 | 29 (4) → 25 (4) | 0 → 0 | 0 → 0 | 1 → 1 | 15 → 15 |
| 14 in 16 | 1 → **0** | 49 → **52, worse** | 36 (5) → 34 (5) | 0 → 0 | 0 → 0 | 1 → 1 | 19 → 19 |
| 20 regular in 24 | 3 → **0** | 120 → 11 | 42 (5) → 7 (2) | 0 → 0 | 6 → 6 | 1 → 1 | 0 → 0 |
| 23 in 24 | 3 → **0** | 33 → 15 | 24 (4) → 18 (4) | 0 → 0 | 0 → 0 | 1 → 1 | 33 → 33 |
| 24 asymmetric in 24, 6 lane pairs | 6 → **0** | 69 → 9 | 34 (4) → 27 (3) | 0 → 0 | 0 → 0 | 0 → 0 | 36 → 36 |
| 24 regular in 24, 8 lane pairs | 6 → **2** | 108 → 108 | 2 (1) → 1 (1) | 0 → 0 | 0 → 0 | 1 → 1 | 0 → 0 |
| 24 regular in 24, **7 lane pairs** (new) | 6 → **0** | 108 → 45 | 2 (1) → 2 (1) | 0 → 0 | 0 → 0 | 1 → 1 | 0 → 0 |
| 25 in 28 | 1 → **0** | 0 → 0 | 25 (4) → 13 (2) | 0 → 0 | 2 → 2 | 1 → 1 | 25 → 25 |
| 26 in 28 | 1 → **0** | 0 → 0 | 21 (2) → 15 (2) | 0 → 0 | 0 → 0 | 1 → 1 | 36 → 36 |
| 37 in 40 | 12 → **0** | 0 → 0 | 14 (2) → 5 (2) | 1 → 0 | 2 → 0 | 1 → 1 | 43 → **51, worse** |
| 38 in 40 | 8 → **0** | 0 → 0 | 12 (2) → 7 (1) | 0 → 0 | 5 → 0 | 1 → 1 | 35 → **54, worse** |

- The long round is now round 2 for 26 (9 + 10 + 9 weeks) and 38 (13 + 14 + 13). It was round 3.
- **Regular 24 on 8 lane pairs: two versions, a trade-off.** The library's 6 bowlers off miss by one visit on two lane pairs each (12 visits out). The new file also has 12 visits out, all on two bowlers: bowler 3 never plays lane pair 4 and bowler 15 never plays lane pair 3.
- **Regular 24 on 7 lane pairs** uses different groups: the mixed-week round `hybrid/files/v24_0-1-7_mixed.json` three times. Two weeks in each round mix trios and foursomes.

## What is forced

- Weeks = 4 × lane pairs in every season except the 24 on 7 or 8, so exact means exactly 4 visits everywhere.
- **Regular 24 on 8 lane pairs: at least 12 visits out, for any groups.** Each of the three trio weeks fills every lane pair, so a lane pair hosts 9 + 4x bowlers over the season. Exact needs 72. The nearest totals are 73 (one over) and 69 (three short), and overs must equal shorts, so the best is six lane pairs at 73 and two at 69. Both files reach that. One bowler off is not ruled out: that bowler would miss two lane pairs completely and visit the other six 4 times. A few minutes of matching found nothing below 2.

## How

1. **An extra week that fixes the lanes (26, 37, 38; `extra_week.py`, `extra37.py`).** The library's 40-bowler season has 39 weeks on 10 lane pairs with exact lanes, so each bowler has 4 visits to nine lane pairs and 3 to one. Each lane pair is short by exactly four bowlers. So one more week, with everyone on the lane pair they are short on, makes every count 4. Leave out two or three bowlers, put the extra week in one round, and let CP-SAT choose who scores in that round so that every couple meets once and the mixes agree. The same holds for 28 bowlers in 27 weeks and 16 in 15. It gives lanes that are exact inside every round too.
2. **Match the rounds (20, 23, 24, 25; `match3.cpp`).** First collect lane layouts of each round that are as even as possible on their own. Then rename bowlers within their class (same mix in that round), and lane pairs of whole rounds, by annealing until the season counts are exact. Renaming moves two bowlers, where a lane swap moves about eight, so it is a much easier search. 20 needed one extra check: choose layouts whose lane totals can add up. Issue 16's agent found the same method independently for two meetings.
3. **Anneal lanes and names together (13, 14; `lanes3.cpp`).** Their first two rounds are the 16-bowler round less 2 or 3 bowlers, which gets no closer than 8 visits out on its own. Two of 120 restarts solved 14, and one of 57 longer ones solved 13.
4. **Polish (`polish.py`).** `lanes3` again at low temperature, with season counts weighted highest, for same-lane moves and lanes within rounds.

Speed on the shared machine: about 17 million renames a second in `match3`, 2.6 million moves a second in `lanes3`.

## Checks

- `measure.py`, written separately from the searches, and the library's `check_multi.py` both pass all 11 files: every couple once per round, one season mix, everyone once a week.
- Positive control for the matcher: it finds exact names for the 40-bowler season. That run started from the exact names, so it is a weak control. Every published result was checked from its file.

## Tried, without success

- **First temperatures.** The first annealer was frozen: a lane swap cost about 64 against a starting temperature of 4. Lane swaps alone, even at sensible temperatures, stopped at 8 to 12 visits out for 13 and 14, and 24 or more for the rest.
- **37 and 38 by matching.** With the library's layouts, 316 matchings for 38 got no lower than 16 visits out, the library's own figure. The number of misplaced visits fell by a factor of about 3 in frequency for each 2 fewer, so exact would have taken roughly a million tries.
- **Two-lane moves (`pair2.cpp`).** Score all 4,096 or 8,192 ways to swap two lane pairs week by week and draw one, about 21,000 moves a second. From random starts it stopped at 7 to 12 visits out per round, no better than single swaps.
- **The extra week for 13, 14 and 25.** 13 and 14: none of the 1,680 and 360 choices from the library's 16-bowler season can be scored fairly. 25: none found among 9,828 choices from the 28-bowler season, but 6,261 were skipped without a proof because a bowler had two 2-way nights in the other rounds. Other 28-bowler seasons were not tried.

## Left

- 14: 52 visits out within rounds against 49. Three exact solutions were polished.
- 24 on 8 lane pairs: whether 1 bowler off exists.

## Files

`v*.json` are the seasons (format in `check_multi.py`). To rerun: `mkdir tmp`, compile `lanes3.cpp` and `match3.cpp` into `tmp/` with `c++ -O3 -march=native -std=c++17`, and write the search input with `run3.text(json)`. `extra_week.py` and `extra37.py` need OR-Tools.
