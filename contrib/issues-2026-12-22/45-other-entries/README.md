# Qualifying: the other entries marked "?" (issue 45)

22 December 2026.

| Size (pairs × per pair, blocks) | Verdict |
|---|---|
| 9×4 at 11 | **Solved**: no repeated meeting (was 47) |
| 6×4 at 7 | **Solved**: no repeated meeting (was 19), at the cost of one more stay and one more quick return |
| 5×4 at 12 | **Solved**: nobody meets more than twice (was three times). All ten scores at their bounds |
| 6×5 at 11 | **Solved**: nobody meets more than twice (was three), and every couple meets |
| 6×5 at 12 | **Solved**: nobody meets more than twice (was three), and every couple meets |
| 4×5 at 9 | **"At most twice" ruled out** by a published result, so three is optimal. Seating improved |
| 10×5 at 9 | One couple orbit short here; solved on 23 December with blocks 5+2+2 ([method](../../issues-2026-12-23/03-qualifying-10x5x9/README.md)) |
| 6×5 at 7, 7×5 at 8, 8×5 at 9 | Undecided: short sweeps only, nothing close |

9×5 at 10 and 11 and 10×5 at 10 to 12 were left alone, as asked.

## The draws, beside the published ones

`draws/ID.json`, library format. Fields not shown are equal and at their bounds. Every size has all lane pairs linked by every bowler.

| Measure (library order) | 9×4, 11 | 6×4, 7 | 5×4, 12 | 6×5, 11 | 6×5, 12 | 4×5, 9 |
|---|---|---|---|---|---|---|
| Most meetings | 2 → **1** | 2 → **1** | 3 → **2** | 3 → **2** | 3 → **2** | 3 |
| Repeated meetings | 47 → **0** | 19 → **0** | 170 | 228 → **225** | 289 → **285** | 170 |
| Fewest meetings | 0 | 0 | 1 | 0 → **1** | 0 → **1** | 1 |
| Side / position spread | 1 / 1 | 1 / 1 | 2 / 5 → **0 / 0** | 1 / 1 | 1 / 2 → **1 / 1** | 3 / 5 → **1 / 2** |
| Worst takeover gap | 5 → **4** | 4 → **3** | 4 | 5 → **3** | 5 → **2** | 3 |
| Most sharing | 14 | 9 → **8** | 28 | 20 | 24 → **23** | 20 |
| Total takeover gap | 928 → **814** | 318 → 336 (worse) | 324 → **250** | 708 → **440** | 694 → **320** | 224 |
| Sharing over the even share | 39 → **36** | 7 → **0** | 46 → **30** | 42 → **40** | 4 → **0** | 11 |
| Connectivity | 26.17 → **32.12** | 16.25 → **21** | 20 | 28 → **30** | 27 → **30** | 20 |
| Walk: worst | 36 → 37 (worse) | 16 | 24 | 25 → 27 (worse) | 29 | 15 |
| Walk: total | 1126 → **1108** | 316 → **314** | 410 → 412 (worse) | 652 → 674 (worse) | 722 → **718** | 246 |
| Stays | 9 → **8** | 3 → 4 (worse) | 13 → **11** | 20 → **5** | 14 → **10** | 11 |
| Quick returns | 6 → **5** | 3 → 4 (worse) | 26 → **18** | 19 → **10** | 23 → **0** | 18 |

The longest single move is unchanged everywhere.

- **6×4 at 7 breaks the cap on stays and quick returns.** All 77 solutions found have the same pattern of lane overlaps between blocks. In the 71 tested,
  over all 5,040 block orders, the choices are 4 stays and 4 quick returns, 2 and 6, or 6 and 2. The published draw has 3 and 3.
  Nothing shows that every possible solution has this pattern.
- **4×5 at 9** keeps the published groups, lanes and order; only the bowling positions change. It still has three repeated
  follows (either way) against a simple bound of none.

## 4×5 at 9: why three meetings are needed

