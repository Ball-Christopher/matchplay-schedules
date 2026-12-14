# Takeover balance for the qualifying draws (14–15 December 2026)

Bowler *a* **takes over from** *b* once for every earlier block in which *b*
bowled on the pair *a* is on now. For each couple the gap is
|a-from-b − b-from-a|. The library now scores (largest gap, total gap) after
the ten fields and before walking (`model.succession`, `succ_key`; see "Taking
over a pair" in `qualifying/README.md`). This folder holds the search that
re-laid the draws for it.

## Files

* `full.cpp`: simulated annealing over the whole draw. Moves: swap two bowlers
  between pairs in a block, swap seats within a pair, swap two pairs in a
  block, swap two blocks, swap two bowlers everywhere. The stored ten-field
  score is a cap: any field above it is a violation, weighted up during a run
  (4 to ×10⁴). Takeover gaps cost Σ d·64^(d−1), so the worst couple dominates;
  walking is a tie-break, then a second phase cuts walking without letting
  takeovers or balance get worse. Restarts cycle starting temperatures 3, 128,
  4096.
  Input (stdin): `M K B secs seed stays_max qr_max`, the ten caps, then B lines
  of bowlers (0-based, pair by pair). Output: a key line, then the draw.
  Build: `c++ -O2 -std=c++17 -o full full.cpp`.
* `succ.cpp`: the first version (groups fixed, lanes and block order only).
  Kept for reference; `full.cpp` supersedes it.
* `exact_fixed.py`: exact best (largest, total) gap when a draw's groups and
  bowling orders are kept: every lane layout (block 1 fixed; needs B ≤ M) times
  every block order. `python3 exact_fixed.py ID ...`. Proved that 8×4 for 6
  blocks cannot do better than (3, 416) with its groups.
* `count_layouts.py`: how many lane layouts a draw's groups allow.
* `run_all.py`: runs `full.cpp` on every draw except the seven nested ones and
  one-block draws, from every library draw that ties the recommended one on the
  ten fields (and the stored best from earlier passes). Accepts a result only if
  the ten fields are equal or better and nobody stays on a pair or comes straight
  back more often. Pass 1 also runs `exact_fixed.py` (in its own process, 5
  minutes at most) where B ≤ min(M, 8) and there are at most 50 layouts.
  Best per draw kept in `results/best.json`.
  `python3 run_all.py SECONDS_SCALE PASS [ID ...]`; search time per start is
  max(2, scale·M·K·B/100) seconds.
* `try.py`: quick trial on a few ids.
* `check.py`: independent check (does not use `model.py`) of the stored
  `succession` fields, lane balance and seating.
* `log/`: run logs.

## Runs

Pass 1 at scale 5 (the first attempt stalled for two hours inside the exact
layout count for M10_K4_B8; the count now runs with a time limit), then pass 2
at scale 5 over all 345 draws. Three draws (M4_K4_B9, M7_K5_B11, M7_K5_B12) had
no accepted result, because the search had found draws better on the ten fields
and the runner then accepted only exact ties; with ties-or-better accepted, a
rerun at scale 10 (pass 4) found draws for all three.

The draws were written to `qualifying/results/succession/` (1-based) and
`build_schemes.py` picks, among draws with the best ten fields and no more
stays or quick returns than the draw walking alone would pick, the one with the
best takeovers, then walking.

## Results

Over the 352 draws with two or more blocks: every couple within 1 in 82 draws
(44 before), worst couple 5 or more apart in 71 (160), largest gap 9 (11),
gaps added 101358 (123032). Walking costs: total 119838 pairs (106718), worst
walks summed 5668 (4813), full-width moves in 284 draws (222). Per-draw
figures: `qualifying/archive/README.md`.

Where nobody meets twice, swapping a bowler between groups almost always
breaks the design, so those draws improve mainly through lanes and block order.
Draws with more blocks than pairs gain most.
