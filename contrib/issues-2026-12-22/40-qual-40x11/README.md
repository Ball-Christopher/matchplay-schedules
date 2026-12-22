# 40 bowlers, ten lane pairs, eleven blocks: a draw with no repeated meeting

**Solved.** `M10_K4_B11.json` has 660 meetings between 660 different couples. Every bowler meets 33 opponents,
bowls every lane pair, and visits exactly one of them twice. All ten score fields are at their lower bounds.

| Measure (library order) | Published | `M10_K4_B11.json` | `M10_K4_B11_gap3.json` |
|---|---|---|---|
| Most meetings / repeated meetings | 2 / 10 | **1 / 0** | **1 / 0** |
| Other eight score fields | 1 1 0 1 0 0 1 1 | same | same |
| Links: groups, unlinked, fewest linking, spread | 1, 0, 40, 0 | same | same |
| Worst takeover gap | 5 | 4 | **3** |
| Most sharing / couples over target | 12 / 0 | 12 / 0 | 12 / 0 |
| Total takeover gap | 1060 | **988** | 1048 |
| Algebraic connectivity | 28.725 | 29.561 | **29.937** |
| Walking: worst, longest move, total | **38**, 9, **1284** | 41, 9, 1362 | 41, 8, 1372 |
| Stays / quick returns | 0 / 0 | 0 / 0 | 5 / 5 |

The second file ranks first under `full_key`, but five bowlers stay on a lane pair and five come straight back.
`build_schemes.py` caps both at the walking-best draw's count, so the first file is recommended.

**Cost:** the published ten-block draw is no longer the first ten blocks. That nesting cannot be kept without
repeats: ten is optimal for that opening (`qualifying/check_soma40.py`). Adopting this draw means taking
`M10_K4_B11` out of `NESTED`.

## Method
Require a symmetry of order ten. Bowlers are (type t, x), four types by x in Z10, and x -> x+1 moves everyone one lane
along. Six blocks are fixed by the order-five part and five are cycled by it. A bowler's lane is x + offset, so the draw
becomes 44 (type, offset) entries in eleven foursomes. It is valid exactly when each offset difference occurs in at most
one foursome and each type uses all ten offsets. The published draw's lane condition comes free.

- `ten.c` anneals that puzzle. s is the number of block pairs exchanged by x -> x+5. About 850 runs of 2 million moves
  a minute on one core, and a solution every 1,500 to 2,000 runs.
  Runs with 2 million moves: s=1 gave 9 solutions in 13,808 runs, s=2 gave 7 in 14,133. s=0 (374 runs) and s=3 (75 runs), both at
  5 million moves, gave none, which proves nothing.
- `solutions.txt` holds the 16 solutions, some equivalent. `order.c` tries all 11!/2 playing orders of each for the
  takeover gaps (with `strict`, only orders without stays or quick returns), then anneals the lane order for walking.
  `finish.py` expands, checks, seats and compares them.
  So the takeover figures are the best for these 16, not for all draws. Walking is not proved best.

## Checks
- `check.py`: standard library only, separate from the search. Recounts everything in the table except connectivity.
- `qualifying/model.py` `evaluate`, `links` and `full_key` give the same figures (`order_free.log`, `order_strict.log`).
- `qualifying/check_lanes40.cpp` calls the groups "feasible".

## Smaller results on the way
- **A Z5 symmetry fixing all eleven blocks is impossible.** Bowlers form eight classes and lanes two tracks; each block
  puts four classes on each track, and two classes can share a track at most five times. A class is on track 0 five or
  six times. Two classes share an odd number of blocks if those counts agree and an even number (so at most four) if they differ.
  Each class shares 33 class-places in all against a maximum of 35, so it has either no or exactly two classes of the other
  count. Mixed counts would then mean two classes of each kind, four in all, not eight. Equal counts need 44/8 = 5.5.
  `pat.py` agrees (infeasible for 11 blocks, solvable for the control with 9).
- Z5 or Z3 with one extra reflection or swap: `z5plus.py`, `z5mplus.py`, `z3plus.py` ran 229 cases by SAT.
  199 were impossible, 30 undecided at 40 to 60 seconds. `sweep10.log` has short annealing runs on most of the undecided ones.
- `sa5.c` (Z5 only) got to two repeated orbits. `ext5.c` (choose the five-cycle, complete the rest exactly) reached five
  of the last six foursomes. Both would need far longer than the order-ten puzzle.

## Left open
A lower takeover gap, or less walking, from more solutions. No eleven-block draw containing a published shorter draw was sought.
