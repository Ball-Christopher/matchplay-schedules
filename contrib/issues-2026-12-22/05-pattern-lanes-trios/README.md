# Trios: lane pairs even inside every oil pattern (22 December 2026)

**Solved at 18, 24, 30 and 36 bowlers, and the best possible found at 12.** Every new round has exact season lanes, three patterns
as before, and no couple meeting twice in a pattern. "Visits off" is the sum over bowlers, lane pairs and patterns of visits outside
⌊b/n⌋ to ⌈b/n⌉.

| Bowlers | Patterns now → new | Visits off now → new | Best possible |
|---|---|---|---|
| 12 | 4+4+3 → 3+4+4 | 40 → **27** | 27 (proved by complete enumeration) |
| 18 | 8+5+4 → 7+5+5 | 53 → **0** | 0 |
| 24 | 11+6+6 → 8+8+7 | 24 → **0** | 0 |
| 30 | 14+9+6 → 10+9+10 | 80 → **0** | 0 |
| 36 | 16+10+9 → 12+11+12 | 200 → **0** | 0 |

The other scored measures, now → new (`v12` and `vN_oil` in `3way/` against the files here; `python3 compare.py`):

| Bowlers | Same lane pair next week | Couples in consecutive weeks | Repeated trios | Weeks at spread 2 (worst spread 2 in all) | Mean lane change |
|---|---|---|---|---|---|
| 12 | 10 → 8 | 3 → 0 | 3 → 1 | 3 → 3 | 1.43 → 1.52 |
| 18 | 15 → 1 | 3 → 0 | 3 → 3 | 3 → 4 | 2.08 → 2.26 |
| 24 | 2 → 1 | 0 → 0 | 0 → 1 | 5 → 7 | 2.67 → 2.87 |
| 30 | 5 → 1 | 0 → 0 | 0 → 1 | 7 → 8 | 3.35 → 3.44 |
| 36 | 17 → 1 | 4 → 0 | 0 → 1 | 8 → 10 | 3.93 → 4.15 |

**What got worse:** one repeated trio at 24, 30 and 36 (there was none), 1 to 2 more weeks at spread 2 at 18 to 36, and slightly longer
moves at every size. Positions are balanced as before (never more than one apart).

The files `v12`, `v18`, `v24`, `v30`, `v36` (`.json` and `.toml`) are in the library's format. If they are adopted, the two-round
files that contain the current round 1 (`v12_x2`, `v18_oil_x2` and so on) would need a new round 2, or stay on the old round 1.
The `_oil_lanes` files give up exact season lanes for evener patterns, so these beat them on both counts at 18, 24, 30 and 36
(they had 8, 18, 40 and 69 visits off); at 12, `v12_oil_lanes` still has fewer (24 against 27).

## 24, 30 and 36: one lane pair and three bowlers held still

With n lane pairs, patterns of n, n and n−1 weeks need each bowler on every lane pair once in the long patterns and at most once in the
short one; the season is then exact by itself. The earlier work rotated all n lane pairs, which a parity argument rules out for even n.
Here the rotation has odd order m = n−1:

- bowlers are three classes of m that rotate, plus three fixed bowlers; m lane pairs rotate and one is fixed;
- the two long patterns are one base week developed over m weeks plus one fixed week; the short one is a developed base week;
- in the fixed weeks the three fixed bowlers meet on the fixed lane pair, so that trio always meets twice (the one repeat above).

`search/chain.cpp` finds pattern 1 by annealing, pattern 2 by exact cover (it must meet everything pattern 1 missed), and pattern 3 by exact
cover (exactly the couples met once), with lanes by backtracking and no other trio used twice. Yields on the loaded machine, one core each:
12 designs in 40 s for 24, 17 in 40 s for 30, 21 in 159 s for 36. (`starter.py` is the same model in CP-SAT. It solved 24 in 2 s only with
an extra symmetry of order 3, and that design repeats 15 trios.) `finish.py` picks among the designs in `search/solsN.txt` and
orders the weeks.

This family has nothing for 18 or 12: `exhaust.cpp` lists it completely, even without the lane condition.

## 18: a rotation of order 3, searched exhaustively

