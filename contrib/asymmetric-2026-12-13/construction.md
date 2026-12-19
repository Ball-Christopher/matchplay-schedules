# Building an asymmetric 25-player season

The target is nine weeks, each with a pair, a trio and five foursomes. Each bowler must score one opponent once, two once and three seven times. The [profile count](README.md#scoring-patterns-at-25-and-37) forces 43 full foursomes and just three further three-opponent seats in the two partial foursomes. Call a week **ordinary** when all seven groups score every internal match.

The [symmetry exclusion](unordered.md) still allows a structured opening followed by an unrelated ending. Week order is immaterial here.

## Developing five ordinary weeks

**No five ordinary weeks can form an orbit under an order-five player permutation**, even with four free weeks. This test does not assume that the permutation acts on the ending.

A fixed player must be in a full foursome in the starting week because a second low night of the same kind is forbidden. Two fixed players cannot share a group. Thus there are zero or five fixed players. Write the others in rows of length five. The pair occupies two different rows, and the trio three different rows, for the same low-night reason. The two sets of rows can overlap.

Number the moving players from zero, by row. Shift rows independently to put the pair at 0,5 and the trio's unshared rows at their origins. When a row is shared, call the first such row row zero and choose the generator so the trio member is at 1. A second shared row cannot also have offset one, as that repeats the pair. This gives the starter cases below. When five players are fixed, assign their names in order of first use.

| Fixed players | Rows shared | Trio | Starts | Pass individual test | Pack 18 full foursomes |
|---:|---:|---|---:|---:|---:|
| 0 | 0 | 10,15,20 | 89,856 | 1,152 | 0 |
| 0 | 1 | 1,10,15 | 72,520 | 630 | 0 |
| 0 | 2 | 1,b,10 with b in 7–9 | 185,550 | 900 | 0 |
| 5 | 1 | 1,10,15 | 56 | 4 | 0 |
| 5 | 2 | 1,b,10 with b in 7–9 | 140 | 10 | 0 |

[The generator](prefix5.cpp) takes the first unused player and tries every foursome through them with six new, different pair orbits. Each complete starting week gives five weeks without repeats. Counts include equivalent starts.

In the graph of unmet opponents, a future full foursome through a player needs a triangle among that player's neighbours. Find the maximum number of vertex-disjoint such triangles up to the player's remaining high-night quota. The sum of the shortfalls over all players cannot exceed three. For surviving starts, choose the player with the fewest candidate foursomes relative to quota, trying every subset of compatible groups through them. Delete all six edges for each group taken and charge any unfilled high seats to the same budget of three. This allows any arrangement of the remaining groups into weeks. The 25 full foursomes already chosen leave 18 to find.

Run from this directory with a C++17 compiler, keeping assertions enabled.

```sh
work=$(mktemp -d)
c++ -std=c++17 -O3 prefix5.cpp -o "$work/prefix5"
"$work/prefix5"
```
