# Polishing lanes and week order

Used on 13 December 2026 to re-lay the league schedules so bowlers seldom stay on the same lane pair two weeks running, and lanes stay closer to even within each oil pattern. The groups, couple counts, season lanes, positions and prefix spreads are kept no worse. METHODS section 18 has the account; [archive/2026-12-13](../../archive/2026-12-13/README.md) has the old files and a per-file comparison.

| File | What it does |
|---|---|
| `metrics.py` | The measures, read from `docs/schedules.json`: same lane two weeks running, lane excess per pattern, repeated groups, walking. |
| `prep.py` | Writes the search input (one line per schedule: blocks, rounds, pinned weeks, groups per lane pair). |
| `polish.cpp` | The annealer. `./polish INPUT SECONDS RELABEL WALKWEIGHT [ID,ID...] 2> results.jsonl`. Moves: swap lane pairs within a week; swap two weeks of the same format within a block and round; with RELABEL=1, rename bowlers within an unpinned round. Weights can be set with the environment variables WP, WS, WO, WC, WR, WF (pattern lanes, same lane, same opponent, clash, repeated groups, season lanes); NT sets the number of threads. |
| `apply.py` | Writes one-round results back to the files, keeping their layout and header and re-assigning positions in the plain trios and fours files. |
| `x2write.py` | Writes the two-round files: round 1 is the current one-round file, unchanged, and round 2's positions come from CP-SAT (needs `ortools`). |
| `results-2026-12-13.jsonl`, `x2-results-2026-12-13.json` | The results applied that day. |

Build: `c++ -std=c++17 -O3 polish.cpp -o polish`. Results depend on the random seed and machine load, so a rerun gives different but comparable lanes.

Left unchanged on purpose: `4w16` and `4w12-oil` (no gain without worse lanes); five hybrids and asymmetric draws whose bowlers off balance would rise; `as24-1-2-6` and `as24-2-0-7` (tied to the published 24-bowler paper); `hy36-3-1-10` (its README names particular weeks).
