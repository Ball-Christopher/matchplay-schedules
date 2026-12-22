# Open issues

The work still to do, as a checklist. Each item says what's best so far, what would close it, and where to pick it up. The mathematical background is in [OPEN_PROBLEMS.md](OPEN_PROBLEMS.md), and how things were built is in [METHODS.md](METHODS.md).

Status as of 22 December 2026. Contributions are welcome: open a GitHub issue or pull request, with the weeks in the repository's JSON format so they can be checked (`python3 verify.py`, `python3 hybrid/verify.py`, `python3 qualifying/verify.py`).

## Matchplay library (3-way and 4-way, 11–40 bowlers)

| Issue | Best so far | Closed by | Start from |
|---|---|---|---|
| Evener lanes during a 4-way round | A lane gap of 2 or less all season, with spread 2, exact lanes and no repeated foursome, is reached at 20 (`4w20-even-lanes`, 5 oil patterns) and 24 (`4w24-even`). The [36](contrib/prefix-2026-12-13/v36.json) has 10 bowler-weeks at gap 3. Mixing its patterns gave 8, and [longer lane searches on its groups were undecided](contrib/issues-2026-12-22/01-lane-gap/README.md). At 20, no draw of the Z_5 family has both this and 4 patterns. | Lane gap 2 all season at 36, probably from new groups: two halves around a central week, as at 24 | `contrib/issues-2026-12-22/01-lane-gap/` |
| A 24-bowler round that is best at everything | The [new 24](contrib/prefix-2026-12-13/README.md) has spread 2, lane gap 2 and no repeated foursome, but needs 15 oil patterns. The oil round needs 4, with a lane gap of 4 and three repeated foursomes. | One round with 4 patterns, lane gap 2 and no repeated foursome, as the new 36 nearly manages | `contrib/prefix-2026-12-13` |
| Prefix order searched jointly with lanes | Order tuned after lanes are fixed | A joint search | METHODS 11 |

These are impossible and can't be fixed: exact lanes for 3-way 15, 4-way 12 and 4-way 16, and a rotating vacancy for 14 in trios and for 11 or 15 in fours.

## Lanes from week to week and within each pattern (13 December 2026)

Measures and method are in METHODS section 18; the replaced files and what changed are in [archive/2026-12-13](archive/2026-12-13/README.md).

