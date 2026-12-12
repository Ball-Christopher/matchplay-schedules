# Regular hybrids for 34, 37 and 38 bowlers (13 December 2026)

Every couple in a group scores, every couple meets exactly once, and every bowler has the same mix of 2-, 3- and 4-way
nights. The library had no regular hybrid for any of these three sizes.

## Results

| Bowlers | Weeks | 2/3/4-way nights | Lane pairs | Bowlers off | Wrapped | What it beats | File |
|---|---|---|---|---|---|---|---|
| 34 | **13** | 3 / 0 / 10 | 10 | 0 | 6 | no regular hybrid before; shortest possible | `v34_13w_3-0-10` |
| 34 | **13** | 3 / 0 / 10 | 9 | 0 | 19 | same length, one lane pair fewer | `v34_13w_3-0-10_9lanes` |
| 34 | 17 | 3 / 12 / 2 | 12 | 0 | 0 | new mix, same shape every week | `v34_17w_3-12-2` |
| 34 | 17 | 9 / 0 / 8 | 13 | 0 | 0 | new mix, same shape every week | `v34_17w_9-0-8` |
| 37 | **14** | 0 / 6 / 8 | 11 | 3 | 0 | no regular hybrid before; shortest possible | `v37_14w_0-6-8` |
| 37 | 17 | 6 / 3 / 8 | 12 | 0 | 36 | new mix, exact lanes | `v37_17w_6-3-8` |
| 38 | **16** | 1 / 9 / 6 | 13 | 0 | 0 | no regular hybrid before | `v38_16w_1-9-6` |
| 38 | 17 | 7 / 0 / 10 | 12 | 0 | 24 | new mix | `v38_17w_7-0-10` |
| 38 | 17 | 7 / 0 / 10 | 10 | 0 | 58 | same groups, fewest lane pairs for them | `v38_17w_7-0-10_10lanes` |

Every file passes `python3 hybrid/verify.py`; playing positions are balanced in all of them. "Wrapped" counts lane pairs
holding two separate 2-way matches, over the season. The asymmetric library already has 34 in 12 weeks, 37 in 14 and 38
in 14; these are the versions where everybody in a group scores.

## Proofs

- **34 in 13 weeks and 37 in 14 are the shortest possible regular hybrids.** In R weeks a3 + 2·a4 = v − 1 − R, with
  a3·v divisible by 3 and a4·v by 4. For 34 bowlers no mix fits in 11 or 12 weeks, and 3/0/10 is the only one in 13.
  For 37 only 0/0/12 fits in 12 weeks, which would need all 37 bowlers in foursomes every week; nothing fits in 13.
  The only mixes are 0/6/8 in 14 and 0/12/4 in 16 (none in 15).
- For 38 the only mixes below 17 weeks are 1/0/12 (13), 1/3/10 (14), 1/6/8 (15) and 1/9/6 (16).
- **38 in 14 weeks (1/3/10) has no relabelling of order five.** It would fix eight bowlers and four weeks. Each fixed
  bowler meets the other 30 in foursomes in the ten moving weeks, with three bowlers from different 5-cycles. That leaves
  six bowlers per moving week. Couples within a 5-cycle form 12 orbits and can only meet among those six, which cover at
  most three orbits per base week, so at most 6 of 12.
- Lane pairs: 9 is the fewest for the 34-bowler groups (7 + 2 halves-rounded-up, or 5 + 4), 11 for the 37-bowler
  14-week groups and 13 for the 38-bowler 16-week groups (a week has that many groups and at most one 2-way match).

## Method

1. **Choose a relabelling g and how it moves bowlers and weeks** (`cycle_types.py`). Counting around a fixed bowler
   decides which cycle lengths can work. The useful ones:
   34 in 13: bowlers 15 + 15 + 3 + 1, weeks 5 + 5 + 3. 34 in 17: bowlers 17 + 17, weeks 17.
   37 in 14: bowlers 6×6 + 1, weeks 3 + 3 + 2 + 2 + 2 + 2. 37 in 17: 6×6 + 1, weeks 6 + 6 + 3 + 2.
   38 in 16: 6×6 + 1 + 1, weeks 6 + 6 + 3 + 1. 38 in 17: 12×3 + 2, weeks 12 + 4 + 1.
2. **Find the base weeks.** `orbit_solve.py` does it exactly with CP-SAT (the 34s). `orbit_anneal.c` with
   `orbit_anneal.py` draws a template (groups of each size and stabiliser in each base week) and anneals the bowlers into
   it. `race.py` tries many templates briefly and then repeats on the best. This is much faster than CP-SAT: the
   34-bowler case takes under a second, 37 in 14 weeks about five minutes, 38 in 16 about two.
3. **Complete without symmetry** (`complete.py`): keep the foursomes of a near-solution and let CP-SAT choose all the
   2-way matches freely. This gave 38 with 7/0/10. (37 with 6/3/8 came from the same script.)
4. **Lanes** (`lane_anneal.c`, `lanes_fast.py`), then positions with `tools/positions.py`.

Build the C programs with `cc -O3 -o orbit_anneal orbit_anneal.c -lm` (likewise `lane_anneal`) in the working folder.
Weekly groups without lanes are in `raw/`. `lanes.py` (exact CP-SAT lanes) and `lns.py` (repair under a smaller
symmetry) are included but gave nothing the annealers did not.

## Not found (not proven impossible)

- **38 in 15 weeks (1/6/8).** With order six (6×6 + 1 + 1, weeks 6 + 3 + 3 + 2 + 1), 25 annealing runs
  ended one orbit of six couples short (one orbit missed, one met twice) and none finished, in about 25 minutes on a
  busy machine. The 37-in-14 and 38-in-16 draws came out of the same kind of near-misses, after fewer of them, so this is
  the best target for a longer run: groups by week type (6, 0, 54), (12, 30, 0), (0, 30, 6), (0, 4, 16), (1, 12, 0),
  i.e. totals of 2s, 3s and 4s over each cycle of weeks.
- **38 in 14 weeks (1/3/10).** Order five is impossible (above). Every cycle type of order 15, 18, 20, 27 and 30 that
  passes the counting filter was refuted by CP-SAT (filter limit: no nontrivial power fixes more than 13 bowlers). With
  order six (6×6 + 1 + 1, weeks 6 + 3 + 2 + 2 + 1) the best short run had cost 6 (about three orbits missed).
- **37 in 14 weeks with exact lanes on 11 pairs.** Best is 3 bowlers off for the one set of groups found. Other groups
  from `race.py` may do better.
- **37 in 16 weeks (0/12/4).** Orders 4, 6 and 12 with all bowlers but one in full cycles admit no template (counting).
  It is longer than the 14-week draw, so it was not pursued.
- **34 in 14, 15 and 16 weeks** (3/3/8, 3/6/6, 3/9/4): not searched once 13 weeks was found.
- 38 in 13 weeks (1/0/12): skipped, as briefed.
