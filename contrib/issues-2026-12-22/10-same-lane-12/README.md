# Same lane pair two weeks running, 12 bowlers in fours

22 December 2026. Issue: line 29 of OPEN_ISSUES.md.

## Result

**Settled for all four files.** For 12 bowlers, staying on a lane pair and meeting the same people two weeks running trade off one for one. At every change of week:

> bowlers who stay on their lane pair + couples who meet in both weeks ≥ 6 (≥ 5 with one slot empty)

This holds for any groups, lanes and order. `4w12` and `4w12-vacant` already sit exactly on this limit. `4w12-oil` and `4w12-x2` did not, and better files are here.

| File | Now: stays / couples | Fewest stays with no more couples meeting in consecutive weeks | Fewest stays at any number of couples | Draws |
|---|---|---|---|---|
| `4w12` | 27 / 33 | **27** (proved: 60 − 33) | **24**, with 36 couples | `v12_24same_36meet` |
| `4w12-vacant`, empty slot always on pair 3 | 30 / 20 | **30** (proved: 50 − 20) | **30** | none needed |
| `4w12-vacant`, empty slot free to move | 30 / 20 | **30** | **20**, with 31 couples | `v12_vacant_24same_26meet`, `v12_vacant_20same_31meet` |
| `4w12-oil` | 37 / 33 | **27** (proved: 60 − 33) | **23**, with 39 couples | `v12_oil_27same_33meet`, `v12_oil_24same_39meet`, `v12_oil_33same_30meet` |
| `4w12-x2` | 57 / 72 | **54** (proved: 126 − 72) | **51** with the current round 1 (75 couples); **48** with a new round 1 (78) | `v12_x2_54same_72meet`, `v12_x2_51same_75meet`, `v12_x2_newround1_48same_78meet` |

Every draw keeps its file's groups (round 2 of the two-round files is renamed). The minima cover **all** groups, not only the published ones.

Conditions on the last figures: every couple meets equally often, season lanes as good as now, running lane gap at most 4, and
- `4w12`, `4w12-vacant`, `4w12-x2`: running prefix spread at most 2.
- `4w12-oil`: 4 patterns of 3+3+3+2 weeks with 27 repeat meetings, the fewest possible.

They also rest on the published classification of the resolvable 2-(12,4,3) designs (exactly five, Morales and Velarde 2001). The one-for-one limit, and so the middle column, doesn't.

### Every measure, before and after

Positions over the season are balanced in every draw. Walking rises when fewer bowlers stay put.

| | bowlers off | worst prefix spread | running lane gap | groups repeated | **same lane pair** | couples, consecutive weeks | walking | running position gap | repeats on a pattern | lane visits off within patterns |
|---|---|---|---|---|---|---|---|---|---|---|
| `4w12` now | 1 | 2 | 4 | 0 | **27** | 33 | 124 | 1 | | |
| 24same_36meet | 1 | 2 | 4 | 0 | **24** | 36 | 128 | 1 | | |
| `4w12-vacant` now | 0 | 2 | 4 | 0 | **30** | 20 | 100 | 1 | | |
| 24same_26meet | 0 | 2 | 4 | 0 | **24** | 26 | 113 | 1 | | |
| 20same_31meet | 0 | 2 | 4 | 0 | **20** | 31 | 117 | 1 | | |
| `4w12-oil` now | 1 | 3 | 4 | 0 | **37** | 33 | 114 | 1 | 27 | 67 |
| oil_27same_33meet | 1 | 3 | 3 | 0 | **27** | 33 | 124 | 1 | 27 | 57 |
| oil_33same_30meet | 1 | 3 | 4 | 0 | **33** | 30 | 114 | 1 | 27 | 60 |
| oil_24same_39meet | 1 | 3 | 3 | 0 | **24** | 39 | 126 | 1 | 27 | 57 |
| `4w12-x2` now | 0 | 2 | 4 | 0 | **57** | 72 | 260 | 2 | | |
| x2_54same_72meet | 0 | 2 | 4 | 0 | **54** | 72 | 264 | 2 | | |
| x2_51same_75meet | 0 | 2 | 4 | 0 | **51** | 75 | 268 | 2 | | |
| x2_newround1_48same_78meet | 0 | 2 | 4 | 0 | **48** | 78 | 272 | 2 | | |

Prefix spreads are the same week by week as in the current files. The oil draws keep the same four patterns with the two-week one first.

### What to use