| Issue | Best so far | Closed by | Start from |
|---|---|---|---|
| Lane balance within each pattern, fours | With exact season lanes, visits off even: 20: 120 (at most one perfect pattern, proved). 24: 306, or 246 with more same-lane weeks (at least 36). 32: 252. 36: 216, or 198 without the perfect 8-week pattern | More 32-bowler designs (252 is the best of about 270); base weeks for 36 with no symmetry | [Fours](contrib/issues-2026-12-22/06-pattern-lanes-fours/README.md), `src/f21dfs.cpp` |
| Two-round trios files on the new round 1s | `3w18-oil-x2`, `3w24-oil-x2`, `3w30-oil-x2` and `3w36-oil-x2` still start with the earlier oil rounds | Round 2s for the new rounds; `3w12` with its two-round and vacancy files | `contrib/issues-2026-12-22/14-repeated-groups/` (in progress) |
| Two-round file on the new 4-way 32 oil round | `4w32-oil-x2` still starts with the earlier oil round | A round 2 for the new round: 8 patterns, no repeated foursome, even lanes | `contrib/issues-2026-12-22/06-pattern-lanes-fours/`; waiting |
| Positions in the other two-round files | Within 1 of even all season in eleven two-round files since 22 December. Seven others stay within 2 after one short try each, and so do the new `3w18-x2` and `3w30-x2` | Within 1, with round 1 unchanged | `contrib/issues-2026-12-22/09-x2-positions/` |
| Same lane pair two weeks running, small centres | Across the library 2–4% of moves keep the lane pair, and 46 of 346 schedules have none. The worst are the smallest: `4w12-vacant` 27%, `4w16` 25%, `4w12` and `4w12-oil` 23%, `4w12-x2` 21%, `hy16-0-0-15-x3` 22%, `4w16-x2` 22%, and `hy15-0-1-4` and `4w16-vacant` 20%. [Proved the fewest possible](contrib/open-issues-findings-2026-12-21/README.md#same-lane-pair-two-weeks-running-15-and-16-bowlers) for `4w16`, `4w16-vacant`, `hy15-0-1-4` and, with two clash-free rounds, `4w16-x2`. `hy16-0-0-15-x3` has 50 against at least 48. For 12 bowlers in fours, [same-lane moves plus consecutive-week meetings is at least 6 at every change of week](contrib/issues-2026-12-22/10-same-lane-12/README.md), and all four files now meet it. `4w12-moves` and `4w12-moves-x2` take fewer same-lane moves for more consecutive meetings. | Only `hy16-0-0-15-x3` is left (50, bound 48) | `tools/polish/polish.cpp`, `tools/polish/metrics.py` |
| Files left as they were on 13 December | `4w16` and `4w12-oil` (no gain without worse season lanes), and `hy24-0-1-7`, `hy24-0-1-7-mixed`, `hy36-0-1-11`, `hy36-1-2-10-mixed` and `as24-0-1-7` (more bowlers would end off balance). Improving them needs new groups, not just new lanes. `as24-1-2-6`, `as24-2-0-7` and `hy36-3-1-10` were kept for their write-ups. Re-laying them would cut same-lane weeks from 14 to 4 (both 24s, out of 192 moves) and from 9 to 1 (36, out of about 470). The cost is rewriting the 36-row table and worked example in [hybrid/asymmetric/v24.md](hybrid/asymmetric/v24.md) (Astra's text) and the paragraph in [hybrid/README.md](hybrid/README.md) that names weeks 2, 4, 6 and 12–14. The packing24 paper doesn't print or cite these draws. Decided 13 December: keep all three as they are, since the gain is a handful of moves | A regroup that keeps season lanes (the three kept for their write-ups stay as they are) | `tools/polish/`, [archive/2026-12-13](archive/2026-12-13/README.md#what-got-worse-and-what-was-left-alone) |
| Exact season lanes against even lanes within each pattern | Settled for 18, 24, 30 and 36 in trios (both at once). Still a trade at 12 in trios and at 20, 24 and 36 in fours | Designs with both, as in trios | `contrib/issues-2026-12-22/05-pattern-lanes-trios/`, `06-pattern-lanes-fours/` |
| Lane balance within each round, multi-meeting seasons | `hybrid/seasons/` (one oil pattern per round) was only re-laid, with no search of its own. Totals: 927 visits off even over 58 two-meeting seasons and 895 over 53 three-meeting ones. The worst are `hy36-0-2-22-x2` (272), `hy37-12-6-16-x2` (202) and `hy20-3-9-12-x3` (120) | A per-round search like the trios one, keeping exact season lanes | `contrib/pattern-lanes-2026-12-13/trios/`, `contrib/mixed-weeks-2026-12-13/f-multi-round/season.cpp` |
| Repeated groups in two-round files | No main or fours oil two-round file repeats a round-1 group in round 2. The trios oil files still do: `3w18-oil-x2` 3, `3w24-oil-x2` 13, `3w30-oil-x2` 12, `3w36-oil-x2` 22, because their round 2 must keep the published pattern count. Some files also repeat a group inside one round: `3w24-x2` 7, `3w12-x2` 6, `4w24-oil-x2` 6, `4w32-x2` and `4w32-oil-x2` 4, `4w24-x2` 3 | Trios oil round 2s with no repeated trio and the same pattern count, or a proof that the count forces repeats | `tools/polish/x2write.py`, OPEN_PROBLEMS 4 |

## Two rounds in oil patterns (round 1 fixed)

| Size | Oil round first | Main round first | Start from |
|---|---|---|---|
| 4-way 36 | 8 with the 4-pattern round (bound 7) | Same as oil first: since 13 December the main round is the oil round. With the earlier main round it was 30 (bound 29) | Needs a different round 2. For the earlier main round, Astra's 4-pattern round can't be relabelled to reach 29 (proven, `contrib/astra-2026-11-24c/check/grid36.py`). |

All other sizes are optimal, including 3-way 36 oil (5 patterns, Astra's third batch) and 3-way 24 (5 oil first, 18 main first, Astra's fourth batch). The main-first counts were for the old week order of round 1; see the table above for the files as they are now. See OPEN_PROBLEMS 4.

## Two- and three-meeting seasons built from one-meeting rounds

Each round is one oil pattern, so two meetings need only two patterns and three need three. [Seasons and proofs](contrib/mixed-weeks-2026-12-13/f-multi-round/README.md)

| Issue | Best so far | Start from |
|---|---|---|
| Exact lanes, two meetings | 37 regular in 34 weeks is 4 off. Regular 24 in 16 and 36 in 24 can't be exact on 8 and 12 lane pairs (proven). | `contrib/issues-2026-12-22/16-lanes-two-meeting/` |
| Exact lanes, three meetings | Exact everywhere except regular 24 in 24 weeks on 8 lane pairs, where it is [proved impossible](contrib/issues-2026-12-22/17-lanes-three-meeting/README.md): 6 off in the library, 2 off found (two bowlers who never play one lane pair). Seven lane pairs is exact. | Whether 8 lane pairs can reach 1 off |
| Shorter regular seasons, two meetings | Now 28 weeks for 37, 30 for 38, 19 for 23 and 18 for 17. Still open: 17 in 16 or 17 weeks (15 is ruled out by a computer search), 23 in 17 or 18, and 26 in 19. Some symmetries are ruled out for 23 and 26. | [What was tried](contrib/issues-2026-12-22/18-short-two-meeting/README.md), `race.py` there |
| Regular 13 in 19 weeks, three meetings | Nine sets of week shapes annealed, none solved | `f-multi-round/joint.cpp` |

## Lane-exact one-meeting fours (λ = 1)

- **88 bowlers:** open. It is the only open size below 160. Astra's Z_21 × 4 + 4 search found nothing. Everything else from 28 to 148 is solved (OPEN_PROBLEMS 2).

## Hybrid seasons (format changes so every couple meets once)

| Issue | Status | Start from |
|---|---|---|
| 37 bowlers with exact lanes | Solved in 14 weeks (0/6/8), the shortest possible, but 3 bowlers are off on 11 lane pairs, the best for the one set of groups found. 17 weeks (6/3/8) is exact. | [Draws and method](contrib/mixed-weeks-2026-12-13/d-hybrid-34-38/README.md) |
| 38 in 15 weeks (1/6/8) or 14 (1/3/10) | 16 weeks found. For 15, 25 annealing runs with a symmetry of order six all ended one orbit (six couples) short, so a longer run is worthwhile. For 14, symmetries of order 5, 15, 18, 20, 27 and 30 are ruled out, and order six was only tried briefly. | `contrib/mixed-weeks-2026-12-13/d-hybrid-34-38/orbit_anneal.c`, `race.py` |
| 31 in 11 weeks (0/3/8) | Not found as a regular hybrid; 31 in 11 exists as an asymmetric season. Any symmetry group of more than three elements is ruled out, mostly by two programs. Order three with four fixed bowlers is the likeliest case left, but far too big for a complete search. | [Cases](contrib/issues-2026-12-22/23-hybrid-25-31/README.md), `qcover.cpp` there |
| Fewer wrapped lanes at 30 | 30 in 11 weeks (1/2/8) has exact lanes on 9 lane pairs with 3 wraps, or 2 wraps with one bowler off ([both](contrib/issues-2026-12-22/25-wraps-26-30/README.md)). These groups need at least one wrap on 9; no new groups were found that sort into the weeks. On 8 lane pairs 7 wraps is the minimum. | `contrib/issues-2026-12-22/25-wraps-26-30/` |
| Better lanes | Mixing group sizes within weeks gave [11 better draws](contrib/mixed-weeks-2026-12-13/e-lanes/README.md). Still not exact: 36 in 12 weeks (0/1/11) is 5 off on 10 lane pairs, 36 in 13 (1/2/10) is 3 off on 11, 36 in 14 is 6 off (0/7/7) and 4 off (1/5/8) on 12, 24 in 8 (0/1/7) is 6 off on 7, 24 in 10 (0/7/3) is 1 off, and 16 in 7 (3/0/4) is 2 off, optimal for its groups. 0/7/7 and 1/5/8 might fit 11 lane pairs with new groups. | `contrib/mixed-weeks-2026-12-13/e-lanes/` (`reres.py`, `lsa.c`) |
| Mixed sizes not found | 26 1/0/8 (nine weeks); 34 3/3/8, 3/6/6 and 3/9/4 (14 to 16 weeks, not searched now that 13 is found); other mixes for 39 | `hybrid/tools/mixed/`, `contrib/mixed-weeks-2026-12-13/d-hybrid-34-38/` |
| 24 bowlers in 9 weeks on 1/2/6 with mixed weeks | Undecided. The impossibility proof covers uniform weeks only, and [2/0/7 with mixed weeks exists](contrib/mixed-weeks-2026-12-13/b-hybrid-12-24/README.md). Complete searches rule out symmetries of order 7 and 9, Z3×Z3, and one action each of Z8 and S3. Other S3, Z6 and Q8 actions ran out of time. It would need at least seven lane pairs. | `b-hybrid-12-24/gscan.py` |
| 20 in 8 weeks with no wrapped lanes | Exact lanes on six lane pairs with two wraps, the minimum. Exact lanes on seven lane pairs were infeasible for about a dozen groupings. | `b-hybrid-12-24/lanes.py` |
| Citations | Some entries in `hybrid/LITERATURE.md` came from search snippets and are marked as such; they need confirming against the papers | `hybrid/LITERATURE.md` |

## Asymmetric seasons (only some head-to-heads in a group count)

| Issue | Status | Start from |
|---|---|---|
| Shortest seasons, other sizes | Reached for every size from 11 to 19 ([11 in 5 weeks, 12 in 5, 13 and 14 in 6, 17 to 19 in 7](contrib/mixed-weeks-2026-12-13/a-small-asym/README.md); 15 and 16 in 5 were already known), 20 (7 weeks), 22–24 (8), 29 to 32 (11; [31 and 32 on 8 lane pairs](contrib/mixed-weeks-2026-12-13/f-multi-round/README.md#new-one-meeting-rounds)), 33 and 34 (12; 33 as a hybrid), and 35 and 36 (12, exact lanes; 36 is the Lamken–Mills–Rees covering and 35 is it minus one bowler). Only 25, 26, 37 and 38 are still one week above the counting limit, in the next four rows. | [hybrid/asymmetric/README.md](hybrid/asymmetric/README.md) |
| 25 in 9 weeks (mix 1/1/7) | 10 weeks found. The best nine-week trial scores [294 of 300 pairs](contrib/asymmetric-2026-12-15/294.md) (was 291): 17 bowlers meet all 24 opponents, everyone at least 22, positions balanced, four bowlers miss one lane pair. It splits the bowlers 12 and 13. Eight scored 294 draws are known and all share the same 43 full foursomes. Reaching 300 from any of them means changing at least five physical weeks, six scored weeks and eleven full foursomes, and 295 is ruled out if any 38 of those foursomes are kept, in any weeks. Allowing one or two bowlers the 0/3/6 mix gives [296](contrib/asymmetric-2026-12-15/v25_296_individual.json) and [297](contrib/asymmetric-2026-12-15/v25_297_individual.json). The scored groups must have [trivial symmetry](contrib/asymmetric-2026-12-13/unordered.md), even with completely arbitrary weeks. Exactly 299 is impossible. Rings of nine or ten players who play a circle method and meet everyone through scored groups are [ruled out](contrib/rings-2026-12-20/README.md) (CP-SAT, all cases; no second check). So are 43 full foursomes from any Steiner system S(2,4,25). The 43 full foursomes can be packed with no couple shared (another model's example, checked), so packing alone doesn't settle it. The [tightened packing](contrib/k4-packing-2026-12-20/README.md) with the diamond and star/paw conditions is undecided. | [Search log, bounds and draws](contrib/asymmetric-2026-12-15/README.md); [check](contrib/asymmetric-check-2026-12-19/README.md). A construction other than the 12/13 split, or a proof that 300 is impossible |
| 26 in 9 weeks (mix 1/0/8) | 10 weeks found. The best nine-week trial scores [317 of 325](contrib/asymmetric-2026-12-13/v26_trial.json) (was 313). Its last week is the best possible after the first eight, and finishing it means changing at least six weeks. A draw can use only full foursomes and separate pairs. Removing two from the published 28 would mean changing at least eight intact foursomes. All symmetries of odd order are ruled out, even if they don't keep the weeks, and so is swapping every doubles pair at once. | [Trials and proofs](contrib/asymmetric-2026-12-13/README.md). Other symmetries of order two, or none |
| 37 in 13 weeks (mix 1/1/11) | 14 weeks found, and no thirteen-week trial yet. There are 14 possible scoring patterns. Removing three from the published 40 would mean changing at least five intact foursomes. Symmetries that keep the weeks can't have prime order five or more. | [Patterns and bounds](contrib/asymmetric-2026-12-13/README.md). Try order two or three |
| 38 in 13 weeks (mix 1/0/12) | 14 weeks found, with exact lanes. A draw has either no scored stars or four. With none, it can't swap every doubles pair at once or have a symmetry of order 19, even if the weeks aren't kept. With four, prime orders of five or more are ruled out. Removing two from any 40-bowler round means changing at least seven intact foursomes with no stars, or six with four. | [Bounds](contrib/asymmetric-2026-12-13/README.md) and [brief](hybrid/asymmetric/brief-2026-12-03.md#open-problems-after-3-december). Order three is open in both cases |
| Fewer lane pairs at 33 and 34 in 12 weeks | Both fit on 10 lane pairs (33 as a hybrid, 5 off; 34 asymmetric, 6 off). Ten is optimal for a regular 33-bowler hybrid in 12 weeks. Nine remains open with a common scoring mix for both sizes. At 33, one nine-lane trial covers 522 of 528 pairs with everyone on 0/4/8. This is [optimal with 31 bowlers fixed in the 36-bowler covering](hybrid/asymmetric/brief-2026-12-03.md#the-common-mix-limit-with-31-bowlers-fixed-in-the-36-bowler-covering). A [524-pair draw](contrib/asymmetric-2026-12-03/v33_12w_9lanes_trade_3off.json) has three mix exceptions. A [526-pair draw](contrib/asymmetric-2026-12-03/v33_12w_9lanes_mobile_4off.json) has four exceptions. Another covers all 528 once with five mix exceptions. Reaching a common 0/4/8 mix from that all-pairs draw requires [regrouping at least six weeks](hybrid/asymmetric/brief-2026-12-03.md#a-526-pair-draw-for-33-and-a-five-week-repair-bound). Reducing those five while retaining all pairs requires [regrouping at least four weeks](hybrid/asymmetric/brief-2026-12-03.md#regrouping-the-28-on-mix-draw-for-33). [Schedules and deletion bound](hybrid/asymmetric/brief-2026-12-03.md#transferring-the-34-bowler-trial-to-33-on-nine-lane-pairs). The [34-bowler nine-lane trial](contrib/asymmetric-2026-12-03/v34_12w_9lanes_trial.json) covers 557 of 561 pairs with the required 0/3/9 mix. At 33, mix 0/4/8 requires changing at least two surviving full foursomes for every final-trio deletion from the 36-bowler hybrid. [Exhaustive check](hybrid/asymmetric/brief-2026-12-03.md#nine-lane-pairs-for-33-in-12-weeks). At 34, mix 0/3/9 cannot retain all 75 fully scored foursomes of the ten-lane draw. Both have exact lanes on 9 lane pairs in 13 weeks. | [Construction and lane bound](hybrid/asymmetric/brief-2026-12-03.md#ten-lane-pairs-for-33-and-34-in-12-weeks) |
| Lanes | 20 in 7 (0/2/5) is 4 off, optimal for the published groups in any arrangement into weeks. 23 in 8 is now 2 off and 24 in 8 is 3 off, both optimal for the two known 24-bowler coverings. Doing better needs a new covering; symmetric searches timed out. Trios with an extra lane pair have not been tried. | [Draws and bounds](contrib/mixed-weeks-2026-12-13/e-lanes/README.md) |

For those four sizes, most of the searches and bounds have been [checked with separate code](contrib/asymmetric-check-2026-12-13/README.md). The check on swapping doubles pairs at 26 needs [`13_4_2.gz` from the 2-design library](https://zenodo.org/records/8262681).

Full results and proofs: [hybrid/README.md](hybrid/README.md).

## Qualifying movements

| Issue | Best so far | Closed by | Start from |
|---|---|---|---|
| 40 bowlers on ten lane pairs, eleven blocks | Ten repeated meetings, optimal for the published ten-block opening. Zero remains open. At least three opening blocks would have to change. | A draw with no repeated meeting, or a proof that none exists | [Playing order and fixed-group checks](qualifying/README.md#eleven-block-draw-for-40-bowlers) |
| Taking over a pair (measured since 15 December 2026) | Every couple within one takeover of each other in 109 of 352 draws. The worst couples are 6 apart, in 8 × 4 at 11 blocks (nested, not re-laid) and 8 × 5 and 9 × 5 at 12; 25 more draws are 5 apart. At six blocks with four per pair, four pairs now reach 3 and ten reach 2. Eight pairs can't reach 1 with any symmetry (computer search) | At six blocks with four per pair: six pairs at 2 (closest is one repeated meeting over), eight or ten at 1. Longer searches for new groups at 9 to 12 blocks | [22 December](contrib/issues-2026-12-22/41-takeovers/README.md), [All 48 results](contrib/even-blocks/README.md), [Six-block results and proof](contrib/six-blocks/README.md) |
| Sharing a pair (new measure, 15 December 2026) | A couple share a pair once for every earlier block in which one bowled on the pair the other is on now, either way round. The worst couple is at the even share (best possible) in 139 of 352 draws, 1 above in 171, 2 above in 38 and 3 above in 4 (5 × 3 at 12 blocks, 7 × 4 at 11, 8 × 5 and 9 × 5 at 12). Where blocks are a multiple of pairs sharing is fixed by the meetings. 3 × 4 and 3 × 5 at 6 are [proved the best possible](contrib/open-issues-findings-2026-12-21/README.md#fewest-repeated-meetings-when-there-are-few-pairs) | Bounds above the even share (it ignores how meetings and pair visits interact); 4 blocks: 7 × 3, 9 × 3, 7 × 4, 7 × 5 and 8 × 5 still have a couple sharing 4 times against an even share of 2 | [contrib/sharing-2026-12-15](contrib/sharing-2026-12-15/README.md) |
| Walking between lane pairs | Re-laid on 13 December 2026 (worst bowler's walk −29%, total −13% over 352 draws), then partly given back on 15 December, when takeovers were ranked above walking: total walking +12%, the whole centre crossed in 324 draws now (222 on 13 December). 8 × 4 and 10 × 4 at 6–9 blocks are well above their bounds, and 10 × 4 crosses the whole centre at all four lengths | Less walking with takeovers kept; tighter bounds than one block change at a time | [contrib/qualifying-walk-2026-12-13](contrib/qualifying-walk-2026-12-13/README.md), [contrib/succession-2026-12-14](contrib/succession-2026-12-14/README.md) |
| Other entries marked `?` | Listed under "Open" in [qualifying/README.md](qualifying/README.md), mostly B = 7–12 with 1 meeting not ruled out | A draw at the bound, or a proof that it can't be reached | `qualifying/exact.py`, `qualifying/anneal.c` |

## Settled on 22 December 2026

- **Qualifying takeovers, five blocks and up:** 166 draws re-laid. Worst gap of 5 or more in 28 draws (was 52), takeover totals down 10%, links up, no ten-field score worse in any draw and better in 8. Total walking rose 0.6%. [What changed](contrib/issues-2026-12-22/41-takeovers/README.md)
- **Regular hybrids for 25 and 31:** 25 in 10 weeks (0/6/4), the shortest possible, and 31 in 13 (0/9/4), both with exact lanes and no shared lane pairs (were 13 and 16 weeks). [Method](contrib/issues-2026-12-22/23-hybrid-25-31/README.md)
- **Shorter two-meeting seasons:** 37 in 28 weeks (was 34), 38 in 30 (or 32 with no shared lane pairs), 23 in 19 (was 22) and 17 in 18. 17 in 15 weeks is impossible by a complete computer search, not yet repeated with a second program. [Method](contrib/issues-2026-12-22/18-short-two-meeting/README.md)
- **Wrapped lanes at 26 and 30:** 26 in 10 weeks now has exact lanes on 8 lane pairs with no wraps, and 30 in 11 weeks has exact lanes on 9. [Method](contrib/issues-2026-12-22/25-wraps-26-30/README.md)
- **Exact lanes in three-meeting seasons:** 13, 14, regular 20, 23, asymmetric 24, 25, 26, 37 and 38 are now exact, and regular 24 has an exact version on 7 lane pairs. [Method](contrib/issues-2026-12-22/17-lanes-three-meeting/README.md)
- **Lane balance within each pattern, trios:** 18, 24, 30 and 36 now have designs with lanes even within every pattern and exact over the season (the main `-oil` files). For 12, 27 visits off is proved the best with exact season lanes; that draw is in the folder. [Method and proof](contrib/issues-2026-12-22/05-pattern-lanes-trios/README.md)
- **Exact lanes in two-meeting seasons:** 22 in 18 weeks, 29 in 28 and 14 in 11 are now exact on the same lane pairs, with the same groups in each round. [Method](contrib/issues-2026-12-22/16-lanes-two-meeting/README.md)
- **Qualifying links after the rebuild:** the 31 draws at two to four blocks were searched again in the final order. 24 are better, and the other 7 are proved best on the whole order. [Field by field](contrib/issues-2026-12-22/44-links/README.md)
- **Oil patterns in the main two-round files:** `3w18-x2` now needs 8 (was 12) and `3w30-x2` 20 (was 21), each the fewest possible after its round 1. `4w24-x2` stays at 22, proved the fewest. [Bounds and draws](contrib/issues-2026-12-22/08-x2-patterns/README.md)
- **Evener lanes for 20 in fours:** `4w20-even-lanes` never lets a bowler's lane pairs get more than 2 visits apart. [Search](contrib/issues-2026-12-22/01-lane-gap/README.md)
- **16 bowlers in 6 weeks on 4 lane pairs with exact lanes: impossible**, whatever scoring mix is used. Three separately written complete searches agree. The closest are three missed couples, or everyone met with four bowlers off lane balance. [Proof and draws](contrib/issues-2026-12-22/37-asym-16/README.md)
- **Qualifying, 12 bowlers on three lane pairs, ten blocks:** a draw where nobody follows the same bowler twice, best possible on all ten score fields. [Draw and method](contrib/issues-2026-12-22/39-qual-12x10/README.md)
- **Positions in two-round files:** running counts now stay within 1 of even in eleven files, with nothing scored worse. [Method and proofs](contrib/issues-2026-12-22/09-x2-positions/README.md)
- **Vacancy and two-round files for the evener 24:** `4w24-even-vacant` and `4w24-even-x2`, both at spread 2, kept beside `4w24-vacant` and `4w24-x2`. [Comparison](contrib/issues-2026-12-22/03-vacancy-24/README.md)
- **26 bowlers in 12 weeks (1/9/2):** solved with a symmetry of order three that also moves the weeks. Exact lanes on 9 pairs, none wrapped: `hy26-1-9-2`. [Method](contrib/issues-2026-12-22/24-hybrid-26/README.md)
- **Same lane pair, 12 bowlers in fours:** a bound, better `4w12-oil` and `4w12-x2`, and `4w12-moves` as an option. [Proof](contrib/issues-2026-12-22/10-same-lane-12/README.md)

## Settled on 20–21 December 2026

- **Qualifying: fewest repeated meetings proved for 25 more draws**, by counting how blocks overlap when there are few pairs. 12 more draws are optimal on all ten fields. 8 × 3 at 4 blocks has a better draw (worst takeover gap 2, was 3). [Proofs and draw](contrib/open-issues-findings-2026-12-21/README.md)

- **Qualifying: no separate subgroups.** Each squad should be comparable on its own. Ten draws split into groups who never met, three of them really two separate events on the two halves of the centre. Links now rank straight after the ten fields: separate groups, unlinked couples of pairs, then how many bowlers link the worst-linked two pairs. Algebraic connectivity comes after takeovers and sharing, and walking is the lowest priority. 51 draws changed with the ten fields the same. None splits now, and unlinked couples of pairs fell from 246 to 98, all in nine 2-block draws that can't link every pair. [What changed](qualifying/archive/README.md), [survey and method](contrib/qualifying-subgroups-2026-12-20/README.md)

## Progress on 15–18 December 2026

- **Asymmetric 25 in nine weeks: 294 of 300 pairs** (was 291), by Astra. Put twelve bowlers in three rows of four and develop two four-week cycles, so the twelve meet everyone once. The other 13 fill the gaps and cover 72 of their 78 pairs. [Draw and construction by hand](contrib/asymmetric-2026-12-15/294.md). Many partial bounds: 294 is the best for this construction under its scoring assumptions. Reaching 300 from any known 294 means changing at least five physical weeks. The rotating constructions tried cap at 295–298. Still open between 294 and 300. [Search log](contrib/asymmetric-2026-12-15/README.md); all 16 saved draws recounted with separate code in [the check](contrib/asymmetric-check-2026-12-19/README.md). A [literature scan](contrib/asymmetric-literature-2026-12-19/REPORT.md) found no earlier work on this problem or on groups where only some matches count.

## Settled on 15 December 2026

- **Qualifying: sharing a pair is now scored.** Taking over from the same bowler twice and being taken over by them twice is level but worse than once each way. Couples' shared pairs (takeovers either way added) are now compared with takeovers: worst takeover gap, worst sharing, then the totals. 154 of 352 draws re-laid; worst couple at the even share in 118 draws (79), takeovers within 1 in 94 (89). Walking rose 1.3% overall, more on short draws over many pairs. [What changed](qualifying/archive/README.md), [measure](qualifying/README.md#sharing-a-pair)

- **Three or four per pair, six, eight and ten blocks.** The wider search improved 31 draws after the six-block pass below. At three per pair the peak and total are both settled for three through six pairs at six blocks, and for three, four and eight pairs at eight blocks. Five pairs of three at six blocks is settled at peak 3 and total 90. Ten pairs of three at ten blocks now reaches peak 2 and total 420. Peak 1 would force total 300 and remains open. On nine pairs of four at ten blocks, improving (4, 668) requires changing the groups. [Results and proof limits](contrib/even-blocks/README.md)

- **Four per pair, six blocks.** Perfectly level takeovers are impossible for all eight sizes at the published meeting scores. Three pairs is optimal at (2, 60), five and seven attain the optimal worst gap of two, and nine attains one. With stays and quick returns capped at the original values, exhaustive searches rule out gaps below three on four pairs and below two on six. Reaching one on eight or ten pairs would require changing at least 25 of 32 or 26 of 40 bowlers’ histories respectively. Four draws improved with the same ten scores, stays and quick returns. [Draws, proof and search limits](contrib/six-blocks/README.md)

- **Qualifying: taking over a pair is now scored.** Bowler *a* takes over from *b* once for every earlier block in which *b* bowled on *a*'s pair. The gap between the two counts is scored after the ten fields and before walking. 289 of 352 draws were re-laid: worst couple 5 or more apart in 71 draws (160 before), and three draws (`M4_K4_B9`, `M7_K5_B11`, `M7_K5_B12`) also improved on the ten fields. The seven nested draws are unchanged. [What changed](qualifying/archive/README.md), [measure](qualifying/README.md#taking-over-a-pair)

## Settled on 13 December 2026

- **Exact season lanes or evener lanes within patterns: both published.** Eight `_oil_lanes` files keep the groups and weeks of the oil files, with season lanes allowed one off. [Figures](contrib/pattern-lanes-2026-12-13/season-one-off/README.md)
- **Main 20 and 36 in fours now use the oil weeks**, which beat the earlier main rounds on every measure (spread 2 instead of 3, fewer same-lane weeks and consecutive-week meetings). Their one-short and two-round files were rebuilt: both two-round files now need 8 patterns (30 before) and repeat no group. `4w20-oil-x2` is new. [Archive notes](archive/2026-12-13/README.md)
- **League lanes re-laid.** Bowlers on the same lane pair two weeks running: 11,145 → 4,229 over the library. No main two-round file repeats a round-1 group in round 2. 20 in fours and 36 in fours have better oil rounds. [What changed](archive/2026-12-13/README.md)
- **12 trios can't have perfectly balanced lanes on every pattern**, for any groups, and **20 in fours can have at most one perfect pattern**. [Trios](contrib/pattern-lanes-2026-12-13/trios/README.md), [fours](contrib/pattern-lanes-2026-12-13/fours/README.md)
- **Qualifying draws with less walking**, counted without wrap-around, with no score field worse. [What changed](qualifying/archive/README.md)

- **Exclusions for 25 and 26 bowlers in nine weeks, asymmetric.** At 25 [the scored groups must have trivial symmetry](contrib/asymmetric-2026-12-13/unordered.md). At 26 the symmetry group of the quartets must have order a power of two. No quick repair of the published 28-bowler round or of the best trials. The seasons themselves are still open. [Proofs](contrib/asymmetric-2026-12-13/README.md) and [check of the earlier results](contrib/asymmetric-check-2026-12-13/README.md)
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
- After the 13 December re-lay, the same couple meeting in consecutive weeks rose by one or two in 13 hybrid and asymmetric files (for example `as11-0-5-0` 14 → 16 and `as33-2-3-8` 2 → 4). The figure isn't shown on the web page. The list is in `tools/polish/results-2026-12-13.jsonl` (field 8 of `before` and `after`).
- `tools/polish` results depend on the random seed and machine load, so a rerun gives different but comparable lanes. The files as published are the record.
- The 2019 North City Singles archive file (`hybrid/files/v24_archive2019.json`) keeps its original, unbalanced lanes for comparison. The balanced version is `v24_0-10-1`.
