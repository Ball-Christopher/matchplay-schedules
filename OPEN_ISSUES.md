# Open issues

The work still to do, as a checklist. Each item says what's best so far, what would close it, and where to pick it up. The mathematical background is in [OPEN_PROBLEMS.md](OPEN_PROBLEMS.md), and how things were built is in [METHODS.md](METHODS.md).

Status as of 13 December 2026. Contributions are welcome: open a GitHub issue or pull request, with the weeks in the repository's JSON format so they can be checked (`python3 verify.py`, `python3 hybrid/verify.py`, `python3 qualifying/verify.py`).

## Matchplay library (3-way and 4-way, 11–40 bowlers)

| Issue | Best so far | Closed by | Start from |
|---|---|---|---|
| Evener lanes during a 4-way round | Spread 2 is now reached with no repeated foursome at [20](contrib/prefix-2026-12-12/README.md), [24](contrib/prefix-2026-12-13/v24.json) and [36](contrib/prefix-2026-12-13/v36.json), all lane-exact. The largest lane gap at any point is 2 for 24, but 3 for 20 (8 weeks) and 36 (4 weeks). | Lane gap 2 all season at 20 and 36. At 20, both current sets of foursomes are ruled out, so it needs new groups. | `contrib/prefix-2026-12-12/exhaustive.py` |
| A 24-bowler round that is best at everything | The [new 24](contrib/prefix-2026-12-13/README.md) has spread 2, lane gap 2 and no repeated foursome, but needs 15 oil patterns. The oil round needs 4, with a lane gap of 4 and three repeated foursomes. | One round with 4 patterns, lane gap 2 and no repeated foursome, as the new 36 nearly manages | `contrib/prefix-2026-12-13` |
| Put the new 20, 24 and 36 rounds in the library | Standalone files | Rebuild the vacancy and two-round files, which still extend the old main rounds | `contrib/prefix-2026-12-12`, `contrib/prefix-2026-12-13` |
| Prefix order searched jointly with lanes | Order tuned after lanes are fixed | A joint search | METHODS 11 |

These are impossible and can't be fixed: exact lanes for 3-way 15, 4-way 12 and 4-way 16, and a rotating vacancy for 14 in trios and for 11 or 15 in fours.

## Two rounds in oil patterns (round 1 fixed)

| Size | Oil round first | Main round first | Start from |
|---|---|---|---|
| 4-way 36 | 8 with the new 4-pattern round (bound 7) | 30 (bound 29) | Needs a different round 2. For the main round, Astra's 4-pattern round can't be relabelled to reach 29 (proven, `contrib/astra-2026-11-24c/check/grid36.py`). |

All other sizes are optimal, including 3-way 36 oil (5 patterns, Astra's third batch) and 3-way 24 (5 oil first, 18 main first, Astra's fourth batch). See OPEN_PROBLEMS 4.

## Two- and three-meeting seasons built from one-meeting rounds

Each round is one oil pattern, so two meetings need only two patterns and three need three. [Seasons and proofs](contrib/mixed-weeks-2026-12-13/f-multi-round/README.md)

| Issue | Best so far | Start from |
|---|---|---|
| Exact lanes, two meetings | 22 regular in 18 weeks is 8 off, 14 regular in 11 is 1 off (best for those groups), 29 regular in 28 is 2 off, 37 regular in 34 is 4 off. Regular 24 in 16 and 36 in 24 can't be exact on 8 and 12 lane pairs (proven). | `f-multi-round/season.cpp` |
| Exact lanes, three meetings | 13 in 16 weeks (2 off), 14 in 16 (1), 20 regular in 24 (3), 23 in 24 (3), 24 in 24 (6), 25 and 26 in 28 (1 each), 37 and 38 in 40 (12 and 8) | `f-multi-round/season.cpp` |
| Shorter regular seasons, two meetings | 17 in 15 weeks, 23 in 17 and 26 in 19 pass the counting conditions and have not been searched. 37 and 38 can be rebuilt from the new 14- and 16-week rounds: 28 weeks for 37 (now 34) and 32 for 38. | `f-multi-round/joint.py`, `build_season.py` |
| Regular 13 in 19 weeks, three meetings | Nine sets of week shapes annealed, none solved | `f-multi-round/joint.cpp` |

## Lane-exact one-meeting fours (λ = 1)

