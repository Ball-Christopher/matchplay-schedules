# Counting weekly low-night patterns · 20 December 2026

How large is a proof by patterns (Fable's direction 3)? A pattern is the 9 × 9 table N[s][t] of bowlers whose one-opponent night is in week s and two-opponent night in week t, with each week's type (triangle or path trio, and where the diamond and the star or paw sit). [`count_patterns.py`](count_patterns.py) counts the tables that pass the obvious necessary conditions: zero diagonal, row and column totals from each week's seats, and at most one shared bowler between two pieces that both score all their couples (for example a pair and a later triangle).

| Case | Labelled tables | Up to relabelling weeks (≈ labelled / 9!) |
|---|---:|---:|
| Star | 7.0 × 10¹⁴ | about 1.9 × 10⁹ |
| Paw | 2.0 × 10¹⁵ | about 5.5 × 10⁹ |

So the weekly route is also in the billions, the same order as the leftover-graph route (about 3 × 10⁹ and 7 × 10¹⁰). Each pattern would still need a packing test; Fable's grid pattern was undecided after 15 minutes. A proof by enumerating patterns would first need much stronger cheap necessary conditions to cut the count by several orders of magnitude.

Run: `python3 count_patterns.py` (about a minute).
