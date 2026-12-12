# Seasons built from one-meeting rounds (13 December 2026)

A round in which every couple meets once is one oil pattern. So L rounds give L meetings per couple on L patterns,
the fewest possible. This folder compares such seasons with the library for 11–40 bowlers and 2 or 3 meetings
([TABLE.md](TABLE.md), from `tabulate.py`) and holds the season files. `check_multi.py` checks them all.

**Answer.**
- **2 meetings: yes.** Built seasons win on weeks and on patterns at every size where the library takes v−1 weeks (or v, less one bowler) on
  three patterns: 11, 12, 17, 18, 23, 24, 29, 30, 35 and 36. At 24 it is 16 or 17 weeks on 2 patterns against 23 on 3.
  Where the library repeats a one-meeting round (2 patterns already), they save weeks wherever foursomes replace trios (14, 20, 21, 26,
  32, 33, 38) and tie where that round is already fours (15, 16, 27, 28, 39, 40). Sizes 13, 19, 22, 25, 31, 34 and 37 had no
  2-meeting file.
- **3 meetings: never on weeks, always on patterns.** The library's 4-way round takes v−1 weeks, the minimum for 3 meetings in
  groups of at most four. Three rounds take 1 week more at 23, 24, 35 and 36, 2 more at 19, 20, 31 and 32, and 4 more at 11 and
  12, but use 3 patterns instead of 4. At 27, 28, 39 and 40 three fours rounds take 27 or 39 weeks on 3 patterns,
  the minimum on both counts. The library had no 3-meeting file for those sizes.

**The trade-off.** Against a pure trio season the saving comes from foursomes, so the format is a different one.
A 16-week season for 24 is fourteen 4-way weeks and two 3-way weeks. Keeping it nearly all trios saves almost nothing
(22 weeks of 0/20/2 against 23), and 1/8/0 twice for 18 is a week longer than the library.
Against the library's 4-way rounds the format barely changes. Each built pattern also runs as long as a whole round (8 to 14 weeks from 20 bowlers up, mostly), where the
4-way oil files change after 4 to 9. One gain is free: couple counts never differ by more than 1 after
any week, so a season can stop at any point. The library's λ = 2 and 3 rounds reach a difference of 2.

## Season-fair seasons: one week over the minimum

For 13, 14, 25, 26, 37 and 38 bowlers (16, 28 or 40 less 2 or 3), the one-meeting fours round without those bowlers
lasts (V−1)/3 weeks, the shortest any round can be at these sizes, but a few bowlers get a different mix: the 2 (or 6) who play a 2-way match.
Those rounds can still be used if the last round makes it up. It is an asymmetric round one week longer, with the
scoring nights chosen so that exactly those bowlers get one 1-opponent night fewer (`season_fair.py`, `rescore.py`).
Everyone then has the same mix over the season, though not inside each round. L rounds take L(V−1)/3 + 1 weeks,
one over the minimum. Repeating the shortest fair round takes L(V−1)/3 + L.
A season stopped after round 1 leaves those bowlers with a different mix.

## New one-meeting rounds

- **31 bowlers in 11 weeks, mix 0/3/8, exact on 8 lane pairs** (`v31_11w_0-3-8_asym`). The library needed 12. Eleven is the
  minimum: ten weeks would need everyone in a full foursome every week, and 31 is not divisible by 4.
- **32 bowlers in 11 weeks, mix 0/2/9, exact on 8 lane pairs, no wrapped lanes** (`v32_11w_0-2-9_asym`). The library has 1/0/10 with 8
  wrapped lanes. Here everyone is in a foursome every week, and nobody has a one-opponent night.

Both come from `hybrid/files/v32_1-0-10.json` (`from32.py`). Its 2-way week already seats two matches on each lane pair. Each such
four also scores a second 2-way matching, taken out of two earlier foursomes. For 31, one bowler leaves and
the partner joins the match on the same lane pair. No lane changes, so the balance carries over.

## Lane balance over several rounds

