# No involution of a nine-week draw at 25

**If an exact 1/1/7 draw exists, the only permutation of bowlers taking its scored weeks to scored weeks is the identity.** This holds even if lane numbers and positions may change. The [earlier bounds](README.md#symmetry-restrictions) exclude odd prime orders and reduce order two to three fixed weeks with either five or three fixed players. Any nontrivial finite symmetry group would have an element of prime order.

**Stronger result.** Even if only the collection of scored groups is preserved, a nonidentity symmetry can fix at most two weeks individually. It suffices to check involutions, since the group has order a power of two and taking a power preserves any weeks already fixed. In fact [every nonidentity symmetry of the collection has order two](#excluding-order-four). The [subsequent search with arbitrary weeks](unordered.md) goes further and excludes all nonidentity symmetries of the scored groups, even if no week is preserved.

For the draw result alone, use the short argument for five fixed players and the first two rows of the [three-player search](#counts-and-reproduction). The additional group counts and search rows establish the stronger result.

## Setting

Every pair of players scores exactly once. Each player scores one opponent once, two opponents once and three opponents seven times. Call the first two appearances low and the others high. The [scoring inventories](README.md#scoring-patterns-at-25-and-37) give one pair, one trio and five foursomes per week. Of the 45 foursomes, 43 are full, one is a diamond (one missing edge), and the last is either a star or a paw (a triangle with a pendant edge). Among the nine trios there are two paths with the star or three paths with the paw. All the other trios are triangles.

An involution fixes some players individually and swaps the rest in pairs. A fixed group or week is invariant as a set, including its scores. A group that scores two fixed players against each other, or scores the two members of a swapped pair against each other, must be invariant by uniqueness of the score. Both partial foursomes are invariant by uniqueness of their shapes. Each fixed player's two low groups are invariant by uniqueness of the degrees.

## Five fixed players

Suppose the involution permutes the weeks and fixes three. An invariant group must occur in a fixed week. In each of the six moved weeks every fixed player is therefore in a full foursome with three movers. The five fixed players are in separate groups.

Each mover has seven requirements, namely five fixed opponents and two low nights. A moved week can satisfy at most one, so every mover needs at least one requirement in the three fixed weeks. Count those requirements over all 20 movers.

- Each fixed player meets 18 movers in the six moved weeks. That leaves `5 × (20 − 18) = 10` scores against movers in fixed weeks.
- In a moved week the pair and trio account for all five low seats, occupied by movers. That leaves `2 × 20 − 6 × 5 = 10` low appearances by movers in fixed weeks.

This gives exactly one requirement per mover in fixed weeks. Yet any mover scoring against a fixed player in such a week must share the group with their swapped mate. If low, the mover meets two requirements immediately. If high, the fourth seat must belong to another fixed player, so the mover scores two fixed opponents. Either way the ten required scores are impossible.

## Allowing the other six weeks to be arbitrary

Assume from here on that an involution preserves the **collection of scored groups**. Suppose three specified weeks are invariant. Each fixed player has to be in an invariant group in each such week. The remaining six weeks need not map to weeks. In particular, an invariant group can occur outside the three specified weeks.

### Five or more fixed players

Let `f` be the number of fixed players. It is odd and at least three, since a fixed player's sole opponent on their degree-one night must also be fixed. A group exchanged with another can contain a fixed player only in a full foursome with three movers. Let `N` count such foursomes, counting the two members of each orbit separately.

[fixed_counts.py](fixed_counts.py) counts the possible group inventories. For each of the pair, path and triangle types, choose how many groups are entirely fixed players and how many are invariant with movers. The rest occur in exchanged pairs. A mixed invariant trio has a fixed player of degree two. An invariant pair of movers consists of a swapped pair. The diamond can be all fixed, all movers, or mixed with its missing edge between either the two movers or the two fixed players. The star or paw can be all fixed or have a fixed centre and leaf. Match the fixed players' degree-one and degree-two totals to `f` each.

Choose the number of all-fixed full foursomes. The remaining scores between fixed players determine the number of full foursomes with two fixed players, each supplying one score. The unused scores internal to swapped pairs determine the number of invariant full foursomes on movers, each supplying two. Finally, the unused high appearances of fixed players give `N`. Both `N` and the remaining number of full foursomes on movers must be nonnegative and even.

For `f ≥ 9` no inventory survives, even without any assumption on weeks. For five and seven use the following additional tests.

- The three specified weeks need at least three invariant pairs and three invariant trios. All `N` foursomes must fit into the other six weeks, so `N ≤ 30`.
- At seven, a week with five such foursomes has two fixed players left. They must form the pair, since a trio cannot have exactly two fixed players. With `p` all-fixed pairs and `u` invariant pairs of movers, at most `min(p, p + u − 3)` all-fixed pairs are available outside the three weeks. Hence `N ≤ 24 + min(p, p + u − 3)`.
- At five, each specified week needs an all-fixed pair, an all-fixed trio or an invariant foursome with zero or four fixed players. Otherwise the trio contains one fixed player and the other four fixed players occupy two invariant foursomes. The remaining three foursomes cannot be exchanged in pairs.

No inventory survives at seven. At five the only remaining counts are as follows.

| Full foursomes with one fixed player (`N`) | Star inventories | Paw inventories |
|---:|---:|---:|
| 26 | 6 | 9 |
| 28 | 22 | 20 |
| 30 | 23 | 14 |

Each fixed player has an odd number of invariant high groups, since the other high groups occur in pairs. Each invariant high group gives at least one fixed opponent, and the degree-one group also gives one. With only four fixed opponents, the invariant high count is one or three. Including both low groups, the player therefore has three or five invariant groups. Exactly `(30 − N)/2` players have five. They each have two invariant groups outside the three specified weeks.

- **None, when N = 30.** All fixed players are in separate full foursomes throughout the six other weeks. This is exactly the situation needed for the [seven requirements argument](#five-fixed-players). All five foursomes there are full, even though the six weeks need not map to weeks.
- **One, when N = 28.** Both extra groups would have only one fixed player. Each would have to be an invariant trio, repeating that player's degree-two appearance.
- **Two, when N = 26.** Only these two players can be in invariant groups outside the three weeks. Each must spend their degree-two appearance there. Otherwise both of that player's extra groups would have to include and score the other player, repeating their match. The three invariant trios in the specified weeks now use all three other players' degree-two appearances, one apiece.

Let `s` of those three trios be all-fixed paths. An all-fixed triangle would consume three fixed degree-two appearances, so each of the other `3 − s` trios has just one fixed player. The paths use `2s` fixed degree-one appearances, hence `s ≤ 2`. For each of the `3 − s` fixed players in mixed trios, their degree-one appearance gives one fixed opponent and their trio gives none. Their single invariant high appearance must therefore give all three remaining fixed opponents.

This requires at least one all-fixed foursome. At most three fixed players could score three fixed opponents in a single group. Indeed, each of the two players with five invariant groups must use their three high groups to score one fixed opponent each. An all-fixed full foursome is therefore impossible. An all-fixed diamond or paw would need fixed degree-two appearances, all used already. This leaves only the unique star, which supplies one such high appearance and uses three more fixed degree-one appearances. We would need both `3 − s ≤ 1` and `2s + 3 ≤ 5`, a contradiction.

## Three fixed players

In each of the three specified weeks the unique trio is invariant. A path has a fixed centre and a triangle has a fixed member, so each trio consumes at least one fixed player's degree-two appearance. This uses all three.

An all-fixed trio is impossible. Its degree-two player would have met both other fixed players, yet their degree-one group must give them a fixed opponent. Thus each trio contains one fixed player with a swapped pair. The other two fixed players in that week must share an invariant group, since every other group has even size. They score each other, as omitting their edge in the diamond would give them two more degree-two appearances.

The three trios have different fixed players, so the three weeks score all three fixed-fixed edges. Each fixed player must have degree one on one of these edges and degree three on the other. The star or paw has a fixed centre A, one fixed leaf B and a swapped pair. Write C for the third fixed player. Up to renaming and reordering this forces the following groups.

| Week | Group with two fixed players | Fixed player in trio | Pair group |
|---|---|---|---|
| AB | Star or paw with A high and B low | C | Swapped pair |
| BC | Full foursome or diamond with B and C high | A | Swapped pair |
| AC | Pair | B | A and C |

No other invariant group can contain a fixed player. An invariant trio would need another fixed degree-two appearance. An even group would need at least two fixed players and their score has already been used, with the missing edge of a diamond again impossible. Consequently each of the remaining six weeks has three full foursomes each with one fixed player, two foursomes of movers, one trio of movers and one pair of movers.

### Counting invariant groups

Call each of the eleven swapped pairs an **axis** as in the code. Its two members score each other in exactly one invariant group. Use the following parameters.

- `r = 0` for the star or `1` for the paw. Of the three invariant trios, `t = r + 2k` are paths, with `k = 0` or `1`. The remaining paths are exchanged in pairs.
- `d = 1` if BC is the diamond and `0` otherwise.
- Outside the fixed weeks there are `a = 2e` invariant pair groups, since the other pair groups are exchanged in twos. Let `b` count the invariant foursomes there.
- Let `u` count invariant full foursomes consisting only of movers, anywhere in the season.

Count the eleven scores internal to axes. The invariant pair groups of movers give `2 + 2e`, the triangles `3 − t`, the paw `r`, and the BC group `1 − d`. A diamond on movers has a missing edge within one axis and scores the other axis internally, contributing `1 − d`. Each invariant full foursome on movers contributes two. Thus

```text
11 = (2 + 2e) + (3 − t) + r + (1 − d) + (1 − d) + 2u
 u = 2 + d + k − e.
```

There are `2 + (1 − d) + u = 5 + k − e` invariant foursomes. This is odd because the total is 45, so `k` and `e` have equal parity. Each fixed week has a positive odd number of invariant foursomes, leaving either zero or two outside. The table below covers every possible `(a,b)`. Only `(0,0)` is needed for a symmetry that permutes the weeks.

### Exhaustive check

The search keeps only the axis of a mover. This loses information, so a passing list would need further testing. A failure suffices to exclude the original draw.

1. [involution.py](involution.py) chooses the path weeks, the location of the diamond and the numbers of invariant full foursomes on movers in each fixed week and outside. Label the eleven axes by the slots where they score internally. Try every axis in each remaining slot of an invariant group. Reject duplicate seats in a fixed week, repeated low degrees or fixed opponents, and repeated scores between two whole axes.
2. Each exchanged pair of groups projects to one set of axes, with one player from each axis in each group. Indeed, a full group, triangle or pair cannot include both members without repeating their score. Two swapped path endpoints would each repeat degree one. In a fixed week, partition the remaining axes into sets of four for the exchanged full foursomes.
3. Between two axes there are four scores in two orbits, corresponding to the two perfect matchings. An invariant foursome containing both axes uses both orbits. A projected scored edge in exchanged groups uses one. Two projected cliques cannot share three axes. Label the two ends of each axis 0 and 1. The matching on an edge is the XOR of the two chosen labels. The three XORs around a triangle sum to zero modulo two, so a second clique cannot reverse all three matchings. The search enforces this test on the full foursomes and limits each axis pair to two orbits throughout.
4. [involution.cpp](involution.cpp) first chooses the `6 − b/2` exchanged pairs of full foursomes on movers outside the fixed weeks. For each axis let `L` count low degrees and `S` count fixed opponents already supplied by invariant groups. Let `R` count invariant groups containing this axis outside the three fixed weeks. Each member needs exactly `6 − R − (2 − L) − (3 − S) = 1 + L + S − R` appearances in these full foursomes. Exhaust one axis at a time, taking its groups in increasing order. Then for each fixed player partition the nine axes still to meet into three triples for the mixed foursomes.
5. The remaining trios project to two triangles and one path if `k = 0`, or three triangles if `k = 1`. Try all partitions of the axes still needing degree two into the triangles and any path centre. Choose any path endpoints still needing degree one. The remaining edge orbits must form a matching on exactly the axes still needing degree one.
6. For each completed list, choose two foursomes of movers, one mixed foursome for each fixed player, one trio and one pair. Allow both copies of an exchanged pair of foursomes in the same week. Each axis must supply exactly two seats, counting an invariant group as using both members. Take the union of the group orbits seen in all such candidate weeks. **Every list has at least one orbit absent from this union.** There is no need to check orientations or whether the candidate weeks are mutually compatible.

In the main run identical projected inputs are merged. For the extra cases the Python script also permutes axis labels and sorts sets within each role before comparing residual problems. It uses incidence colours to choose a permutation, then requires equality of the explicitly relabelled data. The three fixed opponents and the three sets of unused axes may each be reordered because their original association is no longer used. The star and paw cases can merge here if the remaining constraints agree.

## Excluding order four

This argument concerns symmetries of the scored groups alone. Suppose such a symmetry `g` has order four. Its square is an involution with a multiple of four movers, since only the four-cycles of `g` move under its square. The [fixed player counts](#five-or-more-fixed-players) leave three, five or seven fixed players, of which only five is congruent to 25 modulo four.

The diamond and the star or paw are each preserved by `g`. Its square fixes them pointwise. The diamond has two degree classes of size two, the paw has only two interchangeable vertices, and a permutation of the three star leaves whose order divides four has square the identity. Thus **both partial foursomes lie on the same five fixed players** and overlap in at least three.

The overlap cannot include the centre of the star or paw. At least two of its incident edges would be in the overlap and the diamond omits just one. For a paw the remaining three players include its two degree-two vertices. The diamond would have to omit the edge between them, repeating their degree-two appearances. Only the star is possible, with precisely its three leaves in the overlap.

Let E be the star centre and D the fourth member of the diamond. Under the square of `g`, E must score a fixed opponent on its degree-one night. That can only be D, since E has met the three leaves. Both partial foursomes are already used. A path with E as a fixed endpoint would need another fixed endpoint, but all three leaves have spent their degree-one appearances. Thus DE is a pair.

Only the diamond's omitted edge remains among the five. Its endpoints have already used degree two in the diamond and degree one in the star or the DE pair. They must score together in a full foursome. The omitted edge is invariant under `g`, so this foursome is also invariant. Its two other players must lie outside the five, since every other fixed-fixed edge has scored. Yet `g` preserves that two-element set, so its square fixes both players. This contradicts the fixed count of five.

The [odd prime exclusion](README.md#symmetry-restrictions) and the absence of order four imply that every nonidentity symmetry has order two. Such symmetries commute, since the product of two is its own inverse. The symmetry group of the scored groups is therefore an elementary abelian 2-group, possibly trivial.

## Counts and reproduction

The first two rows alone finish the draw symmetry proof. The last five extend the three-player result to unrestricted arrangements of the six remaining weeks. Counts describe this search order and can include equivalent lists. Candidate weeks are summed over lists.

| Invariant pairs/fours outside | Inputs | After mover fours | After mixed fours | Complete lists | Candidate weeks | Survive |
|---|---:|---:|---:|---:|---:|---:|
| 0/0 star | 19,568 | 8,546,448 | 177,860 | 6,996 | 688 | 0 |
| 0/0 paw | 44,792 | 20,511,056 | 482,728 | 19,936 | 1,976 | 0 |
| 0/2 | 56,610 | 418,034 | 6,622 | 348 | 34 | 0 |
| 2/0 | 74,118 | 20,211,175 | 338,469 | 323 | 30 | 0 |
| 2/2 | 929,922 | 47,131,000 | 785,336 | 573 | 54 | 0 |
| 4/0 | 348,432 | 79,640,460 | 161,100 | 1,416 | 264 | 0 |
| 6/0 | 71,760 | 0 | 0 | 0 | 0 | 0 |

Run from this directory with Python 3.10 or later, assertions enabled, and a C++17 compiler such as Clang or GCC. Compare the counts with the table. The executable exits unsuccessfully on any survivor.

```sh
set -e
work=$(mktemp -d)
python3 profiles.py
python3 fixed_counts.py
c++ -O3 -std=c++17 involution.cpp -o "$work/involution"
python3 involution.py > "$work/main"
"$work/involution" < "$work/main"
python3 involution.py --extra > "$work/extra"
"$work/involution" < "$work/extra"
```