- **88 bowlers:** open. It is the only open size below 160. Astra's Z_21 × 4 + 4 search found nothing. Everything else from 28 to 148 is solved (OPEN_PROBLEMS 2).

## Hybrid seasons (format changes so every couple meets once)

| Issue | Status | Start from |
|---|---|---|
| 37 bowlers with exact lanes | Solved in 14 weeks (0/6/8), the shortest possible, but 3 bowlers are off on 11 lane pairs, the best for the one set of groups found. 17 weeks (6/3/8) is exact. | [Draws and method](contrib/mixed-weeks-2026-12-13/d-hybrid-34-38/README.md) |
| 38 in 15 weeks (1/6/8) or 14 (1/3/10) | 16 weeks found. For 15, 25 annealing runs with a symmetry of order six all ended one orbit (six couples) short, so a longer run is worthwhile. For 14, symmetries of order 5, 15, 18, 20, 27 and 30 are ruled out, and order six was only tried briefly. | `contrib/mixed-weeks-2026-12-13/d-hybrid-34-38/orbit_anneal.c`, `race.py` |
| 25 in 10 weeks (0/6/4); 31 in 11 or 13 (0/3/8, 0/9/4) | Not found as regular hybrids. About 4,500 symmetric designs for 25, 990 for 31 in 11 and 640 for 31 in 13 don't split into weeks. The closest for 25 misses by 5 couples. 31 in 11 exists as an asymmetric season. | [What was tried](contrib/mixed-weeks-2026-12-13/c-hybrid-25-32/README.md), `contrib/mixed-weeks-2026-12-13/c-hybrid-25-32/gdes.py` |
| 26 in 12 weeks (1/9/2) | Barely searched: about 136 designs, each taking seconds | `contrib/mixed-weeks-2026-12-13/c-hybrid-25-32/gdes.py` |
| Fewer wrapped lanes at 26 and 30 | 26 in 10 weeks (1/3/6) has one wrap on 8 lane pairs, none on 9. 30 in 11 weeks (1/2/8) has 7 wraps on 8, the minimum. On 9 its best is 3 wraps with 2 bowlers off. | `contrib/mixed-weeks-2026-12-13/c-hybrid-25-32/lanean.c` |
| Better lanes | Mixing group sizes within weeks gave [11 better draws](contrib/mixed-weeks-2026-12-13/e-lanes/README.md). Still not exact: 36 in 12 weeks (0/1/11) is 5 off on 10 lane pairs, 36 in 13 (1/2/10) is 3 off on 11, 36 in 14 is 6 off (0/7/7) and 4 off (1/5/8) on 12, 24 in 8 (0/1/7) is 6 off on 7, 24 in 10 (0/7/3) is 1 off, and 16 in 7 (3/0/4) is 2 off, optimal for its groups. 0/7/7 and 1/5/8 might fit 11 lane pairs with new groups. | `contrib/mixed-weeks-2026-12-13/e-lanes/` (`reres.py`, `lsa.c`) |
| Mixed sizes not found | 26 1/0/8 (nine weeks); 34 3/3/8, 3/6/6 and 3/9/4 (14 to 16 weeks, not searched now that 13 is found); other mixes for 39 | `hybrid/tools/mixed/`, `contrib/mixed-weeks-2026-12-13/d-hybrid-34-38/` |
| 24 bowlers in 9 weeks on 1/2/6 with mixed weeks | Undecided. The impossibility proof covers uniform weeks only, and [2/0/7 with mixed weeks exists](contrib/mixed-weeks-2026-12-13/b-hybrid-12-24/README.md). Complete searches rule out symmetries of order 7 and 9, Z3×Z3, and one action each of Z8 and S3. Other S3, Z6 and Q8 actions ran out of time. It would need at least seven lane pairs. | `b-hybrid-12-24/gscan.py` |
| 20 in 8 weeks with no wrapped lanes | Exact lanes on six lane pairs with two wraps, the minimum. Exact lanes on seven lane pairs were infeasible for about a dozen groupings. | `b-hybrid-12-24/lanes.py` |
| Citations | Some entries in `hybrid/LITERATURE.md` came from search snippets and are marked as such; they need confirming against the papers | `hybrid/LITERATURE.md` |

## Asymmetric seasons (only some head-to-heads in a group count)

