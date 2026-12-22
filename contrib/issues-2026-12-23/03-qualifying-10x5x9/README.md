# 50 bowlers, ten lane pairs, nine blocks: a draw with no repeated meeting

23 December 2026. **Solved.** In `M10_K5_B9.json` the 900 meetings are between 900 different couples. Every bowler meets 36
opponents and visits nine of the ten lane pairs once each. All ten score fields are at their lower bounds.

| Measure (library order) | Published | New |
|---|---|---|
| Lane pair balance | 1 | 1 |
| Most meetings of a couple | 2 | **1** |
| Repeated meetings | 80 | **0** |
| Follows, in order: most / repeats | 1 / 0 | 1 / 0 |
| Follows, either way: most / repeats | 1 / 0 | 1 / 0 |
| Fewest meetings of a couple | 0 | 0 |
| Spread of left starts / of positions | 1 / 1 | 1 / 1 |
| Links: groups, unlinked, fewest linking, spread | 1, 0, 40, 0 | same |
| Worst takeover gap | **3** | 4 (worse) |
| Most sharing / over the even share | 8 / 0 | 8 / 0 |
| Total takeover gap | **1280** | 1542 (worse) |
| Algebraic connectivity | 27.962 | **30.813** |
| Walk: worst bowler | **33** | 34 (worse) |
| Walk: longest move / total | 9 / 1436 | 9 / **1384** |
| Stays / quick returns | 0 / 0 | 0 / 0 |

Of the takeover gap, 800 couples have an odd number of takeovers between them, so no order of these groups can total less than 800.

**It is the only draw with a symmetry of order ten** (up to renaming bowlers, lane pairs and blocks). That is a complete
computer search, not a sample. The shapes tried on 22 December, with five, one, one, one and one blocks to a cycle, contain none.

## The draw
Bowlers are (type t, x), with five types and x from 0 to 9. The symmetry adds 1 to x and moves everyone one lane pair along, wrapping
round. Written for lane pair 0, the nine base groups are below; "t:o" means the bowler of type t with x = -o. Moving a group
s lane pairs along adds s to every x. In block A the first group covers the even lane pairs and the second the odd ones; B is the reverse, and
C and D work the same way. Of the five cycled groups, number j (from 0) moved along s sits in block j + s, modulo five.

| Blocks | Base groups |
|---|---|
| A, B (swapped by each step) | 0:0 0:1 1:0 1:3 2:0 and 2:2 3:0 3:1 4:0 4:3 |
| C, D (swapped by each step) | 0:8 1:4 1:5 2:9 4:5 and 0:6 2:3 3:3 3:6 4:7 |
| E to I (cycled) | 0:2 2:5 2:6 2:8 4:8, 0:3 0:9 2:1 3:5 3:7, 1:1 1:9 2:7 3:2 3:8, 1:2 1:6 3:4 4:1 4:9, 0:4 0:7 1:8 4:2 4:6 |

The library file has the blocks and lane pairs reordered and the bowlers seated.

## Method
1. **Reduce.** With this symmetry a draw is nine sets of five points in a 5 × 10 array (type, offset). The sets are disjoint, and
   every difference between two offsets, for each couple of types or within a type, occurs at most once. Blocks then have
   to fit together: a fixed block is one set with one point of each type, a swapped couple of blocks is two sets, a five-cycle is
   five sets, each with a parity or remainder condition.
2. **Try the untried shapes.** In issue 45 only 5+1+1+1+1 had long runs; 5+2+2 had 14 short ones. On 5+2+2 its `offs.c` found a
   draw in 1,434 runs of 2 million moves (100 seconds on one core), then the same draw ten more times.
3. **Decide it exactly.** `z10.cpp` lists the fixed blocks and swapped couples up to renaming, then for each
   case lists every five-cycle that completes it.
4. **Finish.** `order.c` tries all 9!/2 playing orders for the takeover gaps, then all 10!/2 lane-pair orders for walking. `finish.py` seats with CP-SAT.

| Blocks to a cycle | Cases completed | Draws |
|---|---|---|
| 5+2+2 | 254,211 | **1** (reached 3 times, see Checks) |
| 5+2+1+1 | 1,831,288 | none |
| 5+1+1+1+1 | 1,119,592 | none |
| 2+2+2+2+1, 2+2+2+1+1+1, 2+2+1×5, 2+1×7, 1×9 | all | none |

