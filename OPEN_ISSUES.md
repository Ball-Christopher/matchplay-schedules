# Open issues

The work still to do, as a checklist. Each item says what's best so far, what would close it, and where to pick it up. The mathematical background is in [OPEN_PROBLEMS.md](OPEN_PROBLEMS.md), and how things were built is in [METHODS.md](METHODS.md).

Status as of 4 December 2026. Contributions are welcome: open a GitHub issue or pull request, with the weeks in the repository's JSON format so they can be checked (`python3 verify.py`, `python3 hybrid/verify.py`, `python3 qualifying/verify.py`).

## Matchplay library (3-way and 4-way, 11–40 bowlers)

| Issue | Best so far | Closed by | Start from |
|---|---|---|---|
| 4-way 24, short-season spread | Spread 2 (lane-exact) | A spread-1 round, or a proof it can't exist. It needs a 7-week clash-free packing whose unmet couples form six disjoint 4-cycles. | OPEN_PROBLEMS 3; Astra's 6×6-board construction in `contrib/astra-2026-11-24/`. Trades of up to 4 weeks from the published packing only give relabellings of it (`contrib/astra-2026-11-25/`), so start from a different packing or change 5+ weeks at once. |
| 4-way 20, 24 and 36 main rounds peak at spread 3 | Spread 3 | Lane-exact main rounds with spread 2. No reordering of the current weeks can do it (proven), so new weekly groups are needed. The oil rounds of 20, 24 and 36 already reach 2. | METHODS 8; `contrib/astra-2026-11-24c/check/prefix_z3.py` |
| Prefix order searched jointly with lanes | Order tuned after lanes are fixed | A joint search | METHODS 11 |

These are impossible and can't be fixed: exact lanes for 3-way 15, 4-way 12 and 4-way 16, and a rotating vacancy for 14 in trios and for 11 or 15 in fours.

## Two rounds in oil patterns (round 1 fixed)

| Size | Oil round first | Main round first | Start from |
|---|---|---|---|
| 4-way 36 | 8 with the new 4-pattern round (bound 7) | 30 (bound 29) | Needs a different round 2. For the main round, Astra's 4-pattern round can't be relabelled to reach 29 (proven, `contrib/astra-2026-11-24c/check/grid36.py`). |

All other sizes are optimal, including 3-way 36 oil (5 patterns, Astra's third batch) and 3-way 24 (5 oil first, 18 main first, Astra's fourth batch). See OPEN_PROBLEMS 4.

## Lane-exact one-meeting fours (λ = 1)

- **88 bowlers:** open. It is the only open size below 160. Astra's Z_21 × 4 + 4 search found nothing. Everything else from 28 to 148 is solved (OPEN_PROBLEMS 2).

## Hybrid seasons (format changes so every couple meets once)

