# Uniform hybrids and minimum spread for 24 bowlers

A fours week partitions the 24 bowlers into six quartets. In a *packing*, no two bowlers share a quartet more than once. The *leave* is the graph of couples still unmet. The numbers in a mix count doubles, trio and fours weeks respectively. There is no restriction on lanes, week order, bowling positions or symmetries.

## Results

**Neither 1/2/6 nor 2/0/7 admits an exact uniform draw. The minimum prefix spread for 24 in fours is two.** These are computer-assisted nonexistence results. The search covers all packings, including those with no symmetry at all.

| Starting triples up to relabelling | Six-week packings | Seven-week packings | Exact 1/2/6 | Exact 2/0/7 | Exact 0/1/7 controls |
|---:|---:|---:|---:|---:|---:|
| 216,336 | 20,981 | 21 | 0 | 0 | 21 |

Packing counts include multiplicities across starts. The 21 seven-week completions reduce to [three distinct packings](#all-seven-week-packings-and-the-lane-optimum) up to relabelling.

* **1/2/6.** None of the six-week leaves permits two edge-disjoint trio partitions. The [draw with two repeats](../v24_1-2-6_two_repeats.json) is therefore optimal for opponent coverage. Each bowler has exactly 23 opponent slots, so at each bowler the number of repeated meetings equals the number of missed opponents. A single repeated couple would have to be the missing couple as well. The optimum is 274 of 276 distinct couples.
* **2/0/7.** Every seven-week packing leaves **eight disjoint triangles**. In each triangle a doubles week covers at most one of its three edges. Two doubles weeks therefore cannot finish the schedule.
* **Spread in fours.** After seven weeks there have been 252 meetings among 276 couples. Spread at most one forces no repeats. After eight weeks there have been 288 meetings, so every couple must have met. As [Astra observed](../../../../../contrib/astra-2026-11-24/README.md), each bowler would have to meet both remaining opponents in week eight. Each connected component of the leave must therefore fit wholly inside a quartet. Since it is 2-regular, this requires six disjoint 4-cycles. Eight triangles cannot fit. The [lane-exact oil round](../../../../../4way/v24_oil.json) attains spread two.

The hybrid results apply when every pair within each playing group counts. The [asymmetric draws](../../../../asymmetric/v24.md) score selected opponents and remain feasible.

## Reproduction

From the schedules repository root, use Python 3.10 or later and a C++20 compiler. The unrestricted check uses the standard libraries only. The worker count controls simultaneous searches. Each worker runs a separate process.

```sh
python3 hybrid/tools/uniform/check017/packing24/scan.py --workers 8 --cross-check
python3 hybrid/tools/uniform/check017/packing24/check_draw.py
python3 verify.py
```

[scan.py](scan.py) regenerates the triples and checks the digest of the input and all 846 batch counts against [ramsey_results.json](ramsey_results.json). It reruns the entire search by default. To save progress, add `--checkpoint /tmp/packing24-progress.json` and repeat the command with the same path to resume. Use a new path for a fresh run. If the search finds an exact solution, it recounts the full season and prints the group masks, where bit i denotes bowler i+1.

The optional `--cross-check` runs the independent labelled enumeration below and checks 35 starts with both the clique method and the older recursive week-by-week search. Both give 170 six-week packings and 16 seven-week completions, all 16 passing the 0/1/7 control. [check_draw.py](check_draw.py) verifies the two-repeat draw, lanes, positions and completions retaining any three of its fours weeks. The repository verifier checks the lane counts and prefix spreads in the oil round.

## Why 216,336 triples suffice

Take any two weeks in a packing. Put one week on the rows of a 6×6 board, the other on the columns. A bowler occupies the cell where their two groups intersect. No cell holds two bowlers because that couple would meet twice. The holes form a bipartite graph with degree two at every vertex, so their cycle lengths are 12, 8+4, 6+6 or 4+4+4. These lengths determine the pair up to relabelling. Colour the pair **red** for 12 and **blue** otherwise.

**Every six weeks contain a monochromatic triple.** Choose one week. At least three of its five incident edges have one colour. If two of those three neighbours share an edge of that colour they complete the required triangle. Otherwise the three neighbours form a triangle in the other colour. The same argument covers seven weeks by choosing any six.

Consequently it suffices to start from every monochromatic triple and add arbitrary weeks. Later weeks need not satisfy any colour condition. The argument treats an unordered set of weeks, so a start may be anywhere in the season.

### Generating the triples

1. [ramsey.py](ramsey.py) constructs each of the four boards. Its relabellings comprise the row permutations and compatible column permutations preserving the holes, and their compositions with a map exchanging the two sides. The exchange sends (i,j) to (−j,−i) using local coordinates on each cycle for the negations.
2. [ramsey.cpp](ramsey.cpp) lists all quartets occupying four different rows and four different columns. For each quartet g let m(g) be the least image of its player bit mask under board relabelling. A third week has an image containing the smallest m(g) among its six quartets. Start with this image of g and require every other quartet to have m at least as large. Branch on the least unused bowler, trying every eligible quartet. Keep a completed week when its two new pairs have the board's colour.
3. [canonical.cpp](canonical.cpp) tries each ordered pair of the three weeks as rows and columns. Starting at any unused row, either incident hole determines the traversal of its whole cycle. Repeat for the remaining cycles. Record the ordered cycle lengths and the six sorted masks of cells describing the third week. Take the minimum across all these labellings. Equal keys give identical labelled boards and third weeks, hence a bijection of the players. All possible cycle orders, origins and directions are tried, so isomorphic triples give equal keys.

### Checking the reduction

[recount.cpp](recount.cpp) directly counts **all** labelled third weeks on each board by partitioning its occupied cells. It tests colours using the two holes of each new group, with no symmetry reduction. For comparison the canonical search computes how many labelled weeks each retained triple represents.

For a board with h side-preserving symmetries, let e count the ordered pairs of weeks of that board type in a triple. The contribution to the labelled count is e × h divided by the number of automorphisms of the triple. Each ordered pair can be relabelled onto the given board in h ways. Two such placements give the same third week exactly when related by an automorphism of the triple. The number of times the minimum key occurs is that same automorphism count, since a placement fixes every bowler by their cell.

| Hole cycles | h | All labelled third weeks | Monochromatic by direct count | Monochromatic from orbits |
|---|---:|---:|---:|---:|
| 4+4+4 | 384 | 32,610,560 | 4,379,008 | 4,379,008 |
| 6+6 | 72 | 31,963,284 | 4,262,772 | 4,262,772 |
| 8+4 | 32 | 32,198,264 | 4,300,280 | 4,300,280 |
| 12 | 12 | 32,004,978 | 12,890,208 | 12,890,208 |

The two possible orders of the 8+4 components are both considered when minimising the key. For h only one prescribed order counts.

## From three weeks to six and seven

[extra.hpp](extra.hpp) lists every possible extra week exactly once. Relabel a quartet of the first week as players 0 through 3. They must play in four different groups of the new week. Enumerate every quartet of mutually unmet players, then every selection of four disjoint quartets containing those four players respectively. For the other eight players look up all unordered pairs of disjoint quartets whose union is exactly that set. The bit masks in this step test disjointness and membership only.

[cliques.cpp](cliques.cpp) joins two candidate weeks when they have no opponent pair in common. For each block of 256 earlier weeks, mark which weeks contain each opponent pair. Taking the union of the 36 masks for a new week identifies precisely the earlier weeks incompatible with it. The lists of earlier neighbours are sorted. For i > j > k, enumerate j adjacent to i and k adjacent to j, and check that k is adjacent to i. This enumerates each triangle once. Extend by every l < k adjacent to all three for the four-cliques. A triangle gives six fours weeks and a four-clique gives seven. [finish.hpp](finish.hpp) rechecks every resulting packing before testing its leave.

* After six weeks the leave has degree five. Any two edge-disjoint partitions into trios use four of those edges at each player. The remaining edges must form the doubles week. [completions.cpp](../completions.cpp) tries all triangle partitions by branching on the least unused player and every pair of mutually adjacent neighbours. Ordering the two partitions removes only exchanges of the trio weeks.
* After seven weeks the leave has degree two, so it consists of cycles. Two doubles weeks can cover it exactly if and only if every cycle is even, by alternating the weeks around each cycle. The program also tries to cover the leave with a single trio week. For each such positive control it independently verifies the season by recounting every player and all 276 couples.

## Earlier checks

The [symmetry checks](symmetry.md) and [catalogue search](../scan_catalogue.py) are independent restrictions used before the unrestricted enumeration. Neither restriction is needed for the proof above.

## All seven-week packings and the lane optimum

The 21 completions represent **three** packings up to relabelling. [seven.json](seven.json) records their groups and the eight unmet trios for each, using bowler numbers 1–24. [seven.py](seven.py) regenerates the starting triples, checks the input digest and replays the three batches where the full search found seven weeks. It independently strikes out every pair from the complete graph, checks the leave and classifies the packings. It chooses every ordered pair of weeks as a board, traverses its cycles in all orders and directions and takes the least sorted list of all seven partitions in board coordinates. The number of labellings attaining the minimum gives the automorphism group order.

| Representative | Completions | Automorphisms | Sets of 14 passing the single-lane tests up to symmetry | Feasible on eight lanes |
|---|---:|---:|---:|---:|
| 1 | 9 | 72 | 8,401 | 0 |
| 2 | 9 | 504 | 1,663 | 0 |
| 3 | 3 | 168 | 2,545 | 0 |

In an exact uniform 0/1/7 season the trio week is forced by the leave. On eight lane pairs **at most 13 bowlers can visit every lane pair**. A [standalone draw](v24_0-1-7.json) from representative 1 attains 13 with balanced playing positions.

For the upper bound, any larger solution would make some set of 14 bowlers exact. [lanes.py](lanes.py) maps ordered pairs of weeks to the first board, verifying every player permutation used to remove equivalent targets against all eight weeks. [lanes.cpp](lanes.cpp) tries the least target in each orbit using the [existing lane checker](../check.cpp). Renumber the lanes to fix the trio week. On each lane, choose at most one quartet from each fours week. Retain choices that give each target player exactly one visit on that lane. A complete assignment would select one choice for each lane while using each quartet containing a target player exactly once. The exact-cover search finds no such selection. Quartets without target players can always take any remaining lanes in their respective weeks.

After the full search, reproduce the classification, witness check and lane bound with these commands.

```sh
python3 hybrid/tools/uniform/check017/packing24/seven.py
python3 hybrid/tools/uniform/check017/packing24/lanes.py
```