- **Exact is impossible for two or three rounds of 24 in 8 weeks (0/1/7) on 8 lane pairs, and of 36 in 12 weeks
  (0/1/11) on 12.** A trio week fills every lane pair, so over L rounds each lane pair gets 3L + 4x visits. Exact
  lanes need 24L (or 36L). The difference, 21L (or 33L), is L mod 4, so L must be a multiple of 4. With two rounds every lane pair
  misses its total by at least 2 visits, so 8 lane pairs give at least 16 visits out of place.
- The asymmetric 24 in 8 weeks and 36 in 12 (all foursomes, on 6 and 9 lane pairs) have no such obstruction.
- **Single rounds that are not exact can be exact over two:** 23 (3 off), 24 (4 off) and 34 (6 off) asymmetric, and 33 in 12 weeks (5 off). 15 and 16 in fours become exact over three.
- **Three rounds that share every lane pair equally:** 36 bowlers for 36 weeks on 9 lane pairs, each bowler 4 times on every
  lane pair and 9 times in every position (`v36_36w_0-3-33_asym`). The same holds on lanes for 35.

## A regular 14 in 11 weeks

`v14_11w_2-3-6` gives two meetings on 2 patterns (5 + 6 weeks) in plain 2-, 3- and 4-way groups. The library takes 14 weeks. The two
rounds were annealed together with only the season mix fixed (`joint.py`). Two bowlers have round mixes 1/0/4 then
1/3/2, the other twelve 0/2/3 then 2/1/3. It is the shortest regular season on 2 patterns with one mix for everyone: 10 weeks
would be two 5-week rounds with everyone on 1/0/4 in both, and that round is impossible for 14 (`hybrid/README.md`). One bowler is off on 4 lane
pairs, the best for these groups (CP-SAT, `lanes_cp.py`). One couple plays its 2-way match twice.

## Mixed lengths

Any two one-meeting rounds of a size make a 2-pattern season, so the length can be chosen. The library's 24-bowler hybrids give
every total from 16 to 28 weeks. Built here, all exact on 8 lane pairs except the first: 16 weeks (0/2/14, 8 off), 17 (0/5/12), 18
(0/8/10), 20 (0/14/6, an 11-week trio round and a 9-week round) and 22 (0/20/2). For a league that wants every bowler exact, 17 weeks is the best of these.

## Shortest seasons built

**2 meetings, 2 patterns: weeks** (mix of nights scoring 1/2/3 opponents)

| v | library weeks/patterns | regular groups | asymmetric, where shorter |
|--:|---|---|---|
| 11 | 11/3 | - | **10** (0/10/0, 3 lanes, exact) |
| 12 | 11/3 | **10** (0/8/2, 4 lanes, exact) |  |
| 13 | - | - | **11** (2/5/4, 4 lanes, exact, season-fair) |
| 14 | 14/2 | **11** (2/3/6, 4 lanes, 1 off, season-fair) | **11** (1/5/5, 4 lanes, exact, season-fair) |
| 17 | 17/3 | - | **14** (0/10/4, 5 lanes, exact) |
| 18 | 17/3 | **16** (2/10/4, 6 lanes, exact) | **14** (0/8/6, 5 lanes, exact) |
| 19 | - | - | **14** (0/6/8, 5 lanes, exact) |
| 20 | 20/2 | **16** (2/6/8, 6 lanes, exact) | **14** (2/0/12, 5 lanes, exact) |
| 21 | 20/2 | **16** (0/8/8, 7 lanes, exact) |  |
| 22 | - | **18** (6/0/12, 6 lanes, 8 off) | **16** (0/6/10, 7 lanes, exact) |
| 23 | 23/3 | **22** (8/6/8, 9 lanes, exact) | **16** (0/4/12, 6 lanes, exact) |
| 24 | 23/3 | **16** (0/2/14, 8 lanes, 8 off) | **16** (0/2/14, 6 lanes, exact) |
| 25 | - | - | **19** (1/7/11, 7 lanes, exact, season-fair) |
| 26 | 26/2 | **20** (2/6/12, 9 lanes, exact) | **19** (1/5/13, 7 lanes, exact, season-fair) |
| 29 | 29/3 | **28** (8/12/8, 10 lanes, 2 off) | **22** (2/6/14, 8 lanes, exact) |
| 30 | 29/3 | **22** (2/4/16, 8 lanes, exact) |  |
| 31 | - | - | **22** (0/6/16, 8 lanes, exact) |
| 32 | 32/2 | **22** (2/0/20, 8 lanes, exact) |  |
| 33 | 32/2 | **24** (0/8/16, 10 lanes, exact) |  |
| 34 | - | **26** (6/0/20, 10 lanes, exact) | **24** (0/6/18, 10 lanes, exact) |
| 35 | 35/3 | **30** (8/6/16, 11 lanes, exact) | **24** (0/4/20, 9 lanes, exact) |
| 36 | 35/3 | **24** (0/2/22, 12 lanes, 22 off) | **24** (0/2/22, 9 lanes, exact) |
| 37 | - | **34** (12/6/16, 12 lanes, 4 off) | **27** (1/7/19, 10 lanes, exact, season-fair) |
| 38 | 38/2 | - | **27** (1/5/21, 10 lanes, exact, season-fair) |

