# Sharing a pair for the qualifying draws (15 December 2026)

A couple **share a pair** once for every earlier block in which one of them
bowled on the pair the other is on now: a-takes-over-from-b plus
b-takes-over-from-a. The takeover gap (contrib/succession-2026-12-14) only
asks that the two counts be level; two each way is level but worse mixing than
one each way. The library now scores `share_max` (worst couple) and
`share_over` (excess over the even share, ceil(total / couples)), and compares
takeovers and sharing together: worst takeover gap, worst sharing, takeover
total, sharing total (`model.turn_key`). See "Sharing a pair" in
`qualifying/README.md`.

## Why only some draws can change

A couple's sharing is the visits they make to the same pairs minus their
meetings (checked on every draw). Where B is a multiple of M every bowler
visits every pair B/M times, so sharing is fixed by the meetings, which the ten
fields already balance. Elsewhere it depends on which pairs each bowler visits
(or visits an extra time), which no earlier field looks at.

## Files

* `share.cpp`: simulated annealing over the whole draw, derived from
  `../succession-2026-12-14/full.cpp` (same moves). The ten stored fields,
  stays, quick returns and the worst takeover gap are caps. Energy: sum over
  couples of e·64^(e−1) for sharing excess e (weight 1/4, 1, 64 or 4096 by
  restart) plus the same over takeover gaps. Every fourth restart is a plain
  descent on (violations, succ_max, share_max, share_over) with ties accepted:
  on rigid draws, where nearly every bowler swap breaks the meeting design, the
  annealer alone got stuck. Build: `c++ -O2 -std=c++17 -o share share.cpp`.
* `run_all.py SCALE PASS [ID ...]`: every draw with `share_over` > 0 except the
  seven nested ones, from the recommended draw and every saved draw tying it on
  the ten fields (plus the stored best). Search time per start
  max(24, SCALE·M·K·B/100) seconds. Accepts a result only if the ten fields tie
  or improve, the worst takeover gap does not rise, and stays and quick returns
  do not rise. Best per draw in `results/best.json` (0-based).
* `write_results.py`: writes draws that beat the library to
  `qualifying/results/sharing/` (1-based) and prints what changed.
* `log/`: run logs.

## Runs

Pass 1 and pass 2 at scale 10 over the 268 draws with `share_over` > 0 (about
30 minutes each on 16 threads); pass 2 also started from pass 1's best. Before
the descent restarts and the 24-second minimum, short trials left rigid draws
such as M8_K4_B4 untouched although lane swaps alone improve them.

## Results

154 draws re-laid (`write_results.py` output in `log/write.txt`). Over the 352
draws with two or more blocks: worst couple at the even share in 118 (79), 2
or more above it in 56 (94), excess added up 9508 (11477). Worst takeover gaps
improved where the search found it (within 1 in 94 draws, 89 before; 5 or more
apart in 49, 63 before) but takeover totals rose to 100006 (98058). Total
walking 121550 (119996). Nobody's worst sharing rose, and none of the 35 draws
from Astra's six-, eight- and ten-block searches changed. Per-draw figures:
`qualifying/archive/README.md`.

The 4-block draws on 7 to 10 pairs: 7 × 2, 8 × 2, 9 × 2, 10 × 2, 10 × 3 and
10 × 4 reach the even share of 2; 7 × 3, 8 × 4, 9 × 3, 9 × 4, 9 × 5 and 10 × 5
are at 3; 7 × 4, 7 × 5, 8 × 3 and 8 × 5 are still at 4. Whether these four can
reach 3 without a worse takeover gap is open.
