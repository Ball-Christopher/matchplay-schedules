# Open issues

The work still to do, as a checklist. Each item says what's best so far, what would close it, and where to pick it up. The mathematical background is in [OPEN_PROBLEMS.md](OPEN_PROBLEMS.md), and how things were built is in [METHODS.md](METHODS.md).

Status as of 22 December 2026. Contributions are welcome: open a GitHub issue or pull request, with the weeks in the repository's JSON format so they can be checked (`python3 verify.py`, `python3 hybrid/verify.py`, `python3 qualifying/verify.py`).

## Matchplay library (3-way and 4-way, 11–40 bowlers)

| Issue | Best so far | Closed by | Start from |
|---|---|---|---|
| Evener lanes during a 4-way round | A lane gap of 2 or less all season, with spread 2, exact lanes and no repeated foursome, is reached at 20 (`4w20-even-lanes`, 5 oil patterns) and 24 (`4w24-even`). The [36](contrib/prefix-2026-12-13/v36.json) has 10 bowler-weeks at gap 3. Mixing its patterns gave 8, and [longer lane searches on its groups were undecided](contrib/issues-2026-12-22/01-lane-gap/README.md). At 20, no draw of the Z_5 family has both this and 4 patterns. | Lane gap 2 all season at 36, probably from new groups: two halves around a central week, as at 24 | `contrib/issues-2026-12-22/01-lane-gap/` |
| A 24-bowler round that is best at everything | [One round](contrib/issues-2026-12-22/02-best-24/README.md) now has 4 oil patterns, lane gap 2, spread 2 and no repeated foursome, but 14 bowlers are off exact season lanes and bowlers stay on a lane pair 48 times (in the library as `4w24-oil-even`). Another has 10 off, with gap 3 in two bowler-weeks. The library rounds (`4w24-oil`, `4w24-even`) keep exact lanes. | The same with exact season lanes: neither found nor ruled out. A season-lane solver should first solve the groups of `4w24-oil` | `contrib/issues-2026-12-22/02-best-24/` |
| Prefix order searched jointly with lanes | Order tuned after lanes are fixed | A joint search | METHODS 11 |

These are impossible and can't be fixed: exact lanes for 3-way 15, 4-way 12 and 4-way 16, and a rotating vacancy for 14 in trios and for 11 or 15 in fours.

## Lanes from week to week and within each pattern (13 December 2026)

Measures and method are in METHODS section 18; the replaced files and what changed are in [archive/2026-12-13](archive/2026-12-13/README.md).