**3 meetings, 3 patterns: weeks** (mix of nights scoring 1/2/3 opponents)

| v | library weeks/patterns | regular groups | asymmetric, where shorter |
|--:|---|---|---|
| 11 | 11/11 | - | **15** (0/15/0, 3 lanes, exact) |
| 12 | 11/11 | **15** (0/12/3, 4 lanes, exact) |  |
| 13 | - | - | **16** (2/8/6, 4 lanes, 2 off, season-fair) |
| 14 | - | - | **16** (1/7/8, 4 lanes, 1 off, season-fair) |
| 15 | - | **15** (0/3/12, 4 lanes, exact) |  |
| 16 | - | **15** (0/0/15, 4 lanes, exact) |  |
| 17 | - | - | **21** (0/15/6, 5 lanes, exact) |
| 18 | - | **24** (9/3/12, 5 lanes, exact) | **21** (0/12/9, 5 lanes, exact) |
| 19 | 19/4 | - | **21** (0/9/12, 5 lanes, exact) |
| 20 | 19/4 | **24** (3/9/12, 6 lanes, 3 off) | **21** (3/0/18, 5 lanes, exact) |
| 21 | - | **24** (0/12/12, 7 lanes, exact) |  |
| 22 | - | **27** (9/0/18, 6 lanes, exact) | **24** (0/9/15, 7 lanes, exact) |
| 23 | 23/4 | **33** (12/9/12, 9 lanes, exact) | **24** (0/6/18, 6 lanes, 3 off) |
| 24 | 23/4 | **24** (0/3/21, 8 lanes, 6 off) |  |
| 25 | - | - | **28** (2/8/18, 7 lanes, 1 off, season-fair) |
| 26 | - | **30** (3/9/18, 9 lanes, exact) | **28** (1/7/20, 7 lanes, 1 off, season-fair) |
| 27 | - | **27** (0/3/24, 7 lanes, exact) |  |
| 28 | - | **27** (0/0/27, 7 lanes, exact) |  |
| 29 | - | - | **33** (3/9/21, 8 lanes, exact) |
| 30 | - | **33** (3/6/24, 8 lanes, exact) |  |
| 31 | 31/4 | - | **33** (0/9/24, 8 lanes, exact) |
| 32 | 31/4 | **33** (3/0/30, 8 lanes, exact) |  |
| 33 | - | **36** (0/12/24, 10 lanes, exact) |  |
| 34 | - | **39** (9/0/30, 10 lanes, exact) | **36** (0/9/27, 10 lanes, exact) |
| 35 | 35/4 | - | **36** (0/6/30, 9 lanes, exact) |
| 36 | 35/4 | - | **36** (0/3/33, 9 lanes, exact) |
| 37 | - | - | **40** (1/10/29, 10 lanes, 12 off, season-fair) |
| 38 | - | - | **40** (1/7/32, 10 lanes, 8 off, season-fair) |
| 39 | - | **39** (0/3/36, 10 lanes, exact) |  |
| 40 | - | **39** (0/0/39, 10 lanes, exact) |  |

