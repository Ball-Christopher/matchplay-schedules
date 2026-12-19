# Asymmetric 25 in nine weeks · new structures tried · 19–20 December 2026

**No improvement on 294.** This folder tests structures that start far from the known draws. The best draw built here scores 285. The useful output is a set of structural facts, three exact exclusions and one family that is still open.

All scores below were confirmed with `llm-tests/check_season.py --partial`. Every draw has seven groups a week (five foursomes, a trio and a pair). Lanes are not assigned.

| Idea | Result | Status |
|---|---|---|
| [Full foursomes taken from a Steiner system S(2,4,25)](#1-the-43-full-foursomes-never-come-from-a-steiner-system) | Impossible | Proved; complete check is in the literature folder |
| [Seven weeks rotating under an order-7 permutation, two free weeks](#2-a-rotation-through-seven-weeks-is-impossible) | Impossible | Proved by hand |
| [Grid of low nights with four slope weeks](#4-four-slope-weeks-on-the-grid) | No exact draw | Proved, three cases, seconds each |
| [Grid of low nights, everything else free](#5-the-grid-with-everything-else-free) | Undecided after 15 minutes | Open |
| [Ring of nine by the circle method, 16 free players](#6-a-ring-of-nine-by-the-circle-method) | Undecided after 25 minutes, general and clean versions | Open |
| [Ring of ten (ring plus centre), 15 free players, clean](#7-a-ring-of-ten-and-room-squares) | Undecided after 25 minutes | Open |
| [Ring of ten with two Room-square layers](#8-two-room-square-layers) | Best 285 | All 166 low-collision cases tried, 20 s each |

## Facts used throughout

These hold for any exact draw. They follow from the [forced profile](../asymmetric-2026-12-13/README.md#scoring-patterns-at-25-and-37): 43 full foursomes, one diamond, and either a star with two path trios or a paw with three.

**The leftover graph.** Remove the 258 couples scored in full foursomes. The other 42 couples form a graph H. Twenty-two players have three couples in H: their one-opponent night and their two-opponent night. Three players have six: the two three-opponent corners of the diamond and the centre of the star or paw. (If the centre is also a diamond corner, that player has nine and one other has six.) H is seven disjoint triangles, two paths, a diamond, a star and nine single edges (star profile).

**Who has which low night.** The nine pairs hold 18 different players. The other seven get their one-opponent night as a star leaf (three) or a path end (four). For the two-opponent night, 21 players are in triangles, two are path centres and two are the low corners of the diamond.

**Clean and dirty players.** Six meetings do not score: one in the diamond, three between the star leaves, one between the ends of each path. They involve at most nine players (star) or eleven (paw). So at least 16 players (star) are *clean*: every time they share a group with anyone, it scores, and they meet everyone exactly once.

**The low-night pattern.** Each week has five "low" seats (pair and trio). Twenty players are low in two different weeks. Five players are low in a week only once, because their other low night is inside the diamond or star. Draw the nine weeks as dots. Each of the 20 players is a line joining their two low weeks, and the five are stubs. Every week has five ends.

**Every exact draw has a 20/5 split.** At least five weeks have five full foursomes and a triangle. In such a week 20 players sit in full foursomes and five are low. This split loses no generality, unlike 12/13 or 16/9.

## 1. The 43 full foursomes never come from a Steiner system

**Claim.** In an exact draw, the 43 full foursomes are not 43 of the 50 blocks of any S(2,4,25), even with weeks ignored.

This was found independently in [asymmetric-literature-2026-12-19/steiner_subset.py](../asymmetric-literature-2026-12-19/steiner_subset.py), which is the complete check: it covers all seven overlap patterns of the seven missing blocks and shows that at least five path trios would be needed, against two or three allowed. Use that script as the reference.

[steiner_leave.py](steiner_leave.py) here is a second, separately written check of the main case only: 22 players in one missing block and three in two (five overlap patterns). It asks whether the union of seven K4s splits into nine pairs, nine trios, one diamond and one star or paw, with every player low exactly once at each level. All five are infeasible. It does **not** cover the two patterns where the star centre is also a diamond corner (one player in three missing blocks).

Embedding fewer than 43 of the full foursomes in a Steiner system, or embedding in other designs, is still open.

## 2. A rotation through seven weeks is impossible

Take a permutation of order seven with three cycles of seven players and four fixed players. Suppose it carries week 1 to week 2, and so on through week 7, and leave weeks 8 and 9 free. The seven triangles then rotate, which looks natural.

It cannot work. A fixed player has the same number of opponents in all seven rotating weeks, so that number is three. Their two low nights are in weeks 8 and 9, and give three more opponents. They have 24 − 21 = 3 opponents left, and none of the 21 rotating ones are fixed players (a fixed couple in a rotating week would score seven times). So the four fixed players score all six of their mutual couples in weeks 8 and 9, each with one opponent in one week and two in the other. The scored graph on the four in one week is then a path on four vertices or two separate edges. A path forces all four into one group, which is not an allowed foursome. Two separate edges need two pairs, or a pair and a group where two of them have one opponent each without a common centre. Neither exists.

Cycle types with 11 or 18 fixed players fail sooner: a fixed player would need 21 different moving opponents. The general lesson: a player fixed by a rotation has three opponents in every rotating week, so the fixed players' low nights crowd into the few free weeks. That is why every ring below leaves the non-ring players completely free.

## 3. The grid of low nights

The low-night pattern suggests a five-by-five grid. Put the players in cells (r, c). Rows 1 to 4 are the low players of four "row weeks". Columns 0 to 4 are the low players of five "column weeks". Row 0 holds the five players with one low week: the two low corners of the diamond and the three star leaves.

Counting one- and two-opponent nights by rows and by columns gives 40 − 2c = 36 + 2r, where c and r count path trios in column and row weeks. With two paths this forces both paths into column weeks. The same count with a paw puts all three paths in column weeks. So the pattern is consistent, and it is the most regular pattern possible: the line picture is the complete two-sided graph on 4 + 5 weeks plus five stubs.

This is an assumption. An exact draw need not have this pattern.

## 4. Four slope weeks on the grid

Use the affine plane of order five on the grid. Give row r a slope m(r), all four different. In row week r, the five foursomes are the five lines of slope m(r), each without its point in row r. The row itself is the pair and trio. The five column weeks are free except that column c is low in week c.

This is not covered by the earlier affine bound of 298, which keeps six sets of lines. Here only four are kept.

**No exact draw.** Up to the symmetries of the grid there are three slope assignments. [grid_slopes.py](grid_slopes.py) proves each infeasible in under ten seconds. The model allows every pair, trio and partial foursome that the profiles allow. After the slope weeks, each player has only 12 to 14 opponents left, and they do not form enough four-cliques.

## 5. The grid with everything else free

[grid_free.py](grid_free.py) fixes only the low-night pattern of section 3 (star profile, diamond corners and leaves named in row 0). All 45 foursomes are free. CP-SAT with 14 workers gave no answer in 15 minutes. This is the full problem with one pattern fixed, so that is no surprise. It is listed for completeness.

## 6. A ring of nine by the circle method

Nine players R sit on a ring, numbered 0 to 8. In week w the ring pairs are {w+1, w−1}, {w+2, w−2}, {w+3, w−3}, {w+4, w−4} and player w is alone. This is the classic circle method. The nine play a full round robin in nine weeks. The other 16 players join the ring parts or form their own groups.

Two things make this attractive. Nine weeks is exactly the length of the circle method on nine. And the parts are as small as they can be, so the free players have many ways through the season. The 12/13 search found that more routes helped.

**Routes.** If ring players are clean, each free player meets each ring player once. Their ring companions over the season are then a set of ring pairs and lone ring players that covers the ring exactly once, in different weeks. A ring pair {x, y} plays in week (x+y)/2 mod 9. So a route is a splitting of the ring into pairs and singles with different midpoints. There are only **325 routes**.

**A count.** With the ring clean, the free players share a group 126 times, whatever the layout. They need 120. So all six unscored meetings fall among the free 16, as in the 294 draw.

**Results.** [ring9.py](ring9.py) is the general model (scoring free within the profiles, ring players need not be clean). Exact mode gave no answer in 25 minutes on four workers. Maximise mode is weak: 259 after three minutes, which says nothing about the family. [ring_clean.py](ring_clean.py) is the clean version as a relaxation: every free couple must share a group at least once. It gave no answer in 25 minutes on five workers. **Undecided.**

## 7. A ring of ten and Room squares

Add a centre to the ring: player 9 pairs with player w in week w. Now ten players R play the circle method with no bye. Every R player is in an R pair every week.

If the ten are clean, the structure is forced in a pleasing way.

- Each R player has one night where their R pair plays alone (the weekly pair) and one where it takes a single free player (a triangle). On the other seven nights the R pair takes two free players as a full foursome. That gives 1 + 14 = 15 free opponents. Exact.
- So five R pairs play alone, and they form a perfect matching E0 of R. Five host one player, and form a second matching E1.
- Each of the 15 free players owns a perfect matching of R whose five edges fall in five different weeks. Call this a rainbow matching. There are only **189**.
- The free players' own pairs come in the four weeks without an E0 pair: eight players. The other seven are the three star leaves and four path ends. The counts match exactly.
- The free players share a group 111 times and need 105. Again all six unscored meetings are among them.

Rainbow matchings are what Room squares are made of. A set of nine that splits all 45 edges is a one-factorisation orthogonal to the circle one, which is a Room square of side 9. [room_count.py](room_count.py) finds five kinds of E0 up to the 54 symmetries of the ring, and 212 orthogonal one-factorisations through them.

One small surprise: no two disjoint rainbow matchings use the same five weeks. So E0 and E1 never occupy the same weeks, and every clean ring-of-ten draw has weeks of at least three kinds.

[ring10_clean.py](ring10_clean.py) is the relaxation for this ring: every free couple must share a group at least once, scoring ignored. It gave no answer in 25 minutes on 12 workers. **Undecided.**

**Link to the 28-player design (not checked by computer).** The resolvable design on 28 points from a maximal arc in the plane of order eight contains a ten-point hyperoval, and every block meets it in none or two points. An external line then makes the nine weeks pair the ten points by the circle method. So the known 28-player design is "a ring of ten plus 18", and the ring of ten here is the same skeleton with 15.

## 8. Two Room-square layers

A special case of section 7 that can be searched completely. Suppose the 15 free players split 8 + 7 so that two players on the same side never share an R pair. Then the eight are a one-factorisation G through E0, with E0 removed. The seven are another, G′, with E0 and E1 removed. Two Room squares of side 9 that share a row.

[room_pairs.py](room_pairs.py) lists all 11,114 choices of (E0, G, G′, E1). The two sides always collide: at least two couples share two R pairs. The search scores every choice with at most three such collisions (166 of them) with a CP-SAT model of the remaining groups, 20 seconds each. **The best is 285.** Scores ran from 277 to 285, and 52 choices gave no legal mix in the time. Some runs stopped at the time limit, so 285 is the best found, not a proved maximum for the template. The 10,948 choices with four or more collisions were skipped.

Sample draw: [room_285.json](room_285.json), 285 couples.

The layers make the idle players each week too rigid. Their leftover couples do not fit into the leftover foursomes.

## What the ring results say

The trend from the earlier work continues. Scaffolds of 24, 16 and 12 players gave 290, 293 and 294. A scaffold only helps if the free players keep many routes. The circle method gives the smallest possible parts, but the "different weeks" rule cuts the routes to a few hundred, and a two-layer rule cuts them to almost nothing.

## Reproduce

    cd schedules/contrib/fable-asym25-2026-12-19
    uv run --with ortools python steiner_leave.py        # section 1, seconds
    uv run --with ortools python grid_slopes.py          # section 4, under a minute
    uv run --with ortools python grid_free.py 900        # section 5
    uv run --with ortools python ring9.py pairs exact 1500   # section 6, general
    uv run --with ortools python ring_clean.py 9 1500 8      # section 6, clean relaxation
    uv run --with ortools python ring10_clean.py 1500 12     # section 7 (ring_clean.py 10 is the same model)
    python3 room_count.py                                # section 7 counts
    uv run --with ortools python room_pairs.py room      # section 8, about an hour on one core; add 0..4 to run one E0 class
    python3 ../../../llm-tests/check_season.py room_285.json --partial

[score_physical.py](score_physical.py) takes any physical draw (groups only) and finds the best scoring under the 1/1/7 mix.

## What I would try next

1. **Settle the clean rings with a route search.** With 189 or 325 routes, the exhaustive route method used for 12/13 is small here. It would give the exact maximum for "nine or ten clean players on a circle-method ring", not just feasibility. Other starters on the ring (for example the triple {0, 1, 3} with the pair {4, 8}) and the group Z3 × Z3 in place of Z9 give further rings at no extra cost. `ring9.py` already accepts other starters.
2. **Use the clean set as the scaffold.** Every star-profile draw has 16 clean players, and when the diamond's low corners are a pair, the other eight pairs split the 16 clean players into eight couples. Search for the nine weekly partitions of those 16 first (120 couples, each once, parts of size at most four), with no symmetry assumed, then seat the nine dirty players. This is the 16/9 split with the two sets chosen by the problem, not by a rotation.
3. **Classify low-night patterns.** The grid is one pattern. A short program can list all patterns (graphs on nine weeks with 20 lines and five stubs, plus the pair or trio marking) up to symmetry. Each pattern that fails a cheap clique count, as the slope weeks did, is excluded for good. That is a route to a nonexistence proof that does not depend on any known draw.

Also open: an exact draw with all 300 couples and as few 0/3/6 players as possible. Deleting three players from the 28-player design gives one with 19 such players. Counting shows s ordinary-shaped weeks need at least 31 − 4s such players, so the ladder s = 3, 4, …, 9 is a sequence of exact problems ending at the target.