| Issue | Status | Start from |
|---|---|---|
| **37 bowlers** | No schedule within 16 weeks. 0/6/8 (14 weeks), 0/12/4 (16) and 6/3/8 (17) were not found. Many symmetry groups are ruled out. | `hybrid/tools/mixed/` (`gsat.py`, `ggsat.py`, `sanneal.c`); logs in `logs/g/` |
| 24 bowlers, 2×2-way + 7×4-way | Open in the published literature. Every three- or four-week subset of fours must have a non-vertex-transitive opponent graph. | `hybrid/tools/uniform/symsat.py`, `labeled_sat.py` |
| 24 bowlers, 1×2-way + 2×3-way + 6×4-way | [Four repeats, 272/276 couples covered](hybrid/README.md#a-nine-week-126-draw-with-four-repeated-couples). An exact season must avoid all 413 archived triples and all vertex-transitive opponent graphs on three or four fours weeks. | [Opponent-graph census](hybrid/README.md#opponent-graphs-for-three-or-four-fours-weeks) |
| 25 in 10 weeks (0/6/4); 31 in 11 or 13 (0/3/8, 0/9/4) | Not found; Z_6 templates gave no answer in an hour | `hybrid/tools/mixed/gtemplates.py` |
| Better lanes | 24 in 8 weeks is 12 off, optimal across all sevenfold groups (bound 1 across unrestricted designs); 36 in 12 weeks is 19 off (bound 1; the asymmetric 36 in 12 has exact lanes on 9 lane pairs); 36 in 14 weeks is 7 off; other 36 files 1–11 off | `hybrid/tools/uniform/lanes.c` |
| Mixed sizes not found | 26 1/0/8 and 7/0/6, 34 3/3/8 and 3/0/10, 38 1/3/10; other mixes for 39 | `hybrid/tools/mixed/` |
| Citations | Some entries in `hybrid/LITERATURE.md` came from search snippets and are marked as such; they need confirming against the papers | `hybrid/LITERATURE.md` |

The two open 24-bowler mixes above require uniform weeks. Allowing individual scoring opponents within a lane gives [verified nine-week draws for both mixes](hybrid/asymmetric/v24.md).

## Asymmetric seasons (only some head-to-heads in a group count)

| Issue | Status | Start from |
|---|---|---|
| Shortest seasons | Reached for 20 (7 weeks), 22–24 (8), 29 and 30 (11), 33 and 34 (12; 33 as a hybrid), and 35 and 36 (12, exact lanes; 36 is the Lamken–Mills–Rees covering and 35 is it minus one bowler). 25 and 26 have 10 weeks (9 needs mix 1/1/7 or 1/0/8; the 26 case must use only full foursomes and independent pairs, and simultaneous partner-swap symmetry is ruled out by Astra's census check, which needs [`13_4_2.gz` from the 2-design library](https://zenodo.org/records/8262681) and was rerun with an independent check on 4 December). 37 has 14 (13 needs a one-opponent night). | [hybrid/asymmetric/README.md](hybrid/asymmetric/README.md) |
| 38 in 13 weeks | 14 weeks with exact lanes. Thirteen requires mix 1/0/12 with zero or four scored stars. The zero-star case requires breaking simultaneous partner-swap symmetry. | [Brief](hybrid/asymmetric/brief-2026-12-03.md#open-problems-after-3-december) |
| Fewer lane pairs at 33 and 34 in 12 weeks | Both fit on 10 lane pairs (33 as a hybrid, 5 off; 34 asymmetric, 6 off). Ten is optimal for a regular 33-bowler hybrid in 12 weeks. Nine remains open with asymmetric scoring for both sizes. At 33, mix 0/4/8 requires changing a surviving full foursome for every final-trio deletion from the 36-bowler hybrid. [Exhaustive check](hybrid/asymmetric/brief-2026-12-03.md#nine-lane-pairs-for-33-in-12-weeks). Both have exact lanes on 9 lane pairs in 13 weeks. | [Construction and lane bound](hybrid/asymmetric/brief-2026-12-03.md#ten-lane-pairs-for-33-and-34-in-12-weeks) |
| Lanes | 20 0/2/5 is 4 off; 23 in 8 is 3 off; 24 in 8 is 4 off (optimal for its groups) | `contrib/asymmetric-2026-12-02/lanes_fixed.py` |

Full results and proofs: [hybrid/README.md](hybrid/README.md).

## Qualifying movements

| Issue | Best so far | Start from |
|---|---|---|
| 12 bowlers on three lane pairs, ten blocks | Maximum three meetings and two ordered follows. One ordered follow remains open. The published grouping and 55 one-block deletions from the archived schedules all force a repeated follow. | [Exact check and search result](qualifying/qualifying-draws-2026-12-01.md#remaining-12-bowler-case) |
| 40 bowlers on ten lane pairs, eleven blocks | Ten repeated meetings, optimal for the published ten-block opening. Zero remains open. At least three opening blocks would have to change. | [Playing order and fixed-group checks](qualifying/README.md#eleven-block-draw-for-40-bowlers) |
| Other entries marked `?` | Listed under "Open" in [qualifying/README.md](qualifying/README.md), mostly B = 7–12 with 1 meeting not ruled out | `qualifying/exact.py`, `qualifying/anneal.c` |

## Settled 2–4 December 2026

- Asymmetric shortest seasons: 23 in 8 weeks (3 off, minimal) and in 9 (exact); 29 and 30 in 11 (exact; 10 is impossible); 35 and 36 in 12 (exact lanes on 9 lane pairs; 36 is the Lamken–Mills–Rees covering).
- 33 and 34 in 12 weeks, the shortest possible, now on 10 lane pairs (5 and 6 off). Ten is optimal for a regular 33-bowler hybrid in 12 weeks, and a regular 34-bowler hybrid can't be done in 12.
- Hybrid 33 mix 4/2/8 in 14 weeks, exact lanes on 9 lane pairs (previously not found).
- 26 in 9 weeks with simultaneous partner-swap symmetry is impossible: of 2,461 2-(13,4,2) designs, 155 have block intersections of at most two and none splits into the required weeks. Astra's checker and an independent rewrite agree.
- No 2- or 3-bowler deletion from the 36-in-12 covering scores, so 33 and 34 can't come from it.

## Settled on 1 December 2026

- Qualifying, 40 bowlers on ten lane pairs for ten blocks. The [playing order](qualifying/README.md#ten-block-draw-for-40-bowlers) reaches all ten scoring bounds.
- Qualifying, 15 bowlers on three lane pairs for ten blocks. Four meetings and one ordered follow are optimal. [Coding bound](qualifying/README.md#lower-bounds-used-for-proven-optimal)
- [21 bowlers, four trios and four foursomes each](hybrid/README.md#eight-week-draw-for-21-bowlers). Eight weeks and seven lane pairs are both minimal, with exact lanes and balanced positions.
- [24 bowlers in eight weeks](hybrid/README.md#lane-balance-for-the-published-24-bowler-groups). Improving on 12 off requires a different grouping.

- Qualifying draws for 20, 24, 25, 30 and 40 bowlers. All 14 cases now have optimal maximum meetings and ordered follows. The [case summary and playing orders](qualifying/qualifying-draws-2026-12-01.md) give the bounds reached by each draw.

## Settled on 30 November 2026

- Qualifying, 30 bowlers on ten lane pairs for eleven blocks. The [playable draw](qualifying/README.md#eleven-block-draw-for-30-bowlers) has no repeat opponents and reaches all ten score bounds.
- Qualifying, 24 bowlers on eight lane pairs for nine blocks. The [playable draw](qualifying/README.md#nine-block-draw-for-24-bowlers) has no repeat opponents and reaches all ten score bounds.
- Qualifying, 21 bowlers on seven lane pairs for eight blocks. The [playable draw](qualifying/README.md#eight-block-draw-for-21-bowlers) has no repeat opponents and reaches all ten score bounds.

- Playing positions are balanced after every week in the [448-bowler round](contrib/balanced-positions/index1_448.json) and the [640-bowler round](contrib/balanced-positions/index1_640.json). Both keep every foursome on its original lane pair.

## Settled in the fourth batch (25 November 2026)

- 3-way 24 over two rounds: 5 patterns with the oil round first and 18 with the main round first, both optimal.
- Qualifying 5×3 at 6 blocks: 2 meetings is the minimum, so the published draw is optimal.

## Housekeeping

- `contrib/astra-2026-11-24b/two_rounds/4w36_oil.json` extends the **old** 11-pattern oil round, which the library has since replaced. It is kept as received.
- The 2019 North City Singles archive file (`hybrid/files/v24_archive2019.json`) keeps its original, unbalanced lanes for comparison. The balanced version is `v24_0-10-1`.
