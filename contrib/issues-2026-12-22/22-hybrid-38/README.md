# 38 bowlers in 15 weeks, mix 1/6/8: solved (22 December 2026)

**[`v38_15w_1-6-8.json`](v38_15w_1-6-8.json)**: every couple meets exactly once, and every bowler has 1 doubles week, 6 trios weeks and 8 fours weeks. It uses 11 lane pairs with exact lanes (each bowler visits every pair once or twice) and balanced positions. In each of three weeks, two lane pairs hold two doubles matches, so there are six wraps.

14 weeks (1/3/10) is still open: no draw found, and not ruled out. See [below](#14-weeks-1310-still-open).

| 38-bowler regular hybrid | Weeks | Lane pairs | Bowlers off | Wrapped |
|---|---:|---:|---:|---:|
| **1/6/8, new** | **15** | **11** | **0** | **6** |
| 1/9/6 (`v38_16w_1-9-6`), the best before | 16 | 13 | 0 | 0 |

It is a week shorter on two fewer lane pairs, but the 16-week draw has no wraps. Eleven lane pairs and six wraps are both the fewest possible for this mix:

- **Lane pairs.** The season has 76 trios and 76 fours, and each needs a lane pair to itself. Ten pairs give only 150 places over 15 weeks.
- **Wraps.** Eleven pairs give 165 places. That leaves 13 for the 19 doubles matches, so at least six must share.

These groups need three wraps on 12 lane pairs and none on 13, but short runs found no exact lanes there. The best was 2 visits out on 12 pairs. On 13 with no wraps it was 9, and 7 to 9 for six other sets of groups.

## Method

The symmetry that worked has order 12: A4, the rotations of a tetrahedron. It moves the bowlers in orbits of 12, 12, 6, 4 and 4 and the weeks in orbits of 4, 4, 4 and 3. That leaves four base weeks to choose and 64 orbits of couples to cover once each. The earlier searches used cyclic symmetries only.

1. [`actions.py`](actions.py) lists the ways a small group can act on the bowlers and weeks that pass the counting rules below, and writes a layout file for each.
2. [`gan.c`](gan.c) anneals the base weeks of any layout. Bowlers move in whole orbits, so the season stays symmetric, and group sizes can change as it runs. The score is updated from tables of couple orbits at about 14 million moves per processor-second.
3. A4 layout 15 was solved in 4 seconds, on the second run of 20 million moves. Other seeds solved it too, about one run in ten.
4. Lanes came from `lanean.c` and `lanean.py` in `../../mixed-weeks-2026-12-13/c-hybrid-25-32/`, in 74 seconds.

To repeat:

```
cc -O3 -march=native -o gan gan.c -lm
python3 actions.py 15 a4        # writes cfgs/
./gan cfgs/15_a4_15.txt 102 60 0.7 0.25 20 base_new.txt
python3 -c "import json,layout as l; json.dump({'weeks': l.expand('15_a4_15','base_new.txt')}, open('raw.json','w'))"
```

[`base_weeks.txt`](base_weeks.txt) holds the base weeks of the published draw.

## Checks

- `python3 hybrid/verify.py`: valid, format-fair, 0 bowlers off lanes, 0 off positions.
- [`check.py`](check.py), written separately: couples, mix, lanes and positions all pass. It also passes the 16-week draw and rejects a copy of the new one with two bowlers swapped.
- Both generators of the symmetry map the finished season to itself.

## Counting rules for symmetries

These cover symmetries that map weeks to weeks. They were worked out by hand and coded in `actions.py`, with no second check. The 15-week draw doesn't depend on them; the 14-week exclusions do.

- **Prime order 5 or more: impossible, for 15 and 14 weeks.** In a fixed week, a fixed bowler's group-mates are all fixed. A fixed bowler's one doubles partner is fixed too, so the number of fixed bowlers is even. Counting opponents then leaves order five only: 28 fixed (15 weeks), which would need 28 separate groups in a moving week, or 8 fixed (14 weeks), ruled out on 13 December. With no fixed bowlers the order must be 19, which would put 57 bowlers in one week's trios.
- **Order 3:** 15 weeks needs 2 fixed bowlers and 3 or 6 fixed weeks. 14 weeks needs 2 fixed bowlers and 2 or 5 fixed weeks, or 8 fixed bowlers and 5 fixed weeks.
- **Order 2:** at most 10 fixed bowlers. `inv_ok` in `actions.py` has the full list.

## 14 weeks (1/3/10): still open

[`exact.cpp`](exact.cpp) searches one layout completely, as an exact cover with bitmasks, at up to a million nodes a second. It branches on the couple orbit, bowler or doubles place with the fewest choices left, and drops choices that are equivalent under the layout's own symmetries.

| Symmetry (order) | Layouts passing the counts | Ruled out | Undecided |
|---|---:|---:|---:|
| A4, Z12, Dic3 (12) | 50 | 50 | 0 |
| D6 (12) | 3,090 | 3,054 | 36 |
| Z6 × Z2 (12) | 214 | 190 | 24 |
| S4 (24) | 264 | 264 | 0 |
| Z9, Z3 × Z3 (9) | 16 | 16 | 0 |
| Z4 × Z2 (8) | 3,208 | 3,160 | 48 |
| D4 (8) | 10,568 | 10,424 | 144 |
| Z8, Q8 (8) | 0 | | |

"Undecided" means the time limit was reached: 1 second for order 8, and 20 for the rest, with up to 90 for 13 of the D6 layouts. [`undecided14.txt`](undecided14.txt) lists them. Z2 × Z2 × Z2, order 16 and other groups of order 18 or more weren't run.

Annealing got closest on the layouts below. The cost is roughly the number of couple orbits missed or repeated, and 0 is a draw.

| Layout | Couple orbits | Best cost | Status |
|---|---:|---:|---|
| A4 number 36 | 64 | 4 | ruled out |
| D6 number 2807 | 71 | 4 | ruled out |
| S3 number 121 | 127 | 6 | undecided |
| Z6 × Z2 number 209 | 64 | 7 | undecided |
| S3 number 114 | 127 | 8 | undecided |
| Z6 number 22 | 121 | 9 | undecided |
| Z4 | 181 | 23 | undecided |
| order 3 alone (three layouts) | 235 or 253 | 22 | undecided |

All 30 Z6, 136 S3 and 28 Z4 layouts were annealed three times each at 10 million moves; the closest had longer runs.

**Completing near misses.** `exact.cpp` can also keep a random 30 to 70% of a near miss and solve the rest exactly. As a control, it rebuilt the 15-week draw from 25% of its groups. On the best near misses for 14 weeks, about 1.2 million completions found nothing. Those included A4, D6 and Z6 × Z2 near misses loosened to half or a quarter of their symmetry, where annealing from the same starts didn't help either.

**Controls for `exact.cpp`.** [`controls.py`](controls.py) ran it on small seasons of 12, 16 and 18 bowlers, and an earlier build on 14, with and without the symmetry shortcuts. The two gave the same verdict wherever both finished, and the annealer never solved a layout it had ruled out. An early control failed because the program assumes at most one doubles week per bowler; it now refuses other mixes.

Build with `c++ -std=c++17 -O3 -march=native -o exact4 exact.cpp` (add `-DNW=9 -o exact6` for groups of order 8 or less), and run `./exact4 cfgs/14_d6_2807.txt 20`. `controls.py` expects `exact4` and `gan`; `pool.py` expects `gan` copied to `gan2`.

## Left

14 weeks. V4 has 2,395 layouts that pass the counting rules. Only 35 were tried, for 5 seconds each: 14 ruled out and 21 undecided. Tighter counting for pairs of order-two symmetries should come first. If V4, Z4, Z6 and S3 were all ruled out, only symmetries of order two or three would remain.
