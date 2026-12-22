# 25 in nine weeks (mix 1/1/7): no physical symmetry at all · 22-23 December 2026

**Result: an exact draw can't have any physical symmetry of order two.** That holds even if the scoring ignores the symmetry. The [15 December work](../../asymmetric-2026-12-15/README.md#odd-orders-for-physical-weeks) had already ruled out odd prime orders by hand. Together they show that in any exact draw the only permutation of the bowlers that takes weeks to weeks, looking only at who shares a lane pair, is the identity. Orders 4 and 8 go too, because a power of such a permutation has order two.

The best draw is still 294 of 300, and the issue stays open. Any exact draw has to be found without symmetry.

## What the draw must look like

- Every week has one pair, one trio and five foursomes: 1 + 3 + 30 = 34 meetings, so 306 over nine weeks against 300 needed. **The slack is exactly six.** Every couple shares a group at least once, and six shared meetings (counted with repeats) don't score.
- 43 foursomes score in full. One is a diamond (one couple doesn't score). The last is a star (three don't) or a paw (two don't).
- Seven or six trios score in full and two (with the star) or three (with the paw) are paths, with one couple not scoring in each.
- So the couples that meet more than once are known up to renaming. The **surplus graph** is a triangle, one other couple and two separate couples (star), or a two-edge path, one other couple and three separate couples (paw). There are 24 such graphs, and 186 when an order-two symmetry acting on them is added ([surplus.py](surplus.py)).

Any exact draw is therefore a physical draw in which every couple shares a group exactly 1 + (surplus) times. The searches below use that equality, not just "at least once".

## Proof

Suppose a permutation of order two keeps the physical weeks. It fixes f bowlers and F weeks, both odd. A moved week and its image form one orbit.

| Step | Cases | How | Second check |
|---|---|---|---|
| 1 | f ≥ 9, all F; f = 7 with F = 5, 7, 9 | Counting: each swapped couple must meet all f fixed bowlers, but a fixed bowler can sit with a swapped couple in a fixed week only when both of them are there ([bound.py](bound.py)) | By hand |
| 2 | (f,F) = (1,5), (1,7), (1,9), (3,7), (3,9), (5,1), (5,9), (7,1) | No way to seat the fixed bowlers ([stage1.py](stage1.py)) | [fixed_cases.py](fixed_cases.py), a separate CP-SAT model that doesn't use the surplus graphs |
| 3 | (1,3), (3,5), (5,3), (5,5), (5,7), (7,3) | Seatings exist, but none can take the swapped couples and place the unscored meetings ([stage2.py](stage2.py), CP-SAT, seconds) | (5,5) and (5,7): the seatings put swapped couples together 16 or more times when at most 14 are allowed. The rest: see Checks |
| 4 | (3,3), (3,1), (1,1) | stage2 leaves 14 solvable cases and one undecided at (3,3), one at (3,1) and four at (1,1). An exhaustive search ([routes.cpp](routes.cpp)) finds no draw in any of them | Partly, for (3,3): see Checks |

**Step 4 search.** Treat each swapped couple as one unit. Its route is where its two members sit in the fixed weeks and in one week of each moved orbit. Two couples must share groups exactly twice, plus any surplus, which few routes allow. Which member sits where is a set of equations modulo 2, checked as each couple is added. Identical groups and identical weeks are only tried in one order. Every job ran to completion:

| Case | Jobs | Largest job (nodes) | Deepest level reached | Draws |
|---|---:|---:|---|---:|
| f = 1, F = 1 | 12 | 57 million | 9 of 12 couples | 0 |
| f = 3, F = 1 | 42 | 0.6 million | 8 of 11 | 0 |
| f = 3, F = 3 | 59 | 9.4 million | 8 of 11 or less | 0 |

## Checks

- **Positive control, full size.** The published [28-bowler draw](../../../4way/v28.json) has 63 symmetries of order two, each with four fixed bowlers and one fixed week, so it has the same shape as the hardest case here. Given only the group sizes, routes.cpp finds 28-bowler draws, and 27-bowler draws with a trio each week. [lift.py](lift.py) turned the first 50 solutions of each back into weeks, and in all 100 every couple meets exactly once ([control28.py](control28.py)).
- **Control for the surplus couples.** CP-SAT made 20 random partial seatings with surplus couples, four for each case that stage2 leaves at (1,1) and (3,1). routes.cpp generated and accepted all 20 ([control_surplus.py](control_surplus.py)).
- **Second program.** [routes33.cpp](routes33.cpp), written first and with different symmetry handling, finished four of the (3,3) cases (7, 31, 61 and 71) and found nothing. It shares the method and author.
- **Step 3 again.** routes.cpp also ran on the step 3 seatings: all 32 jobs for (1,3), (3,5) and (5,3) finished with no draw. (5,5), (5,7) and (7,3) need no search, because the seatings put swapped couples together too often ((7,3) at least 15 times against 9 allowed). It also ran on every (3,1) seating, not just the one stage2 left.
- **Run again, wider (23 December, main session).** `routes.cpp`, recompiled, ran on every seating mkroutes.py makes for (1,1), (3,1) and (3,3): 51, 42 and 104 jobs, including the ones stage2 had already excluded. All 197 finished with no draw, so for these cases the result doesn't rest on CP-SAT. The largest job, split into six shards, visited 56,988,398 nodes, the same as the first run. Both controls gave 50 complete draws out of 50 again. The slack of six was checked by hand, and separate code also counts 24 surplus graphs.
- **A fault in `routes.cpp` that doesn't matter here.** The [26-bowler work](../33-asym-26/README.md) found that it can skip cases when no swapped couple is singled out in advance. That can't happen at 25 with up to five fixed bowlers: every surplus graph touches at least seven bowlers, and every job for (1,1), (3,1), (3,3), (1,3), (3,5) and (5,3) singles out at least two couples. For any other problem use the fixed copy, `../33-asym-26/routes_copy.cpp`.
- **Not checked.** Nobody has checked this with a separate program. Steps 2 to 4 share the surplus list from surplus.py. The full (1,1) and (3,1) searches have one program each. There is no control that ends in a complete draw with surplus couples, because none is known.

## Physical covers with a symmetry

Before the proof, [phys.cpp](phys.cpp) looked for nine weeks where every couple shares a group at least once. It ran at about 3 to 8 million moves a second on a very busy machine, for two minutes on each case with a symmetry and 12 seconds at each of two settings without one.

| Symmetry | Couples covered, best |
|---|---:|
| f = 1, F = 1 | 291 |
| f = 5, F = 3 | 291 |
| f = 3, F = 3 | 290 |
| f = 3, F = 1 | 289 |
| none (24 seconds in all) | 287 |

None reaches the 295 to 297 couples that share a lane pair in the known 294 draws. These are short runs, not bounds. **A physical cover of all 300 couples was not found.** The proof only covers physical draws that allow an exact 1/1/7 scoring. A cover with a symmetry and some other pattern of repeats is still possible. The joint annealer without symmetry (step 3 of the brief) wasn't built.

## What is left

- Exact draws with no symmetry of any kind.
- The strengthened packing of 43 foursomes in [k4-packing](../../k4-packing-2026-12-20/README.md).
- The route method depends on the symmetry: without it there are 25 separate bowlers instead of 12 couples. It could work with a set of bowlers whose meetings are fixed in advance, as in the 12/13 split, or on 26 in nine weeks, where [seven order-two cases are open](../27-mixed-sizes/README.md).

## Reproduce

```sh
c++ -std=c++17 -O3 -march=native routes.cpp -o routes
python3 surplus.py; python3 bound.py; python3 stage1.py
uv run --with ortools python fixed_cases.py        # some cases stay undecided at 60 s; the table uses only the finished ones
for a in "1 3" "3 5" "5 3" "5 5" "5 7" "7 3" "3 1" "1 1" "3 3"; do uv run --with ortools python stage2.py ${=a} 40; done   # zsh
python3 mkroutes.py 1 1 > j; ./routes -1 < j       # also 3 1 and 3 3; job lines must all say COMPLETE and leaves 0
python3 control28.py ctl; G0=3 ./routes 0 240 < ctl_4_1_del0.txt > c0; python3 lift.py ctl_4_1_del0.txt c0
G0=2 ./routes 0 100 < ctl_4_1_del1.txt > c1; python3 lift.py ctl_4_1_del1.txt c1
uv run --with ortools python control_surplus.py 1 1 4
c++ -std=c++17 -O3 -march=native phys.cpp -o phys; ./phys 1 1 60 1 0.45 0.3 1e8 -1   # f F seconds seed T0 T1 steps keep
```

Search output: [results.txt](results.txt).
