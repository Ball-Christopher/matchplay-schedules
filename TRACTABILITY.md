# Schedule research priorities, 12 December 2026

This is an estimate of the work to get a **verified result**, based on the [issue list](OPEN_ISSUES.md), [open problems](OPEN_PROBLEMS.md) and [qualifying table](qualifying/README.md#open-max-meetings-or-max-follows-not-proven-optimal). Rank 1 is the most promising first attempt. A new witness suffices for an existence question. A failed search settles only the family exhaustively checked. A lane improvement can be useful even when the optimum is unknown.

## Overall order

| Rank | Target | Reason and first experiment |
|---:|---|---|
| 1 | Joint week order and lane search for 20 in fours | The revised draw has 25 bowler-weeks at lane gap three, down from 39. Both designs have now been exhausted over exact lane assignments and week orders. Reaching both gaps of two requires new foursomes. [Result](contrib/prefix-2026-12-12/README.md) |
| 2 | Improve lane counts for fixed hybrid and asymmetric seasons | [Hybrid 28 and 36](hybrid/README.md#exact-lanes-for-28-and-36-bowlers) now have exact lanes for 6/0/7 and 3/1/10. [Mixed weeks](contrib/mixed-weeks-2026-12-13/e-lanes/README.md) give exact lanes for 2/3/9 and bring asymmetric 23 and 24 to two and three bowlers off. The 36-bowler 1/2/10 hybrid is exact since 23 December 2026 ([method](contrib/issues-2026-12-23/01-hybrid-36-13/README.md)). Asymmetric 20, 23 and 24 all need different foursomes to improve further. |
| 3 | Qualifying, first four cases below | Small enough for exact subproblems or a rotation with one extra block. Each has a direct scoring test. |
| 4 | Main rounds at 24 and 36 with spread 2 — settled | [Both new rounds](contrib/prefix-2026-12-13/README.md) have exact lanes and distinct foursomes. The 24-bowler round keeps lane gaps at two or less throughout. The 36-bowler round also has four clash-free oil blocks. |
| 5 | Remaining qualifying, ranks 5–10 below | Test smaller code bounds and restricted constructions before a full search. |
| 6 | Two rounds at 36, oil first then main first | Only one block above the lower bound in each case. A different second round is needed and the main opening rules out an entire relabelling family. |
| 7 | Nine lane pairs at 33 then 34 in twelve weeks with a common mix | **Solved 22 December 2026** for both ([method](contrib/issues-2026-12-22/36-lanes-33-34/README.md)). |
| 8 | Mixed hybrid seasons at 25, 31, 26, 34, 38 and 39 | Try 25 in ten weeks and 31 in thirteen first. Several mixes are available, but earlier short cyclic searches stalled. |
| 9 | Remaining qualifying, ranks 11–18 below | Even before assigning lanes several exceed the repository’s best known social golfer length. |
| 10 | Asymmetric 25 and 26 in nine weeks, 37 in thirteen (38 solved 22 December 2026) | Trials reach [294/300](contrib/asymmetric-2026-12-15/README.md), [317/325](contrib/asymmetric-2026-12-13/README.md) and [664/666](contrib/issues-2026-12-22/34-asym-37/README.md). Reaching 300 from any known 294 changes at least five physical weeks. At 26 any repair of the trial changes at least six weeks. At 25 [the scored groups must have trivial symmetry](contrib/asymmetric-2026-12-13/unordered.md), even if the weeks can be arranged freely, and so must [the physical weeks](contrib/issues-2026-12-22/32-asym-25/README.md). At 26 the foursomes [can't have any symmetry](contrib/issues-2026-12-22/33-asym-26/README.md), even one that ignores the weeks. |
| 11 | 88 in fours, every couple once | **Solved 22 December 2026** ([method](contrib/issues-2026-12-22/20-lane-88/README.md)) |
| 12 | Hybrid 37 within sixteen weeks — settled | [0/6/8 takes fourteen weeks](contrib/mixed-weeks-2026-12-13/d-hybrid-34-38/README.md), the fewest possible, with exact lanes since 23 December 2026. |
| 13 | Uniform hybrid 24 and spread 1 in fours — settled | [Exhaustive enumeration](hybrid/tools/uniform/check017/packing24/README.md) rules out 1/2/6, 2/0/7 and spread 1 ([paper on 2/0/7](https://github.com/Ball-Christopher/packing24)). The [1/2/6 draw](hybrid/README.md#a-nine-week-126-draw-with-two-repeated-couples) is optimal at 274 couples. |
| 14 | General minimum spread and full existence classification for one-meeting fours | Require proofs or constructions across infinitely many sizes. Individual witnesses only answer special cases. |

## Qualifying order

Here M×K means M lane pairs of K bowlers. B counts blocks. Ranks compare the likelihood of closing the first unresolved score field, with ties broken by the usefulness of the first experiment. The ranking is subjective. In particular, the number of repeats is a poor proxy for the effort needed to reach zero.

| Rank | M×K | B | First experiment or obstacle |
|---:|---|---:|---|
| 1 | 10×4 | 11 | Develop ten mixed weeks and search for a final transversal, as at 9×4. The published opening cannot extend. |
| 2 | 3×4 | 10 | Enumerate groupings with a three-meeting cap before solving follow directions. The 56 archived candidates all fail. |
| 3 | 6×4 | 7 | **Solved 22 December 2026** ([method](contrib/issues-2026-12-22/45-other-entries/README.md)). |
| 4 | 10×5 | 9 | **Solved 23 December 2026** ([method](contrib/issues-2026-12-23/03-qualifying-10x5x9/README.md)). |
| 5 | 4×5 | 9 | Seek or exclude 20 balanced quaternary words at distance at least seven. |
| 6 | 5×4 | 12 | **Solved 22 December 2026** ([method](contrib/issues-2026-12-22/45-other-entries/README.md)). |
| 7 | 6×5 | 11 | **Solved 22 December 2026** ([method](contrib/issues-2026-12-22/45-other-entries/README.md)). |
| 8 | 6×5 | 12 | **Solved 22 December 2026** ([method](contrib/issues-2026-12-22/45-other-entries/README.md)). |
| 9 | 9×4 | 11 | **Solved 22 December 2026** ([method](contrib/issues-2026-12-22/45-other-entries/README.md)). |
| 10 | 8×4 | 10 | **Settled.** The [cyclic construction](qualifying/README.md#ten-block-draw-for-32-bowlers) leaves one unused opponent per bowler. The same draw reaches all ten bounds at 10, 11 and 12 blocks. |
| 11 | 6×5 | 7 | The repository lists only six blocks even without lane balance. |
| 12 | 7×5 | 8 | The published draw has sixteen repeats. A solution would also improve the recorded unrestricted length. |
| 13 | 8×5 | 9 | Try a field-based eight-block construction with trades before extending. |
| 14 | 9×5 | 10 | More unused opponents than at eleven, but cyclic difference constraints are tight. |
| 15 | 10×5 | 10 | Every lane word must be a permutation. Search for 50 with at most one agreement. |
| 16 | 10×5 | 11 | Exceeds the recorded unrestricted length by two blocks. |
| 17 | 10×5 | 12 | Only one unused opponent per bowler. |
| 18 | 9×5 | 11 | Every couple must meet exactly once, with all lane counts also balanced. |

The [hybrid literature audit](hybrid/LITERATURE.md) is separate editorial work. The two housekeeping notes in the checklist describe archived files.
