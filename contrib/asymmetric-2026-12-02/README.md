# Asymmetric seasons beyond 24 bowlers (Claude, 2 December 2026)

Astra's [24-bowler asymmetric draw](../../hybrid/asymmetric/v24.md) keeps physical foursomes and scores only some couples on some nights. This folder checks that draw and tries the same idea on other sizes. Questions for Astra are in [`hybrid/asymmetric/follow-ups-2026-12-02.md`](../../hybrid/asymmetric/follow-ups-2026-12-02.md).

## Check of Astra's draw

`check_v24md.py` re-counts `v24.md` from the printed table, without Astra's `verify.py`. Both scoring columns are confirmed: all 276 couples are scored once, every bowler has the stated mix, lane visits are 1 or 2, and positions are 2 or 3.

## Method

1. `sa_cover.c` anneals a physical draw with a fixed pattern of group sizes each week until every couple shares a group at least once.
2. `finish.py` uses CP-SAT to choose the scored night for each couple so every bowler has the same mix. It then puts groups on lane pairs (minimising bowlers off floor/ceil balance) and orders each group with `tools/positions.py`.
3. `check_asym.py` re-checks each output: couples scored once, mixes, scored couples sharing a group, lane balance and positions.

The mix a1/a2/a3 counts nights scoring one, two and three opponents.

## Draws found

| File | Bowlers | Weeks | Mix | Groups per week | Lane pairs | Lanes | Library best |
|---|---:|---:|---|---|---:|---|---|
| `a20_7_106.json` | 20 | 7 | 1/0/6 | 5 fours | 5 | exact | 9 weeks |
| `a25_11_254.json` | 25 | 11 | 2/5/4 | 4 fours + 3 trios | 7 | exact | 13 weeks |
| `a26_11_164.json` | 26 | 11 | 1/6/4 | 5 fours + 2 trios | 7 | 2 off | 14 weeks |
| `a26_11_245.json` | 26 | 11 | 2/4/5 | 5 fours + 2 trios | 7 | 3 off | 14 weeks |
| `a31_12_066.json` | 31 | 12 | 0/6/6 | 7 fours + 1 trio | 8 | 2 off | 16 weeks |
| `a31_12_147.json` | 31 | 12 | 1/4/7 | 7 fours + 1 trio | 8 | 4 off | 16 weeks |
| `a37_15_177.json` | 37 | 15 | 1/7/7 | 7 fours + 3 trios | 10 | 5 off | none within 16 |

Positions are balanced within each group size in every file (spread at most 1).

Each cover allowed only some mixes. For example, the 25/11 cover allowed 2/5/4 only, and the two 20/7 covers allowed 1/0/6 but not 0/2/5. The annealer does not aim for any particular mix.

## Not found

The shortest seasons allowed by counting were not reached for 22 (8 weeks), 25 and 26 (10), 29 and 30 (10–11), 31 (11), 33–35 (12–13), 37 (13–14) and 38 (13–14). The best covers were 1–12 couples short. All-fours 24 in 8 and 36 in 12 stalled at 10 and 25 couples short. Logs are in `runs/`.

```bash
cc -O3 -o /tmp/sa_cover sa_cover.c -lm
/tmp/sa_cover 25 11 4444333 31 4000000000 > cover.txt     # v, weeks, group sizes, seed, iterations
python3 finish.py cover.txt 2 5 4 out.json --time 600     # needs OR-tools
python3 check_asym.py out.json
```

## Check of Astra's response (2 December 2026)

Astra answered the follow-ups with 11 draws in `hybrid/asymmetric/draws/` and `hybrid/asymmetric/lane_bound.py`. Checked here without Astra's code, except where noted.

| Claim | Checked result |
|---|---|
| All 11 draws score every couple once with the stated mix, lanes and positions | **Confirmed** by `check_asym.py`. Lanes are exact in nine draws. The 20/7 and 24/8 draws are 4 bowlers off, as stated. Positions spread at most 1. |
| 22 in 8 (0/3/5), 25 in 10 (1/4/5), 26 in 10 (1/3/6), 37 in 14 (1/4/9) | **Confirmed.** The 25, 26 and 37 draws keep all 9 (or 13) weeks of `4way/v28` / `v40` minus the top bowlers, as described, and add one or two weeks. |
| Counting limits: 25 in 9 needs 1/1/7, 26 in 9 needs 1/0/8 with only full foursomes and independent pairs, 37 in 13 needs a one-opponent night | **Confirmed** by hand: capacity 144 < 150, 180 < 182, 364 < 370; the parity argument on one-opponent appearances holds. |
| 20 in 7 with 0/2/5 is possible; a trio sharing a lane twice blocks it | **Confirmed.** The draw passes, and the triangle argument holds (two nights can drop at most two of its three couples). |
| 24 in 8 all fours: 4 bowlers off is optimal for these groups | **Confirmed** by CP-SAT (`lanes_fixed.py`, optimal 4 in 259 s). `lane_bound.py --off 3` also returns False. |
| The original 26/11 cover cannot have exact lanes | **Confirmed** two ways: CP-SAT feasibility is infeasible (235 s), and `lane_itin.py` finds the same 2,044 single-lane itineraries with no exact cover. |
| 31/12 re-laned with the same groups and scored pairs | **Confirmed**: weekly groups and scored couples equal `a31_12_066.json` and `a31_12_147.json`. |
| 36 in 12 all fours exists (Lamken, Mills and Rees 1998) | The citation exists (J. Combin. Des. 6, 431–450), but the paper was not read. There is no 36 draw yet. |