"Off" counts bowlers who miss floor(weeks/lane pairs) or ceil(weeks/lane pairs) on some lane pair. Positions are within one of even for
every bowler and group size, after every round as well as over the season. Where one round's own lanes are exact, counts are usually exact after each round too;
[RESULTS.md](RESULTS.md) lists every file. "Library weeks/patterns" for 11 and 12 with 3 meetings counts patterns with no repeats; the
library file uses 4 patterns with 27 repeats.
Rounds for 11, 13, 14, 17, 18, 19, 20 (regular), 26 (regular), 34 (regular) and 37 (regular) come from the neighbouring
folders of this search; `rounds` in each file gives its sources.

## Bounds

- Two meetings on 2 patterns, or three on 3, force every block to be a complete one-meeting round. So such a season is at
  least L times the shortest one-meeting round, and never below L·⌈(v−1)/3⌉.
- A round also needs one week more than (v−1)/3 when that is a whole number and v is not divisible by 4, since
  everyone would be in a full foursome every week. With that, L times the smallest possible round is reached at 15, 16, 19, 20, 22,
  23, 24, 27, 28, 31, 32, 34, 35, 36, 39 and 40, and missed by one week at 13, 14, 25, 26, 37 and 38.
- At 21, 29, 30 and 33 the rounds are the shortest the library could prove, so repeating them is optimal among seasons of
  rounds that are fair on their own.

## Not found

- Exact lanes: 18 in 18 weeks (2 off after about 700 million moves), 22 in 18 (8 off), regular 36 in 26 on 9 lane pairs (8 off), 24 in 24 (6 off on 6 lane pairs, and 6 on 8, where exact is impossible), 20 in 24 regular (3 off), 23 in 24 (3 off), and the 3-round season-fair files (1 to 12 off; their
  weeks are an exact multiple of the lane pairs, which leaves no slack).
- Regular season-fair 13 in 19 weeks for 3 meetings (6/9/4, rounds of 6 + 6 + 7; nine sets of week shapes annealed, lowest error score 14,
  where 0 is a schedule). 17 in 15 weeks, 23 in 17 and 26 in 19 pass the counting conditions (`season_counts.py`) but were not searched.

## Files

| Script | Use |
|---|---|
| `check_multi.py` | the checker; format in its docstring |
| `tabulate.py`, `summary.py`, `best.py` | TABLE.md, RESULTS.md and the tables above |
| `season_counts.py` | counting conditions for regular seasons with one season mix |
| `build_season.py`, `season.cpp` | join rounds: relabelling by matching, or annealing when the rounds' own lanes do not fit |
| `sym_season.py`, `symsa.cpp` | the same lane layout in every round under a relabelling of order L |
| `tri_match.py` | three exact layouts joined by a 3-dimensional matching; `NEAR=1` gives the fewest off |
| `season_fair.py`, `rescore.py`, `fair3.sh` | season-fair seasons from V−2 and V−3 |
| `joint.py`, `joint.cpp`, `finish_joint.py`, `lanes_cp.py` | regular rounds annealed together, then lanes |
| `from32.py` | the new 31 and 32 draws |
| `make_all.py`, `extra.py` | batch runs |
| `rounds/` | unfair and compensating rounds, and the 31 and 32 draws in the library's asymmetric format |

The scripts read `TMP_OUT` (scratch folder), `SEASON_BIN`, `SYMSA_BIN` and `JOINT_BIN` (compiled `*.cpp`) from the environment. `season_fair.py`,
`tri_match.py`, `from32.py` and `lanes_cp.py` need OR-tools.
