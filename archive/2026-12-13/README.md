# Schedules replaced on 13 December 2026

None of these schedules were in use, so they were replaced in place. The files here are the versions they replaced, kept unchanged. Each row names the current file and says what is better about it.

## What changed

Every couple still meets as often as before, lane pairs are as even over the season as before, and positions are still balanced. The changes are:

- **Same lane pair two weeks running.** Lanes and week order were re-laid (`tools/polish/`) so bowlers move to a new lane pair more often. Over the library this fell from 11,145 bowler-weeks to 4,229. Weeks only move within an oil pattern, so the patterns keep their groups and no couple meets twice on one pattern.
- **Lane balance within each oil pattern.** For trios on 12, 24, 30 and 36 bowlers, the patterns keep the same groups with lanes closer to even inside each pattern (`contrib/pattern-lanes-2026-12-13/trios`). For 20 bowlers in fours there is a new design (`contrib/pattern-lanes-2026-12-13/fours`). For 36 in fours, the weeks of the former `4way/v36_even` (same four patterns, no repeated foursomes) are now `4way/v36_oil`. "Lane excess per pattern" below counts, over every bowler, lane pair and pattern, the visits above or below the even share; 0 would be perfect.
- **Groups repeated in round 2.** Two-round files now take round 1 from the current one-round file, unchanged, and round 2 renamed so fewer groups bowl together again. All main two-round files now have none.
- **Removed:** `4way/v20_even` and `4way/v36_even`. The oil file at each size is now at least as good on every count, including the stopping-early spread of 2.

## What got worse, and what was left alone

- **Oil patterns in four main two-round files.** Re-laying round 1 changes where its clash-free runs end, so the fewest patterns for the whole two rounds went up in `3w18-x2` (10 → 12), `3w30-x2` (18 → 21), `4w20-x2` (30 → 31) and `4w24-x2` (16 → 22). It went down in `3w24-x2` (18 → 15) and `3w36-x2` (24 → 20). Leagues that change oil pattern should use the `-oil-x2` files, which keep their counts.
- **Positions during the season** in `3w12-x2`, `4w12-x2`, `4w20-x2` and `4w32-x2`: each bowler's position counts now stay within 2 of even after every week, not within 1 (no round 2 within 1 was found with round 1 fixed). Season totals are still even. Most other two-round files improved here: in `3w36-x2` the worst gap was 7, now 2.
- **`3w36-oil-x2`** keeps its own round 1, which is the earlier `3way/v36_oil` (archived here), not the current one. No second round with exact lanes was found for the current `v36_oil`: three bowlers always ended one visit short on one lane pair. Its lanes and week order were re-laid within its patterns.
- **Not changed:** `4w16` and `4w12-oil` (no improvement without making lanes worse); `hy24-0-1-7`, `hy24-0-1-7-mixed`, `hy36-0-1-11`, `hy36-1-2-10-mixed` and `as24-0-1-7` (more bowlers would end off-balance); `as24-1-2-6` and `as24-2-0-7` (tied to the published 24-bowler paper and to `hybrid/asymmetric/v24.md`); `hy36-3-1-10` (its README text names particular weeks).
- **Walking** between lane pairs was only a tie-break for league schedules, since league nights are a week apart. The average move is about 1% longer.

Qualifying draws have their own archive: [qualifying/archive](../../qualifying/archive/README.md).

## Files