**Why these are all the shapes.** Let z be the symmetry done twice (order five) and h done five times (order two).
z fixes four or nine blocks. In a block z fixes, a bowler z doesn't move must be on a lane pair z doesn't move.
- If z fixed all ten lane pairs, each cycle of five bowlers would sit together in every block z fixes. So z would move no bowler, and the
  blocks it moves would be copies of each other (or z would do nothing at all).
- If z fixed five lane pairs, each group there in a fixed block is five fixed bowlers or one whole cycle, and a cycle can be used once.
  With f fixed bowlers and four fixed blocks, 4(5 - f/5) ≤ 10 - f/5, so f is at least 20. But in the other five blocks fixed bowlers must all be
  on different moving lane pairs, so f is at most 5. With nine fixed blocks f must be 25, and they would have five lane pairs for nine blocks.
- So z moves every lane pair, and therefore every bowler. h fixes some block, as nine is odd. It commutes with z, so it moves all the lane pairs or none. If none, that block's groups of
  five would each hold a fixed bowler, who would repeat a lane pair in any block h moves. So h would fix all nine blocks and any bowler it moved would
  meet the same partner nine times.
  So h moves every lane pair and bowler: lane pairs form one cycle of ten and bowlers five.

## How good are its takeovers?
Best possible for these groups. They fit the ten lane pairs in only one way (`lanes.py`), the groups sort into nine blocks in only one way
(`blocks.py`), and ten playing orders tie for the best gaps. All ten were tried with every
lane-pair order, so 34, 9 and 1384 for walking are also the best at those gaps.

`trade.cpp` takes out any two, three or four blocks and lists every way to refill them. That gives one other draw, with symmetry of order five:
worst gap 4, total 1564, sharing 9. The total and the sharing are worse, and refilling it the same way leads only back to these two.

## Checks
- `check.py`: standard library only, separate from the search. Recounts everything in the table except connectivity.
- `qualifying/model.py` gives the same figures. In a scratch copy, `build_schemes.py` picked the new file, changed no other draw and marked it optimal on all ten
  fields; `verify.py` passed all 384 draws.
- The exact search reached the draw 3 times. Theory says 2 + 1: once for each symmetry of the swapped couple it starts from. All 11 annealed copies are the same draw.
- Controls (`controls.log`): the same program finds draws at eight blocks for 50 bowlers and nine blocks for 40, and every draw listed passes a separate check.
  Stronger: for 40 bowlers the complete lists have 7,077 draws in shape 5+1+1+1+1 and 8,976 in 5+2+1+1. Annealing with separate code
  found 440 draws in each shape, and all 880 are in the lists (`member.py`).
- The numbers of cases came out the same from an earlier version of the program split differently.

## Limits
- The draw can't be extended: no five bowlers are mutually unmet, so a tenth block without repeats is impossible on any lanes. It is therefore not part of a SOMA(5,10).
- Draws with less symmetry are not ruled out, and one could have better takeovers. Short annealing runs with issue 45's `orb.cpp` found none:
  Z3 × Z3 with five fixed bowlers, 2,986 runs, one couple orbit short once; the dihedral group of order ten on the lane pairs, eight shapes, 220 to 306 runs each, never closer than four.
- Not tried: starting from the known groups (RITD(10,2;5) + G(1)).
- Published work: I read Soicher's [SOMA page](https://webspace.maths.qmul.ac.uk/l.h.soicher/soma/) and Arhin's [follow-up](https://sites.google.com/site/somaspls/outcomes)
  through a page-reading tool, not in full. They give a SOMA(4,10) and say nothing about a SOMA(5,10). I found no published draw of this size with lanes.

## If adopted
Copy `M10_K5_B9.json` to `qualifying/results/links/` and rebuild. In `qualifying/README.md`, "Nine blocks remain open" and the 10×5 row of the zero-repeat table need changing.

## Files
`z10.cpp` exact search, `expand.py` its output as full tables, `solution.txt` the two draws, `trade.cpp` refills, `aut.py` symmetry groups,
`rawcheck.py`, `gen8.py`, `member.py` checks on raw output, `ctl.sh` and `controls.log` controls, `run.sh` and `search.log` every complete search,
`other-symmetries.log` the annealing under Limits.
