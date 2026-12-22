# 33 and 34 bowlers in 12 weeks on nine lane pairs: both solved (22 December 2026)

Every couple scores exactly once, everyone has the same mix, and lanes are exact. Nine is the fewest lane pairs possible for either size (33 / 4 and 34 / 4 round up to 9).

| | 33: library | 33: **new** | 34: library | 34: **new** |
|---|---:|---:|---:|---:|
| File | `hybrid/files/v33_0-4-8_mixed` | [`v33_12w_0-4-8.json`](v33_12w_0-4-8.json) | `asymmetric/draws/v34_12w_0-3-9` | [`v34_12w_0-3-9.json`](v34_12w_0-3-9.json) |
| Format | hybrid | asymmetric | asymmetric | asymmetric |
| Nights scoring 1/2/3 | 0/4/8 | 0/4/8 | 0/3/9 | 0/3/9 |
| Lane pairs | 10 | **9** | 10 | **9** |
| Bowlers off season lanes | 5 | **0** | 6 | **0** |
| Visits out | 10 | **0** | 16 | **0** |
| Same-lane moves (most for one bowler) | 1 (1) | 1 (1) | 1 (1) | 2 (1), one worse |
| Position spread | 1 | 1 | 1 | 1 |
| Meetings in a group that don't score | 0 | 12 (worse) | 3 | 15 (worse) |
| Couples sharing a lane pair more than once | 0 | 12 (worse) | 3 | 12 (worse) |
| Mean lane pairs walked a week | 3.64 | 3.35 | 3.64 | 3.26 |

- **The unscored meetings can't be avoided on nine lane pairs with these mixes.** 33 needs three trios and six fours every week: 45 couples, 540 over the season against 528 to score. 34 needs two trios and seven fours: 48, so 576 against 561. The surplus is exactly 12 and 15.
- The 33 hybrid stays the only 12-week draw where everyone in a group scores, so it is worth keeping. A regular hybrid needs ten lane pairs.
- The week order is the best possible for these groups and lanes, over all their exact lane layouts (9 for 33, 3 for 34).

## The library's ten-lane groups can't have exact lanes

Settled completely. The 110 groups split into 12 weeks on ten lane pairs in 48 ways ([`weekings.cpp`](weekings.cpp)). For each one, every season a single lane pair could have was listed (10,380 to 13,104 of them), and no ten that share no group cover the season. All 48 searches finished, 5.4 billion nodes in all ([`col33.log`](col33.log)).

The 34-bowler ten-lane draw is the same groups with bowler 34 added, and its lanes include those of the first 33, so it can't be exact either. Other groups on ten lane pairs were not searched, since nine now works.

## How they were found

**Counting first.** Nine groups a week leaves 33 with 4+4+4+4+4+4+3+3+3 or 4x7+3+2, and 34 with 4x7+3+3 or 4x8+2. Nothing rules out nine lane pairs. If no week has a two-person group, all that is needed is that every couple shares a lane pair at least once and nobody is in more than four trios (33) or three (34). Each bowler then has exactly as many surplus meetings as there are nights left to score two. The scoring couples followed at once from CP-SAT.

**Symmetry of order nine on bowlers and weeks together.** `actions.py` lists the ways a small group can act and `covan.c` anneals the base weeks, counting the kinds of couple not yet covered. About 20 to 60 million moves were enough. Earlier work changed the 36-bowler covering a few groups at a time and stopped at 526 of 528 and 557 of 561.

| | Group | Bowlers | Weeks | Kinds of couple | Runs that cover everything |
|---|---|---|---|---:|---|
| 33, 0/4/8 | Z9 | 9+9+9+3+3 | 9+3 | 62 | about 1 in 100 |
| 34, 0/3/9 | Z3 x Z3 | 9+9+9+3+3+1 | 9+3 | 67 | about 1 in 30 |

The cyclic group fails for 34: several hundred runs all stopped at least one kind (nine couples) short. Z3 x Z3 worked on its first long run.

**Lanes.** `col.cpp` lists every season one lane pair could have (every bowler once or twice; about 4,700 to 9,200 of them), then covers the groups with nine disjoint ones. It settles a set of groups in 3 to 30 seconds. Annealing alone stopped two or more visits short.
- 33: eight different 0/4/8 covers searched completely, one with exact lanes.
- 34: 189 different covers searched completely (most are variations of a few under a smaller symmetry), three with exact lanes. The one saved needs 2 same-lane moves, the other two 5. The exact ones came from breaking the order-nine symmetry down to order three.

## Checks

- `contrib/asymmetric-2026-12-02/check_asym.py` passes both files.
- [`check.py`](check.py), written separately, passes both and made the table above. It rejects 200 of 200 copies of each with two bowlers swapped.
- `col.cpp` controls: it finds exact lanes for the two new files, confirmed by both checkers. With the published draw's five off bowlers excused, its list for ten lane pairs contains all ten of the published lane seasons. A full cover search on that relaxed case hit its limit of 400 million nodes, so the ten-lane cover step has no complete positive control of its own.
- `covan.c` came within one kind of couple on the known 36-bowler covering's symmetry in short runs but didn't reproduce it.
- Not checked: the website build and `tools/polish/metrics.py`.

## Tried without success

- 33 with mix 1/2/9: six different covers of every couple were found. Three can be scored, but none of those has exact lanes, and the one with exact lanes can't be scored 1/2/9.
- 34 with mix 1/1/10 (A4 symmetry): four covers, none scorable. Bowlers without a two-person night need two repeated couples in one foursome, which `covd.c` adds to the score. No draw from it.
- 34 by adding a bowler to one trio a week of a 33 cover: 32 of 33 opponents at best over eight covers.

## Files

`actions.py`, `layout.py` (from `../22-hybrid-38/`), `covan.c`: groups. `expand.py`, `sub.py`: full weeks, and starts with less symmetry. `score.py`: scoring couples. `col.cpp`, `lanemany.py`: lanes. `mk.py`, `weekings.cpp`: every split of a season's groups into weeks. `finish.py`: week order, positions and the JSON. `groups_33.txt` and `groups_34.txt` the full groups, and `col33.log` the 48 ten-lane results.

```
clang -O3 -march=native -o covan covan.c -lm;  clang++ -O3 -march=native -o col col.cpp
python3 actions.py 33 A z9;  ALL=1 ./covan cfgs/33A_z9_20.txt 26 150 0.4 0.1 8 out
python3 actions.py 34 A z3z3; ALL=1 ./covan cfgs/34A_z3z3_7871.txt 1 40 0.4 0.12 3 out
```
Speed on the busy machine: 5 to 10 million annealing moves a second, 2 to 4 million lane nodes a second.