- **`4w12-oil`: take `v12_oil_27same_33meet`.** Only walking gets worse (114 → 124), and that is the tie-break. `v12_oil_33same_30meet` is no worse on anything, walking included, but only gets to 33.
- **`4w12-x2`: take `v12_x2_54same_72meet`.** Only walking gets worse (260 → 264). Round 1 is `4w12` unchanged.
- **`4w12`, and the rest: a choice.** METHODS 18 ranks same-lane moves above couples meeting in consecutive weeks, so 24 / 36 ranks higher. It is a straight swap, 3 fewer stays for 3 more couples. The polisher charges about 6 for each, which is why it stopped at 27. Taking it means `4w12-x2` should take the 48 / 78 draw, which starts with it.
- **`4w12-vacant`: leave it** if the short group should stay on one lane pair. Under the conditions above, no draw that does so has fewer than 30.

## Why the limit holds

Take two weeks running. For the group on a lane pair in the first week, let *a* be how many stay there. The rest go to the other two pairs as *b* and *c*, with a + b + c = 4. Its share of the total is a + C(a,2) + C(b,2) + C(c,2):

- a = 0: b + c = 4, so at least 2.
- a = 1: b + c = 3, so at least 1 + 1 = 2.
- a = 2: at least 2 + 1 = 3. Larger a costs more.

So each group gives at least 2 and three groups give 6. A group of three gives at least 1, so with an empty slot it is 5. One round has 10 changes of week (60, or 50) and two rounds have 21 (126). [lemma.py](lemma.py) lists every possible table as a check.

## How the other minima were found

At 3 lane pairs there is very little to search, and all of it was covered.

- **Lanes.** Of the 6^10 ways to lay a design's lanes (first week fixed), only 6, 16 and 48 give one bowler off, for three of the five designs, and none for the other two. The published `4w12` groups have 16. With a bowler missing there are 0 to 14.
- **Orders.** For each of those, a dynamic programme over sets of weeks finds the fewest stays for each number of couples (`solve1.cpp`, `solve_oil.cpp`). Prefix spread and lane gap depend only on which weeks have been bowled, so they fit exactly.
- **Only one of the five designs has any week order with prefix spread 2 for 12 bowlers**, the one the library uses. Its orders have 30, 33 or 36 couples meeting in consecutive weeks, never more. So a round has at least 60 − 36 = 24 stays however the lanes are laid. That gives 48 for two rounds, and 27 + 24 = 51 with the current round 1.
- **Two rounds** (`build.py`): round 1 fixed, round 2 a renamed copy of the 24 / 36 round, joined so that season lanes are exact and no group repeats. With round 2's published names kept, 54 / 72 and 51 / 75 are also reachable (`solve_x2.cpp`).

## Checks

- [measure.py](measure.py) computes every measure from the weeks alone. It gives the published 27, 30, 37 and 57, and the published 67 lane visits off within patterns.
- [check_library.py](check_library.py) runs the library's `verify.py` on all the draws in a temporary copy: all pass. It also compares groups, patterns and weekly prefix spreads with the current files.
- [check_brute.py](check_brute.py) redoes the one-round minima by plain enumeration in Python, with no shared code and no dynamic programme. It ran to the end (5 minutes, `brute_out.txt`) and gives the same minima for every design, every missing bowler and every oil split.
- [check_orders.py](check_orders.py) counts the orders behind the 24 a round (`orders_out.txt`).
- Not checked: the classification into five designs is cited, not redone. "One bowler off" is taken as 3, 3 and 5 visits, as now. A bowler further off was not considered.

## Tried and dropped

- A CP-SAT model as the second check had answered nothing after about three minutes, so plain enumeration replaced it.
- Positions within 1 of even all season in the two-round draws: proved impossible for each join tried here. This isn't a proof for the `4w12-x2` row of OPEN_ISSUES.
- Oil with 23 stays needs the two-week pattern away from the start, and reaches prefix spread 3 two weeks earlier. No draw is saved.

## What is left

Nothing on the bounds. Whether to swap stays for couples in `4w12` is a decision, not a search.

## Running it

```
python3 prep.py                                   # designs.txt
c++ -std=c++17 -O3 solve1.cpp -o /tmp/solve1      # the same for solve_oil, solve_x2, anylanes
/tmp/solve1 5 -1 2 4 one.txt                      # design, missing bowler (-1 none), spread, lane gap, output
/tmp/solve1 6 11 2 4 vac.txt                      # SHORT=1 keeps the empty slot on one lane pair
EARLY=1 PUBLISHED=1 WALK=1 /tmp/solve_oil 7 27 4 1 oil_early_tf1.txt    # last number 0: patterns in any order
uv run -q --with ortools python build.py          # writes draws/
```

Designs 0 to 4 are the five; 5 to 8 are the library's `4w12`, `4w12-vacant`, `4w12-oil` and round 2 of `4w12-x2`.
`anylanes.cpp` gives the fronts with no lane-balance rule (`any2.txt`).