Write each bowler's lane pairs as a word of nine letters from four. Meeting at most twice means any two of the 20 words differ in at
least seven places. The largest such code has 18 words: A₄(9,7) = 18, exact, credited to Kapralov and Kapralov in
[Brouwer's table](https://aeb.win.tue.nl/codes/quaternary-1.html). This rests on that table; it was not re-proved here. It fits the searches,
which never got below 12 excess meetings with any symmetry of order 2 to 9, or 20 with none.
The bound ignores lane balance, so uneven lanes would not help either.

## Method

As for 40 bowlers: require a symmetry that moves bowlers, lane pairs and blocks together, so only one block per orbit is stored.

- `cyc.py` lists cyclic symmetries that pass simple counting tests; `ab.py` and `cay.py` list non-cyclic groups moving the lane pairs.
- `orb.cpp` anneals a draw for any given symmetry, meeting cap and size. `offs.c` is a faster version for cyclic groups that move all lane pairs in one cycle.
- `fin.cpp` orders blocks (takeover gap, within the caps on stays and quick returns), orders lane pairs (walking) and seats bowlers.
  `seats.py` seats exactly with CP-SAT, optionally following the draw's own symmetry; that is what reached the bounds for 5×4.
- `cmp.py` ranks with `qualifying/model.py`.

Symmetries that worked:

| Size | Symmetry of the chosen draw |
|---|---|
| 9×4, 11 | Z3 × Z3 on the nine lane pairs and four layers of bowlers. Two blocks fixed; three sets of three, each fixed by a different subgroup of order three. 4 solutions in 3,642 runs of 1.5 million moves, and 2 more at another temperature |
| 6×4, 7 | Order 2 (orders 3 and 4 also work) |
| 5×4, 12 | Order 10: two sets of ten bowlers, five lane pairs, blocks 1+1+10 |
| 6×5, 11 | Order 5 |
| 6×5, 12 | Order 10: three sets of ten bowlers |

Plain ninefold symmetry was not enough for 9×4: about 3,100 runs came within one couple orbit but never reached zero.

## Checks

- `check.py`: standard library only, separate from the searches. Recounts every row of the table except connectivity.
- `qualifying/model.py` gives the same figures.
- `quick.py` checks raw solutions (lanes and meetings) apart from the search.
- Controls: `orb` recomputes its running totals from scratch at the end of the first runs of every case, and it gives the same spread of near misses as the
  40-bowler program. `seats.py` seats a 6×5 draw known to be seatable.

## Undecided

Annealing can't rule anything out, so these are records of effort, not evidence of impossibility. "Best" is the excess in couple orbits.

| Size | Searched | Best |
|---|---|---|
| 10×5 at 9, Z10, blocks 1+1+1+1+5 | 11,373 runs | 1, in 446 runs; never 0 |
| 10×5 at 9, Z3 × Z3 with five fixed bowlers | 2,263 runs | 1, once |
| 10×5 at 9, Z9 with five fixed bowlers | 362 runs | 1.89 |
| 10×5 at 9, other cyclic symmetries of order 3, 5, 8, 9 or 10, and D5 | 2 to 4 seconds each | 2.5 |
| 7×5 at 8, cyclic orders 3, 5, 6, 7, 14 | 3 seconds each | 5 |
| 8×5 at 9, cyclic orders 3, 6, 7, 8, and Z4 × Z2, Q8, D4 | 1.5 to 3 seconds each | 6 |
| 6×5 at 7, cyclic orders 3 to 6, and S3 | 2 to 3 seconds each | 7 |

For comparison, the 40-bowler search reached 0 about once for every 50 runs that ended at 1. So the Z10 shape for 10×5 looks unlikely to work, though this isn't a proof.

For 10×5 at 9 each bowler visits nine of the ten lane pairs once, so a draw is nine rows of a SOMA(5,10): the lanes make it much
harder than the groups, which are known. The seed from RITD(10,2;5) + G(1) was not tried.

## Left

Takeovers and sharing are the best found in pools of 6 to 145 draws, not proved. The one search worth more time is 10×5 at 9, with
Z3 × Z3 and five fixed bowlers, or from the known groups.
