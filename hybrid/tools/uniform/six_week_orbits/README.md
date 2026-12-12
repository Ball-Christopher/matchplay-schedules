# Symmetries of two 24-bowler hybrid mixes

The targets are two doubles weeks and seven fours weeks, or one doubles week, two trio weeks and six fours weeks. Every couple meets once. All arguments concern the weekly groups and allow arbitrary lane assignments.

## Prime-order symmetries

A symmetry of order five on seven fours weeks must fix at least two weeks. In a fixed week its action on the six groups must fix one group and cycle the other five. Fixing every group would fix all bowlers, since a quartet has only four members. Thus the four fixed bowlers form the same quartet in both fixed weeks, repeating six couples.

For the six-fours target, an order-five symmetry fixes each trio week and the doubles week. A fixed trio week has nine fixed bowlers (three fixed groups and one cycle of five groups). The doubles week has either four or fourteen fixed bowlers (two or seven fixed groups). These counts are incompatible.

An order-seven symmetry cannot fix a fours week, since both the number of groups and their size are below seven. This immediately excludes it on six fours weeks. On seven fours weeks it must cycle all seven. At least three of the 24 bowlers are fixed, since the others move in cycles of seven. No two fixed bowlers can meet in a fours week without repeating that meeting in every fours week. They must therefore form a triangle of unmet couples. Two doubles weeks cannot cover a triangle, nor can a union of six disjoint 4-cycles contain one. This also rules out order seven in the opening seven-week packing needed for spread 1.

Any prime greater than seven fixes every fours week, hence every bowler. Consequently the only possible prime divisors of the automorphism group of either full hybrid are two and three. The order-five and order-seven arguments for seven fours weeks also apply to the spread-1 opening packing.

## Generating six fours weeks from one week

Neither hybrid can have a group of order six acting transitively on six of its fours weeks. This includes both the cyclic group C6 and the group S3. The test allows shorter player orbits and fixed players.

1. A transitive action on six weeks by a group of order six is regular: only the identity fixes a week. If a nonidentity element fixes two players, they cannot meet in those six weeks. A set of six fixed players would need to meet all five of their opponents from that set in the remaining weeks, using up every remaining opponent slot. For the seven-fours target this would require splitting six players into quartets. For the six-fours target it would require two clash-free trio partitions of six: any trio in the second week takes two players from the same first-week trio. More than six fixed players already exceed five opponent slots. Thus each nonidentity element fixes at most five players.
2. Enumerate all actions on 24 players satisfying that bound. A transitive player orbit is a coset space of a subgroup. Each of C6 and S3 has one type of transitive action of each size 1, 2, 3 and 6, since subgroups of each possible index are conjugate. There are two admissible combinations of player orbit sizes for C6 and six for S3.
3. In a starting quartet, every opponent pair must have six distinct images and its orbit must differ from those of the other five pairs. Otherwise some pair repeats. To get a full starting week, cover the 24 players with six such quartets, using each pair orbit at most once. Exhaustive search finds no cover in any of the eight actions. For the four-layer regular actions, a positive control finds five disjoint quartets and independently recounts all 180 meetings across the six shifts.

Run `python3 hybrid/tools/uniform/six_week_orbits/check.py` from the repository root with Python 3 and a C++20 compiler. The [subsequent check of prime orders two and three](../check017/packing24/symmetry.md) also rules out actions of order six with the fours weeks split into smaller orbits.

## Regular actions on all 24 bowlers

Neither hybrid admits a group of symmetries acting regularly on the players (one group element carries each player to each specified player). The checker covers all 15 groups of order 24 and allows every permutation of weeks that preserves their sizes. It recovers full one-trio, seven-fours seasons for two of the groups and recounts the 276 couples directly. Run `python3 hybrid/tools/uniform/six_week_orbits/regular24.py`.

To see why the group list suffices, the number of Sylow 3-subgroups is one or four. A normal Sylow 3-subgroup has a Sylow 2-subgroup as a complement. Otherwise conjugation acts transitively on four Sylow 3-subgroups. The image in S4 has order 4, 8, 12 or 24. An image of order 4 or 8 would put all four Sylow 3-subgroups in a kernel of order at most 6, which is too small. An image of order 24 gives S4 itself. For order 12 the image is A4, and the inverse image of its normal Klein four-group is a normal Sylow 2-subgroup with a Sylow 3-complement. The checker constructs both kinds of semidirect products from the five groups of order eight and adds S4.

For each possible week stabilizer, the checker builds a starting week from its orbits of disjoint groups. It develops the week under all player translations and excludes repeated meetings. In any developed set of weeks, the opponents of the identity player determine all meetings by translation. The last step chooses week orbits whose sizes give the required mix and whose opponent sets partition the other 23 players.
