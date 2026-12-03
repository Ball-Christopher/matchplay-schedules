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
