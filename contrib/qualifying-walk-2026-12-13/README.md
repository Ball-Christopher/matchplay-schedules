# Less walking in the qualifying draws (13 December 2026)

Search code and results behind the low-walking draws in `qualifying/`
(`qualifying/results/walk/`, `qualifying/archive/README.md`).

Lane pairs stand in a line; a move from pair p to q walks |p − q| pairs. The
ten score fields of every draw must not get worse. Draws then compare on
worst bowler's walk + longest single move, then worst walk, then total walk
(`model.walk_key`). Nobody may stay on a pair, or return to it after one block,
more often than in the old draw.

| file | what it does |
|---|---|
| `walk.cpp` | simulated annealing. Mode 0 keeps who shares a pair, and moves whole groups between pairs, swaps pairs throughout and reorders blocks. Mode 1 also swaps single bowlers, with a penalty on any couple meeting twice. Targets: every bowler's total ≤ W, every move ≤ L, stays and quick returns limited, lane-pair balance kept. |
| `common.py` | job format for `walk.cpp`, walking statistics |
| `search.py` | rounds over all draws with B ≥ 2: for each longest move L, ask for a smaller worst + longest, or the same with less walking; best so far in `results/best.json` |
| `special.py` | the nested draws: 32 bowlers (10, 11, 12 blocks; two five-block sessions; two blocks before any return; side alternation), 40 bowlers (eleven blocks start with the ten), 50 bowlers (seven blocks are the first seven of eight). The last block of an extension is placed by an assignment problem. `results/special.json` |
| `seats.py` | bowling order inside the groups (CP-SAT): positions and sides within one of the average, no couple following twice |
| `assemble.py` | builds playable draws into `qualifying/results/walk/`, keeping only draws no worse on any score field |
| `tables.py`, `compare.py` | rewrite the printed draw tables, and write `qualifying/archive/README.md` |
| `log/` | output of the runs |

What was run (5 cores, about 55 minutes of search in all; logs in `log/`):

```sh
c++ -std=c++17 -O3 walk.cpp -o walk -pthread
uv run --with ortools python search.py 0 14          # groups kept: 3 rounds, stopped early
uv run --with ortools python search.py 1 30          # new groups where nobody meets twice: 2 rounds, stopped early
uv run --with ortools --with scipy python special.py 2 8x4
uv run --with ortools --with scipy python special.py 2 10x4 10x5
uv run --with ortools python search.py 2 8 M8_K3_B4 ... M10_K4_B9   # mode 2 (cool start) on 8x3, 10x3, 8x4, 10x4, B >= 4
uv run --with ortools --with scipy python assemble.py
cd ../../qualifying && uv run --with ortools python build_schemes.py && python3 verify.py && python3 report.py > results/tables.md
cd - && python3 tables.py && python3 compare.py
```

The searches were stopped when a round improved few draws (search 0: 41 of
331 in round 3; search 1: 47 of 177 in round 2; search 2: 3 of 29). More time
would still help the larger draws, for example 10×4 with 6 to 9 blocks.
