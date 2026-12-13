# Short asymmetric seasons, 13 December 2026

All four existence questions remain open. The two JSON files here are **incomplete research trials**. Use the [library](../../hybrid/asymmetric/README.md) for complete schedules. The [earlier brief](../../hybrid/asymmetric/brief-2026-12-03.md#asymmetric-seasons) gives the counting bounds, mixes and earlier search results.

| Bowlers | Weeks sought | Mix | Result |
|---:|---:|---|---|
| 25 | 9 | 1/1/7 | [291 of 300](v25_trial.json). Only two scoring patterns survive. An exact draw has [no nonidentity symmetry preserving the weeks](involution.md) and at most [one preserving the scored groups](unordered.md), which must fix exactly three players. |
| 26 | 9 | 1/0/8 | [317 of 325](v26_trial.json), up from [313](../asymmetric-2026-12-03/v26_8w_prefix.json). A solution must break every odd-prime symmetry even of the unordered quartet set. |
| 37 | 13 | 1/1/11 | Fourteen scoring patterns. A solution obtained by deleting three from the published 40 must change at least five intact foursomes. |
| 38 | 13 | 1/0/12 | The zero-star case excludes all two-row rotations of order 19 even with unrestricted weeks. Stronger deletion bounds in both cases. |

A **full foursome** scores all six pairs. A **diamond** omits one edge of a foursome. A **paw** is a triangle with one pendant edge. A **star** scores the three edges from one centre. A **path on three** is a trio scoring two edges. Split independent matches sharing a lane into separate pairs throughout. The mix counts appearances scoring one, two and three opponents respectively.

## Nine-week trials

Both trials use seven lane pairs. Every player has the required mix and balanced positions within each group size. Three players per trial miss exact lane balance and nobody visits a lane pair more than three times. Neither lane placement is claimed optimal. The files list every missing and repeated opponent pair. No pair scores more than twice.

| Trial | Distinct pairs through successive weeks | Missing | Repeats after first |
|---|---|---:|---:|
| 25 | 34, 68, 102, 136, 170, 204, 237, 266, 291 | 9 | 9 |
| 26 | 33, 66, 103, 140, 177, 214, 251, 288, 317 | 8 | 8 |

For 26, use the [threefold template](../../hybrid/asymmetric/brief-2026-12-03.md#the-threefold-rotation-search-for-26-in-nine-weeks). The rotation cycles consecutive triples 1–3, 4–6, …, 22–24 and fixes 25 and 26. Weeks 1 and 2 are fixed after splitting the independent pairs. Weeks 3–5 and 6–8 rotate. To find this prefix, reserve 25–26 and one orbit of three full foursomes in week nine. Leave the other twelve seats for later. Choose the whole triples and transverse foursomes in weeks 1 and 2. In the moving weeks pack orbits of quartets with no repeated pair. All pair orbits outside the twelve reserved players must be covered, and those inside may be used at most once. Test whether the twelve quartet orbits can be placed, with independent shifts, in the two moving week representatives. Finish the remaining seats without symmetry.

**Week nine is optimal for these eight weeks.** After 288 distinct pairs, players 25 and 26 must play doubles together. The other missing pairs form three isolated complete graphs of order four, a triangular prism and a complete bipartite graph with parts of size three. Splitting any of the complete fours loses at least three edges. The two six-player components can contribute at most six each even if allowed to split independently into pieces of size at most four. Keeping all three complete fours leaves twelve players whose best partition into three fours captures ten edges. The resulting bound of 1 + 18 + 10 = 29 is attained. [check.py](check.py) recomputes both bounds from the file.

For 25, remove player 4 from the six rotated weeks of the 26-player prefix, renumber the survivors in order and use those weeks first. Keep the surviving full foursomes from the two fixed weeks. Regroup the remaining seats and the final week using the second scoring pattern below. The trial scores the first 237 pairs without repetition. The final two weeks are a search result with no optimality claim.

**Any exact solution must change at least six scored weeks of either trial.** Test all 126 choices of four weeks to keep, allowing them to move anywhere. At 25, 81 choices already repeat a scored pair. At 26, 52 do. For every other choice, [repairs.py](repairs.py) tries to select enough additional full foursomes to reach 43 or 52. Each new foursome must use six available pairs, no two selected foursomes may use the same pair, and each player has only their remaining three-opponent nights available. All 45 and 74 models are infeasible even before assigning the new groups to weeks. This bound concerns keeping the groups **and their scoring**.

## Scoring patterns at 25 and 37

At 25 every week must have **one pair, one trio and five foursomes**. Both possible seasons have 43 full foursomes and one diamond.

| Remaining foursome | Pairs | Triangles | Paths on three |
|---|---:|---:|---:|
| Star | 9 | 7 | 2 |
| Paw | 9 | 6 | 3 |

At 37 the 14 surviving patterns have 100 or 101 full foursomes and at least eight triangles. Usually every week has one pair, one trio and eight foursomes. At most one week may instead have seven foursomes and either three trios or three pairs and one trio. In the latter case two independent pairs can share a lane.

[profiles.py](profiles.py) enumerates weekly partitions into groups of two through four, then season totals and every distribution of partial scores giving exactly one low appearance of each kind per player in aggregate. It checks the list of degree patterns against all simple graphs without isolated vertices on up to four players. Any triangle consumes the unique two-opponent night of all three players, so the triangles must be vertex-disjoint. The count alone does not establish a draw.

## How many intact parent groups must change?

Delete players from a one-meeting round of full foursomes. An intact group counts as kept if the same four survivors still score all six matches together, in **any** week. These lower bounds count how many intact groups must cease to be full foursomes.

| Target | Any such parent | Published parent |
|---|---:|---:|
| 25 from 28 | 1 | **6** |
| 26 from 28 | 5 | **8** |
| 37 from 40 | 1 | **5** |
| 38 from 40, zero stars | 7 | at least 7 |
| 38 from 40, four stars | 6 | at least 6 |

### Three deletions from any parent

If the deleted three shared a group, its survivor has too many intact three-opponent nights. Otherwise the three pairs of deleted players were in different groups. Their six surviving companions each have their full quota of three-opponent appearances already if all intact groups are kept. This leaves 39 intact groups at 25 or 94 at 37. At least four or six new full foursomes respectively must be made from the other survivors.

Colour every available edge between these other survivors by the deleted player whose trio supplied it. Each colour is a union of disjoint triangles, possibly with vertices missing. In a new full foursome no three vertices can come from one such triangle. The fourth vertex would need three edges in the other two colours, but two edges of the same colour would force the edge between their endpoints to have that colour too. Thus each colour supplies a perfect matching in every new full foursome. Each of its two edges uses a different original trio, and a trio cannot supply two disjoint edges to different full foursomes either. Indeed, every such foursome uses up the single remaining high appearance of each of its four members.

Each deleted player supplies seven trios at 25 or eleven at 37, limiting new full foursomes to three or five. Both fall short.

### Two deletions from any parent

Use the [two lists of trios](../../hybrid/asymmetric/brief-2026-12-03.md#how-much-of-a-one-meeting-parent-can-survive) left by the deleted pair. Exclude the two survivors of their common group and call the other 24 or 36 players ordinary. Let `t` be the number of released intact groups, `d` the number of different ordinary players in them and `r = 4t − d`. There are `u = n − 4t + r` untouched ordinary players, with `n` equal to 24 or 36.

An untouched player needs one further high night. Unless a star centre, they need a full foursome with two neighbours from one trio and one from the other. Call that last neighbour X. Neither edge from X to the first two neighbours belongs to the original trio lists, because the lists intersect in at most one player per pair of trios. Those two edges must come from **different** released groups, since the first two neighbours already met in their trio. Thus all three neighbours are touched, and X was touched at least twice.

A player touched `b ≥ 2` times can serve as X at most `b + 1 ≤ 3(b − 1)` times by their high-night quota. Summing gives at most `3r` such roles. With `s` stars, at least `u − s` distinct new full foursomes are required, each needing an X. Hence

```text
n − 4t + r − s ≤ min(3r, k + t)
```

Here `k` is the required number of full foursomes minus the original intact count. It is 6 at 26, 9 at 38 with zero stars and 8 with four stars. Eliminating `r` gives `3(n − s) ≤ 14t + 2k`, yielding the table.

### Exhaustion for the published parents

[parents.py](parents.py) reads [28](../../4way/v28.json) and [40](../../4way/v40.json), ignoring the weeks. It verifies the pair design and checks every relabelling used in the reduction against the original block list. The deletion sets fall into six cases at 25, one at 26 and two at 37. For three or more releases, take the lexicographically least equivalent set under permutations preserving the deletion. Its first three entries must also be least in their orbit, since improving that triple would improve the entire set. Only those prefixes need extending. Using a subgroup instead of the whole automorphism group would merely give more cases.

[pack.cpp](pack.cpp) removes the retained edges, finds all new four-cliques, then selects edge-disjoint ones respecting each player's high-night quota. Reinstating a released original is already covered at smaller release counts. At 37 it suffices to reach 100 full groups even for a pattern needing 101. Extra full groups can be dropped for this necessary test. In the graph left over it asks for six disjoint triangles at 25 or eight at 37.

| Target | Releases tested | Cases after prefix reduction | Full packings tested for triangles | Survive |
|---|---|---:|---:|---:|
| 25 | 0–5 | 2,162,582 | 2,345 | 0 |
| 26 | 0–7 | 32,074,526 | 0 | 0 |
| 37 | 0–4 | 22,329 | 120,932,352 | 0 |

Counts include equivalent completions. They are diagnostics for this ordering and symmetry reduction.

## Symmetry restrictions

A symmetry of the **scored groups** permutes players and preserves the collection of groups with their scored edges, ignoring weeks, lanes and positions. A symmetry of the **draw** must also take weeks to weeks. In the arguments below, a fixed player is fixed individually. A fixed group or week is fixed as a set.

### At 25 the scored groups have a symmetry group of order a power of two

Suppose there is a symmetry of odd prime order. Write `f` for its fixed players and `m = 25 − f` for its movers. The unique diamond is fixed pointwise because its degree classes have size two. The other partial foursome is fixed, with only a possible rotation of the three leaves of a star. A fixed player's unique low nights (degree one and degree two) are each fixed groups. They can involve only fixed players because a fixed group with both kinds must contain a whole moving triple and one fixed player of degree three.

A group that moves cannot score a fixed-fixed pair, since the same pair would score again. Every fixed-moving match therefore occurs in a full foursome with three movers, except possibly the three edges of the fixed star. Each such full foursome consumes three mover-mover edges. Consequently `3` divides `m` and `fm − 3 ≤ m(m − 1)/2`. With `f ≥ 4` this leaves 4 or 7.

- At four, the diamond's degree-three players have already scored against all other fixed players. Their compulsory one-opponent night is impossible.
- At seven, each fixed player scores three edges against fixed players on their two low nights and needs exactly one further high appearance among fixed players. The seven high appearances among fixed players include two from the diamond. A star with moving leaves would leave five to come from full foursomes, impossible. Thus both partial foursomes lie entirely among the seven. Each fixed player gets six full foursomes with movers. These use all `7 × 6 × 3 = 126` high appearances of the eighteen movers. In particular every full foursome meeting the movers contains one fixed player.

The last case cannot be arranged in weeks. At most five fixed players per week can be in mixed groups, so at least two must play in fixed-only groups. The seven players have only 21 fixed-only appearances across nine weeks. A fixed-only full foursome, the diamond and the star or paw are three different groups of size four. Each forces at least two appearances beyond the minimum two in its week, including when counted together. That requires at least 24 appearances. This contradiction rules out the last case for every resolution.

### At 25 the scored weeks admit only the identity

Consider an involution. The odd roster gives a fixed player, who needs another fixed player on their one-opponent night. Thus the fixed count `f` is odd and at least three. In each fixed week the unique trio is invariant. At least one fixed player scores two in it, either the path centre or a fixed triangle member. Hence the number `F` of fixed weeks is at most `f`. Also `F ≥ 3` because each fixed player's two low nights are fixed and `F` is odd.

If all weeks were fixed, each transposed pair could score against at most six fixed players per member. In a fixed week meeting a fixed player requires the two movers to be in that player's group together. They score against one another once and any other such meeting uses one of their two low nights. Each of these at most three groups accommodates at most two fixed opponents. This would contradict `f ≥ F = 9`. In a moved week each fixed player needs three moving opponents in a separate foursome, so `3f ≤ 25 − f`. The possibilities are `(f,F) = (3,3), (5,3), (5,5)`.

For (5,5), each fixed player meets twelve movers in the four moved weeks, and eight more in the five fixed weeks. Each of their fixed nights other than degree one must therefore include a transposed pair of opponents. In particular each fixed trio contains one fixed player with a transposed pair. The unique star or paw has a fixed centre, one fixed leaf and a transposed pair. The other fourteen fixed high appearances have to pair off in seven foursomes with two fixed high players and two movers. At least six of those seven score the movers against each other, with the diamond the only exception. Four remaining fixed degree-one appearances form two fixed pairs, leaving three more pair groups consisting of transposed players. The five trios include at least three triangles in the star case or two in the paw case. The paw itself scores its transposed pair. Altogether at least `6 + 3 + 3 = 12` internal matches of transposed pairs are required, with just ten available.

An involution would therefore have to fix **three weeks** and **three or five players**. The [involution proof and reproducible search](involution.md) exclude both. With five fixed players, counting forces each mover to have exactly one low appearance or fixed opponent across the fixed weeks, yet any meeting with a fixed player uses at least two of those allowances. With three fixed players, all 26,932 projected group lists in the main search contain a group orbit that cannot appear in any remaining week. The extension allows the other six weeks to be arranged freely. A nonidentity symmetry of the collection of scored groups can fix at most two weeks individually, regardless of how many players it fixes.

This excludes every prime order. By Cauchy's theorem any exact draw has trivial symmetry on the scored weeks. For the scored groups considered without weeks, [order four is also impossible](involution.md#excluding-order-four). The [search with completely arbitrary weeks](unordered.md) rules out five and seven fixed players. The five-fixed search tested 64,892,363 complete projections across all 8,558 reduced inputs. Each has a group orbit that cannot fit into any week. At most one nonidentity symmetry can remain. It must fix [exactly three players](unordered.md#remaining-search), exchange eleven pairs of players, fix at most two weeks and exchange at most two pairs of weeks. The branch with exactly four invariant foursomes entirely on movers is also excluded.

The [two symmetric collections](unordered.md#two-collections-scoring-all-300-pairs) both score all 300 pairs and give everyone the required mix. Their groups can form at most four and three compatible weeks respectively. The best trial arranged into all nine weeks remains at 291 pairs.

### Odd prime orders at 26 and 38

At 26 and in the zero-star case at 38 the missing edges of the full quartet set form the doubles matching. Its symmetries follow automatically from those of the quartets. Let an odd prime order permutation fix `f` players and move `m`. Fixed players are matched to fixed players. A quartet with two fixed players must be fixed pointwise. Mixed quartets therefore have just one fixed player and consume as many mover-mover edges as mixed edges. After reserving the movers' doubles, `fm ≤ m(m − 2)/2`. For positive `f`, the other fixed opponents beyond a player's doubles partner come in threes, so `f ≡ 2 mod 6`. The bound leaves 2 or 8 at both sizes.

Eight would require four full quartets on four matched pairs, choosing one member of each pair per quartet. Each pair of binary columns must show all four combinations. A balanced binary column of length four gives one of just three splits up to complementation. Four columns cannot all give different splits.

At two fixed players the moving population is 24 or 36, giving only the odd prime 3. With no fixed players the possibilities are 13 at 26 and 19 at 38. The checks below exclude **both remaining odd primes at 26**, and 19 at 38, even allowing unrestricted week assignments. By Cauchy's theorem the 26-player quartet set in any solution has automorphism group of order a power of two.

For four stars at 38, a prime order of at least five would fix all four stars pointwise. Their twelve leaves are different, so `f ≥ 12`. Mixed edges must again be in full foursomes and movers have doubles among themselves. The same inequality forces `f = 12`, but 26 movers cannot be met in threes by a fixed player. Order three remains open at 38.

### Order three at 26 with arbitrary weeks

[triples.py](triples.py) sets the fixed players to 24 and 25 using zero-based numbering. The eight moving triples pair off for doubles. Label them consecutively in pairs, with partners at equal positions. A fixed point's eight quartets include 2, 5 or 8 invariant quartets, each containing one whole moving triple. Each triple can be used this way only once. The possible counts are (2,2) and (2,5) up to exchanging the fixed points.

There are eight choices of whole triples up to permuting and flipping the matched triples and exchanging the fixed points. Complete player 24's groups up to the remaining triple permutations, common reversal and independent shifts on each matched pair of triples. One shift can be set to zero by global rotation. This gives 48 partial choices. Complete player 25's groups without further symmetry conditions, dropping repeated matches. There are 13,179 seeds of 16 full foursomes plus doubles.

[quartets.cpp](quartets.cpp) covers the remaining 72 edge orbits with twelve choices among 2,520 moving quartet orbits, each covering six distinct edge orbits. [weeks.cpp](weeks.cpp) reconstructs and checks every labelled pair, generates every potential week and tests compatibility without restricting how the groups are assigned to weeks. A week spends an odd number of doubles and can use at most five, reserving one for every other week.

| Maximum compatible weeks using those candidates | 0 | 1 | 2 | 3 | 4 | 5 | 6–9 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Completed block lists | 6,050 | 8,678 | 1,949 | 291 | 50 | 5 | 0 |

The 17,023 lists have 27,162 candidate weeks in total. Equivalent block lists may occur. The bound of five concerns weeks eligible for a nine-week solution under the doubles budget.

### Two equal rows at 26 and 38

For two orbits of odd prime length `n`, doubles must join the two rows. Align the columns by doubles and translate both rows simultaneously. Count unordered differences within each row up to sign, and directed differences across the rows excluding zero. Each must occur once in the starters. If `a,b,c,d,e` count starters containing 4,3,2,1,0 first-row players respectively, then

```text
6a + 3b + c = 6e + 3d + c = (n−1)/2
3b + 4c + 3d = n−1
```

Up to exchanging rows, the possibilities are (0,2,0,2,0) at 13 and (0,3,0,3,0) or (1,0,3,2,0) at 19. [two_rows.py](two_rows.py) joins complementary difference sets. It orients triples by their shortest gap and pairs by their shorter gap, then identifies starter translations, common multipliers and row exchange. This includes the cyclic quartet sets in the [earlier check](../../hybrid/asymmetric/check_cyclic_quartets.py).

| Players | Raw lists | Normalized | Candidate weeks | Resolutions |
|---:|---:|---:|---:|---:|
| 26 | 4 | 1 | 39 | 0 |
| 38 | 23,780 | 1,204 | 13,756 | 0 |

At 38 a candidate week can spend at most seven doubles. The search branches on an uncovered group with the fewest compatible weeks.

### Complete draws at 37

A prime order of at least five cannot preserve the weeks at 37. At least one player is fixed, since a 37-cycle could not preserve the nonempty set of at most four partial foursomes. Every partial foursome is fixed pointwise. Mixed games must use full foursomes with one fixed player, so `fm ≤ m(m − 1)/2` and `m` is divisible by three. There are at least four fixed players, leaving only `(f,m,p) = (4,33,11)` or `(7,30,5)`.

A fixed player meets three movers in every moved week and none in fixed weeks. This forces eleven or ten moved weeks respectively. Each moved week requires at least five low appearances, all by movers. In a fixed week the movers occupy orbits of groups taking one point from each participating player orbit. With three player orbits none can score three. With six orbits at most four can use a foursome. The required low appearances among movers are therefore at least `11 × 5 + 2 × 33 = 121` or `10 × 5 + 3 × 10 = 80`, exceeding 66 or 60.

## Reproduction

Run from this directory with Python 3.10 or later and a C++17 compiler supporting 128-bit integers. The two dependency commands use uv. The other Python scripts need only the standard library. Keep Python assertions enabled.

```sh
set -e
work=$(mktemp -d)
python3 check.py
python3 profiles.py
python3 fixed_counts.py
c++ -std=c++17 -O3 involution.cpp -o "$work/involution"
python3 involution.py > "$work/main"
"$work/involution" < "$work/main"
python3 involution.py --extra > "$work/extra"
"$work/involution" < "$work/extra"
uv run --with ortools==9.15.6755 python repairs.py
c++ -std=c++17 -O3 pack.cpp -o "$work/pack"
uv run --with pynauty==2.8.8.1 python parents.py > "$work/parents"
"$work/pack" < "$work/parents"
c++ -std=c++17 -O3 quartets.cpp -o "$work/quartets"
c++ -std=c++17 -O3 weeks.cpp -o "$work/weeks"
python3 triples.py > "$work/seeds"
"$work/quartets" < "$work/seeds" > "$work/designs"
"$work/weeks" < "$work/designs"
python3 two_rows.py > "$work/rows"
"$work/weeks" < "$work/rows"
```
