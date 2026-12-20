# Ring searches for asymmetric 25 · 20 December 2026

Exhaustive tests of the two ring families left undecided in [Fable's attempt](../fable-asym25-2026-12-19/README.md) (sections 6 and 7). Both assume the ring players are **clean**: every meeting they have is scored, so each meets everyone exactly once.

## Ring of ten: no exact draw

**Result: all 384 cases are infeasible, so a clean ring of ten can't give an exact draw.**

The ten ring players play the circle method (week w: {w±i mod 9} and {9, w}). Being clean forces the structure:
- the R pairs left alone (E0) and the R pairs taking one free player (E1) are disjoint perfect matchings, each with its five pairs in five different weeks;
- every other R pair takes two free players;
- each free player's R pairs form such a matching (a "route").

There are 189 routes. E0 is fixed up to the 54 relabellings that preserve the circle method (5 classes, orbit sizes 27, 27, 27, 54 and 54, which add up to 189). E1 is fixed up to the stabiliser of E0. For each case, [`ring10_cpsat.py`](ring10_cpsat.py) gives CP-SAT the 15 routes and the two idle groups each week, and requires every free couple to share a group at least once. That is necessary, because a clean ring leaves 111 shared groups for the 105 free couples. Every case was infeasible in 3–17 s ([log](ring10_run.log), [results](ring10_results.json)).

Control: with the coverage requirement replaced by "maximise couples covered", the first case gives 93 within 120 s, with a proved bound of 103 out of 105. So the model is satisfiable when it isn't asked for full coverage.

The earlier enumeration in [`ring10_stageA.py`](ring10_stageA.py) (routes only, no coverage) shows how loose the structure is without coverage: one E1 alone has 126,889 route layouts.

Not done: a second, separately written check.

## Ring of nine: no exact draw

**Result (21 December): all 910 cases are infeasible, so a clean ring of nine can't give an exact draw either.** It took three stages, below.

Nine ring players (week w: {w±i} and the single {w}), 16 free players, 325 routes. Being clean makes each ring player's pair night and trio night into two disjoint routes E0 and E1. These fix every ring part's host count: a pair part takes 0, 1 or 2 free players and a single takes 1, 2 or 3, as E0, E1 or neither. That gives 910 cases (9 E0 classes). [`ring9_cpsat.py`](ring9_cpsat.py) adds two valid constraints: each couple shares a group at most twice (every couple has at most one unscored meeting), and each free player has at most one pair group and at most two groups of two or three (the five 1/1/7 size profiles). Sample cases take 1–2 minutes or more, against a few seconds for the ring of ten. The run uses three shards at 300 s a case. Undecided cases will be listed.

Result (finished 20 December): no case found a draw. 793 cases are INFEASIBLE and 117 were UNKNOWN at 300 s. The open cases are listed in `ring9_results_*.json`. By E0 class (infeasible / open; class 0 gives no cases): 1: 42/0, 2: 112/15, 3: 119/3, 4: 59/29, 5: 82/5, 6: 156/21, 7: 81/6, 8: 142/38. The ring of nine is therefore not ruled out yet. The open cases need a longer time limit.

Ranking and rerun (20 December, [`ring9_rank.py`](ring9_rank.py)). Each open case was solved for 60 s with "every free couple shares a group" relaxed, maximising how many of the 120 free couples do. All 117 reached 101–109, and none had a proved bound below 120. The ten best (106–109) were rerun one at a time on all 18 cores with a 30-minute limit. All ten are INFEASIBLE, in 133–558 s (`ring9_rerun.json`). So 107 cases remain open. A high relaxed score did not mean a case was close to feasible.

Final run (20–21 December, [`ring9_finish.py`](ring9_finish.py)): the remaining 107 ran one at a time on all 18 cores with a 30-minute limit. All 107 are INFEASIBLE, in 106–726 s (mean 321 s; `ring9_finish.json`, `ring9_finish.log`). That makes 793 + 10 + 107 = 910 cases, all infeasible.

Control: with coverage replaced by "maximise couples covered", a sample case gives 103 with a proved bound of 120 (60 s runs on all 117 harder cases gave 101–109). So the model is satisfiable without full coverage.

Not done: a second, separately written check.
