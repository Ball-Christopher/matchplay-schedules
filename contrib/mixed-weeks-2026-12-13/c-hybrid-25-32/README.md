# Regular hybrids, 25 to 32 bowlers (13 December 2026)

Every couple in a group scores. All files pass `python3 hybrid/verify.py` with balanced positions, and with exact lanes unless "Off" says otherwise.

| Bowlers | Weeks | Mix 2/3/4 | Lane pairs | Off | Wrapped | File | Beats |
|---:|---:|---|---:|---:|---:|---|---|
| 26 | 10 | 1/3/6 | 9 | 0 | 0 | `v26_10w_1-3-6.json` | regular hybrid in 14 weeks (7/3/4); equals the asymmetric draw's 10 weeks |
| 26 | 10 | 1/3/6 | 8 | 0 | 1 | `v26_10w_1-3-6_8lanes.json` | same groups on the fewest possible lane pairs |
| 26 | 11 | 1/6/4 | 9 | 0 | 0 | `v26_11w_1-6-4.json` | new regular mix; the library has this mix only as an asymmetric draw |
| 26 | 11 | 1/6/4 | 8 | 0 | 3 | `v26_11w_1-6-4_8lanes.json` | different groups, fewest possible lane pairs and wraps |
| 26 | 13 | 1/12/0 | 9 | 0 | 0 | `v26_13w_1-12-0.json` | not new: `3way/v27_vacant.toml` written as a hybrid |
| 26 | 13 | 7/0/6 | 10 | 0 | 0 | `v26_13w_7-0-6.json` | mix listed as not found |
| 26 | 13 | 7/0/6 | 7 | 0 | 39 | `v26_13w_7-0-6_7lanes.json` | same groups on the fewest lane pairs |
| 30 | 11 | 1/2/8 | 8 | 0 | 7 | `v30_11w_1-2-8.json` | regular hybrid in 15 weeks (1/14/0) |
| 30 | 11 | 1/2/8 | 9 | **2** | 3 | `v30_11w_1-2-8_9lanes.json` | trade-off only: re-sorted weeks, 4 fewer wraps, 2 bowlers off |

The 30-bowler draw is `hybrid/asymmetric/draws/v30_11w_1-2-8.json` with its lanes unchanged. `conv30.py` confirms that its
60 foursomes, 20 trios and 15 doubles are all complete scored groups, so it was a regular hybrid all along. Eleven weeks is the
shortest possible (10 was already excluded).

## Proofs

- **26 in 10 weeks (1/3/6) needs 8 lane pairs.** There are 26 trios and 39 foursomes. On 7 lane pairs (70 lane-weeks) they leave 5 for
  13 doubles, and 5 lane-weeks hold at most 10. The 8-lane file reaches this.
- **26 in 11 weeks (1/6/4) needs 8 lane pairs and, on 8, at least 3 wrapped lanes.** 52 trios and 26 foursomes fill 78 lane-weeks, more than
  7 x 11 = 77. On 8 lane pairs there are 91 groups in 88 lane-weeks.
- **30 in 11 weeks (1/2/8) on 8 lane pairs needs 7 wrapped lanes**: 95 groups in 88 lane-weeks. The file reaches this.
  Without wrapping, at least 9 lane pairs are needed (95/11 > 8).
- **29: no regular mix below 14 weeks** (`count29.py 29 14`). The number of doubles needs a2 even, trios a3 divisible by 3, foursomes a4
  divisible by 4. With a2 + 2 a3 + 3 a4 = 28, the only such mix under 14 weeks is 4/0/8 in 12, which has no trios, and 29 is odd. The existing
  4/6/4 in 14 weeks is therefore the shortest.
- **31, 0/3/8 in 11 weeks: no draw whose groups have a Z_31 symmetry.** 400 designs, 16 classes up to multipliers, none splits into weeks
  (`exhaust.py`, SAT, exhaustive). Order 5 is excluded for both 31-bowler mixes: the fixed bowlers would number 1, 6 or 11. One cannot hold a fixed
  trio (both mixes need one). Six would need two foursomes meeting in two bowlers (0/3/8) or three trios and a foursome (0/9/4), which do not fit.
  Eleven have 55 couples, which is not a multiple of 3.
