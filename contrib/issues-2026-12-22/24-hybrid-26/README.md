# 26 bowlers in 12 weeks, mix 1/9/2: solved (22 December 2026)

**[`v26_12w_1-9-2.json`](v26_12w_1-9-2.json)**: every couple meets exactly once, and every bowler has 1 doubles week, 9 trios weeks and 2 fours weeks. It uses 9 lane pairs with exact lanes (each bowler visits every pair once or twice), no wrapped lanes and balanced positions.

Nine lane pairs is the fewest possible for this mix. The season has 13 doubles, 78 trios and 13 foursomes. On 8 lane pairs there are 96 lane-weeks. The 91 trios and foursomes leave 5, which hold at most 10 doubles even if all are wrapped.

| 26-bowler regular hybrid | Weeks | Lane pairs | Bowlers off | Wrapped |
|---|---:|---:|---:|---:|
| 1/3/6 (`v26_1-3-6_mixed`), still the shortest | 10 | 9 (8 with 1 wrap) | 0 | 0 |
| 1/6/4 (`v26_1-6-4_mixed`) | 11 | 9 (8 with 3 wraps) | 0 | 0 |
| **1/9/2, new** | **12** | **9** | **0** | **0** |
| 1/12/0 (`v26_1-12-0_mixed`) | 13 | 9 | 0 | 0 |

It is a new mix, not a shorter season. It suits a league that wants mostly trios. It can't be cut to 8 lane pairs, as 1/3/6 and 1/6/4 can. Its weeks have 8 or 9 groups: six of 8 trios and a double, four of 2 fours and 6 trios, one of 3 fours, 2 trios and 4 doubles, and one of 2 fours, 4 trios and 3 doubles.

## Method

"1/9/2" means weeks of doubles, trios and fours for each bowler: 1 + 9×2 + 2×3 = 25 opponents. As 26 isn't divisible by 3 or 4, no week can be all trios or all fours, so sizes are mixed within weeks. The number of trios in a week is always even.

The earlier search made symmetric groups first and then tried to sort them into weeks. This one uses a symmetry that acts on the weeks too.

Counting by hand leaves few options for a symmetry of prime order that maps weeks to weeks:

- A group holding two fixed bowlers is itself fixed, and so is its week. For order 5 or more, all its members are fixed too, and so are all the group-mates of a fixed bowler in a fixed week. Checking the possible numbers of fixed bowlers and fixed weeks rules out every prime from 5 up.
- For order 3, it leaves only 2 fixed bowlers X and Y, 8 three-cycles of bowlers, 3 fixed weeks and 3 three-cycles of weeks. The fixed weeks must contain {X, Y}; {X + a cycle}, {Y + a cycle}; and {X + a cycle}, {Y + a cycle}, using four different cycles.
- Order 2 was not analysed.

These counts chose the search. The draw doesn't depend on them, and they had no second check.

[`z3anneal.c`](z3anneal.c) anneals three base weeks and the rest of the three fixed weeks. There are 108 couple orbits to cover once each. It starts from random week shapes, and group sizes can change as it runs. Seed 12 solved it on its 51st run, after 328 seconds on one core. Two other seeds, stopped after about six minutes, had got within one orbit but had not solved it.

To repeat: `cc -O3 -march=native -o z3 z3anneal.c -lm && ./z3 12 540 0.45 0.2 60 base_weeks.txt`, then `expand.py base_weeks.txt raw_v26_1-9-2.json`. Lanes came from `lanean.py` in `../../mixed-weeks-2026-12-13/c-hybrid-25-32/`, which found exact ones in 1 second.

## Checks

- `python3 hybrid/verify.py` on the file: valid, format-fair, 0 bowlers off lanes, 0 off positions.
- [`check.py`](check.py), written separately: couples, mix, lanes, positions and the symmetry all pass. It rejects a copy with two bowlers swapped.

## Left

Nothing for this mix: lanes, wraps, positions and lane pairs are all at their best possible values. The same approach (symmetry on the weeks as well, annealed with free group sizes) could be tried on 38 in 15 or 14 weeks and 25 in 10.
