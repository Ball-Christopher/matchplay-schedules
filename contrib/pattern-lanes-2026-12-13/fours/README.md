# Lane pairs balanced inside every oil pattern — rounds in fours (20, 24, 32, 36)

Work of 13 December 2026 (Claude). Aim: a one-round schedule in fours where, inside each
oil pattern, every bowler visits every lane pair at most once ("perfect pattern": exactly
once when the pattern has as many weeks as there are lane pairs).

**Short version.** No size was solved outright. What is here:

| Size | Result |
|---|---|
| 20 | **Proof that at most one of the three 5-week patterns can be perfect**, so "0 excess" is impossible. A checked schedule, [v20.json](v20.json), with excess 120 (32 + 36 + 36 in the 5-week patterns, 16 in the 4-week one) against 220 for the library's `4way/v20_oil`. |
| 32 | No schedule. The natural "Z_7 plus four fixed bowlers" scheme (which is what `4way/v32_oil` is) **cannot** be made perfect: counting plus three CP-SAT infeasibility proofs. One perfect 8-week pattern on its own is in [pattern32_example.json](pattern32_example.json). |
| 36 | No schedule. Several schemes ruled out or shown rare; the one that looks alive (three translate-orbit patterns whose lanes are fixed by a different order-3 subgroup each) gives single perfect 9-week patterns in seconds, one is in [pattern36_example.json](pattern36_example.json), but I did not get three that fit together. |
| 24 | Not attempted beyond the known bounds. |
| 12 | One 3-minute CP-SAT run with everything free found no schedule; nothing to report. |

Excess = over bowlers and lane pairs, visits above ceil(b/L) plus visits below floor(b/L)
in a pattern of b weeks on L lane pairs. `python3 check.py` recomputes everything from
the JSON alone.

## 20 bowlers

### Only one 5-week pattern can be perfect (proof)

Take a 5-week pattern on 5 lane pairs in which nobody meets anybody twice and every
bowler is on every lane pair once. Look at the 25 cells (week, lane pair). A bowler
occupies 5 cells, one in each week and one on each lane pair. Two bowlers share at most
one cell. So the 5 weeks, the 5 lane pairs and the 20 bowlers are 30 sets of 5 cells,
any two of which share at most one cell. They cover 30 × 10 = 300 pairs of cells, and
there are only C(25,2) = 300 pairs. So every two cells lie in exactly one of the 30 sets:
this is the affine plane of order 5, and the bowlers are 20 of its lines, in 4 parallel
classes of 5. Bowlers in the same class never meet in the pattern; bowlers in different
classes meet exactly once.

So a perfect 5-week pattern leaves exactly four sets of five bowlers who do not meet.
Take two perfect patterns. Five bowlers of one set of the first pattern fall into the
four sets of the second, so two of them are in the same set there too. That couple
misses two of the four patterns and can meet at most twice. With three meetings
required, **at most one 5-week pattern is perfect**, for any groups whatever.

The same count for L lane pairs gives 6L·C(L,2) pairs of cells against C(L²,2); they are
equal only for L = 5, so the argument does not carry to 32 and 36. What does carry:
a perfect pattern in which all foursomes take one bowler from each of four fixed sets
(the usual transversal block) can be used at most once, for every L > 4.

### What was built

* `v20_baseweeks.py` lists every base week on Z_5 × 4 whose five translates form a
  clash-free pattern containing all same-layer couples: 3750 up to translation.
* `v20_classes.py` shows they are two classes under the obvious symmetries (750 and 3000
  base weeks). CP-SAT over all lane assignments of one 5-week pattern: the first class
  needs 16 (bowler, lane pair) misses, i.e. excess 32, proven optimal; the second 20
  (excess 40) best found, not proven. This matches the "32–40 per block" already known,
  and shows it holds for every Z_5 design of this shape, not just the current groups.
* `base.cpp` (run with `ONE=1 ./base z5 0 1 5 2000000000`) searches all Z_5 base weeks
  for a lane rule "group j of week h on lane f(j) + h" that is perfect: none
  (complete search, 695 851 nodes). Now a corollary of the proof above.