Six classes of three bowlers; lane pairs in two tracks of three that rotate. A pattern is some base weeks (developed over 3 weeks) and
some fixed weeks. There are 20,586,960 base weeks with no repeated kind of couple, but only 34 types under the 1,049,760 symmetries.

- **6+6+5 at zero can't be done with this symmetry** (`exhaust18.cpp`, complete, 8 minutes). Only 3 types of even 6-week pattern
  exist, giving 530 pairs, and none leaves an even 5-week pattern. Control: without the lane condition in the 5-week pattern
  the same program finds rounds (it was stopped after more than 5; 12 found).
- For the other splits, `pairs18.cpp` joins every even short pattern with every other: 347 pairs for 7+5+5, 268 for 7+6+4, 3 for 8+5+4,
  none for 8+6+3. (Short patterns made only of fixed weeks were left out, as were 7+7+3 and 8+7+2, so this list isn't complete.)
- `long18.cpp` then searches the long pattern exactly and tests whether the three fit over the season. The first 7+5+5 pair gave
  zero. It was stopped with two pairs finished (the other can't be even), since one solution was enough. All 54 solutions kept come from that first pair and repeat 3 trios.

## 12: exactly 27

1. A clash-free run is at most 4 weeks (`five12.cpp`: 56 choices for a third week, 41 runs of 4, none of 5). So three patterns means 4+4+3.
2. `rounds12.cpp` lists every 4+4+3 round. The first two weeks of the 3-week pattern can be fixed, because any two weeks with no common
   couple look alike; its third week has 5 types. That gives 304 rounds, which are 21 different ones after renaming.
3. `lanes12.py` finds the least visits off with exact season lanes for each type (CP-SAT, all 21 OPTIMAL): 27 for 8 types, then 30, 36, 40, 41 and
   49. Each 4-week pattern has at least 12 on its own, in every type.
4. `best12.cpp` (no solver) lists every laning at 27: 32 of them, from 32 of the 304 rounds, which matches 8 types of 4 rounds. `v12` is the one with the best
   week order, weighing same-lane weeks, consecutive meetings and repeated trios equally. Four same-lane weeks is possible at 27, but with 5 consecutive meetings and 4 repeated trios.

Control: the current `3way/v12.json` is one of the 21 types (`control12.py`). Its groups can't go below 40, as was known.

## Checks

- `compare.py` counts everything from the weeks (couples, clashes, season and pattern lanes, positions) and asserts that the library's
  `tools/polish/metrics.py` gives the same figure within patterns.
- The library's `verify.py`, run on copies: all five OK. The earlier `contrib/pattern-lanes-2026-12-13/trios/check.py` agrees too.
- Not checked: the enumerations for 12 and 18 have controls but no second, separately written program.

## What failed

- Annealing all three patterns at once: stuck 2 to 5 couples short for 24 and 30.
- Swapping the two long patterns by a reflection: impossible, because pattern 3 would need a kind of couple the reflection forbids it.
- For 18, choosing groups first and lanes second: 39, then 30 visits off (7+5+5). Lanes have to be part of the search.

## What is left

- A round for 24, 30 or 36 at zero with no repeated trio. The symmetry used here always repeats the fixed one.
- 18 at zero with fewer than 3 repeated trios: 345 of the 347 pairs for 7+5+5 were never finished (`long18.cpp`, about 100 s a pair on the loaded machine).

## Running it again

    c++ -std=c++17 -O3 -march=native -o chain search/chain.cpp && ./chain 12 1 150 0.3 20000000 100000000 > sols36.txt
    c++ -std=c++17 -O3 -march=native -o rounds12 search/rounds12.cpp && ./rounds12 > d12.txt
    uv run --with ortools --with pynauty python search/lanes12.py d12.txt 100
    c++ -std=c++17 -O3 -march=native -o best12 search/best12.cpp && ./best12 d12.txt 100 100 10 100
    c++ -std=c++17 -O3 -march=native -o pairs18 search/pairs18.cpp && ./pairs18          # writes pairs18.txt
    c++ -std=c++17 -O3 -march=native -o long18 search/long18.cpp && ./long18 pairs18.txt zero18.txt 60
    python3 search/to_json18.py zero18.txt 0 start18.json
    uv run --with numpy python search/finish.py search/sols36.txt v36.json 2500 1        # or start18.json
