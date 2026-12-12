# Independent check of the 24-point foursome packing classification (13 December 2026)

Written without opening `hybrid/tools/uniform/check017/`. A week is a partition of 24 points into six 4-sets; a packing is a set of weeks in which no pair shares a 4-set twice; the leave is the graph of uncovered pairs.

The [paper's repository](https://github.com/Ball-Christopher/packing24) has a later version of these programs, with stricter checks.

## Result

1. **Confirmed.** Exactly three 7-week packings up to relabelling, with |Aut| = 72, 504 and 168. Each leave is eight disjoint triangles. The one in `hybrid/files/v24_0-1-7.json` is the class of order 168.
2. **Confirmed.** There are 3,331 six-week packings up to relabelling. Only 74 have a leave with any partition into triangles, and none has two edge-disjoint ones.
3. **Confirmed**, from 1 and 2. Two matchings form a bipartite graph, so their union cannot be eight triangles. A 6-week leave is 5-regular, so after removing two triangle weeks the rest is automatically a perfect matching.

These are computer results with the checks below, not a formally verified proof.

## Why the search is complete

- Two weeks with no repeated pair make a 6x6 board with one point in 24 cells. The 12 holes form a 2-regular bipartite graph, so a pair of weeks is one of four types: 4+4+4, 6+6, 8+4 or 12. The type fixes the pair up to relabelling.
- Every set of three weeks (a triple) contains a pair of its least type. `triples.cpp` fixes that pair as a base, lists every third week by exact cover, and keeps one representative per orbit: the third week that is least over all pairs of least type and all isomorphisms of that pair to the base. All 707,721 classes of triple are listed, not only the ones needed.
- Colour a pair of weeks red if its type is 4+4+4 or 12, blue if it is 6+6 or 8+4. R(3,3)=6, so any six weeks contain a one-colour triple (228,853 classes, "family Y"). The claimed method splits 12 from the rest ("family X", 216,336 classes, the same number as claimed).
- `extend.cpp` takes each such triple, lists every compatible week, and lists every set of three or four further weeks that are mutually compatible, with no other pruning. Any packing of six or more weeks contains a triple in the family, so it appears.
- I extended the union of both families (234,710 classes), so each family alone gives a complete classification.

## Counts

| | classes | sum of 1/&#124;Aut&#124; |
|---|---|---|
| triples | 707,721 | 700,355.847 (per type in `out/triples_*.log`) |
| 6-week packings | 3,331 | 2,941.4 |
| 7-week packings | 3 | 1/72 + 1/504 + 1/168 |

## Checks

- Second weeks: orbit sizes give 18,035,343,360, equal to the count from 67,950 six-by-six 0/1 matrices.
- Third weeks over the four bases: 32,610,560, 31,963,284, 32,198,264 and 32,004,978. A separate Python subset count gives the same four numbers.
- Triples: labelled counts equal the orbit-stabiliser prediction in all 40 (base, type, type) cells, including those counted from a different base.
- Double count: a packing P must be found from triple class R exactly n(R,P)|Aut R|/|Aut P| times. All 21,768 cells for 6 weeks and 8 for 7 weeks match. The number of rows is 25,607 and 23.
- Families X and Y, classified separately, each give the same totals: 3,331 and 3 classes, with equal sums of 1/|Aut|. In family Y all 35 triples of every 7-week class are starts.
- The four 6-week classes inside 7-week packings are all in the list, and they are the only ones whose leave has a foursome week.
- |Aut| and pairwise non-isomorphism of the three classes rechecked by separate backtracking (`autcheck.py`).
- Claim 2 retested in Python on all 25,607 rows, with a positive control that has two triangle weeks plus a matching (`leavecheck.py`).
- Ten sample triples extended again in plain Python by a different method: 4th weeks, compatible pairs, 6-week and 7-week completions all match (`crosscheck.py`, including three triples with 7-week completions).

## Run times

Apple M5 Pro, load 45 to 105 from other work, three workers at `nice -n 10`. Triples about 2 minutes. Extension 52 minutes wall-clock. Classification under a minute. I stopped the optional extension of the other 473,011 triple classes: it is not needed for completeness.

## Rerun

Compile each `.cpp` with `clang++ -O3 -march=native -std=c++20`. Run `triples 0` to `triples 3`, join the outputs in the order 444, 66, 84, 12 as `out/triples.txt`, then `run.sh` (stage A is enough), `consist.py`, `classify known7.txt A`, and the Python checks. `repair.py` tidies the files after an interrupted run.

## Match with the other two sources (added by the main Claude session)

`match.py` counts the relabellings that carry one seven-week packing to another, by plain backtracking. The three here are the same three as in Astra's `seven.json`, and nothing else matches: 72, 504 and 168 relabellings on the diagonal, zero off it. Run on the 11 near-resolutions found in the published S(2,4,25) designs (`../packing24-literature-2026-12-13/s2425-check`), 7 are the order-72 packing, 1 the order-504 packing and 3 the order-168 packing. Kramer, Magliveras and Mathon (1989) list the same orbit sizes, 1, 7 and 3.

Both searches rest on the same idea (pair types plus R(3,3)=6), which this check was told about. The code, the colouring used for completeness, the canonical form and the counts are separate. Family X is Astra's colouring, and its totals (216,336 starts, 20,981 six-week rows, 21 seven-week rows) equal Astra's.

**Stricter scripts.** After a review by Astra on 13 December, the copy in the paper folder stops on any difference from the recorded results. The scripts here are the originals and can report a mismatch without failing.