| Schedule | Archived file | Current file | What is better |
|---|---|---|---|
| `3w12` | [3way/v12](3way/v12.toml) | [3way/v12](../../3way/v12.toml) | same lane next week 22 → 10; lane excess per pattern 66 → 40 |
| `3w12-vacant` | [3way/v12_vacant](3way/v12_vacant.toml) | [3way/v12_vacant](../../3way/v12_vacant.toml) | same lane next week 19 → 8 |
| `3w12-x2` | [3way/v12_x2](3way/v12_x2.toml) | [3way/v12_x2](../../3way/v12_x2.toml) | same lane next week 45 → 13; lane excess per pattern 132 → 64; repeated groups 7 → 6 |
| `3w15` | [3way/v15](3way/v15.toml) | [3way/v15](../../3way/v15.toml) | same lane next week 5 → 1 |
| `3w15-vacant` | [3way/v15_vacant](3way/v15_vacant.toml) | [3way/v15_vacant](../../3way/v15_vacant.toml) | same lane next week 8 → 0 |
| `3w18` | [3way/v18](3way/v18.toml) | [3way/v18](../../3way/v18.toml) | same lane next week 32 → 12 |
| `3w18-oil` | [3way/v18_oil](3way/v18_oil.toml) | [3way/v18_oil](../../3way/v18_oil.toml) | same lane next week 33 → 15 |
| `3w18-oil-x2` | [3way/v18_oil_x2](3way/v18_oil_x2.toml) | [3way/v18_oil_x2](../../3way/v18_oil_x2.toml) | same lane next week 66 → 46; lane excess per pattern 162 → 128 |
| `3w18-vacant` | [3way/v18_vacant](3way/v18_vacant.toml) | [3way/v18_vacant](../../3way/v18_vacant.toml) | same lane next week 32 → 11 |
| `3w18-x2` | [3way/v18_x2](3way/v18_x2.toml) | [3way/v18_x2](../../3way/v18_x2.toml) | same lane next week 64 → 31; repeated groups 3 → 0 |
| `3w21` | [3way/v21](3way/v21.toml) | [3way/v21](../../3way/v21.toml) | same lane next week 12 → 1 |
| `3w21-vacant` | [3way/v21_vacant](3way/v21_vacant.toml) | [3way/v21_vacant](../../3way/v21_vacant.toml) | same lane next week 8 → 1 |
| `3w24` | [3way/v24](3way/v24.toml) | [3way/v24](../../3way/v24.toml) | same lane next week 56 → 3 |
| `3w24-oil` | [3way/v24_oil](3way/v24_oil.toml) | [3way/v24_oil](../../3way/v24_oil.toml) | same lane next week 45 → 2; lane excess per pattern 85 → 24 |
| `3w24-oil-x2` | [3way/v24_oil_x2](3way/v24_oil_x2.toml) | [3way/v24_oil_x2](../../3way/v24_oil_x2.toml) | same lane next week 95 → 19; lane excess per pattern 283 → 199; repeated groups 28 → 19 |
| `3w24-vacant` | [3way/v24_vacant](3way/v24_vacant.toml) | [3way/v24_vacant](../../3way/v24_vacant.toml) | same lane next week 52 → 1 |
| `3w24-x2` | [3way/v24_x2](3way/v24_x2.toml) | [3way/v24_x2](../../3way/v24_x2.toml) | same lane next week 104 → 15; lane excess per pattern 167 → 108; repeated groups 27 → 7; oil patterns 18 → 15 |
| `3w27` | [3way/v27](3way/v27.toml) | [3way/v27](../../3way/v27.toml) | same lane next week 15 → 0 |
| `3w27-vacant` | [3way/v27_vacant](3way/v27_vacant.toml) | [3way/v27_vacant](../../3way/v27_vacant.toml) | same lane next week 15 → 0 |
| `3w30` | [3way/v30](3way/v30.toml) | [3way/v30](../../3way/v30.toml) | same lane next week 80 → 1 |
| `3w30-oil` | [3way/v30_oil](3way/v30_oil.toml) | [3way/v30_oil](../../3way/v30_oil.toml) | same lane next week 72 → 5; lane excess per pattern 245 → 80 |
| `3w30-oil-x2` | [3way/v30_oil_x2](3way/v30_oil_x2.toml) | [3way/v30_oil_x2](../../3way/v30_oil_x2.toml) | same lane next week 145 → 30; lane excess per pattern 514 → 339; repeated groups 15 → 12 |
| `3w30-vacant` | [3way/v30_vacant](3way/v30_vacant.toml) | [3way/v30_vacant](../../3way/v30_vacant.toml) | same lane next week 78 → 0 |
| `3w30-x2` | [3way/v30_x2](3way/v30_x2.toml) | [3way/v30_x2](../../3way/v30_x2.toml) | same lane next week 149 → 36; lane excess per pattern 326 → 217; repeated groups 22 → 0; oil patterns 18 → 21 |
| `3w33` | [3way/v33](3way/v33.toml) | [3way/v33](../../3way/v33.toml) | same lane next week 14 → 1 |
| `3w33-vacant` | [3way/v33_vacant](3way/v33_vacant.toml) | [3way/v33_vacant](../../3way/v33_vacant.toml) | same lane next week 14 → 1 |
| `3w36` | [3way/v36](3way/v36.toml) | [3way/v36](../../3way/v36.toml) | same lane next week 61 → 0 |
| `3w36-oil` | [3way/v36_oil](3way/v36_oil.toml) | [3way/v36_oil](../../3way/v36_oil.toml) | same lane next week 77 → 17; lane excess per pattern 304 → 200 |
| `3w36-oil-x2` | [3way/v36_oil_x2](3way/v36_oil_x2.toml) | [3way/v36_oil_x2](../../3way/v36_oil_x2.toml) | same lane next week 288 → 55 |
| `3w36-vacant` | [3way/v36_vacant](3way/v36_vacant.toml) | [3way/v36_vacant](../../3way/v36_vacant.toml) | same lane next week 61 → 2 |
| `3w36-x2` | [3way/v36_x2](3way/v36_x2.toml) | [3way/v36_x2](../../3way/v36_x2.toml) | same lane next week 130 → 26; lane excess per pattern 392 → 301; repeated groups 32 → 0; oil patterns 24 → 20 |
| `3w39` | [3way/v39](3way/v39.toml) | [3way/v39](../../3way/v39.toml) | same lane next week 21 → 0 |
| `3w39-vacant` | [3way/v39_vacant](3way/v39_vacant.toml) | [3way/v39_vacant](../../3way/v39_vacant.toml) | same lane next week 19 → 0 |
| `4w12` | [4way/v12](4way/v12.toml) | [4way/v12](../../4way/v12.toml) | same lane next week 30 → 27 |
| `4w12-vacant` | [4way/v12_vacant](4way/v12_vacant.toml) | [4way/v12_vacant](../../4way/v12_vacant.toml) | same lane next week 30 → 30 |
| `4w12-x2` | [4way/v12_x2](4way/v12_x2.toml) | [4way/v12_x2](../../4way/v12_x2.toml) | same lane next week 66 → 57; repeated groups 2 → 0 |
| `4w20` | [4way/v20](4way/v20.toml) | [4way/v20](../../4way/v20.toml) | now the `4w20-oil` weeks: same lane next week 58 → 21; spread 3 → 2; couples meeting in consecutive weeks 43 → 11 |
| `4w20-even` | [4way/v20_even](4way/v20_even.toml) | [4way/v20_oil](../../4way/v20_oil.toml) | same lane next week 66 → 21; lane excess per pattern 120 (oil version) |
| `4w20-oil` | [4way/v20_oil](4way/v20_oil.toml) | [4way/v20_oil](../../4way/v20_oil.toml) | same lane next week 75 → 21; lane excess per pattern 220 → 120 |
| `4w20-oil-x2` | (new) | [4way/v20_oil_x2](../../4way/v20_oil_x2.toml) | new on 13 December: two rounds, 8 patterns (optimal), no group repeated from round 1 |
| `4w20-vacant` | [4way/v20_vacant](4way/v20_vacant.toml) | [4way/v20_vacant](../../4way/v20_vacant.toml) | rebuilt from the new `4w20`: same lane next week 56 → 21; spread 3 → 2 |
| `4w20-x2` | [4way/v20_x2](4way/v20_x2.toml) | [4way/v20_x2](../../4way/v20_x2.toml) | round 1 the new `4w20`, round 2 renamed: same lane next week 120 → 36; spread 3 → 2; oil patterns over two rounds 30 → 8 (optimal); same as the new `4w20-oil-x2` |
| `4w24` | [4way/v24](4way/v24.toml) | [4way/v24](../../4way/v24.toml) | same lane next week 80 → 14 |
| `4w24-even` | [4way/v24_even](4way/v24_even.toml) | [4way/v24_even](../../4way/v24_even.toml) | same lane next week 32 → 10 |
| `4w24-oil` | [4way/v24_oil](4way/v24_oil.toml) | [4way/v24_oil](../../4way/v24_oil.toml) | same lane next week 70 → 32 |
| `4w24-oil-x2` | [4way/v24_oil_x2](4way/v24_oil_x2.toml) | [4way/v24_oil_x2](../../4way/v24_oil_x2.toml) | same lane next week 144 → 65; lane excess per pattern 612 → 596 |
| `4w24-vacant` | [4way/v24_vacant](4way/v24_vacant.toml) | [4way/v24_vacant](../../4way/v24_vacant.toml) | same lane next week 78 → 12 |
| `4w24-x2` | [4way/v24_x2](4way/v24_x2.toml) | [4way/v24_x2](../../4way/v24_x2.toml) | same lane next week 156 → 47; lane excess per pattern 370 → 299; oil patterns 16 → 22 |
| `4w28` | [4way/v28](4way/v28.toml) | [4way/v28](../../4way/v28.toml) | same lane next week 11 → 7 |
| `4w28-vacant` | [4way/v28_vacant](4way/v28_vacant.toml) | [4way/v28_vacant](../../4way/v28_vacant.toml) | same lane next week 6 → 6 |
| `4w32` | [4way/v32](4way/v32.toml) | [4way/v32](../../4way/v32.toml) | same lane next week 112 → 58 |
| `4w32-oil` | [4way/v32_oil](4way/v32_oil.toml) | [4way/v32_oil](../../4way/v32_oil.toml) | same lane next week 107 → 61 |
| `4w32-oil-x2` | [4way/v32_oil_x2](4way/v32_oil_x2.toml) | [4way/v32_oil_x2](../../4way/v32_oil_x2.toml) | same lane next week 218 → 120; lane excess per pattern 1078 → 1054 |
| `4w32-vacant` | [4way/v32_vacant](4way/v32_vacant.toml) | [4way/v32_vacant](../../4way/v32_vacant.toml) | same lane next week 111 → 58 |
| `4w32-x2` | [4way/v32_x2](4way/v32_x2.toml) | [4way/v32_x2](../../4way/v32_x2.toml) | same lane next week 230 → 114 |
| `4w36` | [4way/v36](4way/v36.toml) | [4way/v36](../../4way/v36.toml) | now the `4w36-oil` weeks: same lane next week 104 → 5; spread 3 → 2; couples meeting in consecutive weeks 74 → 9 |
| `4w36-even` | [4way/v36_even](4way/v36_even.toml) | [4way/v36_oil](../../4way/v36_oil.toml) | same lane next week 21 → 5; lane excess per pattern 216 (oil version) |
| `4w36-oil` | [4way/v36_oil](4way/v36_oil.toml) | [4way/v36_oil](../../4way/v36_oil.toml) | same lane next week 126 → 5; lane excess per pattern 684 → 216; repeated groups 72 → 0 |
| `4w36-oil-x2` | [4way/v36_oil_x2](4way/v36_oil_x2.toml) | [4way/v36_oil_x2](../../4way/v36_oil_x2.toml) | same lane next week 256 → 10; lane excess per pattern 1368 → 432; repeated groups 144 → 0 |
| `4w36-vacant` | [4way/v36_vacant](4way/v36_vacant.toml) | [4way/v36_vacant](../../4way/v36_vacant.toml) | rebuilt from the new `4w36`: same lane next week 99 → 5; spread 3 → 2 |
| `4w36-x2` | [4way/v36_x2](4way/v36_x2.toml) | [4way/v36_x2](../../4way/v36_x2.toml) | now the same as `4w36-oil-x2`: same lane next week 233 → 10; spread 3 → 2; oil patterns over two rounds 30 → 8; repeated foursomes 72 → 0 |
| `4w40` | [4way/v40](4way/v40.toml) | [4way/v40](../../4way/v40.toml) | same lane next week 13 → 0 |
| `4w40-vacant` | [4way/v40_vacant](4way/v40_vacant.toml) | [4way/v40_vacant](../../4way/v40_vacant.toml) | same lane next week 13 → 0 |
| `hy11-4-3-0` | [hybrid/files/v11_4-3-0_mixed](hybrid/files/v11_4-3-0_mixed.json) | [hybrid/files/v11_4-3-0_mixed](../../hybrid/files/v11_4-3-0_mixed.json) | same lane next week 8 → 0 |
| `hy12-0-8-2-x2` | [hybrid/seasons/v12_10w_0-8-2](hybrid/seasons/v12_10w_0-8-2.json) | [hybrid/seasons/v12_10w_0-8-2](../../hybrid/seasons/v12_10w_0-8-2.json) | same lane next week 8 → 7 |
| `hy12-2-3-1` | [hybrid/files/v12_2-3-1](hybrid/files/v12_2-3-1.json) | [hybrid/files/v12_2-3-1](../../hybrid/files/v12_2-3-1.json) | same lane next week 8 → 7 |
| `hy12-3-4-0` | [hybrid/files/v12_3-4-0](hybrid/files/v12_3-4-0.json) | [hybrid/files/v12_3-4-0](../../hybrid/files/v12_3-4-0.json) | same lane next week 16 → 9 |
| `hy12-4-2-1` | [hybrid/files/v12_4-2-1](hybrid/files/v12_4-2-1.json) | [hybrid/files/v12_4-2-1](../../hybrid/files/v12_4-2-1.json) | same lane next week 11 → 5 |
| `hy12-5-3-0` | [hybrid/files/v12_5-3-0](hybrid/files/v12_5-3-0.json) | [hybrid/files/v12_5-3-0](../../hybrid/files/v12_5-3-0.json) | same lane next week 6 → 4 |
| `hy12-6-1-1` | [hybrid/files/v12_6-1-1](hybrid/files/v12_6-1-1.json) | [hybrid/files/v12_6-1-1](../../hybrid/files/v12_6-1-1.json) | same lane next week 10 → 5 |
| `hy12-7-2-0` | [hybrid/files/v12_7-2-0](hybrid/files/v12_7-2-0.json) | [hybrid/files/v12_7-2-0](../../hybrid/files/v12_7-2-0.json) | same lane next week 15 → 4 |
| `hy12-8-0-1` | [hybrid/files/v12_8-0-1](hybrid/files/v12_8-0-1.json) | [hybrid/files/v12_8-0-1](../../hybrid/files/v12_8-0-1.json) | same lane next week 31 → 10 |
| `hy12-9-1-0` | [hybrid/files/v12_9-1-0](hybrid/files/v12_9-1-0.json) | [hybrid/files/v12_9-1-0](../../hybrid/files/v12_9-1-0.json) | same lane next week 17 → 9 |
| `hy13-6-3-0` | [hybrid/files/v13_6-3-0_mixed](hybrid/files/v13_6-3-0_mixed.json) | [hybrid/files/v13_6-3-0_mixed](../../hybrid/files/v13_6-3-0_mixed.json) | same lane next week 8 → 0 |
| `hy14-1-6-0` | [hybrid/files/v14_1-6-0_mixed](hybrid/files/v14_1-6-0_mixed.json) | [hybrid/files/v14_1-6-0_mixed](../../hybrid/files/v14_1-6-0_mixed.json) | same lane next week 15 → 1 |
| `hy14-2-3-6-x2` | [hybrid/seasons/v14_11w_2-3-6](hybrid/seasons/v14_11w_2-3-6.json) | [hybrid/seasons/v14_11w_2-3-6](../../hybrid/seasons/v14_11w_2-3-6.json) | same lane next week 27 → 23 |
| `hy14-7-0-2` | [hybrid/files/v14_7-0-2_mixed](hybrid/files/v14_7-0-2_mixed.json) | [hybrid/files/v14_7-0-2_mixed](../../hybrid/files/v14_7-0-2_mixed.json) | same lane next week 4 → 0 |
| `hy15-0-3-12-x3` | [hybrid/seasons/v15_15w_0-3-12](hybrid/seasons/v15_15w_0-3-12.json) | [hybrid/seasons/v15_15w_0-3-12](../../hybrid/seasons/v15_15w_0-3-12.json) | same lane next week 50 → 38 |
| `hy15-4-5-0` | [hybrid/files/v15_4-5-0_mixed](hybrid/files/v15_4-5-0_mixed.json) | [hybrid/files/v15_4-5-0_mixed](../../hybrid/files/v15_4-5-0_mixed.json) | same lane next week 5 → 0 |
| `hy16-0-0-15-x3` | [hybrid/seasons/v16_15w_0-0-15](hybrid/seasons/v16_15w_0-0-15.json) | [hybrid/seasons/v16_15w_0-0-15](../../hybrid/seasons/v16_15w_0-0-15.json) | same lane next week 50 → 50 |
| `hy16-0-3-3` | [hybrid/files/v16_0-3-3_mixed](hybrid/files/v16_0-3-3_mixed.json) | [hybrid/files/v16_0-3-3_mixed](../../hybrid/files/v16_0-3-3_mixed.json) | same lane next week 3 → 3 |
| `hy16-12-0-1` | [hybrid/files/v16_12-0-1](hybrid/files/v16_12-0-1.json) | [hybrid/files/v16_12-0-1](../../hybrid/files/v16_12-0-1.json) | same lane next week 42 → 13 |
| `hy16-3-0-4` | [hybrid/files/v16_3-0-4](hybrid/files/v16_3-0-4.json) | [hybrid/files/v16_3-0-4](../../hybrid/files/v16_3-0-4.json) | same lane next week 22 → 17 |
| `hy16-6-0-3` | [hybrid/files/v16_6-0-3](hybrid/files/v16_6-0-3.json) | [hybrid/files/v16_6-0-3](../../hybrid/files/v16_6-0-3.json) | same lane next week 24 → 14 |
| `hy16-9-0-2` | [hybrid/files/v16_9-0-2](hybrid/files/v16_9-0-2.json) | [hybrid/files/v16_9-0-2](../../hybrid/files/v16_9-0-2.json) | same lane next week 34 → 15 |
| `hy17-4-6-0` | [hybrid/files/v17_4-6-0_mixed](hybrid/files/v17_4-6-0_mixed.json) | [hybrid/files/v17_4-6-0_mixed](../../hybrid/files/v17_4-6-0_mixed.json) | same lane next week 9 → 0 |
| `hy18-1-5-2` | [hybrid/files/v18_1-5-2_mixed](hybrid/files/v18_1-5-2_mixed.json) | [hybrid/files/v18_1-5-2_mixed](../../hybrid/files/v18_1-5-2_mixed.json) | same lane next week 8 → 1 |
| `hy18-1-8-0` | [hybrid/files/v18_1-8-0](hybrid/files/v18_1-8-0.json) | [hybrid/files/v18_1-8-0](../../hybrid/files/v18_1-8-0.json) | same lane next week 14 → 2 |
| `hy18-11-3-0` | [hybrid/files/v18_11-3-0](hybrid/files/v18_11-3-0.json) | [hybrid/files/v18_11-3-0](../../hybrid/files/v18_11-3-0.json) | same lane next week 23 → 5 |
| `hy18-2-10-4-x2` | [hybrid/seasons/v18_16w_2-10-4](hybrid/seasons/v18_16w_2-10-4.json) | [hybrid/seasons/v18_16w_2-10-4](../../hybrid/seasons/v18_16w_2-10-4.json) | same lane next week 18 → 6 |
| `hy18-2-16-0-x2` | [hybrid/seasons/v18_18w_2-16-0](hybrid/seasons/v18_18w_2-16-0.json) | [hybrid/seasons/v18_18w_2-16-0](../../hybrid/seasons/v18_18w_2-16-0.json) | same lane next week 44 → 18 |
| `hy18-3-1-4` | [hybrid/files/v18_3-1-4_mixed](hybrid/files/v18_3-1-4_mixed.json) | [hybrid/files/v18_3-1-4_mixed](../../hybrid/files/v18_3-1-4_mixed.json) | same lane next week 11 → 8 |
| `hy18-3-15-6-x3` | [hybrid/seasons/v18_24w_3-15-6](hybrid/seasons/v18_24w_3-15-6.json) | [hybrid/seasons/v18_24w_3-15-6](../../hybrid/seasons/v18_24w_3-15-6.json) | same lane next week 58 → 32 |
| `hy18-3-24-0-x3` | [hybrid/seasons/v18_27w_3-24-0](hybrid/seasons/v18_27w_3-24-0.json) | [hybrid/seasons/v18_27w_3-24-0](../../hybrid/seasons/v18_27w_3-24-0.json) | same lane next week 43 → 12 |
| `hy18-3-7-0` | [hybrid/files/v18_3-7-0](hybrid/files/v18_3-7-0.json) | [hybrid/files/v18_3-7-0](../../hybrid/files/v18_3-7-0.json) | same lane next week 14 → 4 |
| `hy18-5-6-0` | [hybrid/files/v18_5-6-0](hybrid/files/v18_5-6-0.json) | [hybrid/files/v18_5-6-0](../../hybrid/files/v18_5-6-0.json) | same lane next week 11 → 5 |
| `hy18-6-2-8-x2` | [hybrid/seasons/v18_16w_6-2-8](hybrid/seasons/v18_16w_6-2-8.json) | [hybrid/seasons/v18_16w_6-2-8](../../hybrid/seasons/v18_16w_6-2-8.json) | same lane next week 23 → 19 |
| `hy18-7-5-0` | [hybrid/files/v18_7-5-0](hybrid/files/v18_7-5-0.json) | [hybrid/files/v18_7-5-0](../../hybrid/files/v18_7-5-0.json) | same lane next week 16 → 6 |
| `hy18-7-5-0-mixed` | [hybrid/files/v18_7-5-0_mixed](hybrid/files/v18_7-5-0_mixed.json) | [hybrid/files/v18_7-5-0_mixed](../../hybrid/files/v18_7-5-0_mixed.json) | same lane next week 17 → 8 |
| `hy18-9-3-12-x3` | [hybrid/seasons/v18_24w_9-3-12](hybrid/seasons/v18_24w_9-3-12.json) | [hybrid/seasons/v18_24w_9-3-12](../../hybrid/seasons/v18_24w_9-3-12.json) | same lane next week 35 → 28 |
| `hy18-9-4-0` | [hybrid/files/v18_9-4-0](hybrid/files/v18_9-4-0.json) | [hybrid/files/v18_9-4-0](../../hybrid/files/v18_9-4-0.json) | same lane next week 24 → 7 |
| `hy19-6-6-0` | [hybrid/files/v19_6-6-0_mixed](hybrid/files/v19_6-6-0_mixed.json) | [hybrid/files/v19_6-6-0_mixed](../../hybrid/files/v19_6-6-0_mixed.json) | same lane next week 9 → 0 |
| `hy20-1-3-4` | [hybrid/files/v20_1-3-4_mixed](hybrid/files/v20_1-3-4_mixed.json) | [hybrid/files/v20_1-3-4_mixed](../../hybrid/files/v20_1-3-4_mixed.json) | same lane next week 5 → 1 |
| `hy20-10-0-3` | [hybrid/files/v20_10-0-3](hybrid/files/v20_10-0-3.json) | [hybrid/files/v20_10-0-3](../../hybrid/files/v20_10-0-3.json) | same lane next week 32 → 14 |
| `hy20-12-0-15-x3` | [hybrid/seasons/v20_27w_12-0-15](hybrid/seasons/v20_27w_12-0-15.json) | [hybrid/seasons/v20_27w_12-0-15](../../hybrid/seasons/v20_27w_12-0-15.json) | same lane next week 74 → 48 |
| `hy20-2-6-8-x2` | [hybrid/seasons/v20_16w_2-6-8](hybrid/seasons/v20_16w_2-6-8.json) | [hybrid/seasons/v20_16w_2-6-8](../../hybrid/seasons/v20_16w_2-6-8.json) | same lane next week 24 → 14 |
| `hy20-3-9-12-x3` | [hybrid/seasons/v20_24w_3-9-12](hybrid/seasons/v20_24w_3-9-12.json) | [hybrid/seasons/v20_24w_3-9-12](../../hybrid/seasons/v20_24w_3-9-12.json) | same lane next week 56 → 42 |
| `hy20-4-0-5` | [hybrid/files/v20_4-0-5](hybrid/files/v20_4-0-5.json) | [hybrid/files/v20_4-0-5](../../hybrid/files/v20_4-0-5.json) | same lane next week 21 → 14 |
| `hy20-7-0-4` | [hybrid/files/v20_7-0-4](hybrid/files/v20_7-0-4.json) | [hybrid/files/v20_7-0-4](../../hybrid/files/v20_7-0-4.json) | same lane next week 30 → 12 |
| `hy20-8-0-10-x2` | [hybrid/seasons/v20_18w_8-0-10](hybrid/seasons/v20_18w_8-0-10.json) | [hybrid/seasons/v20_18w_8-0-10](../../hybrid/seasons/v20_18w_8-0-10.json) | same lane next week 49 → 31 |
| `hy21-0-12-12-x3` | [hybrid/seasons/v21_24w_0-12-12](hybrid/seasons/v21_24w_0-12-12.json) | [hybrid/seasons/v21_24w_0-12-12](../../hybrid/seasons/v21_24w_0-12-12.json) | same lane next week 16 → 0 |
| `hy21-0-4-4` | [hybrid/files/v21_0-4-4_mixed](hybrid/files/v21_0-4-4_mixed.json) | [hybrid/files/v21_0-4-4_mixed](../../hybrid/files/v21_0-4-4_mixed.json) | same lane next week 3 → 0 |
| `hy21-0-8-8-x2` | [hybrid/seasons/v21_16w_0-8-8](hybrid/seasons/v21_16w_0-8-8.json) | [hybrid/seasons/v21_16w_0-8-8](../../hybrid/seasons/v21_16w_0-8-8.json) | same lane next week 9 → 0 |
| `hy21-2-3-4` | [hybrid/files/v21_2-3-4_mixed](hybrid/files/v21_2-3-4_mixed.json) | [hybrid/files/v21_2-3-4_mixed](../../hybrid/files/v21_2-3-4_mixed.json) | same lane next week 8 → 1 |
| `hy21-6-7-0` | [hybrid/files/v21_6-7-0_mixed](hybrid/files/v21_6-7-0_mixed.json) | [hybrid/files/v21_6-7-0_mixed](../../hybrid/files/v21_6-7-0_mixed.json) | same lane next week 5 → 0 |
| `hy22-3-0-6` | [hybrid/files/v22_3-0-6_mixed](hybrid/files/v22_3-0-6_mixed.json) | [hybrid/files/v22_3-0-6_mixed](../../hybrid/files/v22_3-0-6_mixed.json) | same lane next week 11 → 5 |
| `hy22-6-0-12-x2` | [hybrid/seasons/v22_18w_6-0-12](hybrid/seasons/v22_18w_6-0-12.json) | [hybrid/seasons/v22_18w_6-0-12](../../hybrid/seasons/v22_18w_6-0-12.json) | same lane next week 27 → 16 |
| `hy22-9-0-18-x3` | [hybrid/seasons/v22_27w_9-0-18](hybrid/seasons/v22_27w_9-0-18.json) | [hybrid/seasons/v22_27w_9-0-18](../../hybrid/seasons/v22_27w_9-0-18.json) | same lane next week 62 → 28 |
| `hy22-9-3-2` | [hybrid/files/v22_9-3-2_mixed](hybrid/files/v22_9-3-2_mixed.json) | [hybrid/files/v22_9-3-2_mixed](../../hybrid/files/v22_9-3-2_mixed.json) | same lane next week 18 → 0 |
| `hy23-12-9-12-x3` | [hybrid/seasons/v23_33w_12-9-12](hybrid/seasons/v23_33w_12-9-12.json) | [hybrid/seasons/v23_33w_12-9-12](../../hybrid/seasons/v23_33w_12-9-12.json) | same lane next week 24 → 15 |
| `hy23-4-3-4` | [hybrid/files/v23_4-3-4_mixed](hybrid/files/v23_4-3-4_mixed.json) | [hybrid/files/v23_4-3-4_mixed](../../hybrid/files/v23_4-3-4_mixed.json) | same lane next week 6 → 3 |
| `hy23-4-9-0` | [hybrid/files/v23_4-9-0_mixed](hybrid/files/v23_4-9-0_mixed.json) | [hybrid/files/v23_4-9-0_mixed](../../hybrid/files/v23_4-9-0_mixed.json) | same lane next week 9 → 0 |
| `hy23-8-6-8-x2` | [hybrid/seasons/v23_22w_8-6-8](hybrid/seasons/v23_22w_8-6-8.json) | [hybrid/seasons/v23_22w_8-6-8](../../hybrid/seasons/v23_22w_8-6-8.json) | same lane next week 14 → 9 |
| `hy24-0-10-1` | [hybrid/files/v24_0-10-1](hybrid/files/v24_0-10-1.json) | [hybrid/files/v24_0-10-1](../../hybrid/files/v24_0-10-1.json) | same lane next week 12 → 0 |
| `hy24-0-14-6-x2` | [hybrid/seasons/v24_20w_0-14-6](hybrid/seasons/v24_20w_0-14-6.json) | [hybrid/seasons/v24_20w_0-14-6](../../hybrid/seasons/v24_20w_0-14-6.json) | same lane next week 21 → 3 |
| `hy24-0-2-14-x2` | [hybrid/seasons/v24_16w_0-2-14](hybrid/seasons/v24_16w_0-2-14.json) | [hybrid/seasons/v24_16w_0-2-14](../../hybrid/seasons/v24_16w_0-2-14.json) | same lane next week 6 → 2 |
| `hy24-0-20-2-x2` | [hybrid/seasons/v24_22w_0-20-2](hybrid/seasons/v24_22w_0-20-2.json) | [hybrid/seasons/v24_22w_0-20-2](../../hybrid/seasons/v24_22w_0-20-2.json) | same lane next week 27 → 3 |
| `hy24-0-3-21-x3` | [hybrid/seasons/v24_24w_0-3-21](hybrid/seasons/v24_24w_0-3-21.json) | [hybrid/seasons/v24_24w_0-3-21](../../hybrid/seasons/v24_24w_0-3-21.json) | same lane next week 9 → 2 |
| `hy24-0-4-5` | [hybrid/files/v24_0-4-5](hybrid/files/v24_0-4-5.json) | [hybrid/files/v24_0-4-5](../../hybrid/files/v24_0-4-5.json) | same lane next week 7 → 0 |
| `hy24-0-5-12-x2` | [hybrid/seasons/v24_17w_0-5-12](hybrid/seasons/v24_17w_0-5-12.json) | [hybrid/seasons/v24_17w_0-5-12](../../hybrid/seasons/v24_17w_0-5-12.json) | same lane next week 20 → 1 |
| `hy24-0-7-3` | [hybrid/files/v24_0-7-3](hybrid/files/v24_0-7-3.json) | [hybrid/files/v24_0-7-3](../../hybrid/files/v24_0-7-3.json) | same lane next week 13 → 6 |
| `hy24-0-8-10-x2` | [hybrid/seasons/v24_18w_0-8-10](hybrid/seasons/v24_18w_0-8-10.json) | [hybrid/seasons/v24_18w_0-8-10](../../hybrid/seasons/v24_18w_0-8-10.json) | same lane next week 17 → 0 |
| `hy24-1-11-0` | [hybrid/files/v24_1-11-0](hybrid/files/v24_1-11-0.json) | [hybrid/files/v24_1-11-0](../../hybrid/files/v24_1-11-0.json) | same lane next week 18 → 0 |
| `hy24-1-5-4` | [hybrid/files/v24_1-5-4](hybrid/files/v24_1-5-4.json) | [hybrid/files/v24_1-5-4](../../hybrid/files/v24_1-5-4.json) | same lane next week 8 → 0 |
| `hy24-1-8-2` | [hybrid/files/v24_1-8-2](hybrid/files/v24_1-8-2.json) | [hybrid/files/v24_1-8-2](../../hybrid/files/v24_1-8-2.json) | same lane next week 16 → 3 |
| `hy24-2-0-7` | [hybrid/files/v24_2-0-7_mixed](hybrid/files/v24_2-0-7_mixed.json) | [hybrid/files/v24_2-0-7_mixed](../../hybrid/files/v24_2-0-7_mixed.json) | same lane next week 3 → 1 |
| `hy24-2-0-7-6lanes` | [hybrid/files/v24_2-0-7_mixed_6lanes](hybrid/files/v24_2-0-7_mixed_6lanes.json) | [hybrid/files/v24_2-0-7_mixed_6lanes](../../hybrid/files/v24_2-0-7_mixed_6lanes.json) | same lane next week 14 → 0 |
| `hy24-2-3-5` | [hybrid/files/v24_2-3-5](hybrid/files/v24_2-3-5.json) | [hybrid/files/v24_2-3-5](../../hybrid/files/v24_2-3-5.json) | same lane next week 9 → 4 |
| `hy24-2-6-3` | [hybrid/files/v24_2-6-3](hybrid/files/v24_2-6-3.json) | [hybrid/files/v24_2-6-3](../../hybrid/files/v24_2-6-3.json) | same lane next week 14 → 7 |
| `hy24-2-9-1` | [hybrid/files/v24_2-9-1](hybrid/files/v24_2-9-1.json) | [hybrid/files/v24_2-9-1](../../hybrid/files/v24_2-9-1.json) | same lane next week 18 → 4 |
| `hy24-3-1-6` | [hybrid/files/v24_3-1-6](hybrid/files/v24_3-1-6.json) | [hybrid/files/v24_3-1-6](../../hybrid/files/v24_3-1-6.json) | same lane next week 7 → 3 |
| `hy24-3-10-0` | [hybrid/files/v24_3-10-0](hybrid/files/v24_3-10-0.json) | [hybrid/files/v24_3-10-0](../../hybrid/files/v24_3-10-0.json) | same lane next week 15 → 3 |
| `hy24-3-4-4` | [hybrid/files/v24_3-4-4](hybrid/files/v24_3-4-4.json) | [hybrid/files/v24_3-4-4](../../hybrid/files/v24_3-4-4.json) | same lane next week 16 → 9 |
| `hy24-3-7-2` | [hybrid/files/v24_3-7-2](hybrid/files/v24_3-7-2.json) | [hybrid/files/v24_3-7-2](../../hybrid/files/v24_3-7-2.json) | same lane next week 22 → 8 |
| `hy24-4-0-14-x2` | [hybrid/seasons/v24_18w_4-0-14](hybrid/seasons/v24_18w_4-0-14.json) | [hybrid/seasons/v24_18w_4-0-14](../../hybrid/seasons/v24_18w_4-0-14.json) | same lane next week 10 → 3 |
| `hy24-4-2-5` | [hybrid/files/v24_4-2-5](hybrid/files/v24_4-2-5.json) | [hybrid/files/v24_4-2-5](../../hybrid/files/v24_4-2-5.json) | same lane next week 14 → 7 |
| `hy24-4-5-3` | [hybrid/files/v24_4-5-3](hybrid/files/v24_4-5-3.json) | [hybrid/files/v24_4-5-3](../../hybrid/files/v24_4-5-3.json) | same lane next week 17 → 6 |
| `hy24-4-8-1` | [hybrid/files/v24_4-8-1](hybrid/files/v24_4-8-1.json) | [hybrid/files/v24_4-8-1](../../hybrid/files/v24_4-8-1.json) | same lane next week 25 → 7 |
| `hy24-5-0-6` | [hybrid/files/v24_5-0-6](hybrid/files/v24_5-0-6.json) | [hybrid/files/v24_5-0-6](../../hybrid/files/v24_5-0-6.json) | same lane next week 17 → 8 |
| `hy24-5-3-4` | [hybrid/files/v24_5-3-4](hybrid/files/v24_5-3-4.json) | [hybrid/files/v24_5-3-4](../../hybrid/files/v24_5-3-4.json) | same lane next week 24 → 5 |
| `hy24-5-6-2` | [hybrid/files/v24_5-6-2](hybrid/files/v24_5-6-2.json) | [hybrid/files/v24_5-6-2](../../hybrid/files/v24_5-6-2.json) | same lane next week 14 → 7 |
| `hy24-5-9-0` | [hybrid/files/v24_5-9-0](hybrid/files/v24_5-9-0.json) | [hybrid/files/v24_5-9-0](../../hybrid/files/v24_5-9-0.json) | same lane next week 25 → 6 |
| `hy24-6-0-21-x3` | [hybrid/seasons/v24_27w_6-0-21](hybrid/seasons/v24_27w_6-0-21.json) | [hybrid/seasons/v24_27w_6-0-21](../../hybrid/seasons/v24_27w_6-0-21.json) | same lane next week 47 → 1 |
| `hy24-6-1-5` | [hybrid/files/v24_6-1-5](hybrid/files/v24_6-1-5.json) | [hybrid/files/v24_6-1-5](../../hybrid/files/v24_6-1-5.json) | same lane next week 16 → 4 |
| `hy24-6-4-3` | [hybrid/files/v24_6-4-3](hybrid/files/v24_6-4-3.json) | [hybrid/files/v24_6-4-3](../../hybrid/files/v24_6-4-3.json) | same lane next week 18 → 9 |
| `hy24-6-7-1` | [hybrid/files/v24_6-7-1](hybrid/files/v24_6-7-1.json) | [hybrid/files/v24_6-7-1](../../hybrid/files/v24_6-7-1.json) | same lane next week 19 → 4 |
| `hy24-7-2-4` | [hybrid/files/v24_7-2-4](hybrid/files/v24_7-2-4.json) | [hybrid/files/v24_7-2-4](../../hybrid/files/v24_7-2-4.json) | same lane next week 18 → 7 |
| `hy24-7-5-2` | [hybrid/files/v24_7-5-2](hybrid/files/v24_7-5-2.json) | [hybrid/files/v24_7-5-2](../../hybrid/files/v24_7-5-2.json) | same lane next week 26 → 7 |
| `hy24-8-0-5` | [hybrid/files/v24_8-0-5](hybrid/files/v24_8-0-5.json) | [hybrid/files/v24_8-0-5](../../hybrid/files/v24_8-0-5.json) | same lane next week 26 → 11 |
| `hy24-8-3-3` | [hybrid/files/v24_8-3-3](hybrid/files/v24_8-3-3.json) | [hybrid/files/v24_8-3-3](../../hybrid/files/v24_8-3-3.json) | same lane next week 18 → 4 |
| `hy24-9-1-4` | [hybrid/files/v24_9-1-4](hybrid/files/v24_9-1-4.json) | [hybrid/files/v24_9-1-4](../../hybrid/files/v24_9-1-4.json) | same lane next week 27 → 6 |
| `hy25-6-3-4` | [hybrid/files/v25_6-3-4_mixed](hybrid/files/v25_6-3-4_mixed.json) | [hybrid/files/v25_6-3-4_mixed](../../hybrid/files/v25_6-3-4_mixed.json) | same lane next week 17 → 11 |
| `hy26-1-12-0` | [hybrid/files/v26_1-12-0_mixed](hybrid/files/v26_1-12-0_mixed.json) | [hybrid/files/v26_1-12-0_mixed](../../hybrid/files/v26_1-12-0_mixed.json) | same lane next week 15 → 0 |
| `hy26-1-3-6` | [hybrid/files/v26_1-3-6_mixed](hybrid/files/v26_1-3-6_mixed.json) | [hybrid/files/v26_1-3-6_mixed](../../hybrid/files/v26_1-3-6_mixed.json) | same lane next week 3 → 0 |
| `hy26-1-3-6-8lanes` | [hybrid/files/v26_1-3-6_mixed_8lanes](hybrid/files/v26_1-3-6_mixed_8lanes.json) | [hybrid/files/v26_1-3-6_mixed_8lanes](../../hybrid/files/v26_1-3-6_mixed_8lanes.json) | same lane next week 10 → 1 |
| `hy26-1-6-4` | [hybrid/files/v26_1-6-4_mixed](hybrid/files/v26_1-6-4_mixed.json) | [hybrid/files/v26_1-6-4_mixed](../../hybrid/files/v26_1-6-4_mixed.json) | same lane next week 13 → 7 |
| `hy26-1-6-4-8lanes` | [hybrid/files/v26_1-6-4_mixed_8lanes](hybrid/files/v26_1-6-4_mixed_8lanes.json) | [hybrid/files/v26_1-6-4_mixed_8lanes](../../hybrid/files/v26_1-6-4_mixed_8lanes.json) | same lane next week 8 → 4 |
| `hy26-2-6-12-x2` | [hybrid/seasons/v26_20w_2-6-12](hybrid/seasons/v26_20w_2-6-12.json) | [hybrid/seasons/v26_20w_2-6-12](../../hybrid/seasons/v26_20w_2-6-12.json) | same lane next week 9 → 0 |
| `hy26-3-9-18-x3` | [hybrid/seasons/v26_30w_3-9-18](hybrid/seasons/v26_30w_3-9-18.json) | [hybrid/seasons/v26_30w_3-9-18](../../hybrid/seasons/v26_30w_3-9-18.json) | same lane next week 14 → 0 |
| `hy26-7-0-6` | [hybrid/files/v26_7-0-6_mixed](hybrid/files/v26_7-0-6_mixed.json) | [hybrid/files/v26_7-0-6_mixed](../../hybrid/files/v26_7-0-6_mixed.json) | same lane next week 13 → 0 |
| `hy26-7-0-6-7lanes` | [hybrid/files/v26_7-0-6_mixed_7lanes](hybrid/files/v26_7-0-6_mixed_7lanes.json) | [hybrid/files/v26_7-0-6_mixed_7lanes](../../hybrid/files/v26_7-0-6_mixed_7lanes.json) | same lane next week 16 → 3 |
| `hy26-7-3-4` | [hybrid/files/v26_7-3-4_mixed](hybrid/files/v26_7-3-4_mixed.json) | [hybrid/files/v26_7-3-4_mixed](../../hybrid/files/v26_7-3-4_mixed.json) | same lane next week 4 → 0 |
| `hy27-0-1-8` | [hybrid/files/v27_0-1-8_mixed](hybrid/files/v27_0-1-8_mixed.json) | [hybrid/files/v27_0-1-8_mixed](../../hybrid/files/v27_0-1-8_mixed.json) | same lane next week 11 → 6 |
| `hy27-0-3-24-x3` | [hybrid/seasons/v27_27w_0-3-24](hybrid/seasons/v27_27w_0-3-24.json) | [hybrid/seasons/v27_27w_0-3-24](../../hybrid/seasons/v27_27w_0-3-24.json) | same lane next week 22 → 19 |
| `hy27-6-4-4` | [hybrid/files/v27_6-4-4_mixed](hybrid/files/v27_6-4-4_mixed.json) | [hybrid/files/v27_6-4-4_mixed](../../hybrid/files/v27_6-4-4_mixed.json) | same lane next week 8 → 5 |
| `hy28-0-0-27-x3` | [hybrid/seasons/v28_27w_0-0-27](hybrid/seasons/v28_27w_0-0-27.json) | [hybrid/seasons/v28_27w_0-0-27](../../hybrid/seasons/v28_27w_0-0-27.json) | same lane next week 38 → 21 |
| `hy28-3-0-8` | [hybrid/files/v28_3-0-8](hybrid/files/v28_3-0-8.json) | [hybrid/files/v28_3-0-8](../../hybrid/files/v28_3-0-8.json) | same lane next week 20 → 12 |
| `hy28-6-0-7` | [hybrid/files/v28_6-0-7](hybrid/files/v28_6-0-7.json) | [hybrid/files/v28_6-0-7](../../hybrid/files/v28_6-0-7.json) | same lane next week 18 → 11 |
| `hy29-4-6-4` | [hybrid/files/v29_4-6-4_mixed](hybrid/files/v29_4-6-4_mixed.json) | [hybrid/files/v29_4-6-4_mixed](../../hybrid/files/v29_4-6-4_mixed.json) | same lane next week 19 → 9 |
| `hy29-8-12-8-x2` | [hybrid/seasons/v29_28w_8-12-8](hybrid/seasons/v29_28w_8-12-8.json) | [hybrid/seasons/v29_28w_8-12-8](../../hybrid/seasons/v29_28w_8-12-8.json) | same lane next week 33 → 17 |
| `hy30-1-14-0` | [hybrid/files/v30_1-14-0](hybrid/files/v30_1-14-0.json) | [hybrid/files/v30_1-14-0](../../hybrid/files/v30_1-14-0.json) | same lane next week 20 → 1 |
| `hy30-1-2-8` | [hybrid/files/v30_1-2-8_mixed](hybrid/files/v30_1-2-8_mixed.json) | [hybrid/files/v30_1-2-8_mixed](../../hybrid/files/v30_1-2-8_mixed.json) | same lane next week 17 → 4 |
| `hy30-1-2-8-9lanes` | [hybrid/files/v30_1-2-8_mixed_9lanes](hybrid/files/v30_1-2-8_mixed_9lanes.json) | [hybrid/files/v30_1-2-8_mixed_9lanes](../../hybrid/files/v30_1-2-8_mixed_9lanes.json) | same lane next week 13 → 4 |
| `hy30-2-4-16-x2` | [hybrid/seasons/v30_22w_2-4-16](hybrid/seasons/v30_22w_2-4-16.json) | [hybrid/seasons/v30_22w_2-4-16](../../hybrid/seasons/v30_22w_2-4-16.json) | same lane next week 41 → 10 |
| `hy30-3-6-24-x3` | [hybrid/seasons/v30_33w_3-6-24](hybrid/seasons/v30_33w_3-6-24.json) | [hybrid/seasons/v30_33w_3-6-24](../../hybrid/seasons/v30_33w_3-6-24.json) | same lane next week 60 → 17 |
| `hy31-6-6-4` | [hybrid/files/v31_6-6-4_mixed](hybrid/files/v31_6-6-4_mixed.json) | [hybrid/files/v31_6-6-4_mixed](../../hybrid/files/v31_6-6-4_mixed.json) | same lane next week 32 → 8 |
| `hy32-1-0-10` | [hybrid/files/v32_1-0-10](hybrid/files/v32_1-0-10.json) | [hybrid/files/v32_1-0-10](../../hybrid/files/v32_1-0-10.json) | same lane next week 18 → 4 |
| `hy32-2-0-20-x2` | [hybrid/seasons/v32_22w_2-0-20](hybrid/seasons/v32_22w_2-0-20.json) | [hybrid/seasons/v32_22w_2-0-20](../../hybrid/seasons/v32_22w_2-0-20.json) | same lane next week 37 → 10 |
| `hy32-3-0-30-x3` | [hybrid/seasons/v32_33w_3-0-30](hybrid/seasons/v32_33w_3-0-30.json) | [hybrid/seasons/v32_33w_3-0-30](../../hybrid/seasons/v32_33w_3-0-30.json) | same lane next week 59 → 15 |
| `hy32-4-0-9` | [hybrid/files/v32_4-0-9](hybrid/files/v32_4-0-9.json) | [hybrid/files/v32_4-0-9](../../hybrid/files/v32_4-0-9.json) | same lane next week 19 → 9 |
| `hy33-0-12-24-x3` | [hybrid/seasons/v33_36w_0-12-24](hybrid/seasons/v33_36w_0-12-24.json) | [hybrid/seasons/v33_36w_0-12-24](../../hybrid/seasons/v33_36w_0-12-24.json) | same lane next week 48 → 3 |
| `hy33-0-4-8` | [hybrid/files/v33_0-4-8_mixed](hybrid/files/v33_0-4-8_mixed.json) | [hybrid/files/v33_0-4-8_mixed](../../hybrid/files/v33_0-4-8_mixed.json) | same lane next week 14 → 1 |
| `hy33-0-8-16-x2` | [hybrid/seasons/v33_24w_0-8-16](hybrid/seasons/v33_24w_0-8-16.json) | [hybrid/seasons/v33_24w_0-8-16](../../hybrid/seasons/v33_24w_0-8-16.json) | same lane next week 32 → 4 |
| `hy33-4-2-8` | [hybrid/files/v33_4-2-8_mixed](hybrid/files/v33_4-2-8_mixed.json) | [hybrid/files/v33_4-2-8_mixed](../../hybrid/files/v33_4-2-8_mixed.json) | same lane next week 25 → 12 |
| `hy34-3-0-10` | [hybrid/files/v34_3-0-10_mixed](hybrid/files/v34_3-0-10_mixed.json) | [hybrid/files/v34_3-0-10_mixed](../../hybrid/files/v34_3-0-10_mixed.json) | same lane next week 18 → 3 |
| `hy34-3-0-10-9lanes` | [hybrid/files/v34_3-0-10_mixed_9lanes](hybrid/files/v34_3-0-10_mixed_9lanes.json) | [hybrid/files/v34_3-0-10_mixed_9lanes](../../hybrid/files/v34_3-0-10_mixed_9lanes.json) | same lane next week 34 → 6 |
| `hy34-3-12-2` | [hybrid/files/v34_3-12-2_mixed](hybrid/files/v34_3-12-2_mixed.json) | [hybrid/files/v34_3-12-2_mixed](../../hybrid/files/v34_3-12-2_mixed.json) | same lane next week 20 → 0 |
| `hy34-6-0-20-x2` | [hybrid/seasons/v34_26w_6-0-20](hybrid/seasons/v34_26w_6-0-20.json) | [hybrid/seasons/v34_26w_6-0-20](../../hybrid/seasons/v34_26w_6-0-20.json) | same lane next week 37 → 7 |
| `hy34-9-0-30-x3` | [hybrid/seasons/v34_39w_9-0-30](hybrid/seasons/v34_39w_9-0-30.json) | [hybrid/seasons/v34_39w_9-0-30](../../hybrid/seasons/v34_39w_9-0-30.json) | same lane next week 64 → 12 |
| `hy34-9-0-8` | [hybrid/files/v34_9-0-8_mixed](hybrid/files/v34_9-0-8_mixed.json) | [hybrid/files/v34_9-0-8_mixed](../../hybrid/files/v34_9-0-8_mixed.json) | same lane next week 20 → 0 |
| `hy35-4-3-8` | [hybrid/files/v35_4-3-8_mixed](hybrid/files/v35_4-3-8_mixed.json) | [hybrid/files/v35_4-3-8_mixed](../../hybrid/files/v35_4-3-8_mixed.json) | same lane next week 15 → 4 |
| `hy35-8-6-16-x2` | [hybrid/seasons/v35_30w_8-6-16](hybrid/seasons/v35_30w_8-6-16.json) | [hybrid/seasons/v35_30w_8-6-16](../../hybrid/seasons/v35_30w_8-6-16.json) | same lane next week 33 → 11 |
| `hy36-0-1-11-mixed` | [hybrid/files/v36_0-1-11_mixed](hybrid/files/v36_0-1-11_mixed.json) | [hybrid/files/v36_0-1-11_mixed](../../hybrid/files/v36_0-1-11_mixed.json) | same lane next week 11 → 3 |
| `hy36-0-2-22-x2` | [hybrid/seasons/v36_24w_0-2-22](hybrid/seasons/v36_24w_0-2-22.json) | [hybrid/seasons/v36_24w_0-2-22](../../hybrid/seasons/v36_24w_0-2-22.json) | same lane next week 17 → 2 |
| `hy36-0-4-9` | [hybrid/files/v36_0-4-9](hybrid/files/v36_0-4-9.json) | [hybrid/files/v36_0-4-9](../../hybrid/files/v36_0-4-9.json) | same lane next week 0 → 0 |
| `hy36-0-7-7` | [hybrid/files/v36_0-7-7](hybrid/files/v36_0-7-7.json) | [hybrid/files/v36_0-7-7](../../hybrid/files/v36_0-7-7.json) | same lane next week 13 → 1 |
| `hy36-0-8-18-x2` | [hybrid/seasons/v36_26w_0-8-18](hybrid/seasons/v36_26w_0-8-18.json) | [hybrid/seasons/v36_26w_0-8-18](../../hybrid/seasons/v36_26w_0-8-18.json) | same lane next week 4 → 1 |
| `hy36-1-17-0` | [hybrid/files/v36_1-17-0](hybrid/files/v36_1-17-0.json) | [hybrid/files/v36_1-17-0](../../hybrid/files/v36_1-17-0.json) | same lane next week 26 → 0 |
| `hy36-1-2-10` | [hybrid/files/v36_1-2-10](hybrid/files/v36_1-2-10.json) | [hybrid/files/v36_1-2-10](../../hybrid/files/v36_1-2-10.json) | same lane next week 12 → 2 |
| `hy36-1-5-8` | [hybrid/files/v36_1-5-8](hybrid/files/v36_1-5-8.json) | [hybrid/files/v36_1-5-8](../../hybrid/files/v36_1-5-8.json) | same lane next week 9 → 2 |
| `hy36-2-0-11` | [hybrid/files/v36_2-0-11](hybrid/files/v36_2-0-11.json) | [hybrid/files/v36_2-0-11](../../hybrid/files/v36_2-0-11.json) | same lane next week 19 → 6 |
| `hy36-2-3-9` | [hybrid/files/v36_2-3-9](hybrid/files/v36_2-3-9.json) | [hybrid/files/v36_2-3-9](../../hybrid/files/v36_2-3-9.json) | same lane next week 16 → 5 |
| `hy36-2-3-9-mixed` | [hybrid/files/v36_2-3-9_mixed](hybrid/files/v36_2-3-9_mixed.json) | [hybrid/files/v36_2-3-9_mixed](../../hybrid/files/v36_2-3-9_mixed.json) | same lane next week 20 → 5 |
| `hy36-4-0-22-x2` | [hybrid/seasons/v36_26w_4-0-22](hybrid/seasons/v36_26w_4-0-22.json) | [hybrid/seasons/v36_26w_4-0-22](../../hybrid/seasons/v36_26w_4-0-22.json) | same lane next week 68 → 21 |
| `hy37-0-6-8` | [hybrid/files/v37_0-6-8_mixed](hybrid/files/v37_0-6-8_mixed.json) | [hybrid/files/v37_0-6-8_mixed](../../hybrid/files/v37_0-6-8_mixed.json) | same lane next week 15 → 1 |
| `hy37-12-6-16-x2` | [hybrid/seasons/v37_34w_12-6-16](hybrid/seasons/v37_34w_12-6-16.json) | [hybrid/seasons/v37_34w_12-6-16](../../hybrid/seasons/v37_34w_12-6-16.json) | same lane next week 65 → 30 |
| `hy37-6-3-8` | [hybrid/files/v37_6-3-8_mixed](hybrid/files/v37_6-3-8_mixed.json) | [hybrid/files/v37_6-3-8_mixed](../../hybrid/files/v37_6-3-8_mixed.json) | same lane next week 14 → 0 |
| `hy38-1-9-6` | [hybrid/files/v38_1-9-6_mixed](hybrid/files/v38_1-9-6_mixed.json) | [hybrid/files/v38_1-9-6_mixed](../../hybrid/files/v38_1-9-6_mixed.json) | same lane next week 17 → 1 |
| `hy38-7-0-10` | [hybrid/files/v38_7-0-10_mixed](hybrid/files/v38_7-0-10_mixed.json) | [hybrid/files/v38_7-0-10_mixed](../../hybrid/files/v38_7-0-10_mixed.json) | same lane next week 17 → 2 |
| `hy38-7-0-10-10lanes` | [hybrid/files/v38_7-0-10_mixed_10lanes](hybrid/files/v38_7-0-10_mixed_10lanes.json) | [hybrid/files/v38_7-0-10_mixed_10lanes](../../hybrid/files/v38_7-0-10_mixed_10lanes.json) | same lane next week 35 → 9 |
| `hy39-0-1-12` | [hybrid/files/v39_0-1-12_mixed](hybrid/files/v39_0-1-12_mixed.json) | [hybrid/files/v39_0-1-12_mixed](../../hybrid/files/v39_0-1-12_mixed.json) | same lane next week 13 → 0 |
| `hy39-0-3-36-x3` | [hybrid/seasons/v39_39w_0-3-36](hybrid/seasons/v39_39w_0-3-36.json) | [hybrid/seasons/v39_39w_0-3-36](../../hybrid/seasons/v39_39w_0-3-36.json) | same lane next week 43 → 13 |
| `hy40-0-0-39-x3` | [hybrid/seasons/v40_39w_0-0-39](hybrid/seasons/v40_39w_0-0-39.json) | [hybrid/seasons/v40_39w_0-0-39](../../hybrid/seasons/v40_39w_0-0-39.json) | same lane next week 47 → 15 |
| `hy40-3-0-12` | [hybrid/files/v40_3-0-12](hybrid/files/v40_3-0-12.json) | [hybrid/files/v40_3-0-12](../../hybrid/files/v40_3-0-12.json) | same lane next week 32 → 7 |
| `as11-0-10-0-x2` | [hybrid/seasons/v11_10w_0-10-0_asym](hybrid/seasons/v11_10w_0-10-0_asym.json) | [hybrid/seasons/v11_10w_0-10-0_asym](../../hybrid/seasons/v11_10w_0-10-0_asym.json) | same lane next week 31 → 15 |
| `as11-0-15-0-x3` | [hybrid/seasons/v11_15w_0-15-0_asym](hybrid/seasons/v11_15w_0-15-0_asym.json) | [hybrid/seasons/v11_15w_0-15-0_asym](../../hybrid/seasons/v11_15w_0-15-0_asym.json) | same lane next week 49 → 25 |
| `as11-0-5-0` | [hybrid/asymmetric/draws/v11_5w_0-5-0](hybrid/asymmetric/draws/v11_5w_0-5-0.json) | [hybrid/asymmetric/draws/v11_5w_0-5-0](../../hybrid/asymmetric/draws/v11_5w_0-5-0.json) | same lane next week 13 → 6 |
| `as11-1-3-1` | [hybrid/asymmetric/draws/v11_5w_1-3-1](hybrid/asymmetric/draws/v11_5w_1-3-1.json) | [hybrid/asymmetric/draws/v11_5w_1-3-1](../../hybrid/asymmetric/draws/v11_5w_1-3-1.json) | same lane next week 11 → 6 |
| `as11-2-6-2-x2` | [hybrid/seasons/v11_10w_2-6-2_asym](hybrid/seasons/v11_10w_2-6-2_asym.json) | [hybrid/seasons/v11_10w_2-6-2_asym](../../hybrid/seasons/v11_10w_2-6-2_asym.json) | same lane next week 25 → 17 |
| `as11-3-9-3-x3` | [hybrid/seasons/v11_15w_3-9-3_asym](hybrid/seasons/v11_15w_3-9-3_asym.json) | [hybrid/seasons/v11_15w_3-9-3_asym](../../hybrid/seasons/v11_15w_3-9-3_asym.json) | same lane next week 40 → 26 |
| `as12-0-4-1` | [hybrid/asymmetric/draws/v12_5w_0-4-1](hybrid/asymmetric/draws/v12_5w_0-4-1.json) | [hybrid/asymmetric/draws/v12_5w_0-4-1](../../hybrid/asymmetric/draws/v12_5w_0-4-1.json) | same lane next week 12 → 8 |
| `as13-0-12-0-x2` | [hybrid/seasons/v13_12w_0-12-0_asym](hybrid/seasons/v13_12w_0-12-0_asym.json) | [hybrid/seasons/v13_12w_0-12-0_asym](../../hybrid/seasons/v13_12w_0-12-0_asym.json) | same lane next week 25 → 11 |
| `as13-0-18-0-x3` | [hybrid/seasons/v13_18w_0-18-0_asym](hybrid/seasons/v13_18w_0-18-0_asym.json) | [hybrid/seasons/v13_18w_0-18-0_asym](../../hybrid/seasons/v13_18w_0-18-0_asym.json) | same lane next week 36 → 20 |
| `as13-0-6-0` | [hybrid/asymmetric/draws/v13_6w_0-6-0](hybrid/asymmetric/draws/v13_6w_0-6-0.json) | [hybrid/asymmetric/draws/v13_6w_0-6-0](../../hybrid/asymmetric/draws/v13_6w_0-6-0.json) | same lane next week 9 → 6 |
| `as13-1-4-1` | [hybrid/asymmetric/draws/v13_6w_1-4-1](hybrid/asymmetric/draws/v13_6w_1-4-1.json) | [hybrid/asymmetric/draws/v13_6w_1-4-1](../../hybrid/asymmetric/draws/v13_6w_1-4-1.json) | same lane next week 8 → 5 |
| `as13-2-5-4-x2` | [hybrid/seasons/v13_11w_2-5-4_asym](hybrid/seasons/v13_11w_2-5-4_asym.json) | [hybrid/seasons/v13_11w_2-5-4_asym](../../hybrid/seasons/v13_11w_2-5-4_asym.json) | same lane next week 20 → 17 |
| `as13-2-8-2-x2` | [hybrid/seasons/v13_12w_2-8-2_asym](hybrid/seasons/v13_12w_2-8-2_asym.json) | [hybrid/seasons/v13_12w_2-8-2_asym](../../hybrid/seasons/v13_12w_2-8-2_asym.json) | same lane next week 20 → 13 |
| `as13-2-8-6-x3` | [hybrid/seasons/v13_16w_2-8-6_asym](hybrid/seasons/v13_16w_2-8-6_asym.json) | [hybrid/seasons/v13_16w_2-8-6_asym](../../hybrid/seasons/v13_16w_2-8-6_asym.json) | same lane next week 37 → 29 |
| `as13-3-12-3-x3` | [hybrid/seasons/v13_18w_3-12-3_asym](hybrid/seasons/v13_18w_3-12-3_asym.json) | [hybrid/seasons/v13_18w_3-12-3_asym](../../hybrid/seasons/v13_18w_3-12-3_asym.json) | same lane next week 31 → 19 |
| `as14-0-10-2-x2` | [hybrid/seasons/v14_12w_0-10-2_asym](hybrid/seasons/v14_12w_0-10-2_asym.json) | [hybrid/seasons/v14_12w_0-10-2_asym](../../hybrid/seasons/v14_12w_0-10-2_asym.json) | same lane next week 22 → 11 |
| `as14-0-15-3-x3` | [hybrid/seasons/v14_18w_0-15-3_asym](hybrid/seasons/v14_18w_0-15-3_asym.json) | [hybrid/seasons/v14_18w_0-15-3_asym](../../hybrid/seasons/v14_18w_0-15-3_asym.json) | same lane next week 36 → 18 |
| `as14-0-5-1` | [hybrid/asymmetric/draws/v14_6w_0-5-1](hybrid/asymmetric/draws/v14_6w_0-5-1.json) | [hybrid/asymmetric/draws/v14_6w_0-5-1](../../hybrid/asymmetric/draws/v14_6w_0-5-1.json) | same lane next week 8 → 5 |
| `as14-1-3-2` | [hybrid/asymmetric/draws/v14_6w_1-3-2](hybrid/asymmetric/draws/v14_6w_1-3-2.json) | [hybrid/asymmetric/draws/v14_6w_1-3-2](../../hybrid/asymmetric/draws/v14_6w_1-3-2.json) | same lane next week 5 → 4 |
| `as14-1-5-5-x2` | [hybrid/seasons/v14_11w_1-5-5_asym](hybrid/seasons/v14_11w_1-5-5_asym.json) | [hybrid/seasons/v14_11w_1-5-5_asym](../../hybrid/seasons/v14_11w_1-5-5_asym.json) | same lane next week 22 → 16 |
| `as14-1-7-8-x3` | [hybrid/seasons/v14_16w_1-7-8_asym](hybrid/seasons/v14_16w_1-7-8_asym.json) | [hybrid/seasons/v14_16w_1-7-8_asym](../../hybrid/seasons/v14_16w_1-7-8_asym.json) | same lane next week 43 → 36 |
| `as14-3-9-6-x3` | [hybrid/seasons/v14_18w_3-9-6_asym](hybrid/seasons/v14_18w_3-9-6_asym.json) | [hybrid/seasons/v14_18w_3-9-6_asym](../../hybrid/seasons/v14_18w_3-9-6_asym.json) | same lane next week 57 → 42; lane excess per pattern 64 → 63 |
| `as15-0-4-2` | [hybrid/asymmetric/draws/v15_6w_0-4-2](hybrid/asymmetric/draws/v15_6w_0-4-2.json) | [hybrid/asymmetric/draws/v15_6w_0-4-2](../../hybrid/asymmetric/draws/v15_6w_0-4-2.json) | same lane next week 9 → 8 |
| `as17-0-10-4-x2` | [hybrid/seasons/v17_14w_0-10-4_asym](hybrid/seasons/v17_14w_0-10-4_asym.json) | [hybrid/seasons/v17_14w_0-10-4_asym](../../hybrid/seasons/v17_14w_0-10-4_asym.json) | same lane next week 26 → 5 |
| `as17-0-15-6-x3` | [hybrid/seasons/v17_21w_0-15-6_asym](hybrid/seasons/v17_21w_0-15-6_asym.json) | [hybrid/seasons/v17_21w_0-15-6_asym](../../hybrid/seasons/v17_21w_0-15-6_asym.json) | same lane next week 39 → 9 |
| `as17-0-5-2` | [hybrid/asymmetric/draws/v17_7w_0-5-2](hybrid/asymmetric/draws/v17_7w_0-5-2.json) | [hybrid/asymmetric/draws/v17_7w_0-5-2](../../hybrid/asymmetric/draws/v17_7w_0-5-2.json) | same lane next week 11 → 1 |
| `as17-1-3-3` | [hybrid/asymmetric/draws/v17_7w_1-3-3](hybrid/asymmetric/draws/v17_7w_1-3-3.json) | [hybrid/asymmetric/draws/v17_7w_1-3-3](../../hybrid/asymmetric/draws/v17_7w_1-3-3.json) | same lane next week 10 → 2 |
| `as17-2-6-6-x2` | [hybrid/seasons/v17_14w_2-6-6_asym](hybrid/seasons/v17_14w_2-6-6_asym.json) | [hybrid/seasons/v17_14w_2-6-6_asym](../../hybrid/seasons/v17_14w_2-6-6_asym.json) | same lane next week 21 → 13 |
| `as17-3-9-9-x3` | [hybrid/seasons/v17_21w_3-9-9_asym](hybrid/seasons/v17_21w_3-9-9_asym.json) | [hybrid/seasons/v17_21w_3-9-9_asym](../../hybrid/seasons/v17_21w_3-9-9_asym.json) | same lane next week 38 → 20 |
| `as18-0-12-9-x3` | [hybrid/seasons/v18_21w_0-12-9_asym](hybrid/seasons/v18_21w_0-12-9_asym.json) | [hybrid/seasons/v18_21w_0-12-9_asym](../../hybrid/seasons/v18_21w_0-12-9_asym.json) | same lane next week 39 → 14 |
| `as18-0-4-3` | [hybrid/asymmetric/draws/v18_7w_0-4-3](hybrid/asymmetric/draws/v18_7w_0-4-3.json) | [hybrid/asymmetric/draws/v18_7w_0-4-3](../../hybrid/asymmetric/draws/v18_7w_0-4-3.json) | same lane next week 10 → 4 |
| `as18-0-8-6-x2` | [hybrid/seasons/v18_14w_0-8-6_asym](hybrid/seasons/v18_14w_0-8-6_asym.json) | [hybrid/seasons/v18_14w_0-8-6_asym](../../hybrid/seasons/v18_14w_0-8-6_asym.json) | same lane next week 24 → 8 |
| `as18-1-2-4` | [hybrid/asymmetric/draws/v18_7w_1-2-4](hybrid/asymmetric/draws/v18_7w_1-2-4.json) | [hybrid/asymmetric/draws/v18_7w_1-2-4](../../hybrid/asymmetric/draws/v18_7w_1-2-4.json) | same lane next week 8 → 2 |
| `as18-2-4-8-x2` | [hybrid/seasons/v18_14w_2-4-8_asym](hybrid/seasons/v18_14w_2-4-8_asym.json) | [hybrid/seasons/v18_14w_2-4-8_asym](../../hybrid/seasons/v18_14w_2-4-8_asym.json) | same lane next week 18 → 9 |
| `as18-3-6-12-x3` | [hybrid/seasons/v18_21w_3-6-12_asym](hybrid/seasons/v18_21w_3-6-12_asym.json) | [hybrid/seasons/v18_21w_3-6-12_asym](../../hybrid/seasons/v18_21w_3-6-12_asym.json) | same lane next week 29 → 15 |
| `as19-0-3-4` | [hybrid/asymmetric/draws/v19_7w_0-3-4](hybrid/asymmetric/draws/v19_7w_0-3-4.json) | [hybrid/asymmetric/draws/v19_7w_0-3-4](../../hybrid/asymmetric/draws/v19_7w_0-3-4.json) | same lane next week 11 → 2 |
| `as19-0-6-8-x2` | [hybrid/seasons/v19_14w_0-6-8_asym](hybrid/seasons/v19_14w_0-6-8_asym.json) | [hybrid/seasons/v19_14w_0-6-8_asym](../../hybrid/seasons/v19_14w_0-6-8_asym.json) | same lane next week 27 → 8 |
| `as19-0-9-12-x3` | [hybrid/seasons/v19_21w_0-9-12_asym](hybrid/seasons/v19_21w_0-9-12_asym.json) | [hybrid/seasons/v19_21w_0-9-12_asym](../../hybrid/seasons/v19_21w_0-9-12_asym.json) | same lane next week 40 → 14 |
| `as19-1-1-5` | [hybrid/asymmetric/draws/v19_7w_1-1-5](hybrid/asymmetric/draws/v19_7w_1-1-5.json) | [hybrid/asymmetric/draws/v19_7w_1-1-5](../../hybrid/asymmetric/draws/v19_7w_1-1-5.json) | same lane next week 10 → 3 |
| `as19-2-2-10-x2` | [hybrid/seasons/v19_14w_2-2-10_asym](hybrid/seasons/v19_14w_2-2-10_asym.json) | [hybrid/seasons/v19_14w_2-2-10_asym](../../hybrid/seasons/v19_14w_2-2-10_asym.json) | same lane next week 24 → 15 |
| `as19-3-3-15-x3` | [hybrid/seasons/v19_21w_3-3-15_asym](hybrid/seasons/v19_21w_3-3-15_asym.json) | [hybrid/seasons/v19_21w_3-3-15_asym](../../hybrid/seasons/v19_21w_3-3-15_asym.json) | same lane next week 36 → 23 |
| `as20-0-2-5` | [hybrid/asymmetric/draws/v20_7w_0-2-5](hybrid/asymmetric/draws/v20_7w_0-2-5.json) | [hybrid/asymmetric/draws/v20_7w_0-2-5](../../hybrid/asymmetric/draws/v20_7w_0-2-5.json) | same lane next week 17 → 9 |
| `as20-1-0-6` | [hybrid/asymmetric/draws/v20_7w_1-0-6](hybrid/asymmetric/draws/v20_7w_1-0-6.json) | [hybrid/asymmetric/draws/v20_7w_1-0-6](../../hybrid/asymmetric/draws/v20_7w_1-0-6.json) | same lane next week 12 → 4 |
| `as20-2-0-12-x2` | [hybrid/seasons/v20_14w_2-0-12_asym](hybrid/seasons/v20_14w_2-0-12_asym.json) | [hybrid/seasons/v20_14w_2-0-12_asym](../../hybrid/seasons/v20_14w_2-0-12_asym.json) | same lane next week 26 → 13 |
| `as20-3-0-18-x3` | [hybrid/seasons/v20_21w_3-0-18_asym](hybrid/seasons/v20_21w_3-0-18_asym.json) | [hybrid/seasons/v20_21w_3-0-18_asym](../../hybrid/seasons/v20_21w_3-0-18_asym.json) | same lane next week 42 → 23 |
| `as22-0-3-5` | [hybrid/asymmetric/draws/v22_8w_0-3-5](hybrid/asymmetric/draws/v22_8w_0-3-5.json) | [hybrid/asymmetric/draws/v22_8w_0-3-5](../../hybrid/asymmetric/draws/v22_8w_0-3-5.json) | same lane next week 1 → 0 |
| `as22-0-6-10-x2` | [hybrid/seasons/v22_16w_0-6-10_asym](hybrid/seasons/v22_16w_0-6-10_asym.json) | [hybrid/seasons/v22_16w_0-6-10_asym](../../hybrid/seasons/v22_16w_0-6-10_asym.json) | same lane next week 8 → 0 |
| `as22-0-9-15-x3` | [hybrid/seasons/v22_24w_0-9-15_asym](hybrid/seasons/v22_24w_0-9-15_asym.json) | [hybrid/seasons/v22_24w_0-9-15_asym](../../hybrid/seasons/v22_24w_0-9-15_asym.json) | same lane next week 12 → 1 |
| `as23-0-2-6` | [hybrid/asymmetric/draws/v23_8w_0-2-6](hybrid/asymmetric/draws/v23_8w_0-2-6.json) | [hybrid/asymmetric/draws/v23_8w_0-2-6](../../hybrid/asymmetric/draws/v23_8w_0-2-6.json) | same lane next week 22 → 11 |
| `as23-0-4-12-x2` | [hybrid/seasons/v23_16w_0-4-12_asym](hybrid/seasons/v23_16w_0-4-12_asym.json) | [hybrid/seasons/v23_16w_0-4-12_asym](../../hybrid/seasons/v23_16w_0-4-12_asym.json) | same lane next week 36 → 14 |
| `as23-0-6-18-x3` | [hybrid/seasons/v23_24w_0-6-18_asym](hybrid/seasons/v23_24w_0-6-18_asym.json) | [hybrid/seasons/v23_24w_0-6-18_asym](../../hybrid/seasons/v23_24w_0-6-18_asym.json) | same lane next week 34 → 24 |
| `as23-1-3-5` | [hybrid/asymmetric/draws/v23_9w_1-3-5](hybrid/asymmetric/draws/v23_9w_1-3-5.json) | [hybrid/asymmetric/draws/v23_9w_1-3-5](../../hybrid/asymmetric/draws/v23_9w_1-3-5.json) | same lane next week 14 → 4 |
| `as24-0-2-14-x2` | [hybrid/seasons/v24_16w_0-2-14_asym](hybrid/seasons/v24_16w_0-2-14_asym.json) | [hybrid/seasons/v24_16w_0-2-14_asym](../../hybrid/seasons/v24_16w_0-2-14_asym.json) | same lane next week 42 → 15 |
| `as24-0-3-21-x3` | [hybrid/seasons/v24_24w_0-3-21_asym](hybrid/seasons/v24_24w_0-3-21_asym.json) | [hybrid/seasons/v24_24w_0-3-21_asym](../../hybrid/seasons/v24_24w_0-3-21_asym.json) | same lane next week 70 → 34 |
| `as25-1-4-5` | [hybrid/asymmetric/draws/v25_10w_1-4-5](hybrid/asymmetric/draws/v25_10w_1-4-5.json) | [hybrid/asymmetric/draws/v25_10w_1-4-5](../../hybrid/asymmetric/draws/v25_10w_1-4-5.json) | same lane next week 16 → 7 |
| `as25-1-7-11-x2` | [hybrid/seasons/v25_19w_1-7-11_asym](hybrid/seasons/v25_19w_1-7-11_asym.json) | [hybrid/seasons/v25_19w_1-7-11_asym](../../hybrid/seasons/v25_19w_1-7-11_asym.json) | same lane next week 31 → 17 |
| `as25-2-8-10-x2` | [hybrid/seasons/v25_20w_2-8-10_asym](hybrid/seasons/v25_20w_2-8-10_asym.json) | [hybrid/seasons/v25_20w_2-8-10_asym](../../hybrid/seasons/v25_20w_2-8-10_asym.json) | same lane next week 32 → 17 |
| `as25-2-8-18-x3` | [hybrid/seasons/v25_28w_2-8-18_asym](hybrid/seasons/v25_28w_2-8-18_asym.json) | [hybrid/seasons/v25_28w_2-8-18_asym](../../hybrid/seasons/v25_28w_2-8-18_asym.json) | same lane next week 43 → 25 |
| `as25-3-12-15-x3` | [hybrid/seasons/v25_30w_3-12-15_asym](hybrid/seasons/v25_30w_3-12-15_asym.json) | [hybrid/seasons/v25_30w_3-12-15_asym](../../hybrid/seasons/v25_30w_3-12-15_asym.json) | same lane next week 52 → 27 |
| `as26-1-3-6` | [hybrid/asymmetric/draws/v26_10w_1-3-6](hybrid/asymmetric/draws/v26_10w_1-3-6.json) | [hybrid/asymmetric/draws/v26_10w_1-3-6](../../hybrid/asymmetric/draws/v26_10w_1-3-6.json) | same lane next week 14 → 8 |
| `as26-1-5-13-x2` | [hybrid/seasons/v26_19w_1-5-13_asym](hybrid/seasons/v26_19w_1-5-13_asym.json) | [hybrid/seasons/v26_19w_1-5-13_asym](../../hybrid/seasons/v26_19w_1-5-13_asym.json) | same lane next week 26 → 13 |
| `as26-1-6-4` | [hybrid/asymmetric/draws/v26_11w_1-6-4](hybrid/asymmetric/draws/v26_11w_1-6-4.json) | [hybrid/asymmetric/draws/v26_11w_1-6-4](../../hybrid/asymmetric/draws/v26_11w_1-6-4.json) | same lane next week 14 → 6 |
| `as26-1-7-20-x3` | [hybrid/seasons/v26_28w_1-7-20_asym](hybrid/seasons/v26_28w_1-7-20_asym.json) | [hybrid/seasons/v26_28w_1-7-20_asym](../../hybrid/seasons/v26_28w_1-7-20_asym.json) | same lane next week 41 → 21 |
| `as26-2-4-5` | [hybrid/asymmetric/draws/v26_11w_2-4-5](hybrid/asymmetric/draws/v26_11w_2-4-5.json) | [hybrid/asymmetric/draws/v26_11w_2-4-5](../../hybrid/asymmetric/draws/v26_11w_2-4-5.json) | same lane next week 14 → 6 |
| `as26-2-6-12-x2` | [hybrid/seasons/v26_20w_2-6-12_asym](hybrid/seasons/v26_20w_2-6-12_asym.json) | [hybrid/seasons/v26_20w_2-6-12_asym](../../hybrid/seasons/v26_20w_2-6-12_asym.json) | same lane next week 28 → 16 |
| `as26-3-9-18-x3` | [hybrid/seasons/v26_30w_3-9-18_asym](hybrid/seasons/v26_30w_3-9-18_asym.json) | [hybrid/seasons/v26_30w_3-9-18_asym](../../hybrid/seasons/v26_30w_3-9-18_asym.json) | same lane next week 45 → 25 |
| `as29-1-3-7` | [hybrid/asymmetric/draws/v29_11w_1-3-7](hybrid/asymmetric/draws/v29_11w_1-3-7.json) | [hybrid/asymmetric/draws/v29_11w_1-3-7](../../hybrid/asymmetric/draws/v29_11w_1-3-7.json) | same lane next week 17 → 6 |
| `as29-2-6-14-x2` | [hybrid/seasons/v29_22w_2-6-14_asym](hybrid/seasons/v29_22w_2-6-14_asym.json) | [hybrid/seasons/v29_22w_2-6-14_asym](../../hybrid/seasons/v29_22w_2-6-14_asym.json) | same lane next week 35 → 14 |
| `as29-3-9-21-x3` | [hybrid/seasons/v29_33w_3-9-21_asym](hybrid/seasons/v29_33w_3-9-21_asym.json) | [hybrid/seasons/v29_33w_3-9-21_asym](../../hybrid/seasons/v29_33w_3-9-21_asym.json) | same lane next week 57 → 21 |
| `as30-1-2-8` | [hybrid/asymmetric/draws/v30_11w_1-2-8](hybrid/asymmetric/draws/v30_11w_1-2-8.json) | [hybrid/asymmetric/draws/v30_11w_1-2-8](../../hybrid/asymmetric/draws/v30_11w_1-2-8.json) | same lane next week 17 → 4 |
| `as31-0-3-8` | [hybrid/asymmetric/draws/v31_11w_0-3-8](hybrid/asymmetric/draws/v31_11w_0-3-8.json) | [hybrid/asymmetric/draws/v31_11w_0-3-8](../../hybrid/asymmetric/draws/v31_11w_0-3-8.json) | same lane next week 18 → 4 |
| `as31-0-6-16-x2` | [hybrid/seasons/v31_22w_0-6-16_asym](hybrid/seasons/v31_22w_0-6-16_asym.json) | [hybrid/seasons/v31_22w_0-6-16_asym](../../hybrid/seasons/v31_22w_0-6-16_asym.json) | same lane next week 38 → 9 |
| `as31-0-6-6` | [hybrid/asymmetric/draws/v31_12w_0-6-6](hybrid/asymmetric/draws/v31_12w_0-6-6.json) | [hybrid/asymmetric/draws/v31_12w_0-6-6](../../hybrid/asymmetric/draws/v31_12w_0-6-6.json) | same lane next week 23 → 5 |
| `as31-0-9-24-x3` | [hybrid/seasons/v31_33w_0-9-24_asym](hybrid/seasons/v31_33w_0-9-24_asym.json) | [hybrid/seasons/v31_33w_0-9-24_asym](../../hybrid/seasons/v31_33w_0-9-24_asym.json) | same lane next week 61 → 15 |
| `as31-1-4-7` | [hybrid/asymmetric/draws/v31_12w_1-4-7](hybrid/asymmetric/draws/v31_12w_1-4-7.json) | [hybrid/asymmetric/draws/v31_12w_1-4-7](../../hybrid/asymmetric/draws/v31_12w_1-4-7.json) | same lane next week 23 → 5 |
| `as32-0-2-9` | [hybrid/asymmetric/draws/v32_11w_0-2-9](hybrid/asymmetric/draws/v32_11w_0-2-9.json) | [hybrid/asymmetric/draws/v32_11w_0-2-9](../../hybrid/asymmetric/draws/v32_11w_0-2-9.json) | same lane next week 18 → 4 |
| `as33-2-3-8` | [hybrid/asymmetric/draws/v33_13w_2-3-8](hybrid/asymmetric/draws/v33_13w_2-3-8.json) | [hybrid/asymmetric/draws/v33_13w_2-3-8](../../hybrid/asymmetric/draws/v33_13w_2-3-8.json) | same lane next week 12 → 8 |
| `as33-3-4-7` | [hybrid/asymmetric/draws/v33_14w_3-4-7](hybrid/asymmetric/draws/v33_14w_3-4-7.json) | [hybrid/asymmetric/draws/v33_14w_3-4-7](../../hybrid/asymmetric/draws/v33_14w_3-4-7.json) | same lane next week 13 → 0 |
| `as34-0-3-9` | [hybrid/asymmetric/draws/v34_12w_0-3-9](hybrid/asymmetric/draws/v34_12w_0-3-9.json) | [hybrid/asymmetric/draws/v34_12w_0-3-9](../../hybrid/asymmetric/draws/v34_12w_0-3-9.json) | same lane next week 14 → 1 |
| `as34-0-6-18-x2` | [hybrid/seasons/v34_24w_0-6-18_asym](hybrid/seasons/v34_24w_0-6-18_asym.json) | [hybrid/seasons/v34_24w_0-6-18_asym](../../hybrid/seasons/v34_24w_0-6-18_asym.json) | same lane next week 38 → 4 |
| `as34-0-9-27-x3` | [hybrid/seasons/v34_36w_0-9-27_asym](hybrid/seasons/v34_36w_0-9-27_asym.json) | [hybrid/seasons/v34_36w_0-9-27_asym](../../hybrid/seasons/v34_36w_0-9-27_asym.json) | same lane next week 52 → 6 |
| `as34-1-4-8` | [hybrid/asymmetric/draws/v34_13w_1-4-8](hybrid/asymmetric/draws/v34_13w_1-4-8.json) | [hybrid/asymmetric/draws/v34_13w_1-4-8](../../hybrid/asymmetric/draws/v34_13w_1-4-8.json) | same lane next week 13 → 10 |
| `as34-3-3-8` | [hybrid/asymmetric/draws/v34_14w_3-3-8](hybrid/asymmetric/draws/v34_14w_3-3-8.json) | [hybrid/asymmetric/draws/v34_14w_3-3-8](../../hybrid/asymmetric/draws/v34_14w_3-3-8.json) | same lane next week 17 → 0 |
| `as35-0-2-10` | [hybrid/asymmetric/draws/v35_12w_0-2-10](hybrid/asymmetric/draws/v35_12w_0-2-10.json) | [hybrid/asymmetric/draws/v35_12w_0-2-10](../../hybrid/asymmetric/draws/v35_12w_0-2-10.json) | same lane next week 9 → 9 |
| `as35-0-4-20-x2` | [hybrid/seasons/v35_24w_0-4-20_asym](hybrid/seasons/v35_24w_0-4-20_asym.json) | [hybrid/seasons/v35_24w_0-4-20_asym](../../hybrid/seasons/v35_24w_0-4-20_asym.json) | same lane next week 23 → 18 |
| `as35-0-6-30-x3` | [hybrid/seasons/v35_36w_0-6-30_asym](hybrid/seasons/v35_36w_0-6-30_asym.json) | [hybrid/seasons/v35_36w_0-6-30_asym](../../hybrid/seasons/v35_36w_0-6-30_asym.json) | same lane next week 34 → 28 |
| `as35-2-4-8` | [hybrid/asymmetric/draws/v35_14w_2-4-8](hybrid/asymmetric/draws/v35_14w_2-4-8.json) | [hybrid/asymmetric/draws/v35_14w_2-4-8](../../hybrid/asymmetric/draws/v35_14w_2-4-8.json) | same lane next week 14 → 0 |
| `as36-0-1-11` | [hybrid/asymmetric/draws/v36_12w_0-1-11](hybrid/asymmetric/draws/v36_12w_0-1-11.json) | [hybrid/asymmetric/draws/v36_12w_0-1-11](../../hybrid/asymmetric/draws/v36_12w_0-1-11.json) | same lane next week 9 → 9 |
| `as36-0-2-22-x2` | [hybrid/seasons/v36_24w_0-2-22_asym](hybrid/seasons/v36_24w_0-2-22_asym.json) | [hybrid/seasons/v36_24w_0-2-22_asym](../../hybrid/seasons/v36_24w_0-2-22_asym.json) | same lane next week 21 → 18 |
| `as36-0-3-33-x3` | [hybrid/seasons/v36_36w_0-3-33_asym](hybrid/seasons/v36_36w_0-3-33_asym.json) | [hybrid/seasons/v36_36w_0-3-33_asym](../../hybrid/seasons/v36_36w_0-3-33_asym.json) | same lane next week 35 → 28 |
| `as37-1-10-29-x3` | [hybrid/seasons/v37_40w_1-10-29_asym](hybrid/seasons/v37_40w_1-10-29_asym.json) | [hybrid/seasons/v37_40w_1-10-29_asym](../../hybrid/seasons/v37_40w_1-10-29_asym.json) | same lane next week 46 → 14 |
| `as37-1-4-9` | [hybrid/asymmetric/draws/v37_14w_1-4-9](hybrid/asymmetric/draws/v37_14w_1-4-9.json) | [hybrid/asymmetric/draws/v37_14w_1-4-9](../../hybrid/asymmetric/draws/v37_14w_1-4-9.json) | same lane next week 15 → 0 |
| `as37-1-7-19-x2` | [hybrid/seasons/v37_27w_1-7-19_asym](hybrid/seasons/v37_27w_1-7-19_asym.json) | [hybrid/seasons/v37_27w_1-7-19_asym](../../hybrid/seasons/v37_27w_1-7-19_asym.json) | same lane next week 30 → 9 |
| `as37-1-7-7` | [hybrid/asymmetric/draws/v37_15w_1-7-7](hybrid/asymmetric/draws/v37_15w_1-7-7.json) | [hybrid/asymmetric/draws/v37_15w_1-7-7](../../hybrid/asymmetric/draws/v37_15w_1-7-7.json) | same lane next week 15 → 2 |
| `as37-2-8-18-x2` | [hybrid/seasons/v37_28w_2-8-18_asym](hybrid/seasons/v37_28w_2-8-18_asym.json) | [hybrid/seasons/v37_28w_2-8-18_asym](../../hybrid/seasons/v37_28w_2-8-18_asym.json) | same lane next week 35 → 14 |
| `as37-3-12-27-x3` | [hybrid/seasons/v37_42w_3-12-27_asym](hybrid/seasons/v37_42w_3-12-27_asym.json) | [hybrid/seasons/v37_42w_3-12-27_asym](../../hybrid/seasons/v37_42w_3-12-27_asym.json) | same lane next week 55 → 23 |
| `as38-1-3-10` | [hybrid/asymmetric/draws/v38_14w_1-3-10](hybrid/asymmetric/draws/v38_14w_1-3-10.json) | [hybrid/asymmetric/draws/v38_14w_1-3-10](../../hybrid/asymmetric/draws/v38_14w_1-3-10.json) | same lane next week 17 → 0 |
| `as38-1-5-21-x2` | [hybrid/seasons/v38_27w_1-5-21_asym](hybrid/seasons/v38_27w_1-5-21_asym.json) | [hybrid/seasons/v38_27w_1-5-21_asym](../../hybrid/seasons/v38_27w_1-5-21_asym.json) | same lane next week 36 → 7 |
| `as38-1-7-32-x3` | [hybrid/seasons/v38_40w_1-7-32_asym](hybrid/seasons/v38_40w_1-7-32_asym.json) | [hybrid/seasons/v38_40w_1-7-32_asym](../../hybrid/seasons/v38_40w_1-7-32_asym.json) | same lane next week 47 → 12 |
| `as38-2-6-20-x2` | [hybrid/seasons/v38_28w_2-6-20_asym](hybrid/seasons/v38_28w_2-6-20_asym.json) | [hybrid/seasons/v38_28w_2-6-20_asym](../../hybrid/seasons/v38_28w_2-6-20_asym.json) | same lane next week 37 → 8 |
| `as38-3-9-30-x3` | [hybrid/seasons/v38_42w_3-9-30_asym](hybrid/seasons/v38_42w_3-9-30_asym.json) | [hybrid/seasons/v38_42w_3-9-30_asym](../../hybrid/seasons/v38_42w_3-9-30_asym.json) | same lane next week 60 → 15 |
