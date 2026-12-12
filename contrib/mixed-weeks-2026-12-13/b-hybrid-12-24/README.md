# Regular hybrids for 12 to 24 bowlers with mixed weeks

Every couple in a group scores, every couple meets once, and every bowler has the same mix of 2-, 3- and 4-way nights. All files pass `hybrid/verify.py` with no bowlers off lane balance and balanced positions.

## Results

| Bowlers | Weeks | Mix (2/3/4) | Lane pairs | Bowlers off | Wrapped | Beats | File |
|---:|---:|---|---:|---:|---:|---|---|
| 14 | **7** | 1/6/0 | 5 | 0 | 0 | hybrid library, 9 weeks on 7 lane pairs | `v14_7w_1-6-0.json` |
| 18 | **8** | 1/5/2 | 6 | 0 | 0 | 1/8/0, 9 weeks on 6 lane pairs with 3 wrapped | `v18_8w_1-5-2.json` |
| 18 | **8** | 3/1/4 | **5** | 0 | 11 | the same, with one lane pair fewer | `v18_8w_3-1-4.json` |
| 20 | **8** | 1/3/4 | 6 | 0 | 2 | 4/0/5, 9 weeks on 5 lane pairs | `v20_8w_1-3-4.json` |
| 24 | 9 | 2/0/7 | **6** | 0 | 12 | 0/4/5, 9 weeks on 8 lane pairs | `v24_9w_2-0-7_6lanes.json` |
| 24 | 9 | 2/0/7 | 7 | 0 | 6 | the same, fewer wraps | `v24_9w_2-0-7_7lanes.json` |

- **14.** This is the 15-bowler trios round with one bowler removed. It is `3way/v15_vacant` seen as a hybrid, so the grouping is not new. The hybrid library did not list it.
- **18 on five lane pairs.** 51 groups in 40 lane slots need at least 11 wraps, so 11 is the minimum.
- **20.** 50 groups with 10 doubles need at least 45 lane slots, so six lane pairs is the minimum for this mix and two wraps the minimum on six. CP-SAT found exact lanes on seven lane pairs infeasible for every set of groups tried.
- **24.** Uniform weeks are impossible for 2/0/7 (`hybrid/tools/uniform/check017/packing24`). Here six weeks have four foursomes and four doubles, and three weeks have six foursomes. 12 wraps on six lane pairs is the minimum. The asymmetric draw already did nine weeks on six lane pairs; this one scores every couple in a group.

## Proofs

- **14 in five weeks (1/0/4): impossible.** 14 foursomes with at most three a week means some week is 4+4+4+2. No set of groups contains such a week (`ex14b.py`). This agrees with the earlier z3 result.
- **14 in six weeks (1/3/2): impossible.** Seven foursomes, two per bowler, are the vertices of a 4-regular graph on seven vertices with the bowlers as edges. There are two such graphs and 12 ways to split the foursomes into weeks. Exact cover rules out every one, and CaDiCaL agrees (`ex14.py`). Folder `a-small-asym` reached the same result separately. No other mix counts out in six weeks, so **seven is the shortest for 14**.
- **20 in seven weeks (1/0/6): impossible.** 30 foursomes in seven weeks force a week with five. Fix those five. The ten doubles then form one of seven multigraphs on them, and none can be completed (`gdd210.py`, repeated by `controls.py` with a second solver). No other mix counts out in seven weeks, so **eight is the shortest for 20**.
- **12 with 2/0/3 in five weeks: impossible.** Nine foursomes with three per bowler give 12 x 3 = 36 meetings of two foursomes, which is every pair of foursomes. So no two can share a week, and nine weeks are needed.
- **12 with 1/2/2 cannot improve on `v12_0-4-1`.** Three lane pairs hold 12 bowlers only with no trios, so it needs four, which the library draw already has with exact lanes and no wraps.
- **18 in seven weeks (1/2/4): impossible.** The 12 trios, two per bowler, are the vertices of a cubic graph with the bowlers as edges. There are 94 such graphs (85 connected, matching the known count). For each, every set of 18 foursomes and 9 doubles covering the other 117 couples was enumerated: 13.3 billion search nodes, 412 sets listed (equivalent ones included). None splits into seven weeks (`ex18.py` for the graphs, `run18.py` and `run18a.py` for the search, logs `run18*.log`). No other mix counts out in seven weeks, so **eight is the shortest for 18**. Six weeks fail by counting. The main Claude session repeated the whole search with its own solver and no symmetry reduction (`recheck18/`, a few seconds): the same verdict on all 94 graphs, and identical counts on the 21 that the original also ran without symmetry.

## Not found

- **24 with 1/2/6 in nine weeks.** Not proved impossible. Ruled out by complete search: symmetries of order 7 and 9, Z3xZ3, the cyclic action of order 8 with bowlers in three 8-cycles and weeks 8+1, and S3 with bowlers in four orbits of six and weeks 6+3. S3xZ3 and A4 gave nothing for actions with a week orbit of at least three and at most 12 bowlers in short orbits. Other S3, Z6 and Q8 actions were stopped on time (up to 400 CPU seconds a branch). It would need at least seven lane pairs, since trios leave a seat empty.
- **12 with 1/2/2 in five weeks.** Not searched, because it cannot beat the library draw.

## Method

Assume a small symmetry group acting on bowlers and weeks, reduce to one group per orbit, and solve the quotient by exact cover. Doubles are exact-cover items, which prunes far better than the SAT encoding: cases CaDiCaL left open after 400 CPU seconds finish in under two.

- `orbsat.py`, `scan.py`, `rscan.py`, `rall.py`: cyclic symmetries. `rscan.py` also removes equivalent starting groups.
- `orbgrp.py`, `gscan.py`: any small group (Z2xZ2, S3, Z3xZ3, Q8, ...). This found the 20- and 24-bowler draws.
- `one.py`: one named action for longer. Set `FAST=1` to use `fx.cpp` when every bowler has exactly one double.
- `o3.py`, `f20b.py`: order-3 cases split by the fixed weeks.
- `xc.cpp`, `fx.cpp`: the exact-cover solvers. `controls.py` checks `fx.cpp` against known counts (840 for STS(9), 1,108,800 for S(2,4,13)).
- `lanes.py`: exact lanes with fewest wraps (CP-SAT), then positions with `tools/positions.py`.
- `raw/`: groups before lanes. `logs/`: run output.

Build with `clang++ -O3 -std=c++20 -o $TMPDIR/xc_b xc.cpp` and `clang++ -DTH=6 -O3 -mcpu=native -std=c++20 -o $TMPDIR/fx_b fx.cpp`, and copy `fx_b` to `fx2_b`. Python needs `python-sat`, `ortools` and `networkx`.
