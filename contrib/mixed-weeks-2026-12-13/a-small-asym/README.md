# Asymmetric seasons for 11 to 19 bowlers (Claude, 13 December 2026)

Every length below is the shortest possible, except 15 in six weeks, which trades a week for exact lanes. All draws have exact lanes on the fewest lane pairs that seat everyone, and positions even within each group size.

| Bowlers | Weeks | Mix 1/2/3 | Lane pairs | Bowlers off | File | Library before |
|---:|---:|---|---:|---:|---|---|
| 11 | **5** | 0/5/0 | 3 | 0 | `v11_5w_0-5-0.json` | hybrid, 7 weeks on 5 lane pairs |
| 11 | **5** | 1/3/1 | 3 | 0 | `v11_5w_1-3-1.json` | same |
| 12 | 5 | 0/4/1 | 3 | 0 | `v12_5w_0-4-1.json` | hybrid, 5 weeks on 4 lane pairs, exact |
| 13 | **6** | 0/6/0 | 4 | 0 | `v13_6w_0-6-0.json` | hybrid, 9 weeks on 6 lane pairs |
| 13 | **6** | 1/4/1 | 4 | 0 | `v13_6w_1-4-1.json` | same |
| 14 | **6** | 0/5/1 | 4 | 0 | `v14_6w_0-5-1.json` | hybrid, 9 weeks on 7 lane pairs; `3way/v15_vacant`, 7 weeks |
| 14 | **6** | 1/3/2 | 4 | 0 | `v14_6w_1-3-2.json` | same |
| 15 | 6 | 0/4/2 | 4 | 0 | `v15_6w_0-4-2.json` | 5 weeks (shortest) is 3 bowlers off, 7 weeks is 1 off, 9 weeks is exact |
| 17 | **7** | 0/5/2 | 5 | 0 | `v17_7w_0-5-2.json` | hybrid, 10 weeks on 7 lane pairs |
| 17 | **7** | 1/3/3 | 5 | 0 | `v17_7w_1-3-3.json` | same |
| 18 | **7** | 0/4/3 | 5 | 0 | `v18_7w_0-4-3.json` | hybrid, 9 weeks on 6 lane pairs |
| 18 | **7** | 1/2/4 | 5 | 0 | `v18_7w_1-2-4.json` | same |
| 19 | **7** | 0/3/4 | 5 | 0 | `v19_7w_0-3-4.json` | hybrid, 12 weeks on 8 lane pairs |
| 19 | **7** | 1/1/5 | 5 | 0 | `v19_7w_1-1-5.json` | same |

Where a size has two files, prefer the first: nobody has a night with only one scored opponent. In the 0/5/0 and 0/6/0 draws every bowler scores exactly two opponents every night. A foursome is then scored round the table, and its two opposite couples don't count. (These are solutions of the Oberwolfach problem with cycles 4,4,3 and 4,3,3,3.)

16 bowlers already have five weeks of complete foursomes, which is the shortest possible.

Check: `python3 ../../asymmetric-2026-12-02/check_asym.py <file>`.

## Mixes that survive counting at the shortest length

