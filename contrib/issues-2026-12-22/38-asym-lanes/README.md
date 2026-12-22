# Lanes in the shortest asymmetric seasons: 20 in 7 weeks, 23 and 24 in 8 (22 December 2026)

**All three draws have better lanes. 20 bowlers drop from 4 off to 3. 23 and 24 stay at 2 and 3 off, but the bowlers who are off now miss
by one visit each, where the published draws keep one bowler on the same lane pair all season. No exact draw was found, and none is proved impossible.**

## Every scored measure

Published, then new. Group sizes, weeks, lane pairs and scoring mix are the same.

| Measure | [20 in 7, 0/2/5](v20_7w_0-2-5.json) | [23 in 8, 0/2/6](v23_8w_0-2-6.json) | [24 in 8, 0/1/7](v24_8w_0-1-7.json) |
|---|---:|---:|---:|
| Bowlers off lane balance | 4 → **3** | 2 → 2 | 3 → 3 |
| Visits out of place, all bowlers | 13 → **4** | 15 → **2** | 19 → **3** |
| Most visits by a bowler to one lane pair | 4 → **3** | 8 → **3** | 8 → **2** |
| Same-lane moves (worst bowler) | 9 (2) → **4 (1)** | 11 (7) → **5 (1)** | 25 (7) → **9 (2)** |
| Lane pairs walked per move | 1.78 → 1.90 (worse) | 2.07 → 2.07 | 1.93 → 2.12 (worse) |
| Repeated groups | 0 → 0 | 0 → 0 | 0 → 0 |
| Position spread | 1 → 1 | 1 → 1 | 0 → 0 |
| Most often a couple share a lane pair | 3 → 3 | 2 → 2 | 2 → 2 |

"Visits out of place" adds up how far each bowler's visits to each lane pair fall outside 1 or 2.

## What is known about the foursomes

Everyone bowls in foursomes every week at 20 and 24, so a draw is a *covering*: every couple shares a group at least once, and the groups sort into weeks.
A 23-bowler draw can come from a 24-bowler one by removing a bowler.
Six coverings are now known, listed in [coverings.txt](coverings.txt) with every way of sorting them into weeks settled completely.

| Covering | Symmetries | Seasons | Fewest off | Common mix |
|---|---:|---:|---:|---|
| 20, type 1 | 8 | 1 | 0 | not 0/2/5 |
| 20, type 2 (**new**, used here) | 64 | 4 | **3** in each | 0/2/5 |
| 20, type 3 (published 1/0/6 draw) | 4 | 1 | 0 | 1/0/6, not 0/2/5 |
| 20, type 4 (published 0/2/5 draw) | 12 | 1 | 4 | 0/2/5 |
| 24, type 1 (published) | 24 | 2 | 3 and 4 | 0/1/7 |
| 24, type 2 (**new**) | 24 | 2 | 3 and 4 | 0/1/7 |

- **The two "known" 24-bowler coverings are one.** Gordon-Stinson and Lamken-Mills-Rees are the same foursomes with the bowlers renamed (nauty). Type 2 is different, and it stops at 3 off too.
- **0/2/5 at 20 can't use a repeated trio.** If three bowlers share a group twice, all three couples have to be left unscored in those same two weeks, and a bowler
  would lose two couples on one night. Types 1 and 3 have exact lanes, but each repeats four trios. That is why the exact lanes of the 1/0/6 draw can't be kept with a 0/2/5 mix.
- **23 can't be better than 2 off from either 24-bowler covering.** Putting the bowler back adds at most one bowler off. 23-bowler draws that don't extend to 24 are possible by counting
  (a bowler may have 0, 1 or 2 nights in the trio), but none was found.

## Not proved

Nothing here rules out exact lanes for a covering nobody has seen. The counts allow them: a lane pair needs 28 places for 20 bowlers with eight of them there twice, and 32 for 24, also with eight.

