# Lane-exact 88: solved · 22 December 2026

**A lane-exact schedule for 88 bowlers exists: `index1_88.json`.** It has 29 weeks of fours on 22 lane pairs. Every couple meets exactly once, and every bowler visits 15 lane pairs once and 7 twice. Each bowler holds each position 7 or 8 times, and after every week their position counts differ by at most 1. This was the only open size below 160.

## Method

- **Bowlers.** Three layers of Z_29 plus one fixed bowler ∞. Bowler x in layer c has id 29c + x and ∞ is 87; the `weeks` use id + 1.
- **Weeks.** Week i is week 0 with i added to every x. The map x → 7x has order 7 mod 29 and keeps week 0 fixed. Week 0 is therefore {∞, 0, 0′, 0″} plus the seven images of each of three base groups: `[72,48,85,51]`, `[64,78,10,16]` and `[21,36,56,13]`. The three groups use one bowler from each of the 12 seven-bowler orbits. Every couple meets once if the 6 same-layer and 12 cross-layer pairs hit each difference class once.
- **Finding designs is easy.** Random choice gives one in roughly 400,000 tries, under a second.
- **Lanes use only x → 7x.** It fixes 4 bowlers, week 0 and lane pair 1, and turns the other lane pairs in three cycles of 7. What is left to choose is the lanes of 4 base weeks plus three shifts in week 0. The search is annealing over those, swapping two groups in a week.

**Counting.**
- Lanes can't also follow the Z_29 shift. All 22 lane pairs would be fixed, so ∞ would stay on one for all 29 weeks. This also rules out lanes that follow Z_87.
- Under order 7 the counts fit. Each fixed bowler gets lane pair 1 once, in week 0, and the three cycles 2, 1 and 1 times in the base weeks.
- A rough independence estimate gave about e^60 lane layouts per design, so one was expected.

**Difference from the earlier search.** That one used Z_21 on four layers plus 4 fixed bowlers, which asks both the design and the lanes to follow order 21. Here the design has a group of order 203 (29 × 7), and the lanes follow only its order-7 part.

## Search record

- The first, slow version (2 million moves/s) finished about 60 restarts between 1 and 4 off.
- The table-driven version runs at about 9 million moves/s. Temperature 0.5 to 0.22 and 100 million moves per restart reached 0 on the fourth design (its second restart, 788 million moves in all, 89 seconds).
- "Off" is the sum of squared visits outside 1–2 over orbit representatives. A fixed bowler's visits count one cell per cycle.

To repeat it:

    clang++ -std=c++17 -O3 -march=native search88.cpp -o search88
    ./search88 22 1200 1e8 .5 .22 2 > raw.json
    python3 export88.py raw.json index1_88.json     # positions from tools/positions.py
    python3 check88.py index1_88.json

## Checks

- `check88.py` reads only the weeks and shares no code with the search. It passes, and it rejects a copy with two bowlers swapped.
- The verifier supplied with the other lane-exact sizes (`contrib/astra-2026-11-24b/earlier_large_leagues/verify_results.py`) also passes the file, run on a copy here.
- Both symmetries were confirmed from the finished weeks: Z_29 on the groups, and x → 7x on the groups with their lanes.

## Not done

- The planned alternatives (Z_11, unsymmetric lanes on a published design, a test on 76 or 100) weren't needed. No literature search was made, so there is no claim that this design is new.
- OPEN_ISSUES, OPEN_PROBLEMS 2 and METHODS 12–14 still call 88 open.
- The same idea may suit the first sizes above 160 of the form 3p + 1, with p prime and a multiplier subgroup to fix week 0.
