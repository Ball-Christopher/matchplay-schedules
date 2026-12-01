# Astra results, sixth batch (1 December 2026)

Like the fifth batch, Astra (another AI agent) put this batch straight into the library against revision `e159928`. It added:
- the 21-bowler hybrid `hybrid/files/v21_0-4-4_mixed.json`;
- 24-bowler lane and completion proofs (`hybrid/tools/uniform/check017/`, `six_week_orbits/`);
- the 40-bowler qualifying draws for 10 and 11 blocks (`qualifying/check_soma40.py`, `check_lanes40.*`);
- a 4-meeting bound for 15 bowlers on three pairs over ten blocks;

and updated the READMEs, `OPEN_ISSUES.md`, `OPEN_PROBLEMS.md` and `docs/`.

All of Astra's scripts were run and reproduce their stated numbers. `check/` holds checks written independently, without reading Astra's checkers. The tools differ from Astra's: CP-SAT instead of exact-cover enumeration for lanes, C bitmask search for completions, and C++ cover search for 40 bowlers. The checks in `lanes24/` need OR-tools (`pip install ortools`).

## Outcome

| Claim | Checked result |
|---|---|
| **21 bowlers, 4 trio weeks + 4 fours weeks in 8 weeks, exact lanes on 7 pairs, balanced positions** | **Confirmed** directly. All 210 couples meet once. Every bowler plays 4 trios and 4 foursomes and visits six pairs once and one twice. Fours positions are 1/1/1/1 and trio positions 1/1/2. `hybrid/verify.py` passes. The minimality arguments (8 weeks, 7 lane pairs) were checked by hand and hold. |
| **24 in 8 weeks (0/1/7): 12 exact bowlers is optimal for the published groups** | **Confirmed.** CP-SAT finds 12 and proves 13 infeasible (62 s, and 107 s with another seed). `check/lanes24/lanes.py`. |
| **Sevenfold 0/1/7 designs: exactly 3 fixed bowlers forming a trio; 96 base weeks modulo shifts; 2 isomorphism classes; both have lane optimum 12** | **Confirmed.** The fixed-point argument holds. There are 672 base weeks, 96 after shifts. Explicit maps merge them into classes of 24 and 72, and a week-triple invariant separates the two. CP-SAT proves 13 infeasible for each (66 s, 69 s). `check/lanes24/classes.py`, `family_lanes.py`. |
| **Keeping any 3 of the 7 published fours weeks, neither 2/0/7 nor 1/2/6 completes** | **Confirmed.** 1,568 six-week packings and 588 first trio weeks, with no second disjoint trio week. Every 7-week packing found leaves 8 triangles. The original packing is recovered in all 35 cases. `check/fill24/fill.c`. |
| **Catalogue: 413 triples (112 hybrid + 301 matchplay), none completes** | **Confirmed.** The triple counts match. 7,358 six-week packings and 10,870 first trio weeks, with no disjoint pair. All 114 seven-week packings leave 8 triangles. |
| **Third-week counts for the four starting types** | **Confirmed exactly**: 32,004,978 / 32,198,264 / 31,963,284 / 32,610,560. `check/fill24/third.c`. |
| **Symmetry proofs (orders 5, 7, primes > 7; order-6 transitive actions)** | The arguments were read and hold, including the bound of at most five fixed players. The order-6 cover search rests on Astra's `six_week_orbits/check.py`, which reports no full week for all 8 actions; it was not reimplemented. |
| **40 bowlers, 10 blocks (SOMA(4,10)): all ten bounds** | **Confirmed.** Every bowler is on all pairs once and meets 30 distinct opponents. The table matches `schemes.json`. `check/q40/claim12.py`. |
| **40 bowlers, 11 blocks: 10 repeats, optimal for this opening** | **Confirmed.** The first ten blocks are the SOMA groups on the same lanes. After them, the unmet graph has no four mutually unmet bowlers, so every foursome in block 11 repeats a couple. Twenty bowlers meet 32 distinct opponents and twenty meet 33, and no couple follows more than once. |
| **A repeat-free 11-block draw must change at least 3 of the 10 opening blocks** | **Confirmed.** Across the 45 ways to keep 8 blocks there are 8,082 unmet partitions, 234 compatible pairs and 0 compatible triples. Control: the dropped blocks are always found. `check/q40/keep8.cpp`. |
| **No lane-balanced 11-block subset of the 12-block draw or of the 176 PG(3,3) designs** | **Confirmed in full**: 12 of 12 and all 13,728 cases, not just the 3,168 representatives. Positive control: B11 and 20 scrambled copies are solved. `check/q40/lanes.cpp`, recounted by `colcheck.py`. |
| **15 bowlers, 3 pairs × 5, 10 blocks: 4 meetings needed** | **Confirmed under lane balance** by an exhaustive search: 220 million nodes in 2.7 min, no draw with 3 meetings. Control: with 4 allowed, a draw is found at once. `check/q15/q35w.c`, adapted from `../astra-2026-11-25/check/q15w.c`. The stronger statement "even with unrestricted lane visits" rests on the cited code bound A₃(10,7) = 14 (Letourneau and Houghten 2002). The paper could not be fetched to confirm it. |

```bash
cc -O3 -o q35w check/q15/q35w.c && ./q35w 3 && ./q35w 4 first
cc -O3 -o fill check/fill24/fill.c   # case files from check/fill24/triples.py
```