| Issue | Best so far | Closed by | Start from |
|---|---|---|---|
| Lane balance within each pattern, fours | With exact season lanes, visits off even: 20: 120 (at most one perfect pattern, proved). 24: 306, or 246 with more same-lane weeks (at least 36). 32: 168. 36: 216, or 198 without the perfect 8-week pattern. New rounds with 0 at 36 (patterns of 11, 11, 11 and 2 weeks) and 213 at 24 were [found on 22 December](contrib/issues-2026-12-22/12-exact-and-even/README.md) and will become the main oil rounds once their two-round and vacancy files are built | More 32-bowler designs (168 is the best found); base weeks for 36 with no symmetry | [Fours](contrib/issues-2026-12-22/06-pattern-lanes-fours/README.md), `src/f21dfs.cpp` |
| Positions in the other two-round files | Within 1 of even all season in eleven two-round files since 22 December. Seven others stay within 2 after one short try each, and so do the new `3w18-x2` and `3w30-x2` | Within 1, with round 1 unchanged | `contrib/issues-2026-12-22/09-x2-positions/` |
| Same lane pair two weeks running, small centres | Across the library 2–4% of moves keep the lane pair, and 46 of 346 schedules have none. The worst are the smallest: `4w12-vacant` 27%, `4w16` 25%, `4w12` and `4w12-oil` 23%, `4w12-x2` 21%, `hy16-0-0-15-x3` 22%, `4w16-x2` 22%, and `hy15-0-1-4` and `4w16-vacant` 20%. [Proved the fewest possible](contrib/open-issues-findings-2026-12-21/README.md#same-lane-pair-two-weeks-running-15-and-16-bowlers) for `4w16`, `4w16-vacant`, `hy15-0-1-4` and, with two clash-free rounds, `4w16-x2`. `hy16-0-0-15-x3` has 50 against at least 48. For 12 bowlers in fours, [same-lane moves plus consecutive-week meetings is at least 6 at every change of week](contrib/issues-2026-12-22/10-same-lane-12/README.md), and all four files now meet it. `4w12-moves` and `4w12-moves-x2` take fewer same-lane moves for more consecutive meetings. | Only `hy16-0-0-15-x3` is left (50, bound 48) | `tools/polish/polish.cpp`, `tools/polish/metrics.py` |
| Files left as they were on 13 December | `4w16` and `4w12-oil` (no gain without worse season lanes), and `hy24-0-1-7`, `hy24-0-1-7-mixed`, `hy36-0-1-11`, `hy36-1-2-10-mixed` and `as24-0-1-7` (more bowlers would end off balance). Improving them needs new groups, not just new lanes. `as24-1-2-6`, `as24-2-0-7` and `hy36-3-1-10` were kept for their write-ups. Re-laying them would cut same-lane weeks from 14 to 4 (both 24s, out of 192 moves) and from 9 to 1 (36, out of about 470). The cost is rewriting the 36-row table and worked example in [hybrid/asymmetric/v24.md](hybrid/asymmetric/v24.md) (Astra's text) and the paragraph in [hybrid/README.md](hybrid/README.md) that names weeks 2, 4, 6 and 12–14. The packing24 paper doesn't print or cite these draws. Decided 13 December: keep all three as they are, since the gain is a handful of moves | A regroup that keeps season lanes (the three kept for their write-ups stay as they are) | `tools/polish/`, [archive/2026-12-13](archive/2026-12-13/README.md#what-got-worse-and-what-was-left-alone) |
| Exact season lanes against even lanes within each pattern | Settled for 18, 24, 30 and 36 in trios (both at once). At 12 in trios, 27 off is proved the fewest with exact season lanes. Still a trade at 20, 24 and 36 in fours | Designs with both, as in trios | `contrib/issues-2026-12-22/05-pattern-lanes-trios/`, `06-pattern-lanes-fours/` |
| Lane balance within each round, multi-meeting seasons | Swept on 22 December: visits out within rounds now total 474 over the two-meeting seasons and 413 over the three-meeting ones (927 and 895 before). The largest left is `hy36-0-2-22-x2` at 174, at least 92 for its groups; `hy36-0-2-22-x2-10lanes` has 12. Several others are proved the best for their groups | Proofs or better lanes for 33 and 34 bowlers | [Tool and bounds](contrib/issues-2026-12-22/13-round-lanes/README.md) |
| Repeated groups in two-round files | No two-round oil file or main fours file repeats a round-1 group in round 2 any more. Some files repeat a group inside one round: `3w24-x2` 7, `3w12-x2` 4, `4w24-oil-x2` 6, `4w32-x2` and `4w32-oil-x2` 4, `4w24-x2` 3, and one in each round of the trios oil files at 24, 30 and 36 | Five patterns over two rounds for 36 in trios on the new round 1: one attempt leaves 9 bowlers one visit off. At 24 and 30 six is proved the fewest | [Method](contrib/issues-2026-12-22/14-repeated-groups/README.md) |

## Two rounds in oil patterns (round 1 fixed)

| Size | Oil round first | Main round first | Start from |
|---|---|---|---|
| 4-way 36 | 7, the fewest possible, in `4w36-oil-x2-7pat`. 8 in `4w36-oil-x2`, proved the fewest with its round 1 | Same as oil first: since 13 December the main round is the oil round | Settled. [Method and bound](contrib/issues-2026-12-22/15-v36-x2/README.md) |

The trios oil files at 24, 30 and 36 were rebuilt on new round 1s on 22 December and use 6 patterns: the fewest with those round 1s at 24 and 30, while 36 has a lower bound of 5 (see the repeated-groups row above). The five-pattern files (Astra) are in `archive/2026-12-22/`. All other sizes are optimal. The main-first counts were for the old week order of round 1; see the table above for the files as they are now. See OPEN_PROBLEMS 4.

## Two- and three-meeting seasons built from one-meeting rounds

Each round is one oil pattern, so two meetings need only two patterns and three need three. [Seasons and proofs](contrib/mixed-weeks-2026-12-13/f-multi-round/README.md)

| Issue | Best so far | Start from |
|---|---|---|
| Exact lanes, two meetings | Every season is exact except regular 24 in 16 weeks (7 off) and 36 in 24 (17 off), which can't be exact on 8 and 12 lane pairs (proven). Both are exact on fewer: 7 and 10 lane pairs, with mixed weeks | [Method](contrib/issues-2026-12-22/13-round-lanes/README.md) |
| Exact lanes, three meetings | Exact everywhere except regular 24 in 24 weeks on 8 lane pairs, where it is [proved impossible](contrib/issues-2026-12-22/17-lanes-three-meeting/README.md): 6 off in the library, 2 off found (two bowlers who never play one lane pair). Seven lane pairs is exact. | Whether 8 lane pairs can reach 1 off |
| Shorter regular seasons, two meetings | Now 28 weeks for 37, 30 for 38, 19 for 23 and 18 for 17. Still open: 17 in 16 or 17 weeks (15 is ruled out by a computer search), 23 in 17 or 18, and 26 in 19. Some symmetries are ruled out for 23 and 26. | [What was tried](contrib/issues-2026-12-22/18-short-two-meeting/README.md), `race.py` there |

## Lane-exact one-meeting fours (λ = 1)

Nothing is open below 160 bowlers: every size from 28 to 148 is solved, the last being 88 on 22 December 2026 ([method](contrib/issues-2026-12-22/20-lane-88/README.md), OPEN_PROBLEMS 2).

## Hybrid seasons (format changes so every couple meets once)

| Issue | Status | Start from |
|---|---|---|
| 37 bowlers with exact lanes | Solved in 14 weeks (0/6/8), the shortest possible, but 1 bowler is off on 11 lane pairs (3 before 22 December). Exact lanes for these groups are undecided; they can't share the groups' symmetries. 17 weeks (6/3/8) is exact. | [What was tried](contrib/issues-2026-12-22/21-hybrid-37-lanes/README.md), [groups](contrib/mixed-weeks-2026-12-13/d-hybrid-34-38/README.md) |
| 38 on the 1/3/10 mix, 14 weeks | Not needed for length: 13 weeks (1/0/12) was found on 22 December ([method](contrib/issues-2026-12-22/35-asym-38/README.md)). Whether 1/3/10 exists is undecided. | [What was tried](contrib/issues-2026-12-22/22-hybrid-38/README.md) |
| 31 in 11 weeks (0/3/8) | Not found as a regular hybrid; 31 in 11 exists as an asymmetric season. Any symmetry group of more than three elements is ruled out, mostly by two programs. Order three with four fixed bowlers is the likeliest case left, but far too big for a complete search. | [Cases](contrib/issues-2026-12-22/23-hybrid-25-31/README.md), `qcover.cpp` there |
| Fewer wrapped lanes at 30 | 30 in 11 weeks (1/2/8) has exact lanes on 9 lane pairs with 3 wraps, or 2 wraps with one bowler off ([both](contrib/issues-2026-12-22/25-wraps-26-30/README.md)). These groups need at least one wrap on 9; no new groups were found that sort into the weeks. On 8 lane pairs 7 wraps is the minimum. | `contrib/issues-2026-12-22/25-wraps-26-30/` |
| Better lanes | Still not exact: 36 in 12 weeks (0/1/11) is 5 off on 10 lane pairs, and 36 in 13 (1/2/10) is 3 off on 11. 24 in 8 (0/1/7) is 6 off on 7 and 16 in 7 (3/0/4) is 2 off on 4; both are proved the fewest for any draw on those lane pairs. | [22 December](contrib/issues-2026-12-22/26-hybrid-lanes/README.md): run `z9.cpp` longer on 36 in 13, where three sets of groups came close. [Earlier work](contrib/mixed-weeks-2026-12-13/e-lanes/README.md) |
| Mixed sizes not found | 26 in nine weeks (1/0/8), the same problem as the asymmetric 26 row below. For 34 and 39, counting shows no other mix can beat the files in the library on weeks, lane pairs or shared lane pairs, except perhaps 34 on 11 lane pairs with none shared (3/0/10 or 3/3/8). | [22 December](contrib/issues-2026-12-22/27-mixed-sizes/README.md) |
| Exact lanes for 24 in 9 weeks on 1/2/6 | Found on 22 December with mixed weeks on 7 lane pairs, one bowler off lane balance by one visit. None of the 21 seasons found can be exact on 7 or 8. | [Method and what is undecided](contrib/issues-2026-12-22/28-hybrid-24/README.md): Z4 and Z2×Z2 symmetries. Low odds |
| 20 in 8 weeks with no wrapped lanes | One wrap with exact lanes on seven lane pairs, or two on six (the minimum there). The groups known, all the same 50 up to renaming, can't do without wraps and keep exact lanes: 3 bowlers off is the best. New groups would have a symmetry of order two at most. | [What was tried](contrib/issues-2026-12-22/29-hybrid-20/README.md): finish order two, starting with the 0/4 layout |

## Asymmetric seasons (only some head-to-heads in a group count)

| Issue | Status | Start from |
|---|---|---|
| Shortest seasons, other sizes | Reached for every size from 11 to 19 ([11 in 5 weeks, 12 in 5, 13 and 14 in 6, 17 to 19 in 7](contrib/mixed-weeks-2026-12-13/a-small-asym/README.md); 15 and 16 in 5 were already known), 20 (7 weeks), 22–24 (8), 29 to 32 (11; [31 and 32 on 8 lane pairs](contrib/mixed-weeks-2026-12-13/f-multi-round/README.md#new-one-meeting-rounds)), 33 and 34 (12, exact lanes on 9 lane pairs), and 35 and 36 (12, exact lanes; 36 is the Lamken–Mills–Rees covering and 35 is it minus one bowler). 38 takes 13. Only 25, 26 and 37 are still one week above the counting limit, in the next rows. | [hybrid/asymmetric/README.md](hybrid/asymmetric/README.md) |
| 25 in 9 weeks (mix 1/1/7) | 10 weeks found. The best nine-week trial scores [294 of 300 pairs](contrib/asymmetric-2026-12-15/294.md) (was 291): 17 bowlers meet all 24 opponents, everyone at least 22, positions balanced, four bowlers miss one lane pair. It splits the bowlers 12 and 13. Eight scored 294 draws are known and all share the same 43 full foursomes. Reaching 300 from any of them means changing at least five physical weeks, six scored weeks and eleven full foursomes, and 295 is ruled out if any 38 of those foursomes are kept, in any weeks. Allowing one or two bowlers the 0/3/6 mix gives [296](contrib/asymmetric-2026-12-15/v25_296_individual.json) and [297](contrib/asymmetric-2026-12-15/v25_297_individual.json). The scored groups must have [trivial symmetry](contrib/asymmetric-2026-12-13/unordered.md), even with completely arbitrary weeks. Exactly 299 is impossible. Rings of nine or ten players who play a circle method and meet everyone through scored groups are [ruled out](contrib/rings-2026-12-20/README.md) (CP-SAT, all cases; no second check). So are 43 full foursomes from any Steiner system S(2,4,25). The 43 full foursomes can be packed with no couple shared (another model's example, checked), so packing alone doesn't settle it. The [tightened packing](contrib/k4-packing-2026-12-20/README.md) with the diamond and star/paw conditions is undecided. | [Search log, bounds and draws](contrib/asymmetric-2026-12-15/README.md); [check](contrib/asymmetric-check-2026-12-19/README.md). A construction other than the 12/13 split, or a proof that 300 is impossible |
| 26 in 9 weeks (mix 1/0/8) | 10 weeks found. The best nine-week trial scores [317 of 325](contrib/asymmetric-2026-12-13/v26_trial.json) (was 313). Its last week is the best possible after the first eight, and finishing it means changing at least six weeks. A draw can use only full foursomes and separate pairs. Removing two from the published 28 would mean changing at least eight intact foursomes. All symmetries of odd order are ruled out, even if they don't keep the weeks, and so is swapping every doubles pair at once. | [Trials and proofs](contrib/asymmetric-2026-12-13/README.md). [22 December](contrib/issues-2026-12-22/27-mixed-sizes/README.md): no symmetry group of order four or more, and any symmetry fixes 0 or 2 bowlers. Three of the ten order-two cases left by counting are complete with no draw (one program, counting by hand); seven are open, about 25 processor-hours |
| 37 in 13 weeks (mix 1/1/11) | 14 weeks found. The best thirteen-week trial scores [664 of 666 couples](contrib/issues-2026-12-22/34-asym-37/v37_trial.json) with every mix exact, the closest possible without being a draw; completing it means changing at least six weeks. A symmetry that keeps the weeks can only have order two (with 3 or 5 fixed bowlers, or 7 with 5 fixed weeks). The orders four and up rest on one program. | [Trial and exclusions](contrib/issues-2026-12-22/34-asym-37/README.md), [scoring patterns](contrib/asymmetric-2026-12-13/README.md). Order two with 7 fixed bowlers and 5 fixed weeks is the smallest case left |
| Lanes | 20 in 7 (0/2/5) is 4 off, optimal for the published groups in any arrangement into weeks. 23 in 8 is now 2 off and 24 in 8 is 3 off, both optimal for the two known 24-bowler coverings. Doing better needs a new covering; symmetric searches timed out. Trios with an extra lane pair have not been tried. | [Draws and bounds](contrib/mixed-weeks-2026-12-13/e-lanes/README.md) |

For those four sizes, most of the searches and bounds have been [checked with separate code](contrib/asymmetric-check-2026-12-13/README.md). The check on swapping doubles pairs at 26 needs [`13_4_2.gz` from the 2-design library](https://zenodo.org/records/8262681).

Full results and proofs: [hybrid/README.md](hybrid/README.md).

## Qualifying movements

| Issue | Best so far | Closed by | Start from |
|---|---|---|---|
| Taking over a pair (measured since 15 December 2026) | Every couple within one takeover of each other in 112 of 352 draws. The worst couples are 6 apart, in 8 × 4 at 11 blocks (nested, not re-laid) and 8 × 5 and 9 × 5 at 12; 24 more draws are 5 apart. At six blocks with four per pair, four pairs now reach 3 and ten reach 2. Eight pairs can't reach 1 with any symmetry (computer search) | At six blocks with four per pair: six pairs at 2 (closest is one repeated meeting over), eight or ten at 1. Longer searches for new groups at 9 to 12 blocks | [22 December](contrib/issues-2026-12-22/41-takeovers/README.md), [All 48 results](contrib/even-blocks/README.md), [Six-block results and proof](contrib/six-blocks/README.md) |
| Sharing a pair (new measure, 15 December 2026) | A couple share a pair once for every earlier block in which one bowled on the pair the other is on now, either way round. The worst couple is at the even share in 153 of 352 draws, 1 above in 175 and 2 above in 24. In 238 draws the worst count is [proved the lowest possible](contrib/issues-2026-12-22/42-sharing/proved.md) for the draw's meetings and lane balance. | The other 114, starting with 6 × 4 at 11 blocks, where 20 (now 21) is one bowling-order fault away | [22 December](contrib/issues-2026-12-22/42-sharing/README.md), [contrib/sharing-2026-12-15](contrib/sharing-2026-12-15/README.md) |
| Walking between lane pairs | Re-laid on 13 December 2026 (worst bowler's walk −29%, total −13% over 352 draws), then partly given back on 15 December, when takeovers were ranked above walking: total walking +12%, the whole centre crossed in 324 draws now (222 on 13 December). 8 × 4 and 10 × 4 at 6–9 blocks are well above their bounds, and 10 × 4 crosses the whole centre at all four lengths | Less walking with takeovers kept; tighter bounds than one block change at a time | [contrib/qualifying-walk-2026-12-13](contrib/qualifying-walk-2026-12-13/README.md), [contrib/succession-2026-12-14](contrib/succession-2026-12-14/README.md) |
| Other entries marked `?` | Listed under "Open" in [qualifying/README.md](qualifying/README.md), mostly B = 7–12 with 1 meeting not ruled out | A draw at the bound, or a proof that it can't be reached | `qualifying/exact.py`, `qualifying/anneal.c` |

## Settled on 22 December 2026

- **33 and 34 bowlers in 12 weeks on nine lane pairs**, asymmetric, with exact lanes (ten lane pairs, with 5 and 6 bowlers off, before). Nine is the fewest possible. The present ten-lane groups can't have exact lanes. [Method](contrib/issues-2026-12-22/36-lanes-33-34/README.md)
- **38 bowlers in 13 weeks** (1/0/12), the shortest possible, with exact lanes on ten lane pairs. It works as an asymmetric draw (was 14 weeks) and as a regular hybrid (was 15), where two matches share a lane pair three times. [Method](contrib/issues-2026-12-22/35-asym-38/README.md)
- **Citations** in `hybrid/LITERATURE.md` checked against publisher records and papers. One claim is still marked (snippet); it doesn't matter for 40 bowlers or fewer. [What was checked](contrib/issues-2026-12-22/30-citations/README.md)
- **88 bowlers in fours, every couple once, exact lanes** on 22 lane pairs in 29 weeks: the last open size below 160. [Method](contrib/issues-2026-12-22/20-lane-88/README.md)
- **Qualifying, sharing a pair:** 48 better draws. The worst couple is at most 2 above the even share in every draw (3 in four draws before), and six draws also score better on repeated meetings or follows. [Method and proofs](contrib/issues-2026-12-22/42-sharing/README.md)
- **Qualifying, 40 bowlers on ten lane pairs for eleven blocks:** nobody meets twice (was ten repeated meetings), and all ten scores are at their bounds. [Method](contrib/issues-2026-12-22/40-qual-40x11/README.md)
- **20 bowlers in 8 weeks:** a version with one shared lane pair (was two), on seven lane pairs, and no same-lane weeks on six or seven. The two-meeting season now shares a lane pair 4 times on six lane pairs, the minimum (was 8), or twice on seven. [Method](contrib/issues-2026-12-22/29-hybrid-20/README.md)
- **24 bowlers in 9 weeks on 1/2/6:** exists with mixed weeks, 7 lane pairs, one bowler off lane balance. [Method](contrib/issues-2026-12-22/28-hybrid-24/README.md)
- **4-way 36 over two rounds on 7 oil patterns** (was 8; bound 7), with a new round 1. The 8-pattern file stays, because its round 1 is `4w36-oil`. [Method](contrib/issues-2026-12-22/15-v36-x2/README.md)
- **Better hybrid lanes:** 24 in 10 weeks (0/7/3) is exact, and 36 in 14 has exact versions on 11 lane pairs for 0/7/7 and 1/5/8, with mixed weeks. [Method and proofs](contrib/issues-2026-12-22/26-hybrid-lanes/README.md)
- **4-way 32:** one new round now serves as `4w32` and `4w32-oil`: 168 visits off even within patterns, lane gap 3, 20 same-lane weeks. The two-round file has 336 visits off, 8 patterns and no round-1 foursome in round 2, and the 31-bowler file is rebuilt from it. [Method](contrib/issues-2026-12-22/46-v32-oil-x2/README.md)
- **Two-round trios oil files:** 18, 24, 30 and 36 now have lanes even within every pattern, exact season lanes and no round-1 trio in round 2, on 6 patterns (5 before). 18 also has a 5-pattern version. [Method](contrib/issues-2026-12-22/14-repeated-groups/README.md)
- **Regular 13 with three meetings:** 19 weeks (6/9/4), proved the shortest possible by counting, with two separate programs. Exact lanes on 5 lane pairs (even within every round, 2 shared) or on 4 (15 shared). The mix evens out over the season, not within a round. [Method](contrib/issues-2026-12-22/19-regular-13/README.md)
- **Even lanes within each round of the multi-meeting seasons:** 23 seasons improved. 18 in 24 and in 18 weeks, asymmetric 14 in 12 and 36 in 26 are now exact over the season. [Method](contrib/issues-2026-12-22/13-round-lanes/README.md)
- **Regular hybrid for 38 in 15 weeks** (1/6/8): exact lanes on 11 lane pairs, six shared. The 16-week one stays, because it has none. [Method](contrib/issues-2026-12-22/22-hybrid-38/README.md)
- **Qualifying takeovers, five blocks and up:** 166 draws re-laid. Worst gap of 5 or more in 28 draws (was 52), takeover totals down 10%, links up, no ten-field score worse in any draw and better in 8. Total walking rose 0.6%. [What changed](contrib/issues-2026-12-22/41-takeovers/README.md)
- **Regular hybrids for 25 and 31:** 25 in 10 weeks (0/6/4), the shortest possible, and 31 in 13 (0/9/4), both with exact lanes and no shared lane pairs (were 13 and 16 weeks). [Method](contrib/issues-2026-12-22/23-hybrid-25-31/README.md)
- **Shorter two-meeting seasons:** 37 in 28 weeks (was 34), 38 in 30 (or 32 with no shared lane pairs), 23 in 19 (was 22) and 17 in 18. 17 in 15 weeks is impossible by a complete computer search, not yet repeated with a second program. [Method](contrib/issues-2026-12-22/18-short-two-meeting/README.md)
- **Wrapped lanes at 26 and 30:** 26 in 10 weeks now has exact lanes on 8 lane pairs with no wraps, and 30 in 11 weeks has exact lanes on 9. [Method](contrib/issues-2026-12-22/25-wraps-26-30/README.md)
- **Exact lanes in three-meeting seasons:** 13, 14, regular 20, 23, asymmetric 24, 25, 26, 37 and 38 are now exact, and regular 24 has an exact version on 7 lane pairs. [Method](contrib/issues-2026-12-22/17-lanes-three-meeting/README.md)
- **Lane balance within each pattern, trios:** 18, 24, 30 and 36 now have designs with lanes even within every pattern and exact over the season (the main `-oil` files). For 12, 27 visits off is proved the best with exact season lanes; that draw is now `3w12`. [Method and proof](contrib/issues-2026-12-22/05-pattern-lanes-trios/README.md)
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
