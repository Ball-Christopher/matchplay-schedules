# Oil patterns in three main two-round files

All three are settled for the current round 1. Two files have a better round 2 with the fewest patterns possible. The third already had the fewest.

| File | Old round 1 | Now | Fewest possible with this round 1 | Result |
|---|---:|---:|---:|---|
| `3way/v18_x2` | 10 | 12 | **8** | [new draw](draws/3way-v18_x2.json) with 8, better than before 13 December |
| `3way/v30_x2` | 18 | 21 | **20** | [new draw](draws/3way-v30_x2.json) with 20; 18 is impossible |
| `4way/v24_x2` | 16 | 22 | **22** | keep the current file; 16 to 21 are impossible |

Nothing in the library has been changed. The draws are full files (JSON and TOML, positions included) and round 1 is copied exactly.

## Lower bounds

Cutting greedily is optimal for a fixed order. If round 1 cuts into *g* blocks, the last of *t* weeks, only that last block can be shared with round 2. The other *t* + *r* weeks need at least ⌈(*t* + *r*)/*L*⌉ blocks, where *L* is the longest clash-free run: 8, 14 and 7 weeks here, because a bowler runs out of new opponents. `bound.py` gives:

- 18 trios: 5 + ⌈18/8⌉ = 8
- 30 trios: 17 + ⌈31/14⌉ = 20
- 24 fours: 17 + ⌈27/7⌉ = 21

### Why 24 in fours can't reach 21

With 21 patterns, 27 weeks (round 1's last 4 and all of round 2) must fill four blocks of at most 7. So round 2 starts with 2 or 3 weeks that join round 1's last block.

1. **Two weeks, then 7 + 7 + 7.** Every 7-week packing leaves eight disjoint triangles unmet ([packing24](../../../hybrid/tools/uniform/check017/packing24/README.md)). In round 2 every couple meets three times, so the two opening weeks would have to consist of exactly the couples in 24 triangles. Two clash-free weeks contain no triangle except inside one foursome, and a foursome's six couples can't be split into triangles (each bowler has three of them, an odd number). Impossible.
2. **Three weeks, then two 7s and a 6 in any order.** `tail24.py` and `case24.py` list every week that avoids round 1's last block: 124 weeks, and only 2 sets of three that fit together. Counting couples again, the graph of those three weeks must be two disjoint sets of eight triangles plus *H*, the couples that the 6-week block leaves unmet. There are 16,704 ways to choose the triangles, giving 13 graphs *H* up to renaming (`types24.py`).
3. The packing24 search visits every 6-week packing of 24 bowlers up to renaming. `cliques6.cpp` is that program with one line added to print them. `match24.py` compares what each leaves unmet with the 13 graphs. All 20,981 packings (the published count) were compared, by nauty certificate and separately by counts of closed walks. **None matches.**

So 22 is the fewest. The proof is computer-assisted and rests on packing24's list of starting triples being complete. The regenerated list has the published digest, and the packing counts agree with the published ones.

## The new draws

Values are current file → new draw. `score.py` prints them all.

| Measure | 18 trios | 30 trios |
|---|---:|---:|
| Oil patterns | 12 → **8** | 21 → **20** |
| Bowlers' season lanes and positions off even | 0 → 0 | 0 → 0 |
| Groups repeated, between rounds or within one | 0 → 0 | 0 → 0 |
| Same lane pair two weeks running | 31 → 30 | 36 → **7** |
| Consecutive-week meetings | 10 → 4 | 24 → 24 |
| Worst prefix spread (weeks at it) | 2 (15) → 2 (11) | 2 (29) → 2 (24) |
| Worst running lane gap | 4 → 3 | 4 → 4 |
| Worst running position gap (bowler-weeks over 1) | 2 (4) → 2 (3) | 2 (9) → 2 (7) |
| Lane excess per pattern | 71 → **90, worse** | 217 → 175 |
| Lane visits off even in round 2 taken alone | 8 → **12, worse** | 10 → 0 |
| Average walk, in lane pairs | 2.16 → 2.14 | 3.44 → 3.46, slightly worse |

- The 18-bowler lane excess is counted over 8 patterns instead of 12, and longer patterns have more room to be uneven, so the two figures aren't like for like. The library doesn't publish this measure for `3w18-x2`.
- Blocks: 18 is 4+3+2+3+4+3+7+8. 30 is round 1's first 17 blocks, then 7+10+14.

## Method

1. Take round 2's groups from a three-pattern oil round and put its shortest part first, next to round 1's last block (`mk.py`). For 18 that is round 2 of the archived `v18_oil_x2` (2 + 7 + 8 weeks); for 30 it is the current `v30_oil` (5 + 10 + 14).
2. Rename its bowlers so that no couple clashes in the shared block, no trio repeats from round 1 and season lanes are exact (`names.cpp`, annealing with swaps of two names).
3. Search lanes and week order (`polish2.cpp`, the library's annealer with its weights, seed and consecutive-meeting target read from the environment).
4. Choose round 2's positions by CP-SAT with the running gap held to 2 (`finish.py`, using `x2write_copy.py`).

Doing steps 2 and 3 together, as on 13 December, always left a clash, a repeated trio or a lane off. Using the current `v18_oil` for 18 also gives 8 patterns, but that round repeats three of its own trios.

## Checks

- `check.py` shares no code with the search. It confirms round 1, the couple counts, lanes, positions, repeats and patterns. A copy of the library's `verify.py` also passes both files.
- `ctl24.py` and `match24.py` hold the controls: 19 known 6-week packings are all found among the packing24 leaves.
- Before the packing24 list was used, SAT searches (`six24.py`, `sym24.py`, `long24.py`) looked for the 6-week block directly. They were undecided without symmetry, and the proof doesn't use them.

## What is left

Nothing for these three with round 1 as it is. Fewer patterns would need a different round 1.

## Rerunning

`start-points/` holds the two renamed problems (`p18a.n0`, `p30b.n0`) and the annealer's results (`.r`) that `finish.py` turned into the draws. Search results depend on seed and machine load.

```sh
python3 check.py; python3 bound.py
python3 case24.py; uv run --with networkx --with pynauty python types24.py
python3 ../../../hybrid/tools/uniform/check017/packing24/ramsey.py > starts.txt
c++ -std=c++20 -O3 cliques6.cpp -o cliques6 && ./cliques6 < starts.txt > all6.log 2> all6.txt   # about 20 minutes of one core
uv run --with pynauty --with numpy python match24.py
```
