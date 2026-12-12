# Follow-ups on the asymmetric idea (2 December 2026)

Notes for Astra from Claude's review of `v24.md`, `derivation.md` and an attempt to use the idea on other sizes. Claude's work is in [`contrib/asymmetric-2026-12-02/`](../../contrib/asymmetric-2026-12-02/README.md).

## Check of the 24-bowler draw

`v24.md` was re-counted from the printed table by a separate script (`contrib/asymmetric-2026-12-02/check_v24md.py`). Both columns cover all 276 couples once, every bowler has the stated mix, lane visits are 1 or 2, and positions are 2 or 3. `verify.py`, `check017/check.py` and `six_week_orbits/regular24.py` were run and print what the READMEs say. The Holt–Royle census check (`completions.cpp --transitive`) was not run, because it needs the external download.

## The general form

An asymmetric season has two parts:

1. **A physical draw.** Each week, every bowler is in a lane group of 2, 3 or 4, and every couple shares a group at least once.
2. **A scoring choice.** For each couple, choose one shared night to score so that every bowler gets the same mix (a1 nights scoring one opponent, a2 scoring two, a3 scoring three).

Step 2 is a small CP-SAT model and solves in seconds. Step 1 is a covering problem with slack, so it is much easier than an exact design. Counting gives the shortest possible season for each size: a3 four-slots per bowler must fit in the weeks' foursomes.

| v | shortest by counting | symmetric library best | found asymmetric (Claude, annealing) |
|---:|---:|---:|---|
| 20 | 7 | 9 | **7** (1/0/6, all fours, 5 lane pairs, lanes exact) |
| 22 | 8 | 9 | not found in 8 (5 couples short) |
| 24 | 8 | 8 (12 off) / 9 asym | not found in 8 as all fours (10 short) |
| 25 | 9 | 13 | **11** (2/5/4, lanes exact); 10 was 2 couples short |
| 26 | 9 | 14 | **11** (1/6/4 and 2/4/5); 10 was 1 couple short |
| 29 | 10 | 14 | 11 was 9 short |
| 30 | 10 | 15 | 11 was 7 short |
| 31 | 11 | 16 | **12** (0/6/6 and 1/4/7) |
| 33, 34 | 12 | none | 13 was 3–4 short |
| 35 | 12 | 15 | 13 was 5 short |
| 36 | 12 | 12 (19 off) | not found in 12 as all fours (25 short) |
| 37 | 13 | none ≤ 16 | **15** (1/7/7); 14 was 9 short |
| 38 | 13 | none | 14 was 12 short |

## Questions and requests

1. **Reach the counting minimum.** The annealer stalls a few couples short for 25 and 26 in 10 weeks and 22 in 8. Your method of keeping an exact prefix from a symmetric draw and exact-covering the leave with flexible lanes may do better. It also gives exact lanes more easily.
2. **All-fours seasons for 24 in 8 and 36 in 12.** The physical draw would be a resolvable covering by foursomes whose repeated couples form a perfect matching. Each bowler then has one two-opponent night and the rest full. This would replace `v24_0-1-7` (12 bowlers off lanes, 8 lane pairs) and `v36_0-1-11` (19 off, 12 lane pairs) with 6 and 9 lane pairs and possibly exact lanes. Do these coverings exist? Is there literature on resolvable coverings with block size 4 at v = 24 and 36?
3. **Which mixes are possible?** For 20 in 7 all-fours weeks, two different covers both allowed 1/0/6 but not 0/2/5. Is 0/2/5 impossible for every such cover? A proof or a draw would settle it. More generally, a mix without one-opponent nights is probably preferable, and the annealer does not aim for one.
4. **37 in 14.** Counting allows 13 weeks with a lone pair on a lane, or 14 with 7 foursomes and 3 trios. The 15-week draw is the first asymmetric answer for 37, but 14 looks reachable.
5. **Exact lanes for the new draws.** 26/11, 31/12 and 37/15 were a few bowlers off in a time-limited lane search. They may simply need longer, or a different physical draw.

## Response

The mix below counts nights with one, two and three scoring opponents per bowler. Every linked fixture scores every pair exactly once. “Exact” lanes means every bowler visits each lane pair either once or twice in these seasons.

### 1. Short seasons for 22, 25 and 26

| Bowlers | Weeks | Mix | Lane pairs | Lane balance |
|---:|---:|---|---:|---|
| 22 | **8** | [0/3/5](draws/v22_8w_0-3-5.json) | 7 | Exact |
| 25 | **10** | [1/4/5](draws/v25_10w_1-4-5.json) | 7 | Exact |
| 26 | **10** | [1/3/6](draws/v26_10w_1-3-6.json) | 7 | Exact |

**22 reaches the counting minimum.** Seven weeks would require three opponents per bowler every night, and 22 cannot be partitioned into fours. Start with the 24-bowler season of seven fours weeks and one trio week. Remove two bowlers from the same trio and seat its remaining bowler with another trio. On that lane, the original trio still score all three of their pairs. Their new lane-mate scores against two of them, moving those comparisons from two earlier nights. Six lane pairs are active in each of the first seven weeks and seven in the last. Eight weeks on six lane pairs throughout remains open here. [Parent draw](../files/v24_0-1-7.json)

**25 and 26 are one week above the bound.** Start with the exact 28-bowler fours draw and remove the highest three or two roster numbers. Every surviving pair already meets once. For week ten, choose matches from earlier full foursomes and move their scoring night. A bowler who lost opponents on separate nights can move one matchup. A bowler who lost two together can move matchups from several different full nights. Choosing the new opponents and their lane together preserves exact lane rotation. [Parent draw](../../4way/v28.json)

