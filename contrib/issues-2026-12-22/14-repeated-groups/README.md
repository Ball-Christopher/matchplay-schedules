# Trios oil files on the new round 1s (issue 14)

22 December 2026. The new round 1s are `v12, v18, v24, v30, v36` in `../05-pattern-lanes-trios/`. Every draw here
starts with that round unchanged: same weeks, lane pairs and positions. This also covers issue 07 (`3way/v36_oil_x2`).

"Visits off" counts how far each bowler's visits to each lane pair, within one oil pattern, fall outside an even share.
A "pattern" is a run of weeks in which no couple meets twice.

## Result

**All five two-round files and the 12 with a vacancy are ready in `draws/` (JSON and TOML).** No trio from round 1
bowls together again in round 2 in any of them. At 18 to 36, lanes are perfectly even within every pattern.
The cost at 18 to 36 is one more oil pattern: 6, where the library files have 5.

Library file, then new draw:

| | 12_x2 | 18_oil_x2 | 24_oil_x2 | 30_oil_x2 | 36_oil_x2 |
|---|---|---|---|---|---|
| Oil patterns | 6, 6 (fewest) | 5, **6** | 5, **6** (fewest) | 5, **6** (fewest) | 5, **6** |
| Visits off within patterns | 64, 51 (fewest) | 128, 0 | 199, 0 | 339, 0 | 977, 0 |
| Round-1 trios again in round 2 | 0, 0 | 3, 0 | 13, 0 | 12, 0 | 22, 0 |
| Trios repeated, whole season | 6, 4 | 6, 6 | 19, 2 | 12, 2 | 29, 2 |
| Same lane pair next week | 12, 11 | 46, 2 | 19, 1 | 30, 1 | 55, 1 |
| Couples in consecutive weeks | 5, 5 | 5, 0 | 2, 0 | 0, 0 | 4, 0 |
| Lane pairs walked | 388, **392** | 1234, **1328** | 2982, 2972 | 5856, 5678 | 10042, 9794 |
| Mean lane change | 1.54, **1.56** | 2.08, **2.24** | 2.76, 2.75 | 3.42, 3.32 | 4.04, 3.94 |
| Sum of weekly spreads | 26, 26 | 39, **40** | 57, 57 | 72, 72 | 92, 88 |
| Weeks at spread 2 | 6, 6 | 7, **8** | 13, 13 | 16, 16 | 24, 20 |
| Worst running lane gap | 3, 3 | 4, 2 | 4, 2 | 4, 2 | 4, 2 |
| Worst running position gap | 1, 1 | 2, 1 | 2, 1 | 2, 1 | 1, 1 |

Bold is worse than the library file. In all ten files every couple meets 4 times, season lanes and positions are
exact, the worst spread is 2 and no couple meets twice on a pattern. "Fewest" means proved with the new round 1.
The 6 trios still repeated at 18 are 3 inside round 1 and 3 inside round 2.

### 18 with five patterns: both versions

Five is the fewest possible at 18, and it costs lane evenness, so both are here.

| | library | `v18_oil_x2_5pat` | `v18_oil_x2` |
|---|---|---|---|
| Oil patterns | 5 (8+5+6+7+8) | 5 (7+5+7+7+8) | 6 (7+5+5+5+5+7) |
| Visits off within patterns | 128 | 12 | 0 |
| Round-1 trios again | 3 | 0 | 0 |
| Trios repeated, whole season | 6 | 3 | 6 |
| Same lane pair next week | 46 | 19 | 2 |
| Couples in consecutive weeks | 5 | 0 | 0 |
| Lane pairs walked | 1234 | 1312 | 1328 |
| Mean lane change | 2.08 | 2.21 | 2.24 |
| Sum of weekly spreads / weeks at 2 | 39 / 7 | 41 / 9 | 40 / 8 |
| Worst running lane gap | 4 | 3 | 2 |
| Worst running position gap | 2 (one week) | 2 (one week, 4 bowlers) | 1 |

Of the 12 visits off, 5 are in the shared 7-week pattern, which is the fewest possible there. The other 7 are in the
last (8-week) pattern; whether those can be reduced is open. A position gap of 2 cannot be avoided with five patterns.

### 12 with one slot empty (`v12_vacant`)

The new 12 with bowler 1's slot empty; bowler 12 takes number 1's place in the numbering. All 12 choices were compared.

| | library | new |
|---|---|---|
| Visits off within patterns | 50 | 20 |
| Repeat meetings on a pattern | 13 | 0 |
| Same lane pair next week | 8 | 6 |
| Couples in consecutive weeks | 4 | 0 |
| Trios repeated | 1 | 1 |
| Couples left as a pair twice | 2 | 0 |
| Sum of weekly spreads / weeks at 2 | 17 / 7 | 13 / 3 |
| Mean lane change | 1.55 | 1.51 |
| Empty slot on the same pair next week | 4 | 2 |
| Empty slot, weeks per lane pair | 3, 3, 2, 3 | 3, 3, 2, 3 |
| Worst running lane / position gap | 3 / 1 | 3 / 1 |

Better or equal on every measure. The library file names no patterns, so 4+4+3 was assumed for it.