* `v20_exact.py` takes every triple of base weeks that, with the four slope weeks, gives
  each couple three meetings (1256 triples), lists **all** lane assignments with exact
  season lanes for each (the enumerator of `contrib/prefix-2026-12-12/lanes.cpp`) and
  keeps the least total excess. Over all 1256 triples (those with a repeated foursome
  skipped) and all their exact lane assignments (about 70 to 250 each) the best is
  **32 + 36 + 36 + 16 = 120**. So with exact season lanes this family stops at 120,
  taking that enumerator to be complete as its README says (without the season rule
  three first-class patterns would give 96). A direct CP-SAT for season-exact lanes on
  fixed groups found nothing in 150 s, which is why the enumerator is used.
* `v20_lns.py` starts from that schedule and lets CP-SAT re-solve a few whole weeks at a
  time (groups and lanes) under the hard rules. No improvement in about 12 minutes
  (three variants; a weak test). So `v20.json` is the best of this family; whether a
  schedule outside the family does better is open.
* `finish.py` then orders patterns and weeks (and renames lanes where the season counts
  allow) against back-to-back lanes and consecutive-week couples.

`v20.json` (from `check.py`): every couple 3 times; no couple twice in a pattern;
season visits 3 or 4; patterns 5+5+4+5 with excess 36, 32, 16, 36 (library oil round:
60, 30, 70, 60); 21 bowler-weeks on the same lane pair as the week before (library: 75);
no repeated foursome; worst prefix spread 2; 11 couples meet in consecutive weeks, all
at pattern changes.

### Tried and failed at 20

* "Affine pattern first": fix pattern 1 as the affine plane and ask CP-SAT for the other
  14 weeks (each of the other three patterns must then contain all 40 same-class
  couples). No schedule in 6 minutes on 3 cores; with patterns 2 and 3 as Z_5 orbits,
  about 220 pairs of base weeks were tried and the 4-week pattern was infeasible each
  time (a few timed out; these two scripts were not kept). Whether a schedule with one perfect pattern exists is open.
* Lanes fixed by a group of order 4 (Z_4 or Z_2², bowlers = group × 5 layers, a pattern
  = one week of the five layers + one base week developed): CP-SAT infeasible in 0.1 s
  (`z4_search.py 5 1 out.json`). Expected, given the proof above.

## 32 bowlers

* **Groups of order 8 are out.** If a pattern is the orbit of one base week under a
  group of order 8 acting on bowlers (Z_8 × 4 layers, GF(8) × 4 layers), two bowlers
  related by an involution of the group can never be in a base group: they would meet
  again in the week moved by that involution. With GF(8) that removes every same-layer
  couple; with Z_8 the 16 couples {x, x+4} would need all three meetings in the one
  pattern that is not an orbit. The same idea kills "an involution that keeps every
  lane pair" for pattern lengths 8+8+8+7: twins (a bowler and its image) can meet only
  in weeks the involution keeps, such a week has all 16 twin couples, so a pattern holds
  at most one, an 8-week pattern holds an even number, i.e. none.
* **Z_7 with four fixed bowlers** (32 = 4·7 + 4, lanes = Z_7 + one fixed lane; long
  pattern = one fixed week + one base week developed; short = one base week developed).
  This is the shape of `4way/v32_oil` (excess 154 + 63 + 140 + 182 = 539). A single perfect long pattern exists
  (`v32_parts.py long 0 1 1 x.jsonl`, under a second; `pattern32_example.json`). But:
  counting the same-layer couples (36 class-uses needed, at most 9 per base week) forces
  every group of four normal bowlers to be "three of one layer with differences 1, 2, 3
  plus one other", each pattern to leave out one layer, and each fixed bowler to skip one
  layer per pattern. `v32_obstruction.py` then proves with CP-SAT (complete, seconds
  each): (1) a long pattern must have the four fixed bowlers skip four different layers;
  (2) such a long pattern always leaves unused, between two of its layers, three
  differences forming a translate of {1,2,4} or {3,5,6}; (3) the short pattern can never
  use such a triple. The short pattern has to use exactly what a long one leaves, so
  **this scheme cannot be perfect**. (The derivation of the shape is by hand, the three
  facts by solver; I have not had it checked independently.)
  Before finding this, `v32_pair.py` tried about 180 pairs of long patterns: none
  could be completed.
* Z_31 + one fixed bowler with the lane pair moving one step per week inside a pattern:
  impossible (the lane of a base group plus the bowler's offset would have to be
  8-periodic and 31-periodic at once).