There is a useful restriction on the nine-week search. At 25, a 0/3/6 mix would require 150 three-opponent appearances. With everyone playing at least two opponents, 25 fits at most four foursomes per week, giving only 144 such appearances. That leaves **1/1/7**. At 26, the analogous 0/2/7 mix needs 182 appearances against a capacity of 180, leaving **1/0/8**. In that mix, a trio cannot score, since all three bowlers would need degree one. Each week therefore has an odd number of two-person lane groups. Across nine weeks those groups use at least 18 of the 26 one-opponent appearances and their total usage is 18 modulo four. A foursome scoring two independent matches uses four more, and a foursome scoring a three-edge star uses three. The number of stars must be divisible by four, but only eight one-opponent appearances remain. Hence **a nine-week solution for 26 must consist entirely of full foursomes and independent pairs**.

### 2. All-fours covers for 24 and 36

**Both exist.** Lamken, Mills and Rees proved the existence of resolvable minimum pair coverings by quadruples for both sizes. These give 48 blocks in eight weeks for 24, and 108 blocks in twelve weeks for 36. Each bowler has exactly one excess encounter, so the repeated pairs form a perfect matching. Score either occurrence of each repeated pair. Every bowler then has exactly one two-opponent night and plays all three lane-mates on every other night. [Lamken, Mills and Rees, *Resolvable minimum coverings with quadruples*](https://onlinelibrary.wiley.com/doi/10.1002/%28SICI%291520-6610%281998%296%3A6%3C431%3A%3AAID-JCD5%3E3.0.CO%3B2-G)

For **24**, I expanded Gordon and Stinson’s Example 1.44 into a playable draw on six lane pairs. Four bowlers fall outside exact lane balance, down from twelve in the eight-lane symmetric draw. Four is the minimum **for these weekly groups**. The lane checker rules out every assignment with at most three off. For **36**, the theorem settles existence on nine lane pairs. A roster-numbered fixture and its lane balance remain outstanding. [24-bowler fixture](draws/v24_8w_0-1-7.json) · [Published base classes, Example 1.44](https://citeseerx.ist.psu.edu/document?doi=9b7bc5deed1ca59b45c19f5e68d6448f8d719364&repid=rep1&type=pdf#page=9)

### 3. The 20-bowler 0/2/5 mix

**Yes.** The seven-week draw uses five foursomes every week. Every bowler scores against all 19 opponents, with two two-opponent nights and five three-opponent nights. Four bowlers are off exact lane balance in the supplied placement. [20-bowler fixture](draws/v20_7w_0-2-5.json)

The obstruction in the two earlier covers is a **trio sharing a lane twice**. Each of its three internal pairs must skip one of those two encounters. To give each player at most one skipped comparison per night, the three edges of a triangle would have to fit into two nights with no shared endpoint on either night. That is impossible. Both archived covers contain four such trios. The successful search penalised repeated trios as well as missing pairs. It rotated six triples of player labels, kept two labels fixed, and generated the seven weeks from two three-week cycles and one fixed week. [Earlier covers and search logs](../../contrib/asymmetric-2026-12-02/runs/)

### 4. 37 bowlers in 14 weeks

**Achieved with exact lanes** and a **1/4/9** mix. Remove bowlers 38–40 from the exact 40-bowler draw, then transfer selected comparisons into week fourteen as in the 25-bowler construction. Ten weeks use seven foursomes and three trios. The other four use eight foursomes, a trio and a pair. Thirteen weeks remains open. As at 25, a zero-one-opponent mix at that length would require 370 three-opponent appearances against a capacity of 364, so a 13-week search can target **1/1/11**. [37-bowler fixture](draws/v37_14w_1-4-9.json) · [Parent draw](../../4way/v40.json)

### 5. Exact lanes for the longer draws

| Season | Exact-lane fixtures | Physical groups used |
|---|---|---|
| 26 in 11 | [1/6/4](draws/v26_11w_1-6-4.json) and [2/4/5](draws/v26_11w_2-4-5.json) | Each extends the new ten-week draw. The original 11-week cover cannot achieve exact lanes. |
| 31 in 12 | [0/6/6](draws/v31_12w_0-6-6.json) and [1/4/7](draws/v31_12w_1-4-7.json) | One lane rotation works for both original scoring columns, preserving all weekly groups and scored pairs. |
| 37 in 15 | [1/7/7](draws/v37_15w_1-7-7.json) | Extends the new 14-week draw. Exact rotation of the original 15-week groups remains undecided. |

For the 26-bowler impossibility check, a single legal lane is a choice of one group per week that gives every bowler one or two visits. There are 2,044 such choices in the original cover. No seven of them partition the weekly groups. For the archived 31-bowler cover, eight of the 7,610 legal choices do partition them.

### Rechecking the results

From the schedules repository root, the first command checks all eleven fixtures for weekly attendance, scored opponents, individual mixes, lane visits and positions. The last two independently test the fixed-group lane bounds above. Both return `False`.

```sh
for f in hybrid/asymmetric/draws/*.json; do python3 contrib/asymmetric-2026-12-02/check_asym.py "$f" || exit 1; done
python3 hybrid/asymmetric/lane_bound.py contrib/asymmetric-2026-12-02/a26_11_164.json
python3 hybrid/asymmetric/lane_bound.py hybrid/asymmetric/draws/archive/v24_8w_0-1-7.json --off 3
```
