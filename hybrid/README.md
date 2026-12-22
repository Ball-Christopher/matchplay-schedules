# Hybrid single-round schedules

These schedules let the matchplay format change during the season (2-way, 3-way or 4-way) so that **every couple meets exactly once**. The model is the North City Singles 2019 league. It ran 24 bowlers as 10 weeks of 3-way plus 1 week of 4-way: 11 weeks, one meeting per couple. Pure 3-way can't do this for 24 bowlers, and pure 4-way can't either.

Lanes and week order in most of these files were re-laid on 13 December 2026, so fewer bowlers stay on the same lane pair two weeks running. Groups, couple counts, season lanes and positions are unchanged or better. The earlier versions are in [archive/2026-12-13](../archive/2026-12-13/README.md).

Status: checked by `verify.py` and listed on the website under **Hybrid** (bowling.collapse.nz/schedules). Mixed weeks added for many sizes on 13 December 2026 ([searches](../contrib/mixed-weeks-2026-12-13/README.md)). For two or three meetings per couple, see [seasons](seasons/README.md).

For leagues scoring individual head-to-head comparisons within a foursome, the [24-bowler asymmetric draw](asymmetric/v24.md) gives both the 1/2/6 and 2/0/7 mixes in nine weeks on six lane pairs. Both scoring options cover all 276 couples and balance lane visits and physical bowling positions. Both mixes are [impossible with uniform weeks](#uniform-hybrids-for-24-bowlers) when every couple within a group scores.

## What "balanced" means here

- **One round:** every couple meets exactly once.
- **Format-fair:** every bowler has the same number of 2-way, 3-way and 4-way weeks. File names give this mix as `a2-a3-a4`; for example, `v24_0-10-1` is 0 two-way, 10 three-way and 1 four-way week. This needs a2 + 2·a3 + 3·a4 = v − 1.
- **Lane-exact:** each bowler is on each lane pair ⌊R/n⌋ or ⌈R/n⌉ times. Here R is the number of weeks and n the number of lane pairs. Weeks with fewer groups leave some lane pairs empty, and the empty ones rotate.
- **Positions:** within each format, each bowler's playing positions are even (differ by at most 1). All files except the 2019 original meet this.
- **"Wrapped" 2-way:** two 2-way matches share one lane pair. This is used only where it was needed to fit or balance the lanes.
- **Uniform vs mixed:** a *uniform* week has one format for everybody. A *mixed* week has groups of different sizes at once, e.g. 11 = 4+4+3. Mixed weeks are the only option for odd sizes not divisible by 3, and they give shorter seasons for some even sizes.

## Results (v = bowlers, R = weeks)

131 published schedules, 112 of them lane-exact. "Wrapped" counts lane pairs shared by two 2-way matches over the season; each shared pair holds two matches, and the other occupied pairs hold one each.

| v | mix (2/3/4-way weeks) | R | lane pairs | lanes | wrapped | weeks | note | file |
|---:|---|---:|---:|---|---:|---|---|---|
| 11 | 4 / 3 / 0 | 7 | 5 | exact |  | mixed |  | `v11_4-3-0_mixed` |
| 12 | 0 / 4 / 1 | 5 | 4 | exact |  | uniform | shortest possible | `v12_0-4-1` |
| 12 | 2 / 3 / 1 | 6 | 4 | exact | 4 | uniform |  | `v12_2-3-1` |
| 12 | 3 / 4 / 0 | 7 | 4 | exact | 7 | uniform |  | `v12_3-4-0` |
| 12 | 4 / 2 / 1 | 7 | 4 | exact | 8 | uniform |  | `v12_4-2-1` |
| 12 | 5 / 3 / 0 | 8 | 4 | **1 off** | 10 | uniform | exact impossible for this design | `v12_5-3-0` |
| 12 | 6 / 1 / 1 | 8 | 4 | **1 off** | 12 | uniform | exact impossible for this design | `v12_6-1-1` |
| 12 | 7 / 2 / 0 | 9 | 4 | exact | 15 | uniform |  | `v12_7-2-0` |
| 12 | 8 / 0 / 1 | 9 | 3 | exact | 24 | uniform |  | `v12_8-0-1` |
| 12 | 9 / 1 / 0 | 10 | 4 | exact | 18 | uniform |  | `v12_9-1-0` |
| 13 | 6 / 3 / 0 | 9 | 6 | exact |  | mixed |  | `v13_6-3-0_mixed` |
| 14 | 1 / 6 / 0 | 7 | 5 | exact |  | mixed | shortest possible; `3way/v15_vacant` | `v14_1-6-0_mixed` |
| 14 | 7 / 0 / 2 | 9 | 7 | exact |  | mixed |  | `v14_7-0-2_mixed` |
| 15 | 0 / 1 / 4 | 5 | 4 | **3 off** |  | mixed | shortest for 15 | `v15_0-1-4_mixed` |
| 15 | 4 / 5 / 0 | 9 | 7 | exact |  | mixed |  | `v15_4-5-0_mixed` |
| 16 | 0 / 3 / 3 | 6 | 5 | exact |  | mixed |  | `v16_0-3-3_mixed` |
| 16 | 3 / 0 / 4 | 7 | 4 | **3 off** | 12 | uniform | 3 off is proven best with uniform weeks | `v16_3-0-4` |
| 16 | 3 / 0 / 4 | 7 | 4 | **2 off** | 12 | mixed | 2 off is proven best for these groups | `v16_3-0-4_mixed` |
| 16 | 6 / 0 / 3 | 9 | 4 | exact | 24 | uniform |  | `v16_6-0-3` |
| 16 | 9 / 0 / 2 | 11 | 4 | exact | 36 | uniform |  | `v16_9-0-2` |
| 16 | 12 / 0 / 1 | 13 | 4 | exact | 48 | uniform |  | `v16_12-0-1` |
| 17 | 4 / 6 / 0 | 10 | 7 | exact |  | mixed |  | `v17_4-6-0_mixed` |
| 18 | 1 / 5 / 2 | 8 | 6 | exact |  | mixed | shortest possible | `v18_1-5-2_mixed` |
| 18 | 3 / 1 / 4 | 8 | 5 | exact | 11 | mixed | shortest possible | `v18_3-1-4_mixed` |
| 18 | 1 / 8 / 0 | 9 | 6 | exact | 3 | uniform | NKTS | `v18_1-8-0` |
| 18 | 3 / 7 / 0 | 10 | 6 | exact | 10 | uniform |  | `v18_3-7-0` |
| 18 | 5 / 6 / 0 | 11 | 6 | exact | 15 | uniform |  | `v18_5-6-0` |
| 18 | 7 / 5 / 0 | 12 | 6 | **1 off** | 22 | uniform | exact impossible for this design | `v18_7-5-0` |
| 18 | 7 / 5 / 0 | 12 | 6 | exact | 21 | mixed |  | `v18_7-5-0_mixed` |
| 18 | 9 / 4 / 0 | 13 | 6 | exact | 30 | uniform |  | `v18_9-4-0` |
| 18 | 11 / 3 / 0 | 14 | 6 | exact | 35 | uniform |  | `v18_11-3-0` |
| 19 | 6 / 6 / 0 | 12 | 8 | exact |  | mixed |  | `v19_6-6-0_mixed` |
| 20 | 1 / 3 / 4 | 8 | 6 | exact | 2 | mixed | shortest possible | `v20_1-3-4_mixed` |
| 20 | 1 / 3 / 4 | 8 | 7 | exact | 1 | mixed | one shared lane pair fewer | `v20_1-3-4_mixed_7lanes` |
| 20 | 4 / 0 / 5 | 9 | 5 | exact | 20 | uniform | shortest possible with uniform weeks | `v20_4-0-5` |
| 20 | 7 / 0 / 4 | 11 | 5 | exact | 35 | uniform |  | `v20_7-0-4` |
| 20 | 10 / 0 / 3 | 13 | 5 | exact | 50 | uniform |  | `v20_10-0-3` |
| 21 | 0 / 4 / 4 | 8 | 7 | exact |  | mixed | shortest possible | [`v21_0-4-4_mixed`](files/v21_0-4-4_mixed.json) |
| 21 | 2 / 3 / 4 | 9 | 7 | exact |  | mixed |  | `v21_2-3-4_mixed` |
| 21 | 6 / 7 / 0 | 13 | 9 | exact |  | mixed |  | `v21_6-7-0_mixed` |
| 22 | 3 / 0 / 6 | 9 | 6 | exact | 12 | mixed | shortest for 22 | `v22_3-0-6_mixed` |
| 22 | 9 / 3 / 2 | 14 | 10 | exact |  | mixed |  | `v22_9-3-2_mixed` |
| 23 | 4 / 3 / 4 | 11 | 9 | exact | 7 | mixed |  | `v23_4-3-4_mixed` |
| 23 | 4 / 9 / 0 | 13 | 10 | exact |  | mixed |  | `v23_4-9-0_mixed` |
| 24 | 0 / 1 / 7 | 8 | 8 | **12 off** |  | uniform | [fewest visits out with 12 off, for any groups](../contrib/issues-2026-12-22/11-left-files/README.md). [11 off with other groups](tools/uniform/check017/packing24/v24_0-1-7.json) | `v24_0-1-7` |
| 24 | 0 / 1 / 7 | 8 | 7 | **6 off** |  | mixed | fewest lane pairs for this mix; 6 off is the fewest possible on 7 | `v24_0-1-7_mixed` |
| 24 | 0 / 1 / 7 | 8 | 7 | **8 off** |  | mixed | nobody on a lane pair more than 3 times | `v24_0-1-7_mixed_even` |
| 24 | 0 / 4 / 5 | 9 | 8 | exact |  | uniform |  | `v24_0-4-5` |
| 24 | 1 / 2 / 6 | 9 | 7 | **1 off** | 5 | mixed | impossible with uniform weeks; fewest lane pairs for this mix | `v24_1-2-6_mixed` |
| 24 | 2 / 0 / 7 | 9 | 7 | exact | 6 | mixed | impossible with uniform weeks ([proof](https://github.com/Ball-Christopher/packing24)) | `v24_2-0-7_mixed` |
| 24 | 2 / 0 / 7 | 9 | 6 | exact | 12 | mixed | one lane pair fewer | `v24_2-0-7_mixed_6lanes` |
| 24 | 0 / 7 / 3 | 10 | 8 | exact |  | uniform |  | `v24_0-7-3` |
| 24 | 1 / 5 / 4 | 10 | 8 | exact | 4 | uniform |  | `v24_1-5-4` |
| 24 | 2 / 3 / 5 | 10 | 8 | exact | 10 | uniform |  | `v24_2-3-5` |
| 24 | 3 / 1 / 6 | 10 | 8 | exact | 14 | uniform |  | `v24_3-1-6` |
| 24 | 0 / 10 / 1 | 11 | 8 | exact |  | uniform | 2019 weeks, re-laned (original 22 off) | `v24_0-10-1` |
| 24 | 1 / 8 / 2 | 11 | 8 | exact | 5 | uniform |  | `v24_1-8-2` |
| 24 | 2 / 6 / 3 | 11 | 8 | exact | 9 | uniform |  | `v24_2-6-3` |
| 24 | 3 / 4 / 4 | 11 | 8 | exact | 13 | uniform |  | `v24_3-4-4` |
| 24 | 4 / 2 / 5 | 11 | 8 | exact | 17 | uniform |  | `v24_4-2-5` |
| 24 | 5 / 0 / 6 | 11 | 6 | exact | 30 | uniform | Schuster–Ge A.15 | `v24_5-0-6` |
| 24 | 1 / 11 / 0 | 12 | 8 | exact | 4 | uniform | NKTS | `v24_1-11-0` |
| 24 | 2 / 9 / 1 | 12 | 8 | exact | 9 | uniform |  | `v24_2-9-1` |
| 24 | 3 / 7 / 2 | 12 | 8 | exact | 14 | uniform |  | `v24_3-7-2` |
| 24 | 4 / 5 / 3 | 12 | 8 | exact | 18 | uniform |  | `v24_4-5-3` |
| 24 | 5 / 3 / 4 | 12 | 8 | exact | 23 | uniform |  | `v24_5-3-4` |
| 24 | 6 / 1 / 5 | 12 | 8 | exact | 25 | uniform |  | `v24_6-1-5` |
| 24 | 3 / 10 / 0 | 13 | 8 | exact | 12 | uniform |  | `v24_3-10-0` |
| 24 | 4 / 8 / 1 | 13 | 8 | exact | 19 | uniform |  | `v24_4-8-1` |
| 24 | 5 / 6 / 2 | 13 | 8 | exact | 21 | uniform |  | `v24_5-6-2` |
| 24 | 6 / 4 / 3 | 13 | 8 | exact | 27 | uniform |  | `v24_6-4-3` |
| 24 | 7 / 2 / 4 | 13 | 8 | exact | 29 | uniform |  | `v24_7-2-4` |
| 24 | 8 / 0 / 5 | 13 | 6 | exact | 48 | uniform |  | `v24_8-0-5` |
| 24 | 5 / 9 / 0 | 14 | 8 | exact | 20 | uniform |  | `v24_5-9-0` |
| 24 | 6 / 7 / 1 | 14 | 8 | exact | 27 | uniform |  | `v24_6-7-1` |
| 24 | 7 / 5 / 2 | 14 | 8 | exact | 29 | uniform |  | `v24_7-5-2` |
| 24 | 8 / 3 / 3 | 14 | 8 | exact | 33 | uniform |  | `v24_8-3-3` |
| 24 | 9 / 1 / 4 | 14 | 8 | exact | 40 | uniform |  | `v24_9-1-4` |
| 25 | 0 / 6 / 4 | 10 | 8 | exact |  | mixed | shortest possible | `v25_0-6-4_mixed` |
| 26 | 1 / 3 / 6 | 10 | 9 | exact |  | mixed |  | `v26_1-3-6_mixed` |
| 26 | 1 / 3 / 6 | 10 | 8 | exact |  | mixed |  | `v26_1-3-6_mixed_8lanes` |
| 26 | 1 / 6 / 4 | 11 | 9 | exact |  | mixed |  | `v26_1-6-4_mixed` |
| 26 | 1 / 6 / 4 | 11 | 8 | exact | 3 | mixed |  | `v26_1-6-4_mixed_8lanes` |
| 26 | 1 / 9 / 2 | 12 | 9 | exact |  | mixed |  | `v26_1-9-2_mixed` |
| 26 | 1 / 12 / 0 | 13 | 9 | exact |  | mixed | `3way/v27_vacant` | `v26_1-12-0_mixed` |
| 26 | 7 / 0 / 6 | 13 | 10 | exact |  | mixed |  | `v26_7-0-6_mixed` |
| 26 | 7 / 0 / 6 | 13 | 7 | exact | 39 | mixed |  | `v26_7-0-6_mixed_7lanes` |
| 26 | 7 / 3 / 4 | 14 | 11 | exact |  | mixed |  | `v26_7-3-4_mixed` |
| 27 | 0 / 1 / 8 | 9 | 7 | exact |  | mixed | shortest possible; 28-bowler round minus one bowler (Astra) | `v27_0-1-8_mixed` |
| 27 | 6 / 4 / 4 | 14 | 11 | exact |  | mixed |  | `v27_6-4-4_mixed` |
| 28 | 3 / 0 / 8 | 11 | 7 | exact | 21 | uniform |  | `v28_3-0-8` |
| 28 | 6 / 0 / 7 | 13 | 7 | exact | 42 | uniform |  | `v28_6-0-7` |
| 29 | 4 / 6 / 4 | 14 | 10 | exact | 9 | mixed |  | `v29_4-6-4_mixed` |
| 30 | 1 / 2 / 8 | 11 | 8 | exact | 7 | mixed | shortest possible; 32-bowler hybrid minus 2 (Astra) | `v30_1-2-8_mixed` |
| 30 | 1 / 2 / 8 | 11 | 9 | exact | 3 | mixed |  | `v30_1-2-8_mixed_9lanes` |
| 30 | 1 / 14 / 0 | 15 | 10 | exact | 6 | uniform | NKTS | `v30_1-14-0` |
| 31 | 0 / 9 / 4 | 13 | 10 | exact |  | mixed |  | `v31_0-9-4_mixed` |
| 32 | 1 / 0 / 10 | 11 | 8 | exact | 8 | uniform | shortest for 32 | `v32_1-0-10` |
| 32 | 4 / 0 / 9 | 13 | 8 | exact | 32 | uniform | RTD(4,8) | `v32_4-0-9` |
| 33 | 0 / 4 / 8 | 12 | 10 | **5 off** |  | mixed | shortest season and minimum lanes for a regular hybrid in 12 weeks | `v33_0-4-8_mixed` |
| 33 | 4 / 2 / 8 | 14 | 9 | exact | 28 | mixed | 36-bowler hybrid minus 3, regrouped (Astra) | `v33_4-2-8_mixed` |
| 34 | 3 / 0 / 10 | 13 | 10 | exact | 6 | mixed | shortest possible | `v34_3-0-10_mixed` |
| 34 | 3 / 0 / 10 | 13 | 9 | exact | 19 | mixed |  | `v34_3-0-10_mixed_9lanes` |
| 34 | 3 / 12 / 2 | 17 | 12 | exact |  | mixed |  | `v34_3-12-2_mixed` |
| 34 | 9 / 0 / 8 | 17 | 13 | exact |  | mixed |  | `v34_9-0-8_mixed` |
| 35 | 4 / 3 / 8 | 15 | 11 | exact | 24 | mixed |  | `v35_4-3-8_mixed` |
| 36 | 0 / 1 / 11 | 12 | 12 | **18 off** |  | uniform | exact impossible; ≥ 1 off | `v36_0-1-11` |
| 36 | 0 / 1 / 11 | 12 | 12 | **15 off** |  | uniform | fewer bowlers off, but further off (98 visits out against 92) | `v36_0-1-11_fewoff` |
| 36 | 0 / 1 / 11 | 12 | 10 | **5 off** |  | mixed | fewest lane pairs for this mix | `v36_0-1-11_mixed` |
| 36 | 0 / 1 / 11 | 12 | 10 | **3 off** |  | mixed | fewer bowlers off, but further off (12 visits out against 7) | `v36_0-1-11_mixed_fewoff` |
| 36 | 0 / 4 / 9 | 13 | 12 | exact |  | uniform | RTD(4,9) + KTS(9) | `v36_0-4-9` |
| 36 | 1 / 2 / 10 | 13 | 12 | **11 off** | 7 | uniform |  | `v36_1-2-10` |
| 36 | 2 / 0 / 11 | 13 | 9 | exact | 18 | uniform |  | `v36_2-0-11` |
| 36 | 1 / 2 / 10 | 13 | 11 | exact | 3 | mixed |  | `v36_1-2-10_mixed` |
| 36 | 1 / 2 / 10 | 13 | 10 | exact | 2 | mixed | fewest lane pairs for this mix | `v36_1-2-10_mixed_10lanes` |
| 36 | 0 / 7 / 7 | 14 | 12 | **6 off** |  | uniform |  | `v36_0-7-7` |
| 36 | 0 / 7 / 7 | 14 | 11 | exact |  | mixed | fewest lane pairs for this mix | `v36_0-7-7_mixed` |
| 36 | 1 / 5 / 8 | 14 | 12 | **4 off** | 6 | uniform |  | `v36_1-5-8` |
| 36 | 1 / 5 / 8 | 14 | 11 | exact | 7 | mixed | fewest lane pairs for this mix | `v36_1-5-8_mixed` |
| 36 | 2 / 3 / 9 | 14 | 12 | **3 off** | 12 | uniform |  | `v36_2-3-9` |
| 36 | 3 / 1 / 10 | 14 | 12 | exact | 18 | uniform |  | `v36_3-1-10` |
| 36 | 2 / 3 / 9 | 14 | 11 | exact | 15 | mixed |  | `v36_2-3-9_mixed` |
| 36 | 1 / 17 / 0 | 18 | 12 | exact | 6 | uniform | NKTS | `v36_1-17-0` |
| 37 | 0 / 6 / 8 | 14 | 11 | exact |  | mixed | shortest possible | `v37_0-6-8_mixed` |
| 37 | 6 / 3 / 8 | 17 | 12 | exact | 36 | mixed |  | `v37_6-3-8_mixed` |
| 38 | 1 / 0 / 12 | 13 | 10 | exact | 3 | mixed | shortest possible | `v38_1-0-12_mixed` |
| 38 | 1 / 6 / 8 | 15 | 11 | exact | 6 | mixed |  | `v38_1-6-8_mixed` |
| 38 | 1 / 9 / 6 | 16 | 13 | exact |  | mixed |  | `v38_1-9-6_mixed` |
| 38 | 7 / 0 / 10 | 17 | 10 | exact | 58 | mixed |  | `v38_7-0-10_mixed_10lanes` |
| 39 | 0 / 1 / 12 | 13 | 10 | exact |  | mixed | shortest possible; 40-bowler round minus one bowler (Astra) | `v39_0-1-12_mixed` |
| 40 | 3 / 0 / 12 | 15 | 10 | exact | 30 | uniform |  | `v40_3-0-12` |

`v24_archive2019.json` is the original 2019 schedule with its original lanes, kept for comparison.

## Eight-week draw for 21 bowlers

Each bowler meets all 20 opponents, plays four trios and four foursomes, and visits six lane pairs once and the other twice. Each cell lists the bowlers in playing order. In fours, everyone plays each position once. In trios, everyone plays two positions once and one twice.

| Week | Pair 1 | Pair 2 | Pair 3 | Pair 4 | Pair 5 | Pair 6 | Pair 7 |
|---|---|---|---|---|---|---|---|
| 1 | 1 8 15 | 16 9 2 | 17 10 3 | 11 4 18 | 5 12 19 | 20 13 6 | 21 14 7 |
| 2 | 1 4 2 14 | 10 16 11 13 | 19 7 8 | 21 6 15 17 | 3 20 12 | 18 5 9 | — |
| 3 | — | 2 8 3 5 | 17 14 12 11 | 9 1 20 | 18 15 16 7 | 13 21 4 | 6 19 10 |
| 4 | 7 11 20 | — | 6 9 4 3 | 12 18 13 8 | 10 2 21 | 16 1 17 19 | 14 15 5 |
| 5 | 8 6 16 | 12 21 1 | — | 4 7 5 10 | 19 13 14 9 | 15 3 11 | 20 17 18 2 |
| 6 | 3 21 19 18 | 7 17 9 | 2 15 13 | — | 11 5 1 6 | 14 10 8 20 | 4 16 12 |
| 7 | 5 13 17 | 15 19 20 4 | 1 18 10 | 3 16 14 | — | 7 2 6 12 | 8 11 9 21 |
| 8 | 9 12 10 15 | 6 14 18 | 5 20 21 16 | 2 19 11 | 4 17 8 | — | 13 3 7 1 |

Start with 24 bowlers playing one trio week and seven fours weeks with every couple meeting once. Remove a whole trio. Its three members were in separate foursomes each following week, since they already met in the trio. Every remaining bowler loses one opponent from each of three different foursomes. This gives one week of seven trios and seven weeks of three trios and three foursomes.

Eight weeks is the minimum for 21. Six weeks give at most 18 opponents. To meet 20 in seven weeks, every bowler would need six foursomes and one trio. That requires 126 foursome places, which cannot be divided into groups of four. Seven lane pairs is also the minimum for this mix. A week of 21 using only trios and fours has either zero or three foursomes. The season needs 21 foursomes in total, forcing seven mixed weeks and one all-trio week.

## Lane balance for the published 24-bowler groups

The [standalone 0/1/7 draw](tools/uniform/check017/packing24/v24_0-1-7.json) gets **13 bowlers on all eight lane pairs, optimal across all groupings**. The [classification and lane search](tools/uniform/check017/packing24/README.md#all-seven-week-packings-and-the-lane-optimum) leaves exactly three seven-week packings up to relabelling. The trio week is forced in each. None permits 14 exact bowlers. The new draw uses the packing with 72 symmetries.

The published eight-week draw attains 12, optimal for its particular groups. The original file remains the input for the earlier checks below.

Fix the trio week on the eight lane pairs by renaming lanes. For any chosen 13 bowlers to be exact, every lane must host each of them exactly once. On one lane, enumerate the options of taking zero or one foursome from each of the other seven weeks. Discard a target set if any lane has no option covering all 13 exactly once. For each surviving target, an exact-cover search must choose one option per lane and place each foursome containing a target bowler exactly once. The other foursomes fit on any unused lanes in their week. A solution with more than 13 exact would also have a subset of 13 exact.

The checker verifies the sevenfold relabelling of the input groups before using it to skip equivalent targets. It also recovers a feasible placement for the published 12 exact bowlers. Run `python3 hybrid/tools/uniform/check017/check.py` from the repository root with a C++20 compiler. [Checker](tools/uniform/check017/check.py)

### All sevenfold groupings

The same lane bound holds for **every** eight-week 24-bowler design whose seven fours weeks are related by an order-seven relabelling, even when the lane assignments have no symmetry. The published schedule attains the best result in this family. Any improvement requires weekly groups without that symmetry.

The relabelling cycles the seven fours weeks: fixing one week would fix its six quartets and all their members. At least three bowlers are fixed. They must meet one another in the trio week, so there are exactly three, forming one trio. The other seven trios are translates, each with one bowler from each of three moving layers of size seven.

Number each layer modulo seven so its trios have matching coordinates. Outside the trio week there are 36 orbits of seven opponent pairs to cover. The checker chooses six quartet orbits covering these exactly, then shifts the individual quartets to partition all 24 bowlers in the first week. It finds 96 base weeks after removing common shifts. Relabelling layers, fixed players and coordinates reduces them to two representatives. The representatives are distinct even under arbitrary renumbering. In the single-lane feasibility test above, 1,370,376 sets of 13 pass on all eight lanes for one representative and 2,043,384 for the other. This count is invariant under relabelling. For each representative, the lane checker finds a placement for 12 exact bowlers and rules out all the surviving sets of 13 when the eight lanes are assigned together. [Classification and lane checker](tools/uniform/check017/sevenfold.py)

## Uniform hybrids for 24 bowlers

**Neither 1/2/6 nor 2/0/7 can cover every couple exactly once with uniform weeks.** The 2/0/7 proof is written up in [a separate paper](https://github.com/Ball-Christopher/packing24). With mixed weeks 2/0/7 exists (`v24_2-0-7_mixed`). In fact every seven-week packing of fours leaves eight disjoint triangles of unmet opponents. Two doubles weeks cover at most two edges per triangle. A single trio week covers them all, as in the published 0/1/7 draw.

The [computer-assisted proof](tools/uniform/check017/packing24/README.md) covers all weekly groups, with no assumptions about lanes or symmetries. Colour each pair of weeks according to whether the holes in its 6×6 board form a single cycle. Among any six weeks, three have all their pairs the same colour. Enumerating these triples gives 216,336 starts up to relabelling. With arbitrary additional weeks they yield 20,981 six-week packings, counting multiplicities. None allows two edge-disjoint trio weeks. All 21 seven-week completions give the eight triangles. This also proves that [prefix spread 2 is optimal for 24 in fours](../OPEN_PROBLEMS.md#3-short-season-balance).

### A nine-week 1/2/6 draw with two repeated couples

The [draw on eight lane pairs](tools/uniform/check017/v24_1-2-6_two_repeats.json) covers **274 of 276 couples, the maximum possible**. Bowlers 1–15 and 2–16 meet twice, while 1–16 and 2–15 never meet. The other 20 bowlers meet every opponent. Playing positions are balanced within each format, and 20 bowlers visit every lane pair once or twice. The file is kept outside the exact schedule library.

Each bowler has 23 opponent slots, so each endpoint of a repeat needs a missing opponent. With a single repeat the one missing couple would have to be the repeated couple itself. The impossibility of exact coverage therefore proves optimality. [Draw checker](tools/uniform/check017/packing24/check_draw.py)

## Which 24-bowler fours weeks can be reused?

The following earlier checks tested restricted families before the unrestricted proof. Both uniform targets were already excluded when keeping any three of the published seven fours weeks.

- **Two doubles weeks and seven fours weeks.** After seven clash-free fours weeks, every bowler has two unmet opponents. Those edges can split into two doubles weeks exactly when every cycle is even: alternate the doubles weeks around each cycle. The published packing leaves eight triangles. Keeping any three published fours weeks and refilling the other four yields only relabellings of that packing, so the triangles persist. The spread-1 matchplay problem asks for the more specific leave of six 4-cycles. [Verified trade enumeration](../contrib/astra-2026-11-25/README.md)
- **One doubles week, two trio weeks and six fours weeks.** Keep any three published fours weeks and enumerate all triples of further, mutually clash-free fours weeks. In the graph of still-unmet opponents, enumerate every possible trio week and test for another edge-disjoint trio week. Two such weeks would finish the problem: each bowler would then have exactly one opponent left for the doubles week. Across the 35 choices of retained weeks, the checker counted 1,568 six-week packings (including repeats across choices) and 588 ways to add a first trio week. None admits a second trio week. [Reproducible checker](tools/uniform/check017/check.py)

The catalogue-wide check starts from every distinct triple of clash-free fours weeks occurring together in a single archived 24-bowler schedule: 112 from hybrid schedules and 301 additional triples from the four-way matchplay files. For all 413, it permits arbitrary new weeks and tests both completions. Neither target is reachable. Since six disjoint 4-cycles would also allow two doubles weeks, none of the triples can occur in a spread-1 opening packing either. [Catalogue checker](tools/uniform/check017/scan_catalogue.py)

For a search beyond the catalogue, two retained weeks have just four types up to relabelling. Draw a bipartite graph on the six groups of each week, with one edge per bowler. It is simple and 4-regular. Its complement inside the complete bipartite graph is 2-regular, so its cycle lengths determine the type. The table counts the possible third weeks with the players labelled and the six new groups unordered. [Counting script](tools/uniform/check017/count_starts.py)

| Complement cycles | Clash-free third weeks |
|---|---:|
| 12 | 32,004,978 |
| 8 + 4 | 32,198,264 |
| 6 + 6 | 31,963,284 |
| 4 + 4 + 4 | 32,610,560 |

Further relabellings can identify many of these third weeks. For the 12-cycle alone the two starting weeks have at most 24 symmetries, since each symmetry acts on the cycle and the players are determined by its two group labels. This leaves at least 1,333,541 inequivalent third weeks with that starting pair distinguished.

The [earlier symmetry checks](tools/uniform/check017/packing24/symmetry.md) also excluded any triple of fours weeks with a nonidentity symmetry. Those tests allowed arbitrary later weeks.

### A nine-week 1/2/6 draw with four repeated couples

The draw covers **272 of 276 couples** on eight lane pairs. Sixteen bowlers meet all 23 opponents and the other eight meet 22. The four repeated couples are 3–7, 4–8, 15–17 and 16–18. The four missed couples are 3–8, 4–7, 15–18 and 16–17. Positions are balanced within each format, and 20 bowlers visit every lane pair once or twice. The file lists the groups in playing order by lane pair. [Nine-week draw](tools/uniform/check017/v24_1-2-6_four_repeats.json)

Four repeats are optimal **with this draw’s first seven weeks fixed**. The six fours weeks and the first trio week have no repeats. Of the remaining opponent pairs, only 12 bowlers belong to any triangle, so at most four of the eight trios in week eight can avoid a repeat. The draw attains that bound and adds no repeats in the doubles week. The [two-repeat draw](#a-nine-week-126-draw-with-two-repeated-couples) changes the starting groups.

### Opponent graphs for three or four fours weeks

An earlier census check excluded **all vertex-transitive opponent graphs on three or four fours weeks** for both 24-bowler targets. Connect bowlers who meet in the chosen weeks and forget the week labels. Vertex-transitivity means the graph has a relabelling taking any chosen bowler to any other while preserving all its edges. The remaining weeks can use arbitrary groups.

| Fours weeks chosen | Opponents per bowler | Graphs in census | Graphs that split into the chosen weeks | Extend to 1/2/6 | Extend to 2/0/7 | Extend to known 0/1/7 |
|---|---:|---:|---:|---:|---:|---:|
| 3 | 9 | 1,473 | 8 | 0 | 0 | 2 |
| 4 | 12 | 2,064 | 11 | 0 | 0 | 2 |

The census contains one representative of every vertex-transitive graph up to relabelling at each degree. The checker partitions each candidate into weeks of six disjoint foursomes, using each edge once. Once it finds one partition, it searches the complement for the remaining weeks. Every partition of that graph leaves exactly the same opponents available. For the positive control it independently recounts all 276 couples in each completed season. [Holt–Royle census](https://doi.org/10.5281/zenodo.4010122) · [Completion checker](tools/uniform/check017/completions.cpp)

To reproduce the table from the repository root, download `alltrans24.tar` from the linked census (SHA-256 `f9cf9ac079a11636e94ba19cae7c90d53ef46f5781dc7cca2aa9e24f4697ea4c`) and run:

```sh
c++ -O3 -std=c++20 hybrid/tools/uniform/check017/completions.cpp -o /tmp/completions24
tar -xOf alltrans24.tar alltrans24_k=09.gz | gzip -dc | /tmp/completions24 --transitive 3
tar -xOf alltrans24.tar alltrans24_k=12.gz | gzip -dc | /tmp/completions24 --transitive 4
```

## Exact lanes for 28 and 36 bowlers

The [28-bowler draw](files/v28_6-0-7.json) keeps all seven foursome weeks unchanged. In the six two-way weeks, 39 matches change lane pair. Every match keeps its week and playing order. Each bowler visits six lane pairs twice and one once.

The [36-bowler draw](files/v36_3-1-10.json) moves one foursome in each of weeks 2, 4 and 6 to an empty lane pair. In weeks 12–14, 24 of the 54 two-way matches change week. All groups retain their playing order. Each bowler visits ten lane pairs once and two twice. Each two-way week has 18 matches on 12 lane pairs, so at least six pairs must host two matches. The draw achieves six each week, down from 20 shared pairs across the three weeks to 18.

The search first assigned lanes to matches, limiting each bowler to one or two visits per lane pair. For 36 bowlers a second search then assigned the two-way matches to weeks, requiring one appearance per bowler and one or two matches per lane pair each week. Infeasible lane assignments were excluded and the search repeated. The final files can be checked directly from the repository root.

```sh
python3 hybrid/verify.py hybrid/files/v28_6-0-7.json hybrid/files/v36_3-1-10.json
```

## Proven limits

- **12:** at most one 4-way week. Two 4-way weeks on 12 bowlers always repeat a couple, because a foursome in week 2 takes two bowlers from one of week 1's three groups. So 5 weeks is the shortest possible. Also, 12 can't be 3-way with a single 2-way week (NKTS(12) doesn't exist). Every other mix for 12 is in the table.
- **14 in 5 weeks (1×2-way + 4×4-way): impossible** (z3, `tools/mixed/sat_p0.py`).
- **16, 7 weeks (4 four-way + 3 two-way):** the four 4-way weeks are forced to be AG(2,4). z3 shows 3 bowlers off is the best possible.
- **19 in 7 weeks (3×3-way + 4×4-way): impossible.** Computer-assisted: z3 shows every bowler is in at most one foursome of the 4-way weeks, which forces a 3×4 grid, and the remaining cases are unsat. The chain is in the `tools/mixed/sat19.py` docstring.
- **20:** six 4-way weeks with no repeat is impossible (social golfer 5-4-6), so 9 weeks is the shortest possible with uniform weeks. Mixed weeks reach 8, which is [the shortest possible](../contrib/mixed-weeks-2026-12-13/b-hybrid-12-24/README.md). 1×2-way + 6×4-way is a known exception in the literature.
- **24, 8 weeks (7 four-way + 1 three-way):** each lane pair gets 3 + 4x visits, never the 24 that exact lanes need. So at least 1 bowler is off (one bowler on the two busiest lane pairs 4 times each could absorb it). The [unrestricted minimum](tools/uniform/check017/packing24/README.md#all-seven-week-packings-and-the-lane-optimum) is 11 off. The published groups alone require 12 off.
- **24, nine uniform weeks.** The [packing enumeration](tools/uniform/check017/packing24/README.md) rules out 1/2/6 and 2/0/7. The remaining mix, 0/4/5, has [exact lanes](files/v24_0-4-5.json).
- **36, 12 weeks (11 four-way + 1 three-way):** the same argument (3 + 4x is never 36), so at least 1 off. Best found: 19.
- **30 and 40:** no uniform hybrid fits in 14 weeks.
- The literature (`LITERATURE.md`) covers uniform hybrids with two formats; see Rees 1987, Dinitz–Ling–Danziger 2009 and Schuster 2009/2013. Explicit 24-bowler designs are printed in Schuster 2009 and Schuster–Ge 2010. Nothing published covers mixed weeks, the same mix for every bowler, or lane balance in any hybrid.

## Open (not found, not proven impossible)

- **Uniform lanes.** Seek better lanes for the 36-bowler files that are not exact.
- **37:** 0/12/4 in 16 weeks has not been found.
- **Mixed, only 3-way and 4-way groups:** 31 in 11 weeks (0/3/8). Any symmetry group of more than three elements is ruled out ([cases](../contrib/issues-2026-12-22/23-hybrid-25-31/README.md)).
- **Other mixed options not found:** 26 1/0/8, 34 3/3/8 and 38 1/3/10. (27 0/1/8 and 39 0/1/12 were found by Astra: delete one bowler from the 28- or 40-bowler one-meeting fours round. The same trick gives a hybrid for v − 1 whenever a one-meeting fours round on v exists; these are the library's `4way/v{v}_vacant` files seen as hybrids, and `v15_0-1-4_mixed` is the same idea for 16.) 26 1/9/2 was found on 22 December 2026 ([method](../contrib/issues-2026-12-22/24-hybrid-26/README.md)).

## Practical caveats

- In a mixed week some bowlers play 1 opponent, others 2 or 3. Format fairness evens this out over the season, but week-by-week points aren't comparable across groups of different sizes.
- Several mixed files have a lot of 2-way matches in one week, so they need wrapped lane pairs to stay lane-exact. For 29 and 35 the wrap counts are the minimum those weeks allow at their lane-pair counts (`tools/mixed/lanes_anneal.py`). No-wrap versions on more lane pairs are in `tools/mixed/raw/nowrap/` (29 on 11).
- In a λ = 1 round the couple counts after any week are 0 or 1, so a season stopped early is as even as it can be (prefix spread 1).

## Files

- `verify.py`: the checker (`python3 verify.py`).
- `profiles.py`: which format mixes are possible for each size, by counting.
- `files/`: the schedules.
- `tools/uniform/`, `tools/mixed/`: the search code.
- `LITERATURE.md`: the literature check. Citations checked on 22 December 2026; one claim is still marked (snippet).