- **Complete:** a 20-bowler covering can't have a symmetry of order five (`z5.cpp`, 772 million nodes). As a control, the same program finds arrangements missing ten couples, and none missing five, which is also where the annealer stopped.
- **By counting:** the only other prime orders possible are two and three, for 20 and 24. (With seven or more, or five at 24, the fixed bowlers can't all meet, or meet too often.)
- **Searched, not complete:** everything in the next section.

## If someone picks this up

The likeliest gain is a 23-bowler covering that doesn't extend to 24, or any covering with no symmetry. Annealing without a symmetry never got closer than two couples for 20 once repeated trios
were penalised, so it would need a different method, such as completing a good set of weeks exactly.

## Searches

`sym.cpp` anneals the foursomes with a symmetry that moves bowlers and weeks together, then sorts each result into weeks in every way and settles the lanes completely (`col.h`, from `26-hybrid-lanes`).
`cfgp.py` lists the templates: bowlers fixed (up to 14), weeks fixed, and how many foursomes the symmetry keeps in each.

| Search | Templates | Runs | Coverings found |
|---|---:|---:|---|
| 20, order two | 195 | 27,944 | ten templates work; types 1 to 4 only, also in 20,000 longer runs |
| 20, order three | 16 | 2,024 | one template works; type 4 only (637 hits in a longer run) |
| 20, no symmetry | – | 373 | types with repeated trios only, and quickly (58 in 15 seconds) |
| 20, no symmetry, repeated trios penalised | – | 1,620 | none; two couples short at best, in runs of 20 million moves |
| 24, order two | 230 | 15,145 | three templates work; types 1 and 2 only, also in 16,000 longer runs |
| 24, order three | 6 | 600 | one template works; types 1 and 2 only |
| 23, order two | 361 | 28,970 | one template works, and its coverings all extend to 24; the others were three couples short at best, also in 4,600 longer runs |
| 23, order three | 22 | 1,289 | none; six couples short at best |
| 20 on six lane pairs, orders two and three | 813 | 72,324 | 22 kinds that score 0/2/5, all with two trio weeks: 4 or 5 off |
| 24 on seven lane pairs, order three | 7 | 959 | none; three couples short at best, also in 3,700 longer runs |
| 24 on seven lane pairs, order two | 429 | 23,157 | none; six couples short at best |

The templates for 20 and 24 leave out symmetries that keep every week in place, and any that fix more than 14 bowlers.

An annealer that keeps landing on the same few types suggests there are few with these symmetries. It isn't a proof.

**An extra lane pair, with some trios.** The second idea in the brief, `cfgd.py` and `sym.cpp` with `DUMMY=4`.
- **20 on six lane pairs:** one week of four trios and two foursomes gave no covering. Two such weeks gave many that score 0/2/5, but the best lanes were 4 off, worse than 3 off on five.
- **24 on seven lane pairs:** only one trio week fits, with four trios and three foursomes. Two such weeks would be the regular hybrid, already proved 6 off at best. Nothing found: the best attempts, with a symmetry of order three, left three couples who never meet.
- **23 on seven lane pairs** wasn't tried.

## Checks

- All three files pass `contrib/asymmetric-2026-12-02/check_asym.py`. `compare.py`, written separately from the search, makes the table above.
- `check_bound.py` repeats the "fewest off" column with its own week sorting and the library's `lane_bound.py`. It agrees on all eleven seasons, and on which ones can score the mix.
- Controls: the lane solver returns the known 4 off, 3 off and 0 off for the published draws, and the annealer finds the published coverings from scratch.
- `sym.cpp` recounts every covering from scratch before using it.
- An early version compared coverings with too weak a fingerprint and would have merged the two 24-bowler types. The fingerprint now singles out every couple, and agrees with nauty. The first sweeps used the weak one,
  so a second type with the same weak fingerprint could have been skipped there. Every template that gave a covering for 20 or 24 was rerun with the strong one, with no new type.
- Not checked: the website build.

## Speed

8 to 18 million moves a second with a symmetry, 29 million without. A complete lane answer takes well under a second.

## Files

`v*.json` are the draws, rebuilt by `make.sh` from the layouts in `layouts/`. `best.cpp` lists every layout with the fewest off and keeps the evenest one, with the weeks in the best order.
`s20.cpp` is the 20-bowler search without a symmetry, `settle.cpp` settles lanes for given foursomes, and `iso.py` compares coverings.
Rebuild: `mkdir tmp`, then `c++ -O3 -march=native -std=c++17 -o tmp/sym2 sym.cpp`, and the same for the others.