- **25, 0/6/4 in 10 weeks: no draw whose groups have a regular Z_25 or Z_5xZ_5 symmetry** (16 and 2 classes, exhaustive). With Z_5
  acting on weeks too (5 tracks), none has an extra symmetry of order 2, 3 or 4 fixing both base weeks (`try25.py`, exhaustive). With order 3,
  Z_6 and S_3 extensions are excluded except one Z_6 case that timed out at 420 s (`try25b.py`), and A_4 acting on bowlers and weeks is excluded
  (`auto.py ... A4 ... "1:4"`, 56 cases).

## Not found (searched, not proved impossible)

"Designs" are block designs with every couple once and the right mix. "None" means the SAT solver proved that the design cannot be split into weeks.

- **25, 0/6/4 in 10 weeks.** 2,149 and 1,909 A_4 designs, 233 Z_5, 97 and 55 Z_6, 54 Z_3, 42 Z_4, 7 V_4: none. Orders 8 and 24 with a fixed bowler
  have no design at all. The raw Z_5 and Z_3 SAT models timed out at 95 s. Annealing on the Z_5 quotient repeatedly stopped one couple
  orbit short (5 couples twice, 5 never), and on Z_3 two orbits short.
- **31, 0/3/8 in 11 weeks.** 219, 241 and 435 A_4 designs, 56 and 3 Z_6, 18 S_3, 9 and 7 Z_3: none. Order 9, 10 and 15 actions have no design.
  Annealing on Z_3 stopped at six orbits. A sweep of A_4 acting on weeks too was stopped part way.
- **31, 0/9/4 in 13 weeks.** 92 Z_31 classes: 91 excluded, one timed out at 60 s. 71 Z_9, 55 Z_3 x Z_3, 21, 26 and 106 A_4, 16 and 18 Z_6,
  26 and 35 S_3, 78 and 98 Z_3 designs: none.
- **26, 1/9/2 in 12 weeks.** 59 Z_13 designs, 5 and 16 Z_6, 56 Z_3: none (two more timed out). Barely searched; each takes seconds.
- **26, 1/3/6 on 8 lane pairs with no wrapped lane.** Needs at most 8 groups every week. None in 2,247 Z_13 designs (sampled until 200 repeats
  in a row) or 346 Z_6 designs.
- **30, 1/2/8 with no wrapped lane on 9 lane pairs.** None of the 16 ways to delete a matched pair from `v32_1-0-10` can be re-sorted into weeks of at
  most 9 groups (SAT, exhaustive), nor can 80 Z_15 designs. On 10 lane pairs weeks of at most 10 groups exist, but annealed lanes
  stayed 12 visits out of balance. Exact lanes on 9 pairs with 3 wraps were not found (best: 2 bowlers off).

## Method

1. Build a block design first: every couple once, every bowler with the right mix, symmetric under a group acting on the bowlers only
   (`cyc.py`, later the general and faster `gdes.py`).
2. Ask a SAT solver (CaDiCaL) to sort its groups into weeks. The weeks need not be symmetric. This took 102 designs for 26 bowlers in 10 weeks,
   and 4 (A_4) or 65 (Z_6) in 11 weeks.
3. Lanes by CP-SAT (`lanes.py`) or annealing (`lanean.c`, `lanean.py`), then `tools/positions.py`.

Other scripts: `twin.py`, `ptwin.py`, `auto.py` (symmetry on weeks too, quotient SAT), `qanneal.c/.py` (annealer on the quotient),
`exhaust.py` (all designs of a regular abelian symmetry), `reres.py`, `del32.py`, `loop30.py` (re-sort the 30-bowler groups), `conv.py`, `sweep.sh`.
Python needs `ortools` and `python-sat`.
