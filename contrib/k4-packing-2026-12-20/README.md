# Packing the 43 full foursomes · 20 December 2026

An exact asymmetric-25 draw contains 43 fully scored foursomes. They share no couple, sit at most one per bowler per week, and fill the weeks 5×7, 4, 4 (type II: diamond and star/paw in different weeks) or 5×8, 3 (type I: same week). All eight known 294 draws reuse two couples between full foursomes, so this packing was a candidate for a short impossibility proof.

## The bare packing exists

Another model found one inside a Steiner system S(2,4,25), with 22 bowlers in 7 foursomes and three in 6. [`other_model_packing.py`](other_model_packing.py) confirms it: 43 foursomes, weeks 5×7, 4, 4, no couple reused, no bowler twice in a week. It can't extend to an exact draw, though. Its three bowlers on 6 already share foursomes, so they can't be the diamond's two high corners, and 43 Steiner blocks are ruled out anyway (`../asymmetric-literature-2026-12-19/steiner_subset.py`). My own plain CP-SAT model ([`pack43.py`](pack43.py)) didn't find one in 10 minutes per type. The bare packing is satisfiable, but hard for CP-SAT from scratch.

## Strengthened packing: undecided

[`pack43_strong.py`](pack43_strong.py) adds what the diamond and star/paw force, with no Steiner assumption:
- u1 and u2 never share a full foursome and both sit out the diamond week, along with two more bowlers x1 and x2;
- the couples u_i–x_j are not in any full foursome;
- the centre w sits out the star/paw week with three bowlers y1–y3, and w–y_k are not in any full foursome.

Week 1 is fixed as a full week with all high bowlers in foursomes.

| Type | Case | Result (15 min, 5 workers, machine shared with other runs) |
|---|---|---|
| II | A: u1, u2, w in different week-1 foursomes | Undecided |
| II | B: w shares u1's week-1 foursome | Undecided |
| I | A | Undecided |
| II | C: w = u1 (one bowler on 5, one on 6) | Undecided |

Deciding these would need a dedicated exact solver or a SAT encoding run much longer. The other model's local searches stall at 5–6 reused couples, and so far only one other Steiner system has been ruled out for the plain packing.
