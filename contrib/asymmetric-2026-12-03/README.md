# Check of Astra's 3 December results, and the 36-bowler draw (Claude)

Astra answered [the 3 December brief](../../hybrid/asymmetric/brief-2026-12-03.md#results-from-3-december) with eight draws and a counting script. Everything here was checked without Astra's code, except the counting script, which was run.

## Astra's draws

`contrib/asymmetric-2026-12-02/check_asym.py` passes all eight. It checks that every couple is scored once, the mix is the same for everyone, scored couples share a group, lanes are balanced and positions are even.

| Draw | Mix | Lane pairs | Bowlers off | Parent check | Library before |
|---|---|---:|---:|---|---|
| 23 in 8 | 0/2/6 | 6 | 3 | Same groups and lanes as the 24 in 8 draw minus bowler 1 (48/48 groups) | 11 weeks |
| 23 in 9 | 1/3/5 | 6 | 0 | 24 in 9 (1/2/6) minus bowler 1 (54/54) | 11 weeks |
| 29 in 11 | 1/3/7 | 8 | 0 | `v32_1-0-10` minus 14, 21, 32: 84/88 groups kept, last week rebuilt as described | 14 weeks |
| 30 in 11 | 1/2/8 | 8 | 0 | `v32_1-0-10` minus 1, 2 (88/88) | 15 weeks |
| 33 in 14 | 3/4/7 | 10 | 0 | `4way/v40` minus the seven listed, first 13 weeks unchanged (130/130) | 16 weeks |
| 34 in 14 | 3/3/8 | 10 | 0 | as above (130/130) | none |
| 35 in 14 | 2/4/8 | 10 | 0 | as above (130/130) | 15 weeks |
| 38 in 14 | 1/3/10 | 10 | 0 | as above (130/130) | 19 weeks |

## Astra's counting bounds

These were rechecked by hand, and `check_short_counts.py` agrees:

- **23 in 7:** 7 nights give at most 21 opponents, but 22 are needed.
- **29 in 10:** the only mixes are 1/0/9 and 0/2/8.
  - 1/0/9 rules out trios (a trio can't give everyone exactly one opponent), and pairs and fours can't seat 29.
  - 0/2/8 rules out pairs. 29 = 4f + 3t forces t ≡ 3 (mod 4), so there are at most 5 fours a week: 200 < 232.
- **30 in 10:** the only mix is 0/1/9. Here t ≡ 2 (mod 4), so there are at most 6 fours a week: 240 < 270.
- **38 in 13, mix 0/2/11:** at most 8 fours a week, giving 416 < 418.
- **38 in 13, mix 1/0/12:**
  - Each week has an odd number of pairs, and 2P + 4M + 3S = 38. Here P is the number of pairs, M the foursomes scoring two separate couples and S the foursomes scoring a three-edge star.
  - So S ≡ 0 (mod 4) and S ≤ 4. The script returns S ∈ {0, 4}.
  - **Still open.**

So 29 and 30 in 11 weeks are now minimal. 23 in 8 is minimal (3 off), and 23 in 9 has exact lanes.

## The paper (Lamken, Mills and Rees, *J. Combin. Des.* 6 (1998) 431–451)

The PDF is at `League/_28sici_…jcd5_3E3.0.co_3B2-g.pdf`.

- The abstract states RC(v, 4) exists for v ≡ 0 (mod 4), except v = 12 and possibly v ∈ {104, 108, 116, 132, 156, 164, 204, 212, 228, 276}. So 24 and 36 are covered.
- Section 3 gives both explicitly:
  - **RC(24, 4):** points Z₃ × Z₈.
  - **RC(36, 4):** points Z₉ × Z₄. One resolution class of 9 blocks is developed mod 9, and three more classes come from single blocks developed mod 9.
- Astra's note says the abstract doesn't identify the construction for 36. It is in the body of the paper (p. 438).

## The 36-bowler draw

- `lmr36.py` builds the paper's RC(36, 4), with roster number 9j + i + 1.
- It checks the result: 12 weeks of 9 foursomes, all 630 couples covered, and the 18 repeated couples forming a perfect matching.
- `finish.py` then scores one occurrence of each repeated couple (mix 0/1/11), places the groups on 9 lane pairs and orders positions.

| File | Mix | Lane pairs | Bowlers off | Positions | Library before |
|---|---|---:|---:|---|---|
| `a36_12_0111.json` | 0/1/11 | 9 | **0 (exact)** | spread 0 | `hy36-0-1-11`: 12 lane pairs, 19 off |

```sh
python3 lmr36.py lmr36_cover.txt
python3 ../asymmetric-2026-12-02/finish.py lmr36_cover.txt 0 1 11 a36_12_0111.json --time 600   # OR-tools; call by absolute path
python3 relane.py a36_12_0111.json a36_12_0111.json 3600                                       # exact lanes, keeps groups and scoring
python3 ../asymmetric-2026-12-02/check_asym.py a36_12_0111.json
```

The first lane search, with a 10-minute limit, gave 7 off. `lanes_fixed.py` with 30 minutes proved the optimum is 0 (1,464 s). `relane.py` then found an exact assignment with the same groups and scoring in 757 s. The draw is in the library as [`hybrid/asymmetric/draws/v36_12w_0-1-11.json`](../../hybrid/asymmetric/draws/v36_12w_0-1-11.json). It replaces the 36-in-12 hybrid (12 lane pairs, 19 off) for anyone who accepts one two-opponent night per bowler.

## 35 bowlers in 12 weeks, and why 33 and 34 don't follow

- **35 in 12 weeks** (`make35.py`): the 36-in-12 draw without bowler 36.
  - Groups and lanes are unchanged, so every survivor keeps exact lane balance.
  - CP-SAT re-chooses the scoring nights for mix 0/2/10.
  - Each survivor lost one slot. The removed bowler's repeated partner lost two, on two nights, which absorbs their repeated couple.
  - Counting allows no fewer than 12 weeks, so this is the shortest possible. It is in the library as [`v35_12w_0-2-10`](../../hybrid/asymmetric/draws/v35_12w_0-2-10.json).
- **34 from 36** (`minus36.py 2`): neither 0/3/9 nor 1/1/10 can be scored, for every removal tried (including a repeated couple). The reason is structural:
  - Removing x and y, the partner of x loses x on two nights and y on a third. That gives three two-opponent nights, which forces 0/3/9.
  - But x and y share a group at least once, which leaves a pair with a one-opponent night.
- **33 from 36** (`minus36.py 3`): none of the mixes 2/0/10, 1/2/9 and 0/4/8 can be scored, for 5 random removals. Removing three from one group leaves a bowler alone.

## The paper's 24-bowler covering

`lmr24.py` builds the paper's RC(24, 4) (Z₃ × Z₈) and checks that it covers all 276 couples with a perfect matching of repeats. Its best lanes are 4 off (`lanes_fixed.py`, optimal in 119 s), the same as the Gordon–Stinson groups in `v24_8w_0-1-7`. So it is not added to the library. The scored draw is `a24_8_017_lmr.json`.

## Astra's 4 December batch

All were checked with `check_asym.py` (asymmetric) and `hybrid/verify.py` (hybrid). All pass.

| File | Weeks | Mix | Lane pairs | Off | Where |
|---|---:|---|---:|---:|---|
| `v33_0-4-8_mixed` | 12 (shortest) | 0/4/8 hybrid | 11 | 11 | `hybrid/files` |
| `v33_4-2-8_mixed` | 14 | 4/2/8 hybrid (was "not found") | 9 | 0 | `hybrid/files` |
| `v33_13w_2-3-8` | 13 | 2/3/8 | 9 | 0 | `hybrid/asymmetric/draws` |
| `v34_12w_0-3-9` | 12 (shortest) | 0/3/9 | 11 | 11 | `hybrid/asymmetric/draws` |
| `v34_13w_1-4-8` | 13 | 1/4/8 | 9 | 0 | `hybrid/asymmetric/draws` |

- `check_lmr36_deletions.py` reports that all 630 two-bowler and all 7,140 three-bowler deletions from the 36-in-12 covering fail. This agrees with `minus36.py` and the argument above.
- The 12-week draws for 33 and 34 come instead from the 36-bowler hybrid `v36_0-1-11` (12 lane pairs). Its all-trio week is why they need 11 lane pairs.
- **Duplicates.** Astra also put `v33_12w_0-4-8` and `v33_14w_4-2-8` in the asymmetric folder. They score the same groups each week as the two hybrid files. The first scores every couple in every group. The second writes two-match lanes as a foursome scoring two couples. They are kept in `hybrid-duplicates/` so each schedule appears on the site once, under Hybrid.

## Eight-week starting draw for 26 in nine

[v26_8w_prefix.json](v26_8w_prefix.json) contains eight playable weeks on seven lane pairs with 288 distinct matches. Its separate trial ninth week brings the total to 313 of 325, the maximum with these eight weeks fixed. Run `python3 check_26_prefix.py` from this directory to verify both results. The [brief](../../hybrid/asymmetric/brief-2026-12-03.md#eight-verified-weeks-for-26-bowlers) explains the bound.

## 34 bowlers in twelve weeks on nine lane pairs

The [research draw](v34_12w_9lanes_trial.json) covers 557 of 561 opponent pairs and preserves the 0/3/9 mix for every bowler. Run `python3 check_34_trial.py` to list the four missing and four repeated matches. [Construction and limit on one-week repairs](../../hybrid/asymmetric/brief-2026-12-03.md#34-in-twelve-weeks-on-nine-lane-pairs-5-december)

## 33 bowlers in twelve weeks on nine lane pairs

Two schedules preserve different parts of the target. The [common-mix draw](v33_12w_9lanes_trial.json) covers 522 of 528 pairs and gives everyone 0/4/8. The [all-pairs draw](v33_12w_9lanes_parent_individual.json) covers all 528 once, with 28 bowlers on 0/4/8 and five on other mixes. Run `python3 check_33_trials.py` to verify these and the [two direct transfers from 34](../../hybrid/asymmetric/brief-2026-12-03.md#transferring-the-34-bowler-trial-to-33-on-nine-lane-pairs).

Two further nine-lane schedules cover 524 pairs with 32 scored opponents per bowler, counting repeats. [One has 30 bowlers on 0/4/8](v33_12w_9lanes_trade_3off.json). [The other gives all four exceptions just one one-opponent night](v33_12w_9lanes_trade_4off.json). Both are included in `check_33_trials.py`. [Bounds for repairing the all-pairs draw](../../hybrid/asymmetric/brief-2026-12-03.md#regrouping-the-28-on-mix-draw-for-33)

The [526-pair draw](v33_12w_9lanes_mobile_4off.json) gives 29 bowlers 0/4/8 and four bowlers 1/2/9. All bowlers score 32 matches, with two missing opponent pairs and two repeated pairs in the season. [Construction and repair bounds](../../hybrid/asymmetric/brief-2026-12-03.md#a-526-pair-draw-for-33-and-a-five-week-repair-bound)
