# Balanced matchplay schedules

Balanced schedules for 3-way and 4-way matchplay bowling leagues of 11–40 bowlers.
Every couple of bowlers meets equally often, and every bowler gets an even share of the lane pairs
and of the bowling positions. Each schedule is a JSON file and a ready-to-paste `[schedule]` TOML block
(`pattern = 3` or `4` in the season file of the league engine).

- **Pick a schedule, add names and export it (CSV, TOML, JSON, print):** [`docs/index.html`](docs/index.html),
  also at <https://bowling.collapse.nz/schedules/>.
- **How they were made, the limits and the open questions:** [`docs/methods.html`](docs/methods.html)
  (source [METHODS.md](METHODS.md)).
- **Open problems, stated on their own:** [OPEN_PROBLEMS.md](OPEN_PROBLEMS.md).
- **Open issues, as a to-do list with where to start:** [OPEN_ISSUES.md](OPEN_ISSUES.md).
- **Outside results, checked here:** Astra's batches and the asymmetric checks ([contrib/asymmetric-2026-12-02](contrib/asymmetric-2026-12-02/README.md)); [contrib/astra-2026-11-24](contrib/astra-2026-11-24/README.md), [-24b](contrib/astra-2026-11-24b/README.md), [-24c](contrib/astra-2026-11-24c/README.md) and [-25](contrib/astra-2026-11-25/README.md).
- **Hybrid seasons** (the format changes between 2-, 3- and 4-way so every couple meets exactly once): [hybrid/README.md](hybrid/README.md). They're also on the web page under "Hybrid".
- **Two- and three-meeting seasons** (hybrid or asymmetric rounds played one after another, one oil pattern each): [hybrid/seasons/README.md](hybrid/seasons/README.md).
- **A proof for 24 bowlers** (no season of seven 4-way and two 2-way weeks has every couple meeting once): [paper, programs and data](https://github.com/Ball-Christopher/packing24).
- **Asymmetric seasons** (the usual lane groups, but only some head-to-heads count on some nights, so every couple is scored once in fewer weeks): [hybrid/asymmetric/README.md](hybrid/asymmetric/README.md). They're on the web page under "Asymmetric".
- **Qualifying lane movements** (M pairs, K per pair, B blocks: mixing, following, lane-pair balance and how far bowlers walk): [qualifying/README.md](qualifying/README.md).
- **Replaced versions:** league schedules re-laid or replaced on 13 December 2026 are in [archive/2026-12-13](archive/2026-12-13/README.md), each with what the current file does better; qualifying draws in [qualifying/archive](qualifying/archive/README.md).

## Reading a schedule
- Each week is a permutation of roster numbers 1..N, read in groups of 3 or 4.
- Group g bowls on lane pair g, counting from `first_lane` up. With `pattern = 4` this is the engine's `lane_pair()` mapping.
- Within a group the order is the bowling position:
  - 3-way: left lane 1st, right lane 1st, left lane 2nd.
  - 4-way: left lane 1st, right lane 1st, left lane 2nd, right lane 2nd.
- The engine scores each pairing in a group, so a 4-way night is worth up to 3 × 14 points.

## Files per roster size
| File | What it is |
|---|---|
| `v{N}` | One round: every couple shares a group the same number of times. |
| `v{N}_even` | One round with the weeks ordered so that no couple is ever more than 2 meetings ahead of another (24 in fours; for 20 and 36 the `_oil` files do this too, and better). |
| `v{N}_vacant` | For N−1 bowlers. Roster number N is an empty slot, so that group plays a bowler short. Balance is judged on the real bowlers. |
| `v{N}_x2` | Two rounds. Round 1 has the same groups and lane pairs as `v{N}`, so you can stop after it. Round 2 tops up each bowler's lane counts and avoids repeating round 1's groups. |

## Balance achieved
Every file:
- **Couples:** every couple meets exactly λ times.
- **Positions:** every bowler holds each position ⌊r/k⌋ or ⌈r/k⌉ times, and stays within one of even after every week (within two in the two-round files).
- **Lane pairs from week to week:** lanes and week order are laid so bowlers seldom stay on the same lane pair two weeks running. The web page gives the count for each schedule ("Same lane pair next week").
- **Lane pairs:** see the tables.

### 3-way
| N | weeks | each couple meets | lanes: single | vacant | two rounds |
|---|---|---|---|---|---|
| 12 | 11 | 2 | exact | exact | exact |
| 15 | 7 | 1 | 1 bowler off (**exact is impossible**: all 7 KTS(15) checked) | exact | exact |
| 18 | 17 | 2 | exact | exact | exact |
| 21 | 10 | 1 | exact | exact | exact |
| 24 | 23 | 2 | exact | exact | exact |
| 27 | 13 | 1 | exact | exact | exact |
| 30 | 29 | 2 | exact | exact | exact |
| 33 | 16 | 1 | exact | exact | exact |
| 36 | 35 | 2 | exact | exact | exact |
| 39 | 19 | 1 | exact | exact | exact |

### 4-way
| N | weeks | each couple meets | lanes: single | vacant | two rounds |
|---|---|---|---|---|---|
| 12 | 11 | 3 | 1 bowler off (**exact is impossible**: no GBTD(4,3), Chee–Kiah–Wang 2013) | exact | exact |
| 16 | 5 | 1 | not exact (**exact is impossible** for AG(2,4)) | 3 off (also impossible) | exact |
| 20 | 19 | 3 | exact | exact | exact |
| 24 | 23 | 3 | exact | exact | exact |
| 28 | 9 | 1 | exact | exact | exact |
| 32 | 31 | 3 | exact | exact | exact |
| 36 | 35 | 3 | exact | exact | exact |
| 40 | 13 | 1 | exact (PG(3,3); first known lane-exact resolvable (40,4,1)) | exact | exact |

### Oil-pattern blocks
For leagues that change oil pattern in blocks, the aim is that no couple meets twice on the same pattern, using as few patterns (blocks of consecutive weeks) as possible. Block lengths are free. The block lengths are stored as `blocks`, or `oil_blocks` in existing files, and given in the TOML header.

| File | Patterns (weeks each) | Same-pattern repeats | Lanes | Notes |
|---|---|---|---|---|
| 3way/v12 | 3 (3,4,4) | 0 | exact | lower bound 3 |
| 3way/v18_oil | 3 (7,5,5) | 0 | exact | lower bound reached |
| 3way/v24_oil | 3 (8,8,7) | 0 | exact | lower bound reached |
| 3way/v30_oil | 3 (10,9,10) | 0 | exact | lower bound reached |
| 3way/v36_oil | 3 (12,11,12) | 0 | exact | lower bound reached |
| 3way/v18_oil_x2 | 6 (7,5,5,5,5,7) over two rounds | 0 | exact | round 1 = v18_oil; lanes even within every pattern |
| 3way/v18_oil_x2_5pat | 5 (7,5,7,7,8) | 0 | exact | round 1 = v18_oil; 5 is optimal; lanes 12 visits off within patterns |
| 3way/v24_oil_x2 | 6 (8,8,7,8,7,8) | 0 | exact | round 1 = v24_oil; lanes even within every pattern; 6 is optimal for this round 1 |
| 3way/v30_oil_x2 | 6 (10,9,10,9,10,10) | 0 | exact | round 1 = v30_oil; lanes even within every pattern; 6 is optimal for this round 1 |
| 3way/v36_oil_x2 | 6 (12,11,12,12,11,12) | 0 | exact | round 1 = v36_oil; lanes even within every pattern; lower bound 5 |
| 4way/v24_oil_x2 | 8 (5,6,6,6,6,6,6,5) | 0 | exact | round 1 = v24_oil; optimal; no foursome repeats |
| 4way/v32_oil_x2 | 8 (8,8,7,8,8,8,7,8) | 0 | exact | round 1 = v32_oil; optimal |
| 4way/v20_oil_x2 | 8 (5,5,4,5,5,5,4,5) | 0 | exact | round 1 = v20_oil; optimal; no group repeated (13 Dec 2026) |
| 4way/v36_oil_x2 | 7 (11,11,11,4,11,11,11) | 0 | exact | round 1 = v36_oil; 7 is optimal; lanes even within every pattern ([method](contrib/issues-2026-12-22/12-exact-and-even/README.md)) |
| 4way/v12_oil | 4 (2,3,3,3) | 27 | 1 off | repeats unavoidable: any two weeks of 12 in fours share a couple |
| 4way/v20_oil | 4 (5,5,4,5) | 0 | exact | lower bound reached; prefix spread 2; no foursome repeats (13 Dec 2026) |
| 4way/v32_oil | 4 (8,8,7,8) | 0 | exact | lower bound reached |
| 4way/v36_oil | 4 (11,11,11,2) | 0 | exact | lower bound reached; lanes even within every pattern; prefix spread 2; no foursome repeats ([method](contrib/issues-2026-12-22/12-exact-and-even/README.md)) |
| 4way/v36_oil_9wk | 4 (9,9,9,8) | 0 | exact | patterns of similar length; prefix spread 2; no foursome repeats (Astra; formerly v36_oil) |
| 4way/v24_oil | 4 (5,6,6,6) | 0 | exact | lower bound reached; prefix spread 2; no foursome repeats ([method](contrib/issues-2026-12-22/12-exact-and-even/README.md)) |
| 4way/v24_oil_vacant | 4 (5,6,6,6) | 0 | exact | v24_oil with one slot empty (23 bowlers) |
| 4way/v24_oil_even | 4 (5,6,6,6) | 0 | 14 bowlers off | lane gap 2 all season, no foursome repeats, prefix spread 2 ([method](contrib/issues-2026-12-22/02-best-24/README.md)) |
| two-round files for 3way 15/21/27/33/39 and 4way 16/28/40 | 2 (one per round) | 0 | exact | each couple meets once on each pattern |

The earlier two-round trios oil files for 24, 30 and 36 needed only 5 patterns, with lanes 199 to 977 visits off within them and 12 to 22 trios coming back in round 2. They are in [archive/2026-12-22](archive/2026-12-22/README.md).

**Lane balance within a pattern.** Within each oil pattern, a bowler would ideally visit every lane pair ⌊b/n⌋ or ⌈b/n⌉ times. The web page counts the visits off that share ("Lane balance per pattern"). Zero is out of reach in most cases: it is impossible for 12 trios on any design and for more than one pattern of 20 in fours, and with exact season lanes it is impossible for the current groups at 18 trios ([trios](contrib/pattern-lanes-2026-12-13/trios/README.md), [fours](contrib/pattern-lanes-2026-12-13/fours/README.md)). The 13 December files cut it by about a quarter overall.

**Two versions where it pays: exact season lanes, or evener lanes within each pattern.** Exact season lanes and even lanes within each pattern pull against each other. League nights rarely keep to the draw's lanes anyway (people move for lane breakdowns, and groups close up when someone is absent), so for three sizes there is also a `_oil_lanes` file. At 20 it has the same groups, weeks, patterns and positions as the exact file; at 24 and 36 it is a different round. It has lanes evener within each pattern, but some bowlers end the season one visit off even on a lane pair (never more). Use the exact file when season lanes matter most.

| Exact file | `_oil_lanes` file: visits off even within patterns (exact) | Bowlers one off over the season |
|---|---|---|
| 4way/v20_oil | 96 (120) | 6 of 20 |
| 4way/v24_oil | 152 (213; 306 for the same groups) | 20 of 24 |
| 4way/v36_oil_9wk | 108 (216) | 18 of 36 |

For 18, 24, 30 and 36 bowlers in threes no choice is needed: since 22 December 2026 the `_oil` files have lanes even within every pattern and exact over the season ([method](contrib/issues-2026-12-22/05-pattern-lanes-trios/README.md)). One trio bowls together twice at 24, 30 and 36.

The 36 `_oil_lanes` file is a new design with its own groups ([method](contrib/issues-2026-12-22/06-pattern-lanes-fours/README.md)). For 32 in fours the main `4way/v32_oil` is also a new design since 22 December 2026, with 168 visits off within patterns (539 before) and exact season lanes ([method](contrib/issues-2026-12-22/46-v32-oil-x2/README.md)). No version is offered for 12 in fours (67 → 55, with four bowlers off instead of one). [Method and figures](contrib/pattern-lanes-2026-12-13/season-one-off/README.md)

Since 13 December 2026 the main 4-way 20 and 36 files (`4way/v20`, `4way/v36`) have the same weeks as their oil files, which beat the earlier main rounds on every measure (36 has a new round since 22 December 2026). Their two-round files are the oil two-round files. The same goes for 32 since 22 December 2026 (`4way/v32`).

`prefix_spread` in each JSON is the max − min of couple meetings after each week. It tells you how even a season that stops early would be. For standalone rounds with exact lanes, no repeated foursomes and peak spread two, see [20 bowlers](contrib/prefix-2026-12-12/README.md) and [24 and 36 bowlers](contrib/prefix-2026-12-13/README.md).

## Schedules by ID
IDs are `{k}w{N}` plus `-vacant`, `-x2`, `-oil`, `-oil-x2` or `-oil-lanes`: `4w20-oil` is 4-way, 20 slots, one round in oil-pattern blocks.
A `-vacant` schedule is for N−1 bowlers. The table is written by `tools/build_pages.py` from the files.

<!-- catalogue:start -->
| ID | Bowlers | Weeks | Couples meet | Lane pairs | Oil patterns / hybrid formats | File |
|---|---|---|---|---|---|---|
| `3w12` | 12 | 11 | 2× | exact | 3+4+4 | [3way/v12.toml](3way/v12.toml) |
| `3w12-vacant` | 11 (slot 12 empty) | 11 | 2× | exact | 3+4+4 | [3way/v12_vacant.toml](3way/v12_vacant.toml) |
| `3w12-x2` | 12 | 22 | 4× | exact | 3+4+4+4+4+3 | [3way/v12_x2.toml](3way/v12_x2.toml) |
| `3w15` | 15 | 7 | 1× | 1 bowler(s) off |  | [3way/v15.toml](3way/v15.toml) |
| `3w15-vacant` | 14 (slot 15 empty) | 7 | 1× | exact |  | [3way/v15_vacant.toml](3way/v15_vacant.toml) |
| `3w15-x2` | 15 | 14 | 2× | exact | 7+7 | [3way/v15_x2.toml](3way/v15_x2.toml) |
| `3w18` | 18 | 17 | 2× | exact |  | [3way/v18.toml](3way/v18.toml) |
| `3w18-vacant` | 17 (slot 18 empty) | 17 | 2× | exact |  | [3way/v18_vacant.toml](3way/v18_vacant.toml) |
| `3w18-x2` | 18 | 34 | 4× | exact | 4+3+2+4+4+6+3+8 | [3way/v18_x2.toml](3way/v18_x2.toml) |
| `3w18-oil` | 18 | 17 | 2× | exact | 7+5+5 | [3way/v18_oil.toml](3way/v18_oil.toml) |
| `3w18-oil-x2` | 18 | 34 | 4× | exact | 7+5+5+5+5+7 | [3way/v18_oil_x2.toml](3way/v18_oil_x2.toml) |
| `3w18-oil-x2-5pat` | 18 | 34 | 4× | exact | 7+5+7+7+8 | [3way/v18_oil_x2_5pat.toml](3way/v18_oil_x2_5pat.toml) |
| `3w21` | 21 | 10 | 1× | exact |  | [3way/v21.toml](3way/v21.toml) |
| `3w21-vacant` | 20 (slot 21 empty) | 10 | 1× | exact |  | [3way/v21_vacant.toml](3way/v21_vacant.toml) |
| `3w21-x2` | 21 | 20 | 2× | exact | 10+10 | [3way/v21_x2.toml](3way/v21_x2.toml) |
| `3w24` | 24 | 23 | 2× | exact |  | [3way/v24.toml](3way/v24.toml) |
| `3w24-vacant` | 23 (slot 24 empty) | 23 | 2× | exact |  | [3way/v24_vacant.toml](3way/v24_vacant.toml) |
| `3w24-x2` | 24 | 46 | 4× | exact | 4+2+2+2+2+2+2+2+5+6+6+11 | [3way/v24_x2.toml](3way/v24_x2.toml) |
| `3w24-oil` | 24 | 23 | 2× | exact | 8+8+7 | [3way/v24_oil.toml](3way/v24_oil.toml) |
| `3w24-oil-x2` | 24 | 46 | 4× | exact | 8+8+7+8+7+8 | [3way/v24_oil_x2.toml](3way/v24_oil_x2.toml) |
| `3w27` | 27 | 13 | 1× | exact |  | [3way/v27.toml](3way/v27.toml) |
| `3w27-vacant` | 26 (slot 27 empty) | 13 | 1× | exact |  | [3way/v27_vacant.toml](3way/v27_vacant.toml) |
| `3w27-x2` | 27 | 26 | 2× | exact | 13+13 | [3way/v27_x2.toml](3way/v27_x2.toml) |
| `3w30` | 30 | 29 | 2× | exact |  | [3way/v30.toml](3way/v30.toml) |
| `3w30-vacant` | 29 (slot 30 empty) | 29 | 2× | exact |  | [3way/v30_vacant.toml](3way/v30_vacant.toml) |
| `3w30-x2` | 30 | 58 | 4× | exact | 8+2+2+2+2+1+2+1+2+1+2+1+3+13+2+14 | [3way/v30_x2.toml](3way/v30_x2.toml) |
| `3w30-oil` | 30 | 29 | 2× | exact | 10+9+10 | [3way/v30_oil.toml](3way/v30_oil.toml) |
| `3w30-oil-x2` | 30 | 58 | 4× | exact | 10+9+10+9+10+10 | [3way/v30_oil_x2.toml](3way/v30_oil_x2.toml) |
| `3w33` | 33 | 16 | 1× | exact |  | [3way/v33.toml](3way/v33.toml) |
| `3w33-vacant` | 32 (slot 33 empty) | 16 | 1× | exact |  | [3way/v33_vacant.toml](3way/v33_vacant.toml) |
| `3w33-x2` | 33 | 32 | 2× | exact | 16+16 | [3way/v33_x2.toml](3way/v33_x2.toml) |
| `3w36` | 36 | 35 | 2× | exact |  | [3way/v36.toml](3way/v36.toml) |
| `3w36-vacant` | 35 (slot 36 empty) | 35 | 2× | exact |  | [3way/v36_vacant.toml](3way/v36_vacant.toml) |
| `3w36-x2` | 36 | 70 | 4× | exact | 5+2+2+2+2+2+2+2+2+2+2+2+3+5+8+16+11 | [3way/v36_x2.toml](3way/v36_x2.toml) |
| `3w36-oil` | 36 | 35 | 2× | exact | 12+11+12 | [3way/v36_oil.toml](3way/v36_oil.toml) |
| `3w36-oil-x2` | 36 | 70 | 4× | exact | 12+11+12+12+11+12 | [3way/v36_oil_x2.toml](3way/v36_oil_x2.toml) |
| `3w39` | 39 | 19 | 1× | exact |  | [3way/v39.toml](3way/v39.toml) |
| `3w39-vacant` | 38 (slot 39 empty) | 19 | 1× | exact |  | [3way/v39_vacant.toml](3way/v39_vacant.toml) |
| `3w39-x2` | 39 | 38 | 2× | exact | 19+19 | [3way/v39_x2.toml](3way/v39_x2.toml) |
| `4w12` | 12 | 11 | 3× | 1 bowler(s) off |  | [4way/v12.toml](4way/v12.toml) |
| `4w12-moves` | 12 | 11 | 3× | 1 bowler(s) off |  | [4way/v12_moves.toml](4way/v12_moves.toml) |
| `4w12-vacant` | 11 (slot 12 empty) | 11 | 3× | exact |  | [4way/v12_vacant.toml](4way/v12_vacant.toml) |
| `4w12-x2` | 12 | 22 | 6× | exact |  | [4way/v12_x2.toml](4way/v12_x2.toml) |
| `4w12-moves-x2` | 12 | 22 | 6× | exact |  | [4way/v12_moves_x2.toml](4way/v12_moves_x2.toml) |
| `4w12-oil` | 12 | 11 | 3× | 1 bowler(s) off | 2+3+3+3 (27 repeats) | [4way/v12_oil.toml](4way/v12_oil.toml) |
| `4w16` | 16 | 5 | 1× | 12 bowler(s) off |  | [4way/v16.toml](4way/v16.toml) |
| `4w16-vacant` | 15 (slot 16 empty) | 5 | 1× | 3 bowler(s) off |  | [4way/v16_vacant.toml](4way/v16_vacant.toml) |
| `4w16-x2` | 16 | 10 | 2× | exact | 5+5 | [4way/v16_x2.toml](4way/v16_x2.toml) |
| `4w20` | 20 | 19 | 3× | exact |  | [4way/v20.toml](4way/v20.toml) |
| `4w20-even-lanes` | 20 | 19 | 3× | exact |  | [4way/v20_even_lanes.toml](4way/v20_even_lanes.toml) |
| `4w20-vacant` | 19 (slot 20 empty) | 19 | 3× | exact |  | [4way/v20_vacant.toml](4way/v20_vacant.toml) |
| `4w20-x2` | 20 | 38 | 6× | exact | 5+5+4+5+5+5+4+5 | [4way/v20_x2.toml](4way/v20_x2.toml) |
| `4w20-oil` | 20 | 19 | 3× | exact | 5+5+4+5 | [4way/v20_oil.toml](4way/v20_oil.toml) |
| `4w20-oil-lanes` | 20 | 19 | 3× | 6 bowler(s) off | 5+5+4+5 | [4way/v20_oil_lanes.toml](4way/v20_oil_lanes.toml) |
| `4w20-oil-x2` | 20 | 38 | 6× | exact | 5+5+4+5+5+5+4+5 | [4way/v20_oil_x2.toml](4way/v20_oil_x2.toml) |
| `4w24` | 24 | 23 | 3× | exact |  | [4way/v24.toml](4way/v24.toml) |
| `4w24-even` | 24 | 23 | 3× | exact |  | [4way/v24_even.toml](4way/v24_even.toml) |
| `4w24-vacant` | 23 (slot 24 empty) | 23 | 3× | exact |  | [4way/v24_vacant.toml](4way/v24_vacant.toml) |
| `4w24-even-vacant` | 23 (slot 24 empty) | 23 | 3× | exact |  | [4way/v24_even_vacant.toml](4way/v24_even_vacant.toml) |
| `4w24-x2` | 24 | 46 | 6× | exact | 1+1+1+1+1+1+1+1+1+1+1+1+1+3+1+1+1+4+6+5+6+6 | [4way/v24_x2.toml](4way/v24_x2.toml) |
| `4w24-even-x2` | 24 | 46 | 6× | exact | 4+1+1+1+1+1+1+1+1+1+1+1+1+5+1+1+6+5+6+6 | [4way/v24_even_x2.toml](4way/v24_even_x2.toml) |
| `4w24-oil` | 24 | 23 | 3× | exact | 5+6+6+6 | [4way/v24_oil.toml](4way/v24_oil.toml) |
| `4w24-oil-lanes` | 24 | 23 | 3× | 20 bowler(s) off | 6+5+6+6 | [4way/v24_oil_lanes.toml](4way/v24_oil_lanes.toml) |
| `4w24-oil-even` | 24 | 23 | 3× | 14 bowler(s) off | 5+6+6+6 | [4way/v24_oil_even.toml](4way/v24_oil_even.toml) |
| `4w24-oil-vacant` | 23 (slot 24 empty) | 23 | 3× | exact | 5+6+6+6 | [4way/v24_oil_vacant.toml](4way/v24_oil_vacant.toml) |
| `4w24-oil-x2` | 24 | 46 | 6× | exact | 5+6+6+6+6+6+6+5 | [4way/v24_oil_x2.toml](4way/v24_oil_x2.toml) |
| `4w28` | 28 | 9 | 1× | exact |  | [4way/v28.toml](4way/v28.toml) |
| `4w28-vacant` | 27 (slot 28 empty) | 9 | 1× | exact |  | [4way/v28_vacant.toml](4way/v28_vacant.toml) |
| `4w28-x2` | 28 | 18 | 2× | exact | 9+9 | [4way/v28_x2.toml](4way/v28_x2.toml) |
| `4w32` | 32 | 31 | 3× | exact |  | [4way/v32.toml](4way/v32.toml) |
| `4w32-vacant` | 31 (slot 32 empty) | 31 | 3× | exact | 8+8+7+8 | [4way/v32_vacant.toml](4way/v32_vacant.toml) |
| `4w32-x2` | 32 | 62 | 6× | exact | 8+8+7+8+8+8+7+8 | [4way/v32_x2.toml](4way/v32_x2.toml) |
| `4w32-oil` | 32 | 31 | 3× | exact | 8+8+7+8 | [4way/v32_oil.toml](4way/v32_oil.toml) |
| `4w32-oil-x2` | 32 | 62 | 6× | exact | 8+8+7+8+8+8+7+8 | [4way/v32_oil_x2.toml](4way/v32_oil_x2.toml) |
| `4w36` | 36 | 35 | 3× | exact |  | [4way/v36.toml](4way/v36.toml) |
| `4w36-vacant` | 35 (slot 36 empty) | 35 | 3× | exact |  | [4way/v36_vacant.toml](4way/v36_vacant.toml) |
| `4w36-x2` | 36 | 70 | 6× | exact | 11+11+11+4+11+11+11 | [4way/v36_x2.toml](4way/v36_x2.toml) |
| `4w36-oil` | 36 | 35 | 3× | exact | 11+11+11+2 | [4way/v36_oil.toml](4way/v36_oil.toml) |
| `4w36-oil-lanes` | 36 | 35 | 3× | 18 bowler(s) off | 9+9+8+9 | [4way/v36_oil_lanes.toml](4way/v36_oil_lanes.toml) |
| `4w36-oil-9wk` | 36 | 35 | 3× | exact | 9+9+9+8 | [4way/v36_oil_9wk.toml](4way/v36_oil_9wk.toml) |
| `4w36-oil-x2` | 36 | 70 | 6× | exact | 11+11+11+4+11+11+11 | [4way/v36_oil_x2.toml](4way/v36_oil_x2.toml) |
| `4w40` | 40 | 13 | 1× | exact |  | [4way/v40.toml](4way/v40.toml) |
| `4w40-vacant` | 39 (slot 40 empty) | 13 | 1× | exact |  | [4way/v40_vacant.toml](4way/v40_vacant.toml) |
| `4w40-x2` | 40 | 26 | 2× | exact | 13+13 | [4way/v40_x2.toml](4way/v40_x2.toml) |
| `hy11-4-3-0` | 11 | 7 | 1× | exact | 3 weeks 3-way, 4 weeks 2-way | [hybrid/files/v11_4-3-0_mixed.json](hybrid/files/v11_4-3-0_mixed.json) |
| `hy12-0-4-1` | 12 | 5 | 1× | exact | 4 weeks 3-way, 1 week 4-way | [hybrid/files/v12_0-4-1.json](hybrid/files/v12_0-4-1.json) |
| `hy12-2-3-1` | 12 | 6 | 1× | exact | 3 weeks 3-way, 1 week 4-way, 2 weeks 2-way | [hybrid/files/v12_2-3-1.json](hybrid/files/v12_2-3-1.json) |
| `hy12-3-4-0` | 12 | 7 | 1× | exact | 4 weeks 3-way, 3 weeks 2-way | [hybrid/files/v12_3-4-0.json](hybrid/files/v12_3-4-0.json) |
| `hy12-4-2-1` | 12 | 7 | 1× | exact | 2 weeks 3-way, 1 week 4-way, 4 weeks 2-way | [hybrid/files/v12_4-2-1.json](hybrid/files/v12_4-2-1.json) |
| `hy12-5-3-0` | 12 | 8 | 1× | 1 bowler(s) off | 3 weeks 3-way, 5 weeks 2-way | [hybrid/files/v12_5-3-0.json](hybrid/files/v12_5-3-0.json) |
| `hy12-6-1-1` | 12 | 8 | 1× | 1 bowler(s) off | 1 week 3-way, 1 week 4-way, 6 weeks 2-way | [hybrid/files/v12_6-1-1.json](hybrid/files/v12_6-1-1.json) |
| `hy12-7-2-0` | 12 | 9 | 1× | exact | 2 weeks 3-way, 7 weeks 2-way | [hybrid/files/v12_7-2-0.json](hybrid/files/v12_7-2-0.json) |
| `hy12-8-0-1` | 12 | 9 | 1× | exact | 1 week 4-way, 8 weeks 2-way | [hybrid/files/v12_8-0-1.json](hybrid/files/v12_8-0-1.json) |
| `hy12-9-1-0` | 12 | 10 | 1× | exact | 1 week 3-way, 9 weeks 2-way | [hybrid/files/v12_9-1-0.json](hybrid/files/v12_9-1-0.json) |
| `hy12-0-8-2-x2` | 12 | 10 | 2× | exact | 8 weeks 3-way, 2 weeks 4-way; patterns 5+5 | [hybrid/seasons/v12_10w_0-8-2.json](hybrid/seasons/v12_10w_0-8-2.json) |
| `hy12-0-12-3-x3` | 12 | 15 | 3× | exact | 12 weeks 3-way, 3 weeks 4-way; patterns 5+5+5 | [hybrid/seasons/v12_15w_0-12-3.json](hybrid/seasons/v12_15w_0-12-3.json) |
| `hy13-6-3-0` | 13 | 9 | 1× | exact | 3 weeks 3-way, 6 weeks 2-way | [hybrid/files/v13_6-3-0_mixed.json](hybrid/files/v13_6-3-0_mixed.json) |
| `hy13-6-9-4-x3` | 13 | 19 | 3× | exact | 9 weeks 3-way, 4 weeks 4-way, 6 weeks 2-way; patterns 6+6+7 | [hybrid/seasons/v13_19w_6-9-4.json](hybrid/seasons/v13_19w_6-9-4.json) |
| `hy13-6-9-4-x3-4lanes` | 13 | 19 | 3× | exact | 9 weeks 3-way, 4 weeks 4-way, 6 weeks 2-way; patterns 7+6+6 | [hybrid/seasons/v13_19w_6-9-4_4lanes.json](hybrid/seasons/v13_19w_6-9-4_4lanes.json) |
| `hy14-1-6-0` | 14 | 7 | 1× | exact | 6 weeks 3-way, 1 week 2-way | [hybrid/files/v14_1-6-0_mixed.json](hybrid/files/v14_1-6-0_mixed.json) |
| `hy14-7-0-2` | 14 | 9 | 1× | exact | 2 weeks 4-way, 7 weeks 2-way | [hybrid/files/v14_7-0-2_mixed.json](hybrid/files/v14_7-0-2_mixed.json) |
| `hy14-2-3-6-x2` | 14 | 11 | 2× | exact | 3 weeks 3-way, 6 weeks 4-way, 2 weeks 2-way; patterns 5+6 | [hybrid/seasons/v14_11w_2-3-6.json](hybrid/seasons/v14_11w_2-3-6.json) |
| `hy15-0-1-4` | 15 | 5 | 1× | 3 bowler(s) off | 1 week 3-way, 4 weeks 4-way | [hybrid/files/v15_0-1-4_mixed.json](hybrid/files/v15_0-1-4_mixed.json) |
| `hy15-4-5-0` | 15 | 9 | 1× | exact | 5 weeks 3-way, 4 weeks 2-way | [hybrid/files/v15_4-5-0_mixed.json](hybrid/files/v15_4-5-0_mixed.json) |
| `hy15-0-3-12-x3` | 15 | 15 | 3× | exact | 3 weeks 3-way, 12 weeks 4-way; patterns 5+5+5 | [hybrid/seasons/v15_15w_0-3-12.json](hybrid/seasons/v15_15w_0-3-12.json) |
| `hy16-0-3-3` | 16 | 6 | 1× | exact | 3 weeks 3-way, 3 weeks 4-way | [hybrid/files/v16_0-3-3_mixed.json](hybrid/files/v16_0-3-3_mixed.json) |
| `hy16-3-0-4` | 16 | 7 | 1× | 3 bowler(s) off | 4 weeks 4-way, 3 weeks 2-way | [hybrid/files/v16_3-0-4.json](hybrid/files/v16_3-0-4.json) |
| `hy16-3-0-4-mixed` | 16 | 7 | 1× | 2 bowler(s) off | 4 weeks 4-way, 3 weeks 2-way | [hybrid/files/v16_3-0-4_mixed.json](hybrid/files/v16_3-0-4_mixed.json) |
| `hy16-6-0-3` | 16 | 9 | 1× | exact | 3 weeks 4-way, 6 weeks 2-way | [hybrid/files/v16_6-0-3.json](hybrid/files/v16_6-0-3.json) |
| `hy16-9-0-2` | 16 | 11 | 1× | exact | 2 weeks 4-way, 9 weeks 2-way | [hybrid/files/v16_9-0-2.json](hybrid/files/v16_9-0-2.json) |
| `hy16-12-0-1` | 16 | 13 | 1× | exact | 1 week 4-way, 12 weeks 2-way | [hybrid/files/v16_12-0-1.json](hybrid/files/v16_12-0-1.json) |
| `hy16-0-0-15-x3` | 16 | 15 | 3× | exact | 15 weeks 4-way; patterns 5+5+5 | [hybrid/seasons/v16_15w_0-0-15.json](hybrid/seasons/v16_15w_0-0-15.json) |
| `hy17-4-6-0` | 17 | 10 | 1× | exact | 6 weeks 3-way, 4 weeks 2-way | [hybrid/files/v17_4-6-0_mixed.json](hybrid/files/v17_4-6-0_mixed.json) |
| `hy17-8-6-4-x2` | 17 | 18 | 2× | exact | 6 weeks 3-way, 4 weeks 4-way, 8 weeks 2-way; patterns 9+9 | [hybrid/seasons/v17_18w_8-6-4.json](hybrid/seasons/v17_18w_8-6-4.json) |
| `hy18-1-5-2` | 18 | 8 | 1× | exact | 5 weeks 3-way, 2 weeks 4-way, 1 week 2-way | [hybrid/files/v18_1-5-2_mixed.json](hybrid/files/v18_1-5-2_mixed.json) |
| `hy18-3-1-4` | 18 | 8 | 1× | exact | 1 week 3-way, 4 weeks 4-way, 3 weeks 2-way | [hybrid/files/v18_3-1-4_mixed.json](hybrid/files/v18_3-1-4_mixed.json) |
| `hy18-1-8-0` | 18 | 9 | 1× | exact | 8 weeks 3-way, 1 week 2-way | [hybrid/files/v18_1-8-0.json](hybrid/files/v18_1-8-0.json) |
| `hy18-3-7-0` | 18 | 10 | 1× | exact | 7 weeks 3-way, 3 weeks 2-way | [hybrid/files/v18_3-7-0.json](hybrid/files/v18_3-7-0.json) |
| `hy18-5-6-0` | 18 | 11 | 1× | exact | 6 weeks 3-way, 5 weeks 2-way | [hybrid/files/v18_5-6-0.json](hybrid/files/v18_5-6-0.json) |
| `hy18-7-5-0` | 18 | 12 | 1× | 1 bowler(s) off | 5 weeks 3-way, 7 weeks 2-way | [hybrid/files/v18_7-5-0.json](hybrid/files/v18_7-5-0.json) |
| `hy18-7-5-0-mixed` | 18 | 12 | 1× | exact | 5 weeks 3-way, 7 weeks 2-way | [hybrid/files/v18_7-5-0_mixed.json](hybrid/files/v18_7-5-0_mixed.json) |
| `hy18-9-4-0` | 18 | 13 | 1× | exact | 4 weeks 3-way, 9 weeks 2-way | [hybrid/files/v18_9-4-0.json](hybrid/files/v18_9-4-0.json) |
| `hy18-11-3-0` | 18 | 14 | 1× | exact | 3 weeks 3-way, 11 weeks 2-way | [hybrid/files/v18_11-3-0.json](hybrid/files/v18_11-3-0.json) |
| `hy18-2-10-4-x2` | 18 | 16 | 2× | exact | 10 weeks 3-way, 4 weeks 4-way, 2 weeks 2-way; patterns 8+8 | [hybrid/seasons/v18_16w_2-10-4.json](hybrid/seasons/v18_16w_2-10-4.json) |
| `hy18-6-2-8-x2` | 18 | 16 | 2× | exact | 2 weeks 3-way, 8 weeks 4-way, 6 weeks 2-way; patterns 8+8 | [hybrid/seasons/v18_16w_6-2-8.json](hybrid/seasons/v18_16w_6-2-8.json) |
| `hy18-2-16-0-x2` | 18 | 18 | 2× | exact | 16 weeks 3-way, 2 weeks 2-way; patterns 9+9 | [hybrid/seasons/v18_18w_2-16-0.json](hybrid/seasons/v18_18w_2-16-0.json) |
| `hy18-3-15-6-x3` | 18 | 24 | 3× | exact | 15 weeks 3-way, 6 weeks 4-way, 3 weeks 2-way; patterns 8+8+8 | [hybrid/seasons/v18_24w_3-15-6.json](hybrid/seasons/v18_24w_3-15-6.json) |
| `hy18-9-3-12-x3` | 18 | 24 | 3× | exact | 3 weeks 3-way, 12 weeks 4-way, 9 weeks 2-way; patterns 8+8+8 | [hybrid/seasons/v18_24w_9-3-12.json](hybrid/seasons/v18_24w_9-3-12.json) |
| `hy18-3-24-0-x3` | 18 | 27 | 3× | exact | 24 weeks 3-way, 3 weeks 2-way; patterns 9+9+9 | [hybrid/seasons/v18_27w_3-24-0.json](hybrid/seasons/v18_27w_3-24-0.json) |
| `hy19-6-6-0` | 19 | 12 | 1× | exact | 6 weeks 3-way, 6 weeks 2-way | [hybrid/files/v19_6-6-0_mixed.json](hybrid/files/v19_6-6-0_mixed.json) |
| `hy20-1-3-4` | 20 | 8 | 1× | exact | 3 weeks 3-way, 4 weeks 4-way, 1 week 2-way | [hybrid/files/v20_1-3-4_mixed.json](hybrid/files/v20_1-3-4_mixed.json) |
| `hy20-1-3-4-7lanes` | 20 | 8 | 1× | exact | 3 weeks 3-way, 4 weeks 4-way, 1 week 2-way | [hybrid/files/v20_1-3-4_mixed_7lanes.json](hybrid/files/v20_1-3-4_mixed_7lanes.json) |
| `hy20-4-0-5` | 20 | 9 | 1× | exact | 5 weeks 4-way, 4 weeks 2-way | [hybrid/files/v20_4-0-5.json](hybrid/files/v20_4-0-5.json) |
| `hy20-7-0-4` | 20 | 11 | 1× | exact | 4 weeks 4-way, 7 weeks 2-way | [hybrid/files/v20_7-0-4.json](hybrid/files/v20_7-0-4.json) |
| `hy20-10-0-3` | 20 | 13 | 1× | exact | 3 weeks 4-way, 10 weeks 2-way | [hybrid/files/v20_10-0-3.json](hybrid/files/v20_10-0-3.json) |
| `hy20-2-6-8-x2` | 20 | 16 | 2× | exact | 6 weeks 3-way, 8 weeks 4-way, 2 weeks 2-way; patterns 8+8 | [hybrid/seasons/v20_16w_2-6-8.json](hybrid/seasons/v20_16w_2-6-8.json) |
| `hy20-2-6-8-x2-7lanes` | 20 | 16 | 2× | exact | 6 weeks 3-way, 8 weeks 4-way, 2 weeks 2-way; patterns 8+8 | [hybrid/seasons/v20_16w_2-6-8_7lanes.json](hybrid/seasons/v20_16w_2-6-8_7lanes.json) |
| `hy20-8-0-10-x2` | 20 | 18 | 2× | exact | 10 weeks 4-way, 8 weeks 2-way; patterns 9+9 | [hybrid/seasons/v20_18w_8-0-10.json](hybrid/seasons/v20_18w_8-0-10.json) |
| `hy20-3-9-12-x3` | 20 | 24 | 3× | exact | 9 weeks 3-way, 12 weeks 4-way, 3 weeks 2-way; patterns 8+8+8 | [hybrid/seasons/v20_24w_3-9-12.json](hybrid/seasons/v20_24w_3-9-12.json) |
| `hy20-12-0-15-x3` | 20 | 27 | 3× | exact | 15 weeks 4-way, 12 weeks 2-way; patterns 9+9+9 | [hybrid/seasons/v20_27w_12-0-15.json](hybrid/seasons/v20_27w_12-0-15.json) |
| `hy21-0-4-4` | 21 | 8 | 1× | exact | 4 weeks 3-way, 4 weeks 4-way | [hybrid/files/v21_0-4-4_mixed.json](hybrid/files/v21_0-4-4_mixed.json) |
| `hy21-2-3-4` | 21 | 9 | 1× | exact | 3 weeks 3-way, 4 weeks 4-way, 2 weeks 2-way | [hybrid/files/v21_2-3-4_mixed.json](hybrid/files/v21_2-3-4_mixed.json) |
| `hy21-6-7-0` | 21 | 13 | 1× | exact | 7 weeks 3-way, 6 weeks 2-way | [hybrid/files/v21_6-7-0_mixed.json](hybrid/files/v21_6-7-0_mixed.json) |
| `hy21-0-8-8-x2` | 21 | 16 | 2× | exact | 8 weeks 3-way, 8 weeks 4-way; patterns 8+8 | [hybrid/seasons/v21_16w_0-8-8.json](hybrid/seasons/v21_16w_0-8-8.json) |
| `hy21-0-12-12-x3` | 21 | 24 | 3× | exact | 12 weeks 3-way, 12 weeks 4-way; patterns 8+8+8 | [hybrid/seasons/v21_24w_0-12-12.json](hybrid/seasons/v21_24w_0-12-12.json) |
| `hy22-3-0-6` | 22 | 9 | 1× | exact | 6 weeks 4-way, 3 weeks 2-way | [hybrid/files/v22_3-0-6_mixed.json](hybrid/files/v22_3-0-6_mixed.json) |
| `hy22-9-3-2` | 22 | 14 | 1× | exact | 3 weeks 3-way, 2 weeks 4-way, 9 weeks 2-way | [hybrid/files/v22_9-3-2_mixed.json](hybrid/files/v22_9-3-2_mixed.json) |
| `hy22-6-0-12-x2` | 22 | 18 | 2× | exact | 12 weeks 4-way, 6 weeks 2-way; patterns 9+9 | [hybrid/seasons/v22_18w_6-0-12.json](hybrid/seasons/v22_18w_6-0-12.json) |
| `hy22-9-0-18-x3` | 22 | 27 | 3× | exact | 18 weeks 4-way, 9 weeks 2-way; patterns 9+9+9 | [hybrid/seasons/v22_27w_9-0-18.json](hybrid/seasons/v22_27w_9-0-18.json) |
| `hy23-4-3-4` | 23 | 11 | 1× | exact | 3 weeks 3-way, 4 weeks 4-way, 4 weeks 2-way | [hybrid/files/v23_4-3-4_mixed.json](hybrid/files/v23_4-3-4_mixed.json) |
| `hy23-4-9-0` | 23 | 13 | 1× | exact | 9 weeks 3-way, 4 weeks 2-way | [hybrid/files/v23_4-9-0_mixed.json](hybrid/files/v23_4-9-0_mixed.json) |
| `hy23-2-9-8-x2` | 23 | 19 | 2× | exact | 9 weeks 3-way, 8 weeks 4-way, 2 weeks 2-way; patterns 8+11 | [hybrid/seasons/v23_19w_2-9-8.json](hybrid/seasons/v23_19w_2-9-8.json) |
| `hy23-8-6-8-x2` | 23 | 22 | 2× | exact | 6 weeks 3-way, 8 weeks 4-way, 8 weeks 2-way; patterns 11+11 | [hybrid/seasons/v23_22w_8-6-8.json](hybrid/seasons/v23_22w_8-6-8.json) |
| `hy23-12-9-12-x3` | 23 | 33 | 3× | exact | 9 weeks 3-way, 12 weeks 4-way, 12 weeks 2-way; patterns 11+11+11 | [hybrid/seasons/v23_33w_12-9-12.json](hybrid/seasons/v23_33w_12-9-12.json) |
| `hy24-0-1-7` | 24 | 8 | 1× | 12 bowler(s) off | 1 week 3-way, 7 weeks 4-way | [hybrid/files/v24_0-1-7.json](hybrid/files/v24_0-1-7.json) |
| `hy24-0-1-7-mixed` | 24 | 8 | 1× | 6 bowler(s) off | 1 week 3-way, 7 weeks 4-way | [hybrid/files/v24_0-1-7_mixed.json](hybrid/files/v24_0-1-7_mixed.json) |
| `hy24-0-1-7-mixed-even` | 24 | 8 | 1× | 8 bowler(s) off | 1 week 3-way, 7 weeks 4-way | [hybrid/files/v24_0-1-7_mixed_even.json](hybrid/files/v24_0-1-7_mixed_even.json) |
| `hy24-0-4-5` | 24 | 9 | 1× | exact | 4 weeks 3-way, 5 weeks 4-way | [hybrid/files/v24_0-4-5.json](hybrid/files/v24_0-4-5.json) |
| `hy24-1-2-6` | 24 | 9 | 1× | 1 bowler(s) off | 2 weeks 3-way, 6 weeks 4-way, 1 week 2-way | [hybrid/files/v24_1-2-6_mixed.json](hybrid/files/v24_1-2-6_mixed.json) |
| `hy24-2-0-7` | 24 | 9 | 1× | exact | 7 weeks 4-way, 2 weeks 2-way | [hybrid/files/v24_2-0-7_mixed.json](hybrid/files/v24_2-0-7_mixed.json) |
| `hy24-2-0-7-6lanes` | 24 | 9 | 1× | exact | 7 weeks 4-way, 2 weeks 2-way | [hybrid/files/v24_2-0-7_mixed_6lanes.json](hybrid/files/v24_2-0-7_mixed_6lanes.json) |
| `hy24-0-7-3` | 24 | 10 | 1× | exact | 7 weeks 3-way, 3 weeks 4-way | [hybrid/files/v24_0-7-3.json](hybrid/files/v24_0-7-3.json) |
| `hy24-1-5-4` | 24 | 10 | 1× | exact | 5 weeks 3-way, 4 weeks 4-way, 1 week 2-way | [hybrid/files/v24_1-5-4.json](hybrid/files/v24_1-5-4.json) |
| `hy24-2-3-5` | 24 | 10 | 1× | exact | 3 weeks 3-way, 5 weeks 4-way, 2 weeks 2-way | [hybrid/files/v24_2-3-5.json](hybrid/files/v24_2-3-5.json) |
| `hy24-3-1-6` | 24 | 10 | 1× | exact | 1 week 3-way, 6 weeks 4-way, 3 weeks 2-way | [hybrid/files/v24_3-1-6.json](hybrid/files/v24_3-1-6.json) |
| `hy24-0-10-1` | 24 | 11 | 1× | exact | 10 weeks 3-way, 1 week 4-way | [hybrid/files/v24_0-10-1.json](hybrid/files/v24_0-10-1.json) |
| `hy24-1-8-2` | 24 | 11 | 1× | exact | 8 weeks 3-way, 2 weeks 4-way, 1 week 2-way | [hybrid/files/v24_1-8-2.json](hybrid/files/v24_1-8-2.json) |
| `hy24-2-6-3` | 24 | 11 | 1× | exact | 6 weeks 3-way, 3 weeks 4-way, 2 weeks 2-way | [hybrid/files/v24_2-6-3.json](hybrid/files/v24_2-6-3.json) |
| `hy24-3-4-4` | 24 | 11 | 1× | exact | 4 weeks 3-way, 4 weeks 4-way, 3 weeks 2-way | [hybrid/files/v24_3-4-4.json](hybrid/files/v24_3-4-4.json) |
| `hy24-4-2-5` | 24 | 11 | 1× | exact | 2 weeks 3-way, 5 weeks 4-way, 4 weeks 2-way | [hybrid/files/v24_4-2-5.json](hybrid/files/v24_4-2-5.json) |
| `hy24-5-0-6` | 24 | 11 | 1× | exact | 6 weeks 4-way, 5 weeks 2-way | [hybrid/files/v24_5-0-6.json](hybrid/files/v24_5-0-6.json) |
| `hy24-1-11-0` | 24 | 12 | 1× | exact | 11 weeks 3-way, 1 week 2-way | [hybrid/files/v24_1-11-0.json](hybrid/files/v24_1-11-0.json) |
| `hy24-2-9-1` | 24 | 12 | 1× | exact | 9 weeks 3-way, 1 week 4-way, 2 weeks 2-way | [hybrid/files/v24_2-9-1.json](hybrid/files/v24_2-9-1.json) |
| `hy24-3-7-2` | 24 | 12 | 1× | exact | 7 weeks 3-way, 2 weeks 4-way, 3 weeks 2-way | [hybrid/files/v24_3-7-2.json](hybrid/files/v24_3-7-2.json) |
| `hy24-4-5-3` | 24 | 12 | 1× | exact | 5 weeks 3-way, 3 weeks 4-way, 4 weeks 2-way | [hybrid/files/v24_4-5-3.json](hybrid/files/v24_4-5-3.json) |
| `hy24-5-3-4` | 24 | 12 | 1× | exact | 3 weeks 3-way, 4 weeks 4-way, 5 weeks 2-way | [hybrid/files/v24_5-3-4.json](hybrid/files/v24_5-3-4.json) |
| `hy24-6-1-5` | 24 | 12 | 1× | exact | 1 week 3-way, 5 weeks 4-way, 6 weeks 2-way | [hybrid/files/v24_6-1-5.json](hybrid/files/v24_6-1-5.json) |
| `hy24-3-10-0` | 24 | 13 | 1× | exact | 10 weeks 3-way, 3 weeks 2-way | [hybrid/files/v24_3-10-0.json](hybrid/files/v24_3-10-0.json) |
| `hy24-4-8-1` | 24 | 13 | 1× | exact | 8 weeks 3-way, 1 week 4-way, 4 weeks 2-way | [hybrid/files/v24_4-8-1.json](hybrid/files/v24_4-8-1.json) |
| `hy24-5-6-2` | 24 | 13 | 1× | exact | 6 weeks 3-way, 2 weeks 4-way, 5 weeks 2-way | [hybrid/files/v24_5-6-2.json](hybrid/files/v24_5-6-2.json) |
| `hy24-6-4-3` | 24 | 13 | 1× | exact | 4 weeks 3-way, 3 weeks 4-way, 6 weeks 2-way | [hybrid/files/v24_6-4-3.json](hybrid/files/v24_6-4-3.json) |
| `hy24-7-2-4` | 24 | 13 | 1× | exact | 2 weeks 3-way, 4 weeks 4-way, 7 weeks 2-way | [hybrid/files/v24_7-2-4.json](hybrid/files/v24_7-2-4.json) |
| `hy24-8-0-5` | 24 | 13 | 1× | exact | 5 weeks 4-way, 8 weeks 2-way | [hybrid/files/v24_8-0-5.json](hybrid/files/v24_8-0-5.json) |
| `hy24-5-9-0` | 24 | 14 | 1× | exact | 9 weeks 3-way, 5 weeks 2-way | [hybrid/files/v24_5-9-0.json](hybrid/files/v24_5-9-0.json) |
| `hy24-6-7-1` | 24 | 14 | 1× | exact | 7 weeks 3-way, 1 week 4-way, 6 weeks 2-way | [hybrid/files/v24_6-7-1.json](hybrid/files/v24_6-7-1.json) |
| `hy24-7-5-2` | 24 | 14 | 1× | exact | 5 weeks 3-way, 2 weeks 4-way, 7 weeks 2-way | [hybrid/files/v24_7-5-2.json](hybrid/files/v24_7-5-2.json) |
| `hy24-8-3-3` | 24 | 14 | 1× | exact | 3 weeks 3-way, 3 weeks 4-way, 8 weeks 2-way | [hybrid/files/v24_8-3-3.json](hybrid/files/v24_8-3-3.json) |
| `hy24-9-1-4` | 24 | 14 | 1× | exact | 1 week 3-way, 4 weeks 4-way, 9 weeks 2-way | [hybrid/files/v24_9-1-4.json](hybrid/files/v24_9-1-4.json) |
| `hy24-0-2-14-x2` | 24 | 16 | 2× | 7 bowler(s) off | 2 weeks 3-way, 14 weeks 4-way; patterns 8+8 | [hybrid/seasons/v24_16w_0-2-14.json](hybrid/seasons/v24_16w_0-2-14.json) |
| `hy24-0-2-14-x2-7lanes` | 24 | 16 | 2× | exact | 2 weeks 3-way, 14 weeks 4-way; patterns 8+8 | [hybrid/seasons/v24_16w_0-2-14_7lanes.json](hybrid/seasons/v24_16w_0-2-14_7lanes.json) |
| `hy24-0-5-12-x2` | 24 | 17 | 2× | exact | 5 weeks 3-way, 12 weeks 4-way; patterns 8+9 | [hybrid/seasons/v24_17w_0-5-12.json](hybrid/seasons/v24_17w_0-5-12.json) |
| `hy24-0-8-10-x2` | 24 | 18 | 2× | exact | 8 weeks 3-way, 10 weeks 4-way; patterns 9+9 | [hybrid/seasons/v24_18w_0-8-10.json](hybrid/seasons/v24_18w_0-8-10.json) |
| `hy24-4-0-14-x2` | 24 | 18 | 2× | exact | 14 weeks 4-way, 4 weeks 2-way; patterns 9+9 | [hybrid/seasons/v24_18w_4-0-14.json](hybrid/seasons/v24_18w_4-0-14.json) |
| `hy24-0-14-6-x2` | 24 | 20 | 2× | exact | 14 weeks 3-way, 6 weeks 4-way; patterns 11+9 | [hybrid/seasons/v24_20w_0-14-6.json](hybrid/seasons/v24_20w_0-14-6.json) |
| `hy24-0-20-2-x2` | 24 | 22 | 2× | exact | 20 weeks 3-way, 2 weeks 4-way; patterns 11+11 | [hybrid/seasons/v24_22w_0-20-2.json](hybrid/seasons/v24_22w_0-20-2.json) |
| `hy24-0-3-21-x3` | 24 | 24 | 3× | 6 bowler(s) off | 3 weeks 3-way, 21 weeks 4-way; patterns 8+8+8 | [hybrid/seasons/v24_24w_0-3-21.json](hybrid/seasons/v24_24w_0-3-21.json) |
| `hy24-0-3-21-x3-7lanes` | 24 | 24 | 3× | exact | 3 weeks 3-way, 21 weeks 4-way; patterns 8+8+8 | [hybrid/seasons/v24_24w_0-3-21_7lanes.json](hybrid/seasons/v24_24w_0-3-21_7lanes.json) |
| `hy24-6-0-21-x3` | 24 | 27 | 3× | exact | 21 weeks 4-way, 6 weeks 2-way; patterns 9+9+9 | [hybrid/seasons/v24_27w_6-0-21.json](hybrid/seasons/v24_27w_6-0-21.json) |
| `hy25-0-6-4` | 25 | 10 | 1× | exact | 6 weeks 3-way, 4 weeks 4-way | [hybrid/files/v25_0-6-4_mixed.json](hybrid/files/v25_0-6-4_mixed.json) |
| `hy26-1-3-6` | 26 | 10 | 1× | exact | 3 weeks 3-way, 6 weeks 4-way, 1 week 2-way | [hybrid/files/v26_1-3-6_mixed.json](hybrid/files/v26_1-3-6_mixed.json) |
| `hy26-1-3-6-8lanes` | 26 | 10 | 1× | exact | 3 weeks 3-way, 6 weeks 4-way, 1 week 2-way | [hybrid/files/v26_1-3-6_mixed_8lanes.json](hybrid/files/v26_1-3-6_mixed_8lanes.json) |
| `hy26-1-6-4` | 26 | 11 | 1× | exact | 6 weeks 3-way, 4 weeks 4-way, 1 week 2-way | [hybrid/files/v26_1-6-4_mixed.json](hybrid/files/v26_1-6-4_mixed.json) |
| `hy26-1-6-4-8lanes` | 26 | 11 | 1× | exact | 6 weeks 3-way, 4 weeks 4-way, 1 week 2-way | [hybrid/files/v26_1-6-4_mixed_8lanes.json](hybrid/files/v26_1-6-4_mixed_8lanes.json) |
| `hy26-1-9-2` | 26 | 12 | 1× | exact | 9 weeks 3-way, 2 weeks 4-way, 1 week 2-way | [hybrid/files/v26_1-9-2_mixed.json](hybrid/files/v26_1-9-2_mixed.json) |
| `hy26-1-12-0` | 26 | 13 | 1× | exact | 12 weeks 3-way, 1 week 2-way | [hybrid/files/v26_1-12-0_mixed.json](hybrid/files/v26_1-12-0_mixed.json) |
| `hy26-7-0-6` | 26 | 13 | 1× | exact | 6 weeks 4-way, 7 weeks 2-way | [hybrid/files/v26_7-0-6_mixed.json](hybrid/files/v26_7-0-6_mixed.json) |
| `hy26-7-0-6-7lanes` | 26 | 13 | 1× | exact | 6 weeks 4-way, 7 weeks 2-way | [hybrid/files/v26_7-0-6_mixed_7lanes.json](hybrid/files/v26_7-0-6_mixed_7lanes.json) |
| `hy26-7-3-4` | 26 | 14 | 1× | exact | 3 weeks 3-way, 4 weeks 4-way, 7 weeks 2-way | [hybrid/files/v26_7-3-4_mixed.json](hybrid/files/v26_7-3-4_mixed.json) |
| `hy26-2-6-12-x2` | 26 | 20 | 2× | exact | 6 weeks 3-way, 12 weeks 4-way, 2 weeks 2-way; patterns 10+10 | [hybrid/seasons/v26_20w_2-6-12.json](hybrid/seasons/v26_20w_2-6-12.json) |
| `hy26-3-9-18-x3` | 26 | 30 | 3× | exact | 9 weeks 3-way, 18 weeks 4-way, 3 weeks 2-way; patterns 10+10+10 | [hybrid/seasons/v26_30w_3-9-18.json](hybrid/seasons/v26_30w_3-9-18.json) |
| `hy27-0-1-8` | 27 | 9 | 1× | exact | 1 week 3-way, 8 weeks 4-way | [hybrid/files/v27_0-1-8_mixed.json](hybrid/files/v27_0-1-8_mixed.json) |
| `hy27-6-4-4` | 27 | 14 | 1× | exact | 4 weeks 3-way, 4 weeks 4-way, 6 weeks 2-way | [hybrid/files/v27_6-4-4_mixed.json](hybrid/files/v27_6-4-4_mixed.json) |
| `hy27-0-3-24-x3` | 27 | 27 | 3× | exact | 3 weeks 3-way, 24 weeks 4-way; patterns 9+9+9 | [hybrid/seasons/v27_27w_0-3-24.json](hybrid/seasons/v27_27w_0-3-24.json) |
| `hy28-3-0-8` | 28 | 11 | 1× | exact | 8 weeks 4-way, 3 weeks 2-way | [hybrid/files/v28_3-0-8.json](hybrid/files/v28_3-0-8.json) |
| `hy28-6-0-7` | 28 | 13 | 1× | exact | 7 weeks 4-way, 6 weeks 2-way | [hybrid/files/v28_6-0-7.json](hybrid/files/v28_6-0-7.json) |
| `hy28-0-0-27-x3` | 28 | 27 | 3× | exact | 27 weeks 4-way; patterns 9+9+9 | [hybrid/seasons/v28_27w_0-0-27.json](hybrid/seasons/v28_27w_0-0-27.json) |
| `hy29-4-6-4` | 29 | 14 | 1× | exact | 6 weeks 3-way, 4 weeks 4-way, 4 weeks 2-way | [hybrid/files/v29_4-6-4_mixed.json](hybrid/files/v29_4-6-4_mixed.json) |
| `hy29-8-12-8-x2` | 29 | 28 | 2× | exact | 12 weeks 3-way, 8 weeks 4-way, 8 weeks 2-way; patterns 14+14 | [hybrid/seasons/v29_28w_8-12-8.json](hybrid/seasons/v29_28w_8-12-8.json) |
| `hy30-1-2-8` | 30 | 11 | 1× | exact | 2 weeks 3-way, 8 weeks 4-way, 1 week 2-way | [hybrid/files/v30_1-2-8_mixed.json](hybrid/files/v30_1-2-8_mixed.json) |
| `hy30-1-2-8-9lanes` | 30 | 11 | 1× | exact | 2 weeks 3-way, 8 weeks 4-way, 1 week 2-way | [hybrid/files/v30_1-2-8_mixed_9lanes.json](hybrid/files/v30_1-2-8_mixed_9lanes.json) |
| `hy30-1-14-0` | 30 | 15 | 1× | exact | 14 weeks 3-way, 1 week 2-way | [hybrid/files/v30_1-14-0.json](hybrid/files/v30_1-14-0.json) |
| `hy30-2-4-16-x2` | 30 | 22 | 2× | exact | 4 weeks 3-way, 16 weeks 4-way, 2 weeks 2-way; patterns 11+11 | [hybrid/seasons/v30_22w_2-4-16.json](hybrid/seasons/v30_22w_2-4-16.json) |
| `hy30-3-6-24-x3` | 30 | 33 | 3× | exact | 6 weeks 3-way, 24 weeks 4-way, 3 weeks 2-way; patterns 11+11+11 | [hybrid/seasons/v30_33w_3-6-24.json](hybrid/seasons/v30_33w_3-6-24.json) |
| `hy31-0-9-4` | 31 | 13 | 1× | exact | 9 weeks 3-way, 4 weeks 4-way | [hybrid/files/v31_0-9-4_mixed.json](hybrid/files/v31_0-9-4_mixed.json) |
| `hy32-1-0-10` | 32 | 11 | 1× | exact | 10 weeks 4-way, 1 week 2-way | [hybrid/files/v32_1-0-10.json](hybrid/files/v32_1-0-10.json) |
| `hy32-4-0-9` | 32 | 13 | 1× | exact | 9 weeks 4-way, 4 weeks 2-way | [hybrid/files/v32_4-0-9.json](hybrid/files/v32_4-0-9.json) |
| `hy32-2-0-20-x2` | 32 | 22 | 2× | exact | 20 weeks 4-way, 2 weeks 2-way; patterns 11+11 | [hybrid/seasons/v32_22w_2-0-20.json](hybrid/seasons/v32_22w_2-0-20.json) |
| `hy32-3-0-30-x3` | 32 | 33 | 3× | exact | 30 weeks 4-way, 3 weeks 2-way; patterns 11+11+11 | [hybrid/seasons/v32_33w_3-0-30.json](hybrid/seasons/v32_33w_3-0-30.json) |
| `hy33-0-4-8` | 33 | 12 | 1× | 5 bowler(s) off | 4 weeks 3-way, 8 weeks 4-way | [hybrid/files/v33_0-4-8_mixed.json](hybrid/files/v33_0-4-8_mixed.json) |
| `hy33-4-2-8` | 33 | 14 | 1× | exact | 2 weeks 3-way, 8 weeks 4-way, 4 weeks 2-way | [hybrid/files/v33_4-2-8_mixed.json](hybrid/files/v33_4-2-8_mixed.json) |
| `hy33-0-8-16-x2` | 33 | 24 | 2× | exact | 8 weeks 3-way, 16 weeks 4-way; patterns 12+12 | [hybrid/seasons/v33_24w_0-8-16.json](hybrid/seasons/v33_24w_0-8-16.json) |
| `hy33-0-12-24-x3` | 33 | 36 | 3× | exact | 12 weeks 3-way, 24 weeks 4-way; patterns 12+12+12 | [hybrid/seasons/v33_36w_0-12-24.json](hybrid/seasons/v33_36w_0-12-24.json) |
| `hy34-3-0-10` | 34 | 13 | 1× | exact | 10 weeks 4-way, 3 weeks 2-way | [hybrid/files/v34_3-0-10_mixed.json](hybrid/files/v34_3-0-10_mixed.json) |
| `hy34-3-0-10-9lanes` | 34 | 13 | 1× | exact | 10 weeks 4-way, 3 weeks 2-way | [hybrid/files/v34_3-0-10_mixed_9lanes.json](hybrid/files/v34_3-0-10_mixed_9lanes.json) |
| `hy34-3-12-2` | 34 | 17 | 1× | exact | 12 weeks 3-way, 2 weeks 4-way, 3 weeks 2-way | [hybrid/files/v34_3-12-2_mixed.json](hybrid/files/v34_3-12-2_mixed.json) |
| `hy34-9-0-8` | 34 | 17 | 1× | exact | 8 weeks 4-way, 9 weeks 2-way | [hybrid/files/v34_9-0-8_mixed.json](hybrid/files/v34_9-0-8_mixed.json) |
| `hy34-6-0-20-x2` | 34 | 26 | 2× | exact | 20 weeks 4-way, 6 weeks 2-way; patterns 13+13 | [hybrid/seasons/v34_26w_6-0-20.json](hybrid/seasons/v34_26w_6-0-20.json) |
| `hy34-9-0-30-x3` | 34 | 39 | 3× | exact | 30 weeks 4-way, 9 weeks 2-way; patterns 13+13+13 | [hybrid/seasons/v34_39w_9-0-30.json](hybrid/seasons/v34_39w_9-0-30.json) |
| `hy35-4-3-8` | 35 | 15 | 1× | exact | 3 weeks 3-way, 8 weeks 4-way, 4 weeks 2-way | [hybrid/files/v35_4-3-8_mixed.json](hybrid/files/v35_4-3-8_mixed.json) |
| `hy35-8-6-16-x2` | 35 | 30 | 2× | exact | 6 weeks 3-way, 16 weeks 4-way, 8 weeks 2-way; patterns 15+15 | [hybrid/seasons/v35_30w_8-6-16.json](hybrid/seasons/v35_30w_8-6-16.json) |
| `hy36-0-1-11` | 36 | 12 | 1× | 18 bowler(s) off | 1 week 3-way, 11 weeks 4-way | [hybrid/files/v36_0-1-11.json](hybrid/files/v36_0-1-11.json) |
| `hy36-0-1-11-fewoff` | 36 | 12 | 1× | 15 bowler(s) off | 1 week 3-way, 11 weeks 4-way | [hybrid/files/v36_0-1-11_fewoff.json](hybrid/files/v36_0-1-11_fewoff.json) |
| `hy36-0-1-11-mixed` | 36 | 12 | 1× | 5 bowler(s) off | 1 week 3-way, 11 weeks 4-way | [hybrid/files/v36_0-1-11_mixed.json](hybrid/files/v36_0-1-11_mixed.json) |
| `hy36-0-1-11-mixed-fewoff` | 36 | 12 | 1× | 3 bowler(s) off | 1 week 3-way, 11 weeks 4-way | [hybrid/files/v36_0-1-11_mixed_fewoff.json](hybrid/files/v36_0-1-11_mixed_fewoff.json) |
| `hy36-0-4-9` | 36 | 13 | 1× | exact | 4 weeks 3-way, 9 weeks 4-way | [hybrid/files/v36_0-4-9.json](hybrid/files/v36_0-4-9.json) |
| `hy36-1-2-10` | 36 | 13 | 1× | 11 bowler(s) off | 2 weeks 3-way, 10 weeks 4-way, 1 week 2-way | [hybrid/files/v36_1-2-10.json](hybrid/files/v36_1-2-10.json) |
| `hy36-2-0-11` | 36 | 13 | 1× | exact | 11 weeks 4-way, 2 weeks 2-way | [hybrid/files/v36_2-0-11.json](hybrid/files/v36_2-0-11.json) |
| `hy36-1-2-10-10lanes` | 36 | 13 | 1× | exact | 2 weeks 3-way, 10 weeks 4-way, 1 week 2-way | [hybrid/files/v36_1-2-10_mixed_10lanes.json](hybrid/files/v36_1-2-10_mixed_10lanes.json) |
| `hy36-1-2-10-mixed` | 36 | 13 | 1× | exact | 2 weeks 3-way, 10 weeks 4-way, 1 week 2-way | [hybrid/files/v36_1-2-10_mixed.json](hybrid/files/v36_1-2-10_mixed.json) |
| `hy36-0-7-7` | 36 | 14 | 1× | 6 bowler(s) off | 7 weeks 3-way, 7 weeks 4-way | [hybrid/files/v36_0-7-7.json](hybrid/files/v36_0-7-7.json) |
| `hy36-1-5-8` | 36 | 14 | 1× | 4 bowler(s) off | 5 weeks 3-way, 8 weeks 4-way, 1 week 2-way | [hybrid/files/v36_1-5-8.json](hybrid/files/v36_1-5-8.json) |
| `hy36-2-3-9` | 36 | 14 | 1× | 3 bowler(s) off | 3 weeks 3-way, 9 weeks 4-way, 2 weeks 2-way | [hybrid/files/v36_2-3-9.json](hybrid/files/v36_2-3-9.json) |
| `hy36-3-1-10` | 36 | 14 | 1× | exact | 1 week 3-way, 10 weeks 4-way, 3 weeks 2-way | [hybrid/files/v36_3-1-10.json](hybrid/files/v36_3-1-10.json) |
| `hy36-0-7-7-mixed` | 36 | 14 | 1× | exact | 7 weeks 3-way, 7 weeks 4-way | [hybrid/files/v36_0-7-7_mixed.json](hybrid/files/v36_0-7-7_mixed.json) |
| `hy36-1-5-8-mixed` | 36 | 14 | 1× | exact | 5 weeks 3-way, 8 weeks 4-way, 1 week 2-way | [hybrid/files/v36_1-5-8_mixed.json](hybrid/files/v36_1-5-8_mixed.json) |
| `hy36-2-3-9-mixed` | 36 | 14 | 1× | exact | 3 weeks 3-way, 9 weeks 4-way, 2 weeks 2-way | [hybrid/files/v36_2-3-9_mixed.json](hybrid/files/v36_2-3-9_mixed.json) |
| `hy36-1-17-0` | 36 | 18 | 1× | exact | 17 weeks 3-way, 1 week 2-way | [hybrid/files/v36_1-17-0.json](hybrid/files/v36_1-17-0.json) |
| `hy36-0-2-22-x2` | 36 | 24 | 2× | 17 bowler(s) off | 2 weeks 3-way, 22 weeks 4-way; patterns 12+12 | [hybrid/seasons/v36_24w_0-2-22.json](hybrid/seasons/v36_24w_0-2-22.json) |
| `hy36-0-2-22-x2-10lanes` | 36 | 24 | 2× | exact | 2 weeks 3-way, 22 weeks 4-way; patterns 12+12 | [hybrid/seasons/v36_24w_0-2-22_10lanes.json](hybrid/seasons/v36_24w_0-2-22_10lanes.json) |
| `hy36-0-8-18-x2` | 36 | 26 | 2× | exact | 8 weeks 3-way, 18 weeks 4-way; patterns 13+13 | [hybrid/seasons/v36_26w_0-8-18.json](hybrid/seasons/v36_26w_0-8-18.json) |
| `hy36-4-0-22-x2` | 36 | 26 | 2× | exact | 22 weeks 4-way, 4 weeks 2-way; patterns 13+13 | [hybrid/seasons/v36_26w_4-0-22.json](hybrid/seasons/v36_26w_4-0-22.json) |
| `hy37-0-6-8` | 37 | 14 | 1× | exact | 6 weeks 3-way, 8 weeks 4-way | [hybrid/files/v37_0-6-8_mixed.json](hybrid/files/v37_0-6-8_mixed.json) |
| `hy37-6-3-8` | 37 | 17 | 1× | exact | 3 weeks 3-way, 8 weeks 4-way, 6 weeks 2-way | [hybrid/files/v37_6-3-8_mixed.json](hybrid/files/v37_6-3-8_mixed.json) |
| `hy37-0-12-16-x2` | 37 | 28 | 2× | exact | 12 weeks 3-way, 16 weeks 4-way; patterns 14+14 | [hybrid/seasons/v37_28w_0-12-16.json](hybrid/seasons/v37_28w_0-12-16.json) |
| `hy38-1-0-12` | 38 | 13 | 1× | exact | 12 weeks 4-way, 1 week 2-way | [hybrid/files/v38_1-0-12_mixed.json](hybrid/files/v38_1-0-12_mixed.json) |
| `hy38-1-6-8` | 38 | 15 | 1× | exact | 6 weeks 3-way, 8 weeks 4-way, 1 week 2-way | [hybrid/files/v38_1-6-8_mixed.json](hybrid/files/v38_1-6-8_mixed.json) |
| `hy38-1-9-6` | 38 | 16 | 1× | exact | 9 weeks 3-way, 6 weeks 4-way, 1 week 2-way | [hybrid/files/v38_1-9-6_mixed.json](hybrid/files/v38_1-9-6_mixed.json) |
| `hy38-7-0-10-10lanes` | 38 | 17 | 1× | exact | 10 weeks 4-way, 7 weeks 2-way | [hybrid/files/v38_7-0-10_mixed_10lanes.json](hybrid/files/v38_7-0-10_mixed_10lanes.json) |
| `hy38-2-0-24-x2` | 38 | 26 | 2× | exact | 24 weeks 4-way, 2 weeks 2-way; patterns 13+13 | [hybrid/seasons/v38_26w_2-0-24.json](hybrid/seasons/v38_26w_2-0-24.json) |
| `hy38-2-0-24-x2-11lanes` | 38 | 26 | 2× | exact | 24 weeks 4-way, 2 weeks 2-way; patterns 13+13 | [hybrid/seasons/v38_26w_2-0-24_11lanes.json](hybrid/seasons/v38_26w_2-0-24_11lanes.json) |
| `hy38-2-12-16-x2` | 38 | 30 | 2× | exact | 12 weeks 3-way, 16 weeks 4-way, 2 weeks 2-way; patterns 15+15 | [hybrid/seasons/v38_30w_2-12-16.json](hybrid/seasons/v38_30w_2-12-16.json) |
| `hy38-2-18-12-x2` | 38 | 32 | 2× | exact | 18 weeks 3-way, 12 weeks 4-way, 2 weeks 2-way; patterns 16+16 | [hybrid/seasons/v38_32w_2-18-12.json](hybrid/seasons/v38_32w_2-18-12.json) |
| `hy38-3-0-36-x3` | 38 | 39 | 3× | exact | 36 weeks 4-way, 3 weeks 2-way; patterns 13+13+13 | [hybrid/seasons/v38_39w_3-0-36.json](hybrid/seasons/v38_39w_3-0-36.json) |
| `hy38-3-0-36-x3-11lanes` | 38 | 39 | 3× | exact | 36 weeks 4-way, 3 weeks 2-way; patterns 13+13+13 | [hybrid/seasons/v38_39w_3-0-36_11lanes.json](hybrid/seasons/v38_39w_3-0-36_11lanes.json) |
| `hy39-0-1-12` | 39 | 13 | 1× | exact | 1 week 3-way, 12 weeks 4-way | [hybrid/files/v39_0-1-12_mixed.json](hybrid/files/v39_0-1-12_mixed.json) |
| `hy39-0-3-36-x3` | 39 | 39 | 3× | exact | 3 weeks 3-way, 36 weeks 4-way; patterns 13+13+13 | [hybrid/seasons/v39_39w_0-3-36.json](hybrid/seasons/v39_39w_0-3-36.json) |
| `hy40-3-0-12` | 40 | 15 | 1× | exact | 12 weeks 4-way, 3 weeks 2-way | [hybrid/files/v40_3-0-12.json](hybrid/files/v40_3-0-12.json) |
| `hy40-0-0-39-x3` | 40 | 39 | 3× | exact | 39 weeks 4-way; patterns 13+13+13 | [hybrid/seasons/v40_39w_0-0-39.json](hybrid/seasons/v40_39w_0-0-39.json) |
| `as11-0-5-0` | 11 | 5 | 1× | exact | asymmetric: 5 nights scoring 2 opponents | [hybrid/asymmetric/draws/v11_5w_0-5-0.json](hybrid/asymmetric/draws/v11_5w_0-5-0.json) |
| `as11-1-3-1` | 11 | 5 | 1× | exact | asymmetric: 1 night scoring 3 opponents, 3 nights scoring 2 opponents, 1 night scoring 1 opponent | [hybrid/asymmetric/draws/v11_5w_1-3-1.json](hybrid/asymmetric/draws/v11_5w_1-3-1.json) |
| `as11-0-10-0-x2` | 11 | 10 | 2× | exact | asymmetric: 10 nights scoring 2 opponents; patterns 5+5 | [hybrid/seasons/v11_10w_0-10-0_asym.json](hybrid/seasons/v11_10w_0-10-0_asym.json) |
| `as11-2-6-2-x2` | 11 | 10 | 2× | exact | asymmetric: 2 nights scoring 3 opponents, 6 nights scoring 2 opponents, 2 nights scoring 1 opponent; patterns 5+5 | [hybrid/seasons/v11_10w_2-6-2_asym.json](hybrid/seasons/v11_10w_2-6-2_asym.json) |
| `as11-0-15-0-x3` | 11 | 15 | 3× | exact | asymmetric: 15 nights scoring 2 opponents; patterns 5+5+5 | [hybrid/seasons/v11_15w_0-15-0_asym.json](hybrid/seasons/v11_15w_0-15-0_asym.json) |
| `as11-3-9-3-x3` | 11 | 15 | 3× | exact | asymmetric: 3 nights scoring 3 opponents, 9 nights scoring 2 opponents, 3 nights scoring 1 opponent; patterns 5+5+5 | [hybrid/seasons/v11_15w_3-9-3_asym.json](hybrid/seasons/v11_15w_3-9-3_asym.json) |
| `as12-0-4-1` | 12 | 5 | 1× | exact | asymmetric: 1 night scoring 3 opponents, 4 nights scoring 2 opponents | [hybrid/asymmetric/draws/v12_5w_0-4-1.json](hybrid/asymmetric/draws/v12_5w_0-4-1.json) |
| `as13-0-6-0` | 13 | 6 | 1× | exact | asymmetric: 6 nights scoring 2 opponents | [hybrid/asymmetric/draws/v13_6w_0-6-0.json](hybrid/asymmetric/draws/v13_6w_0-6-0.json) |
| `as13-1-4-1` | 13 | 6 | 1× | exact | asymmetric: 1 night scoring 3 opponents, 4 nights scoring 2 opponents, 1 night scoring 1 opponent | [hybrid/asymmetric/draws/v13_6w_1-4-1.json](hybrid/asymmetric/draws/v13_6w_1-4-1.json) |
| `as13-2-5-4-x2` | 13 | 11 | 2× | exact | asymmetric: 4 nights scoring 3 opponents, 5 nights scoring 2 opponents, 2 nights scoring 1 opponent; patterns 5+6 | [hybrid/seasons/v13_11w_2-5-4_asym.json](hybrid/seasons/v13_11w_2-5-4_asym.json) |
| `as13-0-12-0-x2` | 13 | 12 | 2× | exact | asymmetric: 12 nights scoring 2 opponents; patterns 6+6 | [hybrid/seasons/v13_12w_0-12-0_asym.json](hybrid/seasons/v13_12w_0-12-0_asym.json) |
| `as13-2-8-2-x2` | 13 | 12 | 2× | exact | asymmetric: 2 nights scoring 3 opponents, 8 nights scoring 2 opponents, 2 nights scoring 1 opponent; patterns 6+6 | [hybrid/seasons/v13_12w_2-8-2_asym.json](hybrid/seasons/v13_12w_2-8-2_asym.json) |
| `as13-2-8-6-x3` | 13 | 16 | 3× | exact | asymmetric: 6 nights scoring 3 opponents, 8 nights scoring 2 opponents, 2 nights scoring 1 opponent; patterns 5+5+6 | [hybrid/seasons/v13_16w_2-8-6_asym.json](hybrid/seasons/v13_16w_2-8-6_asym.json) |
| `as13-0-18-0-x3` | 13 | 18 | 3× | exact | asymmetric: 18 nights scoring 2 opponents; patterns 6+6+6 | [hybrid/seasons/v13_18w_0-18-0_asym.json](hybrid/seasons/v13_18w_0-18-0_asym.json) |
| `as13-3-12-3-x3` | 13 | 18 | 3× | exact | asymmetric: 3 nights scoring 3 opponents, 12 nights scoring 2 opponents, 3 nights scoring 1 opponent; patterns 6+6+6 | [hybrid/seasons/v13_18w_3-12-3_asym.json](hybrid/seasons/v13_18w_3-12-3_asym.json) |
| `as14-0-5-1` | 14 | 6 | 1× | exact | asymmetric: 1 night scoring 3 opponents, 5 nights scoring 2 opponents | [hybrid/asymmetric/draws/v14_6w_0-5-1.json](hybrid/asymmetric/draws/v14_6w_0-5-1.json) |
| `as14-1-3-2` | 14 | 6 | 1× | exact | asymmetric: 2 nights scoring 3 opponents, 3 nights scoring 2 opponents, 1 night scoring 1 opponent | [hybrid/asymmetric/draws/v14_6w_1-3-2.json](hybrid/asymmetric/draws/v14_6w_1-3-2.json) |
| `as14-1-5-5-x2` | 14 | 11 | 2× | exact | asymmetric: 5 nights scoring 3 opponents, 5 nights scoring 2 opponents, 1 night scoring 1 opponent; patterns 5+6 | [hybrid/seasons/v14_11w_1-5-5_asym.json](hybrid/seasons/v14_11w_1-5-5_asym.json) |
| `as14-0-10-2-x2` | 14 | 12 | 2× | exact | asymmetric: 2 nights scoring 3 opponents, 10 nights scoring 2 opponents; patterns 6+6 | [hybrid/seasons/v14_12w_0-10-2_asym.json](hybrid/seasons/v14_12w_0-10-2_asym.json) |
| `as14-2-6-4-x2` | 14 | 12 | 2× | exact | asymmetric: 4 nights scoring 3 opponents, 6 nights scoring 2 opponents, 2 nights scoring 1 opponent; patterns 6+6 | [hybrid/seasons/v14_12w_2-6-4_asym.json](hybrid/seasons/v14_12w_2-6-4_asym.json) |
| `as14-1-7-8-x3` | 14 | 16 | 3× | exact | asymmetric: 8 nights scoring 3 opponents, 7 nights scoring 2 opponents, 1 night scoring 1 opponent; patterns 5+5+6 | [hybrid/seasons/v14_16w_1-7-8_asym.json](hybrid/seasons/v14_16w_1-7-8_asym.json) |
| `as14-0-15-3-x3` | 14 | 18 | 3× | exact | asymmetric: 3 nights scoring 3 opponents, 15 nights scoring 2 opponents; patterns 6+6+6 | [hybrid/seasons/v14_18w_0-15-3_asym.json](hybrid/seasons/v14_18w_0-15-3_asym.json) |
| `as14-3-9-6-x3` | 14 | 18 | 3× | exact | asymmetric: 6 nights scoring 3 opponents, 9 nights scoring 2 opponents, 3 nights scoring 1 opponent; patterns 6+6+6 | [hybrid/seasons/v14_18w_3-9-6_asym.json](hybrid/seasons/v14_18w_3-9-6_asym.json) |
| `as15-0-4-2` | 15 | 6 | 1× | exact | asymmetric: 2 nights scoring 3 opponents, 4 nights scoring 2 opponents | [hybrid/asymmetric/draws/v15_6w_0-4-2.json](hybrid/asymmetric/draws/v15_6w_0-4-2.json) |
| `as17-0-5-2` | 17 | 7 | 1× | exact | asymmetric: 2 nights scoring 3 opponents, 5 nights scoring 2 opponents | [hybrid/asymmetric/draws/v17_7w_0-5-2.json](hybrid/asymmetric/draws/v17_7w_0-5-2.json) |
| `as17-1-3-3` | 17 | 7 | 1× | exact | asymmetric: 3 nights scoring 3 opponents, 3 nights scoring 2 opponents, 1 night scoring 1 opponent | [hybrid/asymmetric/draws/v17_7w_1-3-3.json](hybrid/asymmetric/draws/v17_7w_1-3-3.json) |
| `as17-0-10-4-x2` | 17 | 14 | 2× | exact | asymmetric: 4 nights scoring 3 opponents, 10 nights scoring 2 opponents; patterns 7+7 | [hybrid/seasons/v17_14w_0-10-4_asym.json](hybrid/seasons/v17_14w_0-10-4_asym.json) |
| `as17-2-6-6-x2` | 17 | 14 | 2× | exact | asymmetric: 6 nights scoring 3 opponents, 6 nights scoring 2 opponents, 2 nights scoring 1 opponent; patterns 7+7 | [hybrid/seasons/v17_14w_2-6-6_asym.json](hybrid/seasons/v17_14w_2-6-6_asym.json) |
| `as17-0-15-6-x3` | 17 | 21 | 3× | exact | asymmetric: 6 nights scoring 3 opponents, 15 nights scoring 2 opponents; patterns 7+7+7 | [hybrid/seasons/v17_21w_0-15-6_asym.json](hybrid/seasons/v17_21w_0-15-6_asym.json) |
| `as17-3-9-9-x3` | 17 | 21 | 3× | exact | asymmetric: 9 nights scoring 3 opponents, 9 nights scoring 2 opponents, 3 nights scoring 1 opponent; patterns 7+7+7 | [hybrid/seasons/v17_21w_3-9-9_asym.json](hybrid/seasons/v17_21w_3-9-9_asym.json) |
| `as18-0-4-3` | 18 | 7 | 1× | exact | asymmetric: 3 nights scoring 3 opponents, 4 nights scoring 2 opponents | [hybrid/asymmetric/draws/v18_7w_0-4-3.json](hybrid/asymmetric/draws/v18_7w_0-4-3.json) |
| `as18-1-2-4` | 18 | 7 | 1× | exact | asymmetric: 4 nights scoring 3 opponents, 2 nights scoring 2 opponents, 1 night scoring 1 opponent | [hybrid/asymmetric/draws/v18_7w_1-2-4.json](hybrid/asymmetric/draws/v18_7w_1-2-4.json) |
| `as18-0-8-6-x2` | 18 | 14 | 2× | exact | asymmetric: 6 nights scoring 3 opponents, 8 nights scoring 2 opponents; patterns 7+7 | [hybrid/seasons/v18_14w_0-8-6_asym.json](hybrid/seasons/v18_14w_0-8-6_asym.json) |
| `as18-2-4-8-x2` | 18 | 14 | 2× | exact | asymmetric: 8 nights scoring 3 opponents, 4 nights scoring 2 opponents, 2 nights scoring 1 opponent; patterns 7+7 | [hybrid/seasons/v18_14w_2-4-8_asym.json](hybrid/seasons/v18_14w_2-4-8_asym.json) |
| `as18-0-12-9-x3` | 18 | 21 | 3× | exact | asymmetric: 9 nights scoring 3 opponents, 12 nights scoring 2 opponents; patterns 7+7+7 | [hybrid/seasons/v18_21w_0-12-9_asym.json](hybrid/seasons/v18_21w_0-12-9_asym.json) |
| `as18-3-6-12-x3` | 18 | 21 | 3× | exact | asymmetric: 12 nights scoring 3 opponents, 6 nights scoring 2 opponents, 3 nights scoring 1 opponent; patterns 7+7+7 | [hybrid/seasons/v18_21w_3-6-12_asym.json](hybrid/seasons/v18_21w_3-6-12_asym.json) |
| `as19-0-3-4` | 19 | 7 | 1× | exact | asymmetric: 4 nights scoring 3 opponents, 3 nights scoring 2 opponents | [hybrid/asymmetric/draws/v19_7w_0-3-4.json](hybrid/asymmetric/draws/v19_7w_0-3-4.json) |
| `as19-1-1-5` | 19 | 7 | 1× | exact | asymmetric: 5 nights scoring 3 opponents, 1 night scoring 2 opponents, 1 night scoring 1 opponent | [hybrid/asymmetric/draws/v19_7w_1-1-5.json](hybrid/asymmetric/draws/v19_7w_1-1-5.json) |
| `as19-0-6-8-x2` | 19 | 14 | 2× | exact | asymmetric: 8 nights scoring 3 opponents, 6 nights scoring 2 opponents; patterns 7+7 | [hybrid/seasons/v19_14w_0-6-8_asym.json](hybrid/seasons/v19_14w_0-6-8_asym.json) |
| `as19-2-2-10-x2` | 19 | 14 | 2× | exact | asymmetric: 10 nights scoring 3 opponents, 2 nights scoring 2 opponents, 2 nights scoring 1 opponent; patterns 7+7 | [hybrid/seasons/v19_14w_2-2-10_asym.json](hybrid/seasons/v19_14w_2-2-10_asym.json) |
| `as19-0-9-12-x3` | 19 | 21 | 3× | exact | asymmetric: 12 nights scoring 3 opponents, 9 nights scoring 2 opponents; patterns 7+7+7 | [hybrid/seasons/v19_21w_0-9-12_asym.json](hybrid/seasons/v19_21w_0-9-12_asym.json) |
| `as19-3-3-15-x3` | 19 | 21 | 3× | exact | asymmetric: 15 nights scoring 3 opponents, 3 nights scoring 2 opponents, 3 nights scoring 1 opponent; patterns 7+7+7 | [hybrid/seasons/v19_21w_3-3-15_asym.json](hybrid/seasons/v19_21w_3-3-15_asym.json) |
| `as20-0-2-5` | 20 | 7 | 1× | 3 bowler(s) off | asymmetric: 5 nights scoring 3 opponents, 2 nights scoring 2 opponents | [hybrid/asymmetric/draws/v20_7w_0-2-5.json](hybrid/asymmetric/draws/v20_7w_0-2-5.json) |
| `as20-1-0-6` | 20 | 7 | 1× | exact | asymmetric: 6 nights scoring 3 opponents, 1 night scoring 1 opponent | [hybrid/asymmetric/draws/v20_7w_1-0-6.json](hybrid/asymmetric/draws/v20_7w_1-0-6.json) |
| `as20-2-0-12-x2` | 20 | 14 | 2× | exact | asymmetric: 12 nights scoring 3 opponents, 2 nights scoring 1 opponent; patterns 7+7 | [hybrid/seasons/v20_14w_2-0-12_asym.json](hybrid/seasons/v20_14w_2-0-12_asym.json) |
| `as20-3-0-18-x3` | 20 | 21 | 3× | exact | asymmetric: 18 nights scoring 3 opponents, 3 nights scoring 1 opponent; patterns 7+7+7 | [hybrid/seasons/v20_21w_3-0-18_asym.json](hybrid/seasons/v20_21w_3-0-18_asym.json) |
| `as22-0-3-5` | 22 | 8 | 1× | exact | asymmetric: 5 nights scoring 3 opponents, 3 nights scoring 2 opponents | [hybrid/asymmetric/draws/v22_8w_0-3-5.json](hybrid/asymmetric/draws/v22_8w_0-3-5.json) |
| `as22-0-6-10-x2` | 22 | 16 | 2× | exact | asymmetric: 10 nights scoring 3 opponents, 6 nights scoring 2 opponents; patterns 8+8 | [hybrid/seasons/v22_16w_0-6-10_asym.json](hybrid/seasons/v22_16w_0-6-10_asym.json) |
| `as22-0-9-15-x3` | 22 | 24 | 3× | exact | asymmetric: 15 nights scoring 3 opponents, 9 nights scoring 2 opponents; patterns 8+8+8 | [hybrid/seasons/v22_24w_0-9-15_asym.json](hybrid/seasons/v22_24w_0-9-15_asym.json) |
| `as23-0-2-6` | 23 | 8 | 1× | 2 bowler(s) off | asymmetric: 6 nights scoring 3 opponents, 2 nights scoring 2 opponents | [hybrid/asymmetric/draws/v23_8w_0-2-6.json](hybrid/asymmetric/draws/v23_8w_0-2-6.json) |
| `as23-1-3-5` | 23 | 9 | 1× | exact | asymmetric: 5 nights scoring 3 opponents, 3 nights scoring 2 opponents, 1 night scoring 1 opponent | [hybrid/asymmetric/draws/v23_9w_1-3-5.json](hybrid/asymmetric/draws/v23_9w_1-3-5.json) |
| `as23-0-4-12-x2` | 23 | 16 | 2× | exact | asymmetric: 12 nights scoring 3 opponents, 4 nights scoring 2 opponents; patterns 8+8 | [hybrid/seasons/v23_16w_0-4-12_asym.json](hybrid/seasons/v23_16w_0-4-12_asym.json) |
| `as23-0-6-18-x3` | 23 | 24 | 3× | exact | asymmetric: 18 nights scoring 3 opponents, 6 nights scoring 2 opponents; patterns 8+8+8 | [hybrid/seasons/v23_24w_0-6-18_asym.json](hybrid/seasons/v23_24w_0-6-18_asym.json) |
| `as24-0-1-7` | 24 | 8 | 1× | 3 bowler(s) off | asymmetric: 7 nights scoring 3 opponents, 1 night scoring 2 opponents | [hybrid/asymmetric/draws/v24_8w_0-1-7.json](hybrid/asymmetric/draws/v24_8w_0-1-7.json) |
| `as24-1-2-6` | 24 | 9 | 1× | exact | asymmetric: 6 nights scoring 3 opponents, 2 nights scoring 2 opponents, 1 night scoring 1 opponent | [hybrid/asymmetric/draws/v24_9w_1-2-6.json](hybrid/asymmetric/draws/v24_9w_1-2-6.json) |
| `as24-2-0-7` | 24 | 9 | 1× | exact | asymmetric: 7 nights scoring 3 opponents, 2 nights scoring 1 opponent | [hybrid/asymmetric/draws/v24_9w_2-0-7.json](hybrid/asymmetric/draws/v24_9w_2-0-7.json) |
| `as24-0-2-14-x2` | 24 | 16 | 2× | exact | asymmetric: 14 nights scoring 3 opponents, 2 nights scoring 2 opponents; patterns 8+8 | [hybrid/seasons/v24_16w_0-2-14_asym.json](hybrid/seasons/v24_16w_0-2-14_asym.json) |
| `as24-0-3-21-x3` | 24 | 24 | 3× | exact | asymmetric: 21 nights scoring 3 opponents, 3 nights scoring 2 opponents; patterns 8+8+8 | [hybrid/seasons/v24_24w_0-3-21_asym.json](hybrid/seasons/v24_24w_0-3-21_asym.json) |
| `as25-1-4-5` | 25 | 10 | 1× | exact | asymmetric: 5 nights scoring 3 opponents, 4 nights scoring 2 opponents, 1 night scoring 1 opponent | [hybrid/asymmetric/draws/v25_10w_1-4-5.json](hybrid/asymmetric/draws/v25_10w_1-4-5.json) |
| `as25-1-7-11-x2` | 25 | 19 | 2× | exact | asymmetric: 11 nights scoring 3 opponents, 7 nights scoring 2 opponents, 1 night scoring 1 opponent; patterns 9+10 | [hybrid/seasons/v25_19w_1-7-11_asym.json](hybrid/seasons/v25_19w_1-7-11_asym.json) |
| `as25-2-8-10-x2` | 25 | 20 | 2× | exact | asymmetric: 10 nights scoring 3 opponents, 8 nights scoring 2 opponents, 2 nights scoring 1 opponent; patterns 10+10 | [hybrid/seasons/v25_20w_2-8-10_asym.json](hybrid/seasons/v25_20w_2-8-10_asym.json) |
| `as25-2-8-18-x3` | 25 | 28 | 3× | exact | asymmetric: 18 nights scoring 3 opponents, 8 nights scoring 2 opponents, 2 nights scoring 1 opponent; patterns 9+9+10 | [hybrid/seasons/v25_28w_2-8-18_asym.json](hybrid/seasons/v25_28w_2-8-18_asym.json) |
| `as25-3-12-15-x3` | 25 | 30 | 3× | exact | asymmetric: 15 nights scoring 3 opponents, 12 nights scoring 2 opponents, 3 nights scoring 1 opponent; patterns 10+10+10 | [hybrid/seasons/v25_30w_3-12-15_asym.json](hybrid/seasons/v25_30w_3-12-15_asym.json) |
| `as26-1-3-6` | 26 | 10 | 1× | exact | asymmetric: 6 nights scoring 3 opponents, 3 nights scoring 2 opponents, 1 night scoring 1 opponent | [hybrid/asymmetric/draws/v26_10w_1-3-6.json](hybrid/asymmetric/draws/v26_10w_1-3-6.json) |
| `as26-1-6-4` | 26 | 11 | 1× | exact | asymmetric: 4 nights scoring 3 opponents, 6 nights scoring 2 opponents, 1 night scoring 1 opponent | [hybrid/asymmetric/draws/v26_11w_1-6-4.json](hybrid/asymmetric/draws/v26_11w_1-6-4.json) |
| `as26-2-4-5` | 26 | 11 | 1× | exact | asymmetric: 5 nights scoring 3 opponents, 4 nights scoring 2 opponents, 2 nights scoring 1 opponent | [hybrid/asymmetric/draws/v26_11w_2-4-5.json](hybrid/asymmetric/draws/v26_11w_2-4-5.json) |
| `as26-1-5-13-x2` | 26 | 19 | 2× | exact | asymmetric: 13 nights scoring 3 opponents, 5 nights scoring 2 opponents, 1 night scoring 1 opponent; patterns 9+10 | [hybrid/seasons/v26_19w_1-5-13_asym.json](hybrid/seasons/v26_19w_1-5-13_asym.json) |
| `as26-2-6-12-x2` | 26 | 20 | 2× | exact | asymmetric: 12 nights scoring 3 opponents, 6 nights scoring 2 opponents, 2 nights scoring 1 opponent; patterns 10+10 | [hybrid/seasons/v26_20w_2-6-12_asym.json](hybrid/seasons/v26_20w_2-6-12_asym.json) |
| `as26-1-7-20-x3` | 26 | 28 | 3× | exact | asymmetric: 20 nights scoring 3 opponents, 7 nights scoring 2 opponents, 1 night scoring 1 opponent; patterns 9+10+9 | [hybrid/seasons/v26_28w_1-7-20_asym.json](hybrid/seasons/v26_28w_1-7-20_asym.json) |
| `as26-3-9-18-x3` | 26 | 30 | 3× | exact | asymmetric: 18 nights scoring 3 opponents, 9 nights scoring 2 opponents, 3 nights scoring 1 opponent; patterns 10+10+10 | [hybrid/seasons/v26_30w_3-9-18_asym.json](hybrid/seasons/v26_30w_3-9-18_asym.json) |
| `as29-1-3-7` | 29 | 11 | 1× | exact | asymmetric: 7 nights scoring 3 opponents, 3 nights scoring 2 opponents, 1 night scoring 1 opponent | [hybrid/asymmetric/draws/v29_11w_1-3-7.json](hybrid/asymmetric/draws/v29_11w_1-3-7.json) |
| `as29-2-6-14-x2` | 29 | 22 | 2× | exact | asymmetric: 14 nights scoring 3 opponents, 6 nights scoring 2 opponents, 2 nights scoring 1 opponent; patterns 11+11 | [hybrid/seasons/v29_22w_2-6-14_asym.json](hybrid/seasons/v29_22w_2-6-14_asym.json) |
| `as29-3-9-21-x3` | 29 | 33 | 3× | exact | asymmetric: 21 nights scoring 3 opponents, 9 nights scoring 2 opponents, 3 nights scoring 1 opponent; patterns 11+11+11 | [hybrid/seasons/v29_33w_3-9-21_asym.json](hybrid/seasons/v29_33w_3-9-21_asym.json) |
| `as30-1-2-8` | 30 | 11 | 1× | exact | asymmetric: 8 nights scoring 3 opponents, 2 nights scoring 2 opponents, 1 night scoring 1 opponent | [hybrid/asymmetric/draws/v30_11w_1-2-8.json](hybrid/asymmetric/draws/v30_11w_1-2-8.json) |
| `as31-0-3-8` | 31 | 11 | 1× | exact | asymmetric: 8 nights scoring 3 opponents, 3 nights scoring 2 opponents | [hybrid/asymmetric/draws/v31_11w_0-3-8.json](hybrid/asymmetric/draws/v31_11w_0-3-8.json) |
| `as31-0-6-6` | 31 | 12 | 1× | exact | asymmetric: 6 nights scoring 3 opponents, 6 nights scoring 2 opponents | [hybrid/asymmetric/draws/v31_12w_0-6-6.json](hybrid/asymmetric/draws/v31_12w_0-6-6.json) |
| `as31-1-4-7` | 31 | 12 | 1× | exact | asymmetric: 7 nights scoring 3 opponents, 4 nights scoring 2 opponents, 1 night scoring 1 opponent | [hybrid/asymmetric/draws/v31_12w_1-4-7.json](hybrid/asymmetric/draws/v31_12w_1-4-7.json) |
| `as31-0-6-16-x2` | 31 | 22 | 2× | exact | asymmetric: 16 nights scoring 3 opponents, 6 nights scoring 2 opponents; patterns 11+11 | [hybrid/seasons/v31_22w_0-6-16_asym.json](hybrid/seasons/v31_22w_0-6-16_asym.json) |
| `as31-0-9-24-x3` | 31 | 33 | 3× | exact | asymmetric: 24 nights scoring 3 opponents, 9 nights scoring 2 opponents; patterns 11+11+11 | [hybrid/seasons/v31_33w_0-9-24_asym.json](hybrid/seasons/v31_33w_0-9-24_asym.json) |
| `as32-0-2-9` | 32 | 11 | 1× | exact | asymmetric: 9 nights scoring 3 opponents, 2 nights scoring 2 opponents | [hybrid/asymmetric/draws/v32_11w_0-2-9.json](hybrid/asymmetric/draws/v32_11w_0-2-9.json) |
| `as33-0-4-8` | 33 | 12 | 1× | exact | asymmetric: 8 nights scoring 3 opponents, 4 nights scoring 2 opponents | [hybrid/asymmetric/draws/v33_12w_0-4-8.json](hybrid/asymmetric/draws/v33_12w_0-4-8.json) |
| `as33-2-3-8` | 33 | 13 | 1× | exact | asymmetric: 8 nights scoring 3 opponents, 3 nights scoring 2 opponents, 2 nights scoring 1 opponent | [hybrid/asymmetric/draws/v33_13w_2-3-8.json](hybrid/asymmetric/draws/v33_13w_2-3-8.json) |
| `as33-3-4-7` | 33 | 14 | 1× | exact | asymmetric: 7 nights scoring 3 opponents, 4 nights scoring 2 opponents, 3 nights scoring 1 opponent | [hybrid/asymmetric/draws/v33_14w_3-4-7.json](hybrid/asymmetric/draws/v33_14w_3-4-7.json) |
| `as34-0-3-9` | 34 | 12 | 1× | 6 bowler(s) off | asymmetric: 9 nights scoring 3 opponents, 3 nights scoring 2 opponents | [hybrid/asymmetric/draws/v34_12w_0-3-9.json](hybrid/asymmetric/draws/v34_12w_0-3-9.json) |
| `as34-0-3-9-9lanes` | 34 | 12 | 1× | exact | asymmetric: 9 nights scoring 3 opponents, 3 nights scoring 2 opponents | [hybrid/asymmetric/draws/v34_12w_0-3-9_9lanes.json](hybrid/asymmetric/draws/v34_12w_0-3-9_9lanes.json) |
| `as34-1-4-8` | 34 | 13 | 1× | exact | asymmetric: 8 nights scoring 3 opponents, 4 nights scoring 2 opponents, 1 night scoring 1 opponent | [hybrid/asymmetric/draws/v34_13w_1-4-8.json](hybrid/asymmetric/draws/v34_13w_1-4-8.json) |
| `as34-3-3-8` | 34 | 14 | 1× | exact | asymmetric: 8 nights scoring 3 opponents, 3 nights scoring 2 opponents, 3 nights scoring 1 opponent | [hybrid/asymmetric/draws/v34_14w_3-3-8.json](hybrid/asymmetric/draws/v34_14w_3-3-8.json) |
| `as34-0-6-18-x2` | 34 | 24 | 2× | exact | asymmetric: 18 nights scoring 3 opponents, 6 nights scoring 2 opponents; patterns 12+12 | [hybrid/seasons/v34_24w_0-6-18_asym.json](hybrid/seasons/v34_24w_0-6-18_asym.json) |
| `as34-0-9-27-x3` | 34 | 36 | 3× | exact | asymmetric: 27 nights scoring 3 opponents, 9 nights scoring 2 opponents; patterns 12+12+12 | [hybrid/seasons/v34_36w_0-9-27_asym.json](hybrid/seasons/v34_36w_0-9-27_asym.json) |
| `as35-0-2-10` | 35 | 12 | 1× | exact | asymmetric: 10 nights scoring 3 opponents, 2 nights scoring 2 opponents | [hybrid/asymmetric/draws/v35_12w_0-2-10.json](hybrid/asymmetric/draws/v35_12w_0-2-10.json) |
| `as35-2-4-8` | 35 | 14 | 1× | exact | asymmetric: 8 nights scoring 3 opponents, 4 nights scoring 2 opponents, 2 nights scoring 1 opponent | [hybrid/asymmetric/draws/v35_14w_2-4-8.json](hybrid/asymmetric/draws/v35_14w_2-4-8.json) |
| `as35-0-4-20-x2` | 35 | 24 | 2× | exact | asymmetric: 20 nights scoring 3 opponents, 4 nights scoring 2 opponents; patterns 12+12 | [hybrid/seasons/v35_24w_0-4-20_asym.json](hybrid/seasons/v35_24w_0-4-20_asym.json) |
| `as35-0-6-30-x3` | 35 | 36 | 3× | exact | asymmetric: 30 nights scoring 3 opponents, 6 nights scoring 2 opponents; patterns 12+12+12 | [hybrid/seasons/v35_36w_0-6-30_asym.json](hybrid/seasons/v35_36w_0-6-30_asym.json) |
| `as36-0-1-11` | 36 | 12 | 1× | exact | asymmetric: 11 nights scoring 3 opponents, 1 night scoring 2 opponents | [hybrid/asymmetric/draws/v36_12w_0-1-11.json](hybrid/asymmetric/draws/v36_12w_0-1-11.json) |
| `as36-0-2-22-x2` | 36 | 24 | 2× | exact | asymmetric: 22 nights scoring 3 opponents, 2 nights scoring 2 opponents; patterns 12+12 | [hybrid/seasons/v36_24w_0-2-22_asym.json](hybrid/seasons/v36_24w_0-2-22_asym.json) |
| `as36-0-3-33-x3` | 36 | 36 | 3× | exact | asymmetric: 33 nights scoring 3 opponents, 3 nights scoring 2 opponents; patterns 12+12+12 | [hybrid/seasons/v36_36w_0-3-33_asym.json](hybrid/seasons/v36_36w_0-3-33_asym.json) |
| `as37-1-4-9` | 37 | 14 | 1× | exact | asymmetric: 9 nights scoring 3 opponents, 4 nights scoring 2 opponents, 1 night scoring 1 opponent | [hybrid/asymmetric/draws/v37_14w_1-4-9.json](hybrid/asymmetric/draws/v37_14w_1-4-9.json) |
| `as37-1-7-7` | 37 | 15 | 1× | exact | asymmetric: 7 nights scoring 3 opponents, 7 nights scoring 2 opponents, 1 night scoring 1 opponent | [hybrid/asymmetric/draws/v37_15w_1-7-7.json](hybrid/asymmetric/draws/v37_15w_1-7-7.json) |
| `as37-1-7-19-x2` | 37 | 27 | 2× | exact | asymmetric: 19 nights scoring 3 opponents, 7 nights scoring 2 opponents, 1 night scoring 1 opponent; patterns 13+14 | [hybrid/seasons/v37_27w_1-7-19_asym.json](hybrid/seasons/v37_27w_1-7-19_asym.json) |
| `as37-2-8-18-x2` | 37 | 28 | 2× | exact | asymmetric: 18 nights scoring 3 opponents, 8 nights scoring 2 opponents, 2 nights scoring 1 opponent; patterns 14+14 | [hybrid/seasons/v37_28w_2-8-18_asym.json](hybrid/seasons/v37_28w_2-8-18_asym.json) |
| `as37-1-10-29-x3` | 37 | 40 | 3× | exact | asymmetric: 29 nights scoring 3 opponents, 10 nights scoring 2 opponents, 1 night scoring 1 opponent; patterns 13+13+14 | [hybrid/seasons/v37_40w_1-10-29_asym.json](hybrid/seasons/v37_40w_1-10-29_asym.json) |
| `as37-3-12-27-x3` | 37 | 42 | 3× | exact | asymmetric: 27 nights scoring 3 opponents, 12 nights scoring 2 opponents, 3 nights scoring 1 opponent; patterns 14+14+14 | [hybrid/seasons/v37_42w_3-12-27_asym.json](hybrid/seasons/v37_42w_3-12-27_asym.json) |
| `as38-1-0-12` | 38 | 13 | 1× | exact | asymmetric: 12 nights scoring 3 opponents, 1 night scoring 1 opponent | [hybrid/asymmetric/draws/v38_13w_1-0-12.json](hybrid/asymmetric/draws/v38_13w_1-0-12.json) |
| `as38-1-3-10` | 38 | 14 | 1× | exact | asymmetric: 10 nights scoring 3 opponents, 3 nights scoring 2 opponents, 1 night scoring 1 opponent | [hybrid/asymmetric/draws/v38_14w_1-3-10.json](hybrid/asymmetric/draws/v38_14w_1-3-10.json) |
| `as38-2-0-24-x2` | 38 | 26 | 2× | exact | asymmetric: 24 nights scoring 3 opponents, 2 nights scoring 1 opponent; patterns 13+13 | [hybrid/seasons/v38_26w_2-0-24_asym.json](hybrid/seasons/v38_26w_2-0-24_asym.json) |
| `as38-1-5-21-x2` | 38 | 27 | 2× | exact | asymmetric: 21 nights scoring 3 opponents, 5 nights scoring 2 opponents, 1 night scoring 1 opponent; patterns 13+14 | [hybrid/seasons/v38_27w_1-5-21_asym.json](hybrid/seasons/v38_27w_1-5-21_asym.json) |
| `as38-2-6-20-x2` | 38 | 28 | 2× | exact | asymmetric: 20 nights scoring 3 opponents, 6 nights scoring 2 opponents, 2 nights scoring 1 opponent; patterns 14+14 | [hybrid/seasons/v38_28w_2-6-20_asym.json](hybrid/seasons/v38_28w_2-6-20_asym.json) |
| `as38-3-0-36-x3` | 38 | 39 | 3× | exact | asymmetric: 36 nights scoring 3 opponents, 3 nights scoring 1 opponent; patterns 13+13+13 | [hybrid/seasons/v38_39w_3-0-36_asym.json](hybrid/seasons/v38_39w_3-0-36_asym.json) |
| `as38-1-7-32-x3` | 38 | 40 | 3× | exact | asymmetric: 32 nights scoring 3 opponents, 7 nights scoring 2 opponents, 1 night scoring 1 opponent; patterns 13+14+13 | [hybrid/seasons/v38_40w_1-7-32_asym.json](hybrid/seasons/v38_40w_1-7-32_asym.json) |
| `as38-3-9-30-x3` | 38 | 42 | 3× | exact | asymmetric: 30 nights scoring 3 opponents, 9 nights scoring 2 opponents, 3 nights scoring 1 opponent; patterns 14+14+14 | [hybrid/seasons/v38_42w_3-9-30_asym.json](hybrid/seasons/v38_42w_3-9-30_asym.json) |
<!-- catalogue:end -->

## How they were made
- **One meeting per couple (KTS, affine plane, (28,4,1)):** classical resolvable designs.
- **Two or three meetings per couple:** 1-rotational designs over Z_(N−1) ∪ {∞}, also called the extended circle method. Keeping base group j on lane pair j balances everyone except ∞, which is why the `_vacant` files work.
- **Exact lane balance for the single rounds of 20 and 24 (4-way) and 24 and 27 (3-way):** designs with a symmetry that also rotates the lane pairs, for example Z_5 × 4 classes for 20.
- **Positions:** equitable bipartite edge-colouring (`tools/positions.py`).

Run `python3 verify.py` to re-check everything from the weeks alone. The search code is in each folder's `tools/`.

## Rebuilding the pages
`python3 tools/build_pages.py` recomputes every figure from the weeks and rewrites `docs/` (the page, the
methods HTML via pandoc, and `schedules.json`) and the catalogue above. `--site DIR` also copies the three
files into a website folder. `docs/` is ready for GitHub Pages (Settings → Pages → branch `main`, folder `/docs`).

[METHODS.md](METHODS.md) has the full account: how each design was built, every lane-balance approach that was tried and failed, the impossibility proofs, the two-round and vacancy methods, the limits on short seasons, and what's still open.

## Licence
CC0 1.0 (public domain): use, copy and adapt the schedules and code freely, no attribution required. See [LICENSE](LICENSE).