## Fewest patterns

The new rounds have three patterns each. Round 2 can save one only if some of its weeks share round 1's last pattern.

- **24: 6 is the minimum.** 1,089 weeks could join the last pattern, but no two of them together. One is not enough:
  round 2 would then be 1 + 11 + 11, and that single week would have to be made of two perfect matchings, which
  cannot contain a trio. With none, 23 weeks do not fit in two patterns of at most 11.
- **30: 6 is the minimum.** No week can join: bowlers 28, 29 and 30 have no free trio. 29 weeks do not fit in 14 + 14.
- **18: 5 is the minimum and is reached.** Exactly one pair of weeks can join, so round 2 is 2 + 7 + 8.
- **36: 5 works for the groups, but no finished draw was found.** `partial/v36_five_patterns.json` (12+11+14+16+17)
  has every couple meeting equally, no clash on a pattern, no round-1 trio again and 4 repeats inside round 2. Its season
  lanes are not exact: 9 bowlers are each 1 visit off. Its patterns are 206 visits off, against 977 in the library file and
  0 in the 6-pattern draw.
  Fewer than five is impossible: round 1's last pattern and round 2 make 47 weeks, and no pattern can pass 17.
- **12: 6 is the minimum and is reached.** The 51 visits off are also the fewest: 27 in round 1 plus at least 24 in
  any round 2.

## Method

- **Six patterns (18 to 36):** round 2 is the new round again with the bowlers renamed, its patterns reordered, and lane
  pairs renamed within each pattern. That keeps every pattern even. `sa.cpp` chooses the names, order and lanes; the
  first week is chosen so that positions can stay within 1.
- **12:** the 304 rounds listed in the 05 folder were each tried as round 2.
- **18, five patterns:** the forced pair of weeks, then a 7-week and an 8-week part built with a threefold symmetry
  (`sym18.cpp`) and laid evenly (`lane18.cpp`). `even18.py` and `sa.cpp` combine them, and `lns.py` repairs the season
  lanes by solving a few weeks at a time exactly.
- `finish.py` sets positions and writes the files.

Speed: `embed.cpp` (complete renaming search on bitmasks) runs about 100 million nodes a second, 12 times its first
version with the same counts. `sa.cpp` scores moves incrementally, about 4 million a second. The bitmask `trade.cpp`,
which rebuilds weeks from the same couples, is about 60 times faster than its first version.

## Checks

- `check_library.py`: the library's `verify.py` in a temporary copy passes all 7 draws, and JSON and TOML agree. A
  deliberately damaged copy is reported.
- `compare.py`: every measure recounted from the weeks alone, with the 09 folder's code. Round 1 matches row for row.
- `vacant12.py`: the vacancy figures; three of them also match the library's `tools/polish/metrics.py`.
- `check_join.py`: a second program (CP-SAT) confirms which weeks can join at 18, 24, 30 and 36, with the library's old
  24 and 30 as controls. `check_five18.py` does the same for the 5 visits off.
- Not checked by a second program: the 12's minimum of 51.

## What failed

- 36 with five patterns: season lanes stopped at 9 to 12 visits off in every lane search (annealing at several weights, exact
  repair of 3 to 6 weeks at a time, and 4 minutes of CP-SAT asking only for exact season lanes, which ended undecided).
  This does not show it is impossible. The groups come from `gen36e.cpp` (ninefold symmetry) and `trade.cpp`.
- 18 with five patterns and every pattern but the shared one perfectly even: about 3,800 combinations of parts were
  tried and the best left season lanes 1 visit off. Not a complete search.
- Changing names and lanes in one search froze. Naming first and laying lanes afterwards worked.

## The old round 1s

Stopped when the target changed. `old-round1/3way_v18_oil_x2.json` keeps the old 18 round 1 and five patterns: round-1
trios again 3 to 0, same lane 46 to 34, visits off 128 to 126. The total of repeated trios stays 6. With the old round 1s
and round 2's groups only renamed, the fewest round-1 trios again are 2 at 18, 2 at 24, 0 at 30 and 9 at 36 (complete
searches).

## Left to do

The one worth trying is exact season lanes for the five-pattern 36, starting from other group designs rather than more
searching on this one. It would give a five-pattern option beside the 6-pattern file, as at 18.

## Files

- `draws/`: the finished files. `partial/`: the unfinished 36, not for use. `old-round1/`: the old 18.
- Programs that made the draws: `six.py`, `six.sh`, `many.sh`, `relane.py` (six patterns); `src12.py`, `run12.sh`, `more12.sh` (12);
  `sym18.cpp`, `lane18.cpp`, `even18.py`, `lns.py` (18, five); `sa.cpp`, `finish.py`, `fin.sh` (all).
- Programs for 36 with five patterns: `pairs36.cpp`, `gen36.cpp`, `ftypes36.py`, `embed.cpp`, `emb36.py`, `gen36e.cpp`,
  `d36.py`, `trade.cpp`, `five36.sh`, `exact36.py`, `walk.py`.
- `inputs/`: starting files these need. They read and write a `tmp/` folder, so make one and copy `inputs/` into it.
  Compile the C++ with `g++ -O3 -march=native`.