| Issue | Status | Start from |
|---|---|---|
| Shortest seasons | Reached for every size from 11 to 19 ([11 in 5 weeks, 12 in 5, 13 and 14 in 6, 17 to 19 in 7](contrib/mixed-weeks-2026-12-13/a-small-asym/README.md); 15 and 16 in 5 were already known), 20 (7 weeks), 22–24 (8), 29 to 32 (11; [31 and 32 on 8 lane pairs](contrib/mixed-weeks-2026-12-13/f-multi-round/README.md#new-one-meeting-rounds)), 33 and 34 (12; 33 as a hybrid), and 35 and 36 (12, exact lanes; 36 is the Lamken–Mills–Rees covering and 35 is it minus one bowler). 25 and 26 have 10 weeks (9 needs mix 1/1/7 or 1/0/8; the 26 case must use only full foursomes and independent pairs, and simultaneous partner-swap symmetry is ruled out by Astra's census check, which needs [`13_4_2.gz` from the 2-design library](https://zenodo.org/records/8262681) and was rerun with an independent check on 4 December). 37 has 14 (13 needs a one-opponent night). | [hybrid/asymmetric/README.md](hybrid/asymmetric/README.md) |
| 38 in 13 weeks | 14 weeks with exact lanes. Thirteen requires mix 1/0/12 with zero or four scored stars. The zero-star case requires breaking simultaneous partner-swap symmetry and cannot use a cyclic quartet set, even with unrestricted week assignments. | [Brief](hybrid/asymmetric/brief-2026-12-03.md#open-problems-after-3-december) |
| Fewer lane pairs at 33 and 34 in 12 weeks | Both fit on 10 lane pairs (33 as a hybrid, 5 off; 34 asymmetric, 6 off). Ten is optimal for a regular 33-bowler hybrid in 12 weeks. Nine remains open with a common scoring mix for both sizes. At 33, one nine-lane trial covers 522 of 528 pairs with everyone on 0/4/8. This is [optimal with 31 bowlers fixed in the 36-bowler covering](hybrid/asymmetric/brief-2026-12-03.md#the-common-mix-limit-with-31-bowlers-fixed-in-the-36-bowler-covering). A [524-pair draw](contrib/asymmetric-2026-12-03/v33_12w_9lanes_trade_3off.json) has three mix exceptions. A [526-pair draw](contrib/asymmetric-2026-12-03/v33_12w_9lanes_mobile_4off.json) has four exceptions. Another covers all 528 once with five mix exceptions. Reaching a common 0/4/8 mix from that all-pairs draw requires [regrouping at least six weeks](hybrid/asymmetric/brief-2026-12-03.md#a-526-pair-draw-for-33-and-a-five-week-repair-bound). Reducing those five while retaining all pairs requires [regrouping at least four weeks](hybrid/asymmetric/brief-2026-12-03.md#regrouping-the-28-on-mix-draw-for-33). [Schedules and deletion bound](hybrid/asymmetric/brief-2026-12-03.md#transferring-the-34-bowler-trial-to-33-on-nine-lane-pairs). The [34-bowler nine-lane trial](contrib/asymmetric-2026-12-03/v34_12w_9lanes_trial.json) covers 557 of 561 pairs with the required 0/3/9 mix. At 33, mix 0/4/8 requires changing at least two surviving full foursomes for every final-trio deletion from the 36-bowler hybrid. [Exhaustive check](hybrid/asymmetric/brief-2026-12-03.md#nine-lane-pairs-for-33-in-12-weeks). At 34, mix 0/3/9 cannot retain all 75 fully scored foursomes of the ten-lane draw. Both have exact lanes on 9 lane pairs in 13 weeks. | [Construction and lane bound](hybrid/asymmetric/brief-2026-12-03.md#ten-lane-pairs-for-33-and-34-in-12-weeks) |
| 16 in 6 weeks on 4 lane pairs with exact lanes | Not found for 0/3/3 or 1/1/4 (best miss 3). The 0/3/3 hybrid needs 5 lane pairs. | `contrib/mixed-weeks-2026-12-13/a-small-asym/lanecover.c` |
| Lanes | 20 in 7 (0/2/5) is 4 off, optimal for the published groups in any arrangement into weeks. 23 in 8 is now 2 off and 24 in 8 is 3 off, both optimal for the two known 24-bowler coverings. Doing better needs a new covering; symmetric searches timed out. Trios with an extra lane pair have not been tried. | [Draws and bounds](contrib/mixed-weeks-2026-12-13/e-lanes/README.md) |

At 25, every three-bowler deletion from the published 28-bowler draw requires changing an intact foursome or its week. At 26, the quartet set itself must break simultaneous partner-swap symmetry even if the weeks are reassigned. **26 in nine weeks is paused at 313 of 325 distinct matches**, with one doubles night and eight foursome nights per bowler on seven lane pairs. The first eight weeks cover 288 pairs without repeats. The best ninth week adds 25. Exchanges across all nine weeks in 4,780 selections of three to six bowlers found no improvement. [Draw and pause point](hybrid/asymmetric/brief-2026-12-03.md#eight-verified-weeks-for-26-bowlers). A threefold rotation forces the doubles pattern and cannot extend to a subgroup of order six or nine. [Rotation template and checker](hybrid/asymmetric/brief-2026-12-03.md#the-threefold-rotation-search-for-26-in-nine-weeks). For all five targets at 25, 26, 33, 34 and 38, a symmetry of the complete draw can have only 2 and 3 as prime factors of its order. [Proofs and checkers](hybrid/asymmetric/brief-2026-12-03.md#quartet-constructions-for-38-in-13-weeks-and-26-in-nine)

Full results and proofs: [hybrid/README.md](hybrid/README.md).

## Qualifying movements

| Issue | Best so far | Start from |
|---|---|---|
| 12 bowlers on three lane pairs, ten blocks | Maximum three meetings and two ordered follows. One ordered follow remains open. The published grouping and 55 one-block deletions from the archived schedules all force a repeated follow. | [Exact check and search result](qualifying/qualifying-draws-2026-12-01.md#remaining-12-bowler-case) |
| 40 bowlers on ten lane pairs, eleven blocks | Ten repeated meetings, optimal for the published ten-block opening. Zero remains open. At least three opening blocks would have to change. | [Playing order and fixed-group checks](qualifying/README.md#eleven-block-draw-for-40-bowlers) |
| Other entries marked `?` | Listed under "Open" in [qualifying/README.md](qualifying/README.md), mostly B = 7–12 with 1 meeting not ruled out | `qualifying/exact.py`, `qualifying/anneal.c` |

## Settled on 13 December 2026

- **Asymmetric seasons for 11 to 19 bowlers.** Shortest lengths, all with exact lanes on the fewest lane pairs: 11 in 5 weeks, 12 in 5, 13 and 14 in 6, and 17, 18 and 19 in 7. 15 also has a 6-week season with exact lanes (5 weeks is 3 off). Counting proofs show nothing is shorter. [Draws and proofs](contrib/mixed-weeks-2026-12-13/a-small-asym/README.md)
- **31 bowlers in 11 weeks, asymmetric**, the shortest possible, with exact lanes on 8 lane pairs (was 12 weeks). 32 in 11 also has a version with no shared lane pairs and everyone in a foursome every week. [Draws](contrib/mixed-weeks-2026-12-13/f-multi-round/README.md#new-one-meeting-rounds)
- **Two meetings per couple on two oil patterns** for every size from 11 to 38 that lacked it, in fewer weeks than the library at most sizes: 24 bowlers in 16 or 17 weeks (was 23 on three patterns), 36 in 24 (was 35 on three). Three meetings on three patterns are also built, with no saving in weeks. [All seasons](contrib/mixed-weeks-2026-12-13/f-multi-round/README.md)
- **Shortest regular hybrids for 14, 18 and 20 bowlers: 7, 8 and 8 weeks** (were 9 each), all with exact lanes. The 14 is the 15-bowler trios round less one bowler. One week fewer is impossible in each case: exhaustive searches for 14 in 5 and 6, 18 in 7 and 20 in 7, each confirmed by a second solver. [Draws and proofs](contrib/mixed-weeks-2026-12-13/b-hybrid-12-24/README.md)
- **Regular hybrids for 34, 37 and 38 bowlers**, which the hybrid library lacked: 34 in 13 weeks (3/0/10, exact lanes) and 37 in 14 (0/6/8, 3 off), both the shortest possible, and 38 in 16 (1/9/6, exact lanes). [Draws and proofs](contrib/mixed-weeks-2026-12-13/d-hybrid-34-38/README.md)
- **26 bowlers in 10 weeks and 30 in 11 as regular hybrids** (the shortest were 14 and 15 weeks), with exact lanes. 11 is the shortest possible for 30. The 30 was already in the library, filed as asymmetric. 26 also has 1/6/4 in 11 weeks and 7/0/6 in 13. **29 in 14 weeks is the shortest** regular hybrid, by counting. [Draws and proofs](contrib/mixed-weeks-2026-12-13/c-hybrid-25-32/README.md)
- **24 bowlers on 2/0/7 in 9 weeks with mixed weeks**, every couple in a group scoring, exact lanes on six or seven lane pairs. [Draws](contrib/mixed-weeks-2026-12-13/b-hybrid-12-24/README.md)
- **Lanes.** Exact lanes for 21 bowlers in 9 weeks (2/3/4, was 4 off), 18 in 12 (7/5/0, was 1 off) and 36 in 14 (2/3/9, was 3 off, and now on 11 lane pairs). 36 in 12 weeks falls from 19 off on 12 lane pairs to 5 off on 10. 15 bowlers in 5 weeks can't do better than 3 off, for any draw. [Draws and bounds](contrib/mixed-weeks-2026-12-13/e-lanes/README.md)
- **Spread 2 in the 24- and 36-bowler main rounds**, with exact lanes and no repeated foursome ([24 and 36](contrib/prefix-2026-12-13/README.md)). The [revised 20-bowler round](contrib/prefix-2026-12-12/README.md) does the same. The new 36 also splits into 4 repeat-free blocks (9, 9, 9, 8), matching the oil round, so one schedule can serve as both.
- **Qualifying, 32 bowlers on eight lane pairs.** The [ten-block draw](qualifying/README.md#ten-block-draw-for-32-bowlers) has no repeat opponents, and reaches all ten bounds with one or two extra blocks as well.
- **Qualifying, 36 and 50 bowlers.** [36 on nine lane pairs for ten blocks](qualifying/README.md#ten-block-draw-for-36-bowlers), and [50 on ten for seven or eight](qualifying/README.md#seven-and-eight-blocks-for-50-bowlers), have no repeat opponents.

## Settled for 24 bowlers

**Confirmed twice on 13 December.** Astra's search reproduces in full when rerun, and a [separately written search](contrib/packing24-check-2026-12-13/README.md) finds the same three seven-week packings and no 1/2/6 or 2/0/7 season. 2/0/7 (a MURD(24)) was still listed as open by Wei and Ge in 2017. The three packings themselves were known from Kramer, Magliveras and Mathon (1989); that no others exist is new as far as a [literature scan](contrib/packing24-literature-2026-12-13/REPORT.md) can tell. The eight-lane limit of 13 has been rerun with Astra's code but not checked by a separate program.

- The [eight-week 0/1/7 draw](hybrid/tools/uniform/check017/packing24/v24_0-1-7.json) has 13 bowlers visiting every lane pair. [All three possible groupings](hybrid/tools/uniform/check017/packing24/README.md#all-seven-week-packings-and-the-lane-optimum) rule out 14. That limit is for uniform weeks on eight lane pairs. With mixed weeks, [18 bowlers are exact on seven](contrib/mixed-weeks-2026-12-13/e-lanes/v24_8w_0-1-7.json).
- [Neither uniform 1/2/6 nor 2/0/7 exists](hybrid/tools/uniform/check017/packing24/README.md). The [two-repeat 1/2/6 draw](hybrid/README.md#a-nine-week-126-draw-with-two-repeated-couples) reaches the maximum of 274 couples. Allowing individual scoring opponents within a lane gives [exact nine-week draws for both mixes](hybrid/asymmetric/v24.md).
- **Minimum prefix spread in fours is 2.** All seven-week clash-free packings leave eight triangles, ruling out the six 4-cycles needed for spread 1. The [oil round](4way/v24_oil.json) achieves 2 with exact lanes.

## Lane results on 12 December 2026

- [Exact lanes for 28 and 36 bowlers](hybrid/README.md#exact-lanes-for-28-and-36-bowlers) in the 6/0/7 and 3/1/10 hybrids respectively. Both previously had one bowler off.
- [Asymmetric 20 and 23](hybrid/asymmetric/README.md#lane-limits-for-the-20--and-23-bowler-groups) are optimal for their current groups, with the weeks fixed. Rearranging the weeks has since improved 23 to 2 off.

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