| Bowlers | Weeks | Mixes | Regular hybrid at this length? |
|---:|---:|---|---|
| 11 | 5 | 0/5/0, 1/3/1, 2/1/2 | No: the number of fours nights must be a multiple of 4 and of trio nights a multiple of 3 |
| 13 | 6 | 0/6/0, 1/4/1, 2/2/2, 3/0/3 | No, by the same divisibility (and 13 can't split into trios for 0/6/0) |
| 14 | 6 | 0/5/1, 1/3/2, 2/1/3 | Only 1/3/2 counts out, and it is impossible (exhaustive, below) |
| 17 | 7 | 0/5/2, 1/3/3, 2/1/4 | No, divisibility |
| 18 | 7 | 0/4/3, 1/2/4, 2/0/5 | Only 1/2/4 counts out, and it is impossible (`../b-hybrid-12-24`) |
| 19 | 7 | 0/3/4, 1/1/5 | Only 0/3/4 counts out; already ruled out (`hybrid/tools/mixed/sat19.py`) |

## Why nothing is shorter

"Complete" means all six couples in a foursome score.

- **17, 18, 19 in 6 weeks.** A week holds at most 22, 25 and 27 couples (groups 4 4 4 3 2, 4 4 4 4 2, 4 4 4 4 3). Six weeks give 132, 150 and 162, short of 136, 153 and 171.
- **14 in 5 weeks.** The mix is 0/2/3 or 1/0/4. With 0/2/3 nobody can be in a pair, so every week is 4 4 3 3: 18 couples a week, 90 in all, short of 91. With 1/0/4 there are 56 three-opponent seats and 14 one-opponent seats. A foursome holding a three-opponent seat is either complete or a star (one bowler scoring the other three), so 4c + s = 56 and 3s <= 14, which leaves s = 0, c = 14 (s = 4, c = 13 needs 17 foursomes and only 15 fit). But two weeks can't both have three complete foursomes: each foursome of one week needs a seat in the other week's two leftover places. So there are at most 3 + 4 x 2 = 11 complete foursomes.
- **13 in 5 weeks.** (Four weeks: 64 < 78 couples.) With 0/3/2 every week is 4 3 3 3: 75 couples, short of 78. With 1/1/3 there are 39 three-opponent seats, all in foursomes, so all ten possible foursomes are used and exactly one of their 40 seats scores fewer than three. A missing couple lowers two seats, so this can't happen.
- **12 in 4 weeks.** The mix is 0/1/3, so weeks are 4 4 4 or 3 3 3 3, with at least three 4 4 4 weeks (36 three-opponent seats). Two 4 4 4 weeks repeat at least three couples. Three of them and a trio week have exactly 66 places for 66 couples, so no repeats are allowed. Four of them have 6 spare places, but six pairs of weeks repeat at least 18 times; a couple meeting m <= 4 times uses m - 1 spare places and accounts for at most 2(m - 1) repeats, so 6 spare places cover at most 12.
- **11 in 4 weeks.** With 1/0/3 there are 33 three-opponent seats but only 32 places in foursomes. With 0/2/2 every week is 4 4 3, with 5 spare places. Any two such weeks repeat at least two couples, 12 in all, and 5 spare places cover at most 10.
- **15 and 16:** 14/3 and 15/3 opponents a week already need five weeks.

### No regular hybrid for 14 bowlers in six weeks

`hyb14_exhaustive.py`. The seven foursomes, two per bowler, are the vertices of a 4-regular graph on 7 vertices with the bowlers as edges. There are two such graphs. Every way to place the foursomes in weeks is covered by 12 cases up to symmetry, and SAT finds no trios and pairs for any of them. Three published hybrids serve as positive controls for the encoding.

## How they were made

- `lanecover.c` + `lanesearch.py`: anneal groups and lane pairs together until every couple shares a lane pair and all lane visits are floor or ceiling, then CP-SAT picks the scored nights. Made 11 to 15 (except 13 in 0/6/0).
- `cyclecover.c` + `ob13.py`: the same, with foursomes scored as 4-cycles. Made 13 in 0/6/0.
- `delete20.py`: delete 1, 2 or 3 bowlers from `v20_7w_1-0-6`, rescore and re-lane. Made 19 (1/1/5), 18 (1/2/4) and 17 (1/3/3).
- `orbit.py` + `finish_cover.py`: CP-SAT with an automorphism of order 3. Made 18 in 0/4/3.
- `cover.c` + `search.py`: anneal groups only, then score and lane by CP-SAT. Made 19 in 0/3/4. `search17.sh` runs it at a constant temperature until a cover has exact lanes; of the eight 17-bowler covers it scored, one did. Made 17 in 0/5/2.

## Not found

- **18 in 7 weeks as a regular hybrid (1/2/4).** Annealing over all 53 sets of week shapes (`hybrid_anneal.c`, `hybsearch.py`, 20 million moves each, two rounds) stopped at a combined miss of 7. Since proved impossible (`../b-hybrid-12-24`).
- **16 in 6 weeks with exact lanes on four lane pairs** (mix 0/3/3 or 1/1/4). Eight annealing runs (`lanecover.c`, up to 350 million moves each) stopped at a miss of 3. Not proved impossible. The library's 0/3/3 hybrid uses five lane pairs.