Open: any scheme at 32 that is not one of these. I have no candidate.

## 36 bowlers

Bowlers = GF(9) × 4 layers, as in the current round.

* **Lanes f(j) + h** (lane pair follows the translation): a pattern with no same-layer
  couples exists (it is the transversal block), but one with all 16 same-layer classes
  was not found by randomised search (`base.cpp`, about 120 restarts of 300 000 nodes;
  not exhaustive) and a rough count says there are at most a handful. Astra's current
  blocks are one doubled/one missing offset away from this, consistent with it being rare.
* **Lanes fixed by a group of order 4** (bowlers = group × 9 layers; pattern = one week
  of the nine layers + two base weeks developed). Within designs invariant under
  translating the layers (GF(9), lanes j holding layers j + squares and j + non-squares):
  `v36_alg.py` checks all 576 maps for Z_4 and for Z_2². Z_4: 64 valid patterns but all
  leave out the same difference for every layer pair, so four of them cannot be
  combined; Z_2²: none. Without that invariance CP-SAT (`z4_search.py 9 1 out.json`) was
  undecided after 5 minutes.
* **Lanes fixed by a subgroup of order 3** ("kernel" K): group on lane (u, v) of the base
  week moves to (u + h0, v) in week h. Then same-layer couples whose difference is in K
  cannot be in the pattern, so the three long patterns need three different kernels and
  the 8-week pattern cannot be translation-invariant. A single perfect 9-week pattern of
  this kind is easy (`REQUIRE=0 WORKERS=5 python v36_parts.py 1 1 out.jsonl`, 2 s;
  `pattern36_example.json`: 486 couples, 81 of them same-layer). For a full round each
  long pattern must contain the 8 same-layer classes of the other two kernels; with that
  requirement CP-SAT found nothing (and no proof either) in 5 × 2 min (1 worker),
  2 min (5 workers), 11 min (2 workers) and 9 min (5 workers).
  Tying the three long patterns by an order-3 map (`v36_search.py`): undecided after
  100 s × 5 workers; and if that map fixes the layers, the couples left for the 8-week
  pattern form a three-part graph (no foursome possible), so the layers must be permuted.
  **This is the route I would continue**: more solver time on `v36_parts.py`, then match
  three patterns (every difference class used at least twice) and solve the 8-week
  pattern on the 432 left-over couples.

## 24 bowlers

Nothing new. Known: at most 18 bowlers can be perfect in a 6-week pattern, so excess is
at least 12 per 6-week pattern, 36 in total; `4way/v24_oil` has 306. The "Z_5 plus four
fixed bowlers" shape is impossible by the same count of same-layer couples as in
METHODS.md. I did not get to a search with a smaller symmetry group.

## Files

| File | What |
|---|---|
| `v20.json` | the 20-bowler schedule |
| `check.py` | independent check of requirements 1–9, JSON only |
| `v20_baseweeks.py`, `v20_classes.py`, `v20_exact.py`, `v20_build.py`, `finish.py` | reproduce `v20.json` (in that order) |
| `bw20.json`, `cls20.json`, `v20_best_exact.json` | their saved outputs |
| `v20_lns.py` | the improvement attempt that found nothing |
| `base.cpp` | randomised/complete DFS for "lane f(j)+h" base weeks (z5, z9, f9) |
| `z4_search.py`, `v36_alg.py` | order-4 fixed-lane schemes |
| `v32_parts.py`, `v32_pair.py`, `v32_obstruction.py` | the Z_7 scheme and its obstruction |
| `v36_parts.py`, `v36_search.py` | the kernel scheme for 36 |
| `patterns_build.py`, `pattern32_*.json`, `pattern36_*.json` | two single perfect patterns, verified |

```sh
cd contrib/pattern-lanes-2026-12-13/fours
python3 check.py
python3 v20_baseweeks.py bw20.json
uv run --with ortools==9.15.6755 python v20_classes.py bw20.json cls20.json
python3 v20_exact.py bw20.json v20_best_exact.json 100000 1      # about 20 CPU-minutes; needs c++
python3 v20_build.py v20_best_exact.json v20.json
uv run --with ortools==9.15.6755 python v32_obstruction.py
python3 v36_alg.py
python3 patterns_build.py
```

CP-SAT runs with several workers are not bit-reproducible; the saved JSON files are the
ones the schedule was built from.
