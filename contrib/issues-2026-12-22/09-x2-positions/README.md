# Positions within 1 of even all season in the two-round files

22 December 2026. Issue: line 28 of OPEN_ISSUES.md.

## Result

**Solved with round 1 untouched for all five files. Three change nothing else that is scored; `3w12-x2` gets slightly better; `4w12-moves-x2` has a small cost, which a second version avoids.**

The gap is a bowler's most-used position count minus their least-used, after each week; a file's gap is the worst over bowlers and weeks. By this definition all five current files have gap 2 (round 1 alone has 1). In `3w12-x2`, `4w20-x2` and `4w32-x2` it is 2 only after the first week of round 2; in the two `4w12` files it is 2 after each of weeks 12 to 21.

| File | Reordering inside round 2's groups only | New draw, round 1 identical | Other scored measures |
|---|---|---|---|
| `4w12-x2` | impossible | [gap 1](draws/4way_v12_x2.json) | none changed |
| `4w20-x2` | impossible | [gap 1](draws/4way_v20_x2.json) | none changed |
| `4w32-x2` | impossible | [gap 1](draws/4way_v32_x2.json) | none changed |
| `3w12-x2` | impossible | [gap 1](draws/3way_v12_x2.json) | same lane next week 13 → 12, couples in consecutive weeks 6 → 5. Round 2's patterns run 4+4+3 instead of 3+4+4, and one of the weeks with prefix spread 2 moves (week 15 → 18) |
| `3w12-x2`, pattern order kept | | [gap 1](draws/3way_v12_x2_sameorder.json) | walking 388 → 382, nothing else |
| `4w12-moves-x2` | impossible | [gap 1](draws/4way_v12_moves_x2.json) | same lane 48 → 50, couples in consecutive weeks 78 → 76, walking 272 → 268 |
| `4w12-moves-x2`, order in three round-1 groups changed | | [gap 1](draws/4way_v12_moves_x2_round1order.json) | none changed (48 / 78 kept) |

The full before-and-after list is in [compare.txt](compare.txt) (changed measures only; `compare.py -v` prints all of them).

**To decide**
- `3w12-x2`: the first draw is better on same-lane moves, which METHODS 18 ranks above walking. The second keeps the pattern dates.
- `4w12-moves-x2`: its purpose is few same-lane moves, so I would take the `_round1order` version and make the same change in `4way/v12_moves`, so that round 1 still equals it. The change is the bowling order in one group in each of weeks 9, 10 and 11. `v12_moves` stays within 1 of even.

## Why

With k to a group, all these rounds have a length one short of a multiple of k (11, 19, 31 weeks for fours, 11 for trios).

1. **Round 1 fixes the first week of round 2.** After round 1 every bowler has had each position equally often except one, which they are owed. To stay within 1, everyone must get the owed position in the next week. So **each group in that week must hold k bowlers owed k different positions.**
2. **That condition is also enough.** After that week everyone is level. Any k further weeks form a graph of bowlers against groups in which every bowler is in k groups and every group has k bowlers. By König's theorem its edges can be coloured with k colours, which gives every bowler each position once. The shorter run at the end works the same way.

So the whole question is about one week. In the current files it fails in 2 of 4 groups (`3w12-x2`), 2 of 3 (`4w12-x2`), 3 of 3 (`4w12-moves-x2`), 3 of 5 (`4w20-x2`) and 8 of 8 (`4w32-x2`). That is why position solving alone, as in `x2write.py`, could not get there.

Renaming round 2's bowlers changes only season lanes, repeats of round-1 groups, running lane gap and the join between the rounds. Everything inside round 2 stays. `rename.py` asks for a renaming that meets the condition and is no worse on any of those; it answers in under 2 seconds.

**`3w12-x2`:** no renaming works with the weeks as they are (complete). `orders.py` also moves weeks within patterns, moves whole patterns and relabels lane pairs.

**`4w12-moves-x2`:** the join now has 0 same-lane moves and 6 repeat meetings. `junction12.py` lists all 34,650 possible first weeks. None that meets the condition has 0 same-lane moves, and none has 1 with only 5 repeat meetings. So 48 is out of reach with round 1's order fixed, whatever round 2 is. At the smallest possible total (same lane + repeat meetings = 126), 50 / 76 has the fewest same-lane moves. (This uses the 24-per-round minimum from [10-same-lane-12](../10-same-lane-12/README.md), for spread 2.) Allowing the total to rise by one gives 49 / 79 with walking 270 (`moves.py` finds it; no draw saved), and 49 is then the fewest possible at all.

**Changing only the order in round 1** always works, by the same colouring argument: use the last k−1 weeks of round 1 with the first of round 2. The fewest groups to touch (proved) is 1 (`3w12-x2`), 2 (`4w12-x2`), 3 (`4w12-moves-x2`), 3 (`4w20-x2`) and 6 (`4w32-x2`). Those draws are the `_round1order` files. They change no other measure, but round 1's rows then differ from the one-round file unless that changes too.

## Other two-round files

Thirteen more two-round files also have gap 2 (`gap.py` lists them); the row names only four. The same renaming gives gap 1 with no scored measure worse for `4w20-oil-x2` (same weeks as `4w20-x2`, so both should change together), `4w24-x2`, `4w32-oil-x2`, `4w36-x2`, `4w36-oil-x2` and `3w36-x2`. Draws are in [other/](other/).

Not solved, one 40-second try each: `3w18-x2` and `4w24-oil-x2` (no renaming with the current week order), `3w30-x2` (undecided), and `3w18-oil-x2`, `3w24-oil-x2`, `3w30-oil-x2`, `3w24-x2`, where an oil pattern runs across the join and the renaming found made couples meet twice on it.

## Checks

- `compare.py` uses only the standard library and shares no code with the search. It recomputes every measure from the weeks and confirms round 1 is identical row for row.
- `check_library.py` runs the library's `verify.py` on every draw in a temporary copy: all pass.
- `fixed.py` is a separate CP-SAT model of the reorder-only question: infeasible for all five at gap 1, feasible at gap 2. As a control, it finds gap 1 on the new draws' groups for four files. For `4w32-x2` the control ran out of time (120 s), but the draw itself is the witness, and the "impossible" rests on the owed-position argument as well.
- `rename.py FILE SECONDS norainbow` is the control for the renaming model: feasible for all five.

## Running it

```
uv run -q --with ortools python rename.py 4way/v12_x2 120        # also 4way/v20_x2, 4way/v32_x2
uv run -q --with ortools python orders.py 3way/v12_x2 250        # add "0 same" to keep the pattern order
uv run -q --with ortools python moves.py                         # 4w12-moves-x2
uv run -q --with ortools python finish.py 4way/v12_x2 ...        # groups/ -> draws/
uv run -q --with ortools python reorder1.py 4way/v12_moves_x2 ...
python3 junction12.py; python3 compare.py -v; python3 check_library.py
```

The draws hold weeks and patterns only. Stored counts and headers need rebuilding when a draw goes into the library.
