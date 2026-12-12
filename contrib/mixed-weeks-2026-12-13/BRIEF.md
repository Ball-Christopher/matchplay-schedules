# Mixed-week search, 13 December 2026: shared brief

Goal: use weeks in which lane pairs hold different group sizes (2, 3 and 4 in the same week) to beat the current library. The library already has about 30 mixed-week draws, but only at sizes where uniform weeks are impossible. This search covers the cases never tried.

## What counts as an improvement
Judge against `hybrid/README.md`, `hybrid/asymmetric/README.md`, the top-level `README.md` table and `OPEN_ISSUES.md`. In order of value:
1. Fewer weeks with every couple scored exactly once and the same mix for every bowler.
2. Better lane balance: each bowler on each lane pair floor(R/n) or ceil(R/n) times, n lane pairs, R weeks. "k off" counts bowlers breaking that.
3. Fewer lane pairs for the same weeks.
4. Fewer wrapped lanes (two separate 2-way matches on one lane pair).
5. For seasons of more than one round: fewer weeks, or fewer oil patterns with no couple meeting twice on a pattern.

## Two kinds of draw
- **Regular hybrid**: groups of 2, 3 or 4, and every couple in a group scores. Every couple meets once. Every bowler has the same mix a2/a3/a4 (2-, 3-, 4-way nights), a2+2a3+3a4 = v-1. Format and checker: `hybrid/verify.py` (wrapped lanes are `{"wrapped": [[a,b],[c,d]]}`). Necessary: v*a2 even, v*a3 divisible by 3, v*a4 divisible by 4, and weeks that can realise the totals (`hybrid/profiles.py`, `gap.py` here).
- **Asymmetric**: groups of 2-4 share lanes, only some couples in a group score. Every couple scores exactly once, and every bowler has the same mix a1/a2/a3 (nights scoring 1, 2, 3 opponents, never 0). Format: `hybrid/asymmetric/draws/`. Checker: `contrib/asymmetric-2026-12-02/check_asym.py`.
A regular hybrid is the cleaner product. If both reach the same weeks, prefer the regular one.

## Tools and methods that worked
- OR-tools (CP-SAT) and python-sat: needed by many of the scripts. Make an environment with `uv venv` in your scratch space.
- `contrib/asymmetric-2026-12-02/`: `sa_cover.c` (anneal a covering), `finish.py` (CP-SAT scoring + lanes + positions; call by absolute path), `lanes_fixed.py` (lanes for fixed groups, gives a bound). `contrib/asymmetric-2026-12-03/relane.py` (exact lanes as hard constraints). `tools/positions.py`, `tools/schedlib.py`.
- `hybrid/tools/mixed/`: cyclic-group template SAT (`gsat.py`, `ggsat.py`, `gtemplates.py`), annealers (`sanneal.c`, `tabu.c`), `lanes_anneal.py`.
- Assume an automorphism (Z_3, Z_5, Z_7, Z_p with fixed points, acting on weeks too) and solve the small quotient exactly. This has cracked most hard cases.
- Delete bowlers from a larger one-round design, then regroup or add a transfer week.
- Known designs: 4-GDDs, Kirkman frames, {2,3,4}-resolvable designs. Find the block design first, then resolve it into weeks of mixed shape as an exact cover.

## Rules
- Write only inside your own subfolder of `contrib/mixed-weeks-2026-12-13/`. Another AI (Astra) is editing this repository right now: do not touch, move, or revert anything else. No git commands that change state. No publishing.
- The machine is busy with other work. Run at most 2 heavy processes at once, prefix them with `nice -n 10`, and kill everything you started before you finish.
- Budget about 2 hours of wall-clock. Order targets by likely payoff, and move on from a target after about 25 minutes without progress.
- A draw only counts if the checker passes on the saved file. Report the exact output. Don't call a timed-out search "impossible". Give a counting or exhaustive proof, or say "not found" with what was tried.
- Save successful draws as `v{v}_{weeks}w_{mix}.json` with a `method` field, the scripts that made them, and a short `README.md` with: results table (bowlers, weeks, mix, lane pairs, bowlers off, wrapped, what it beats), impossibility proofs, and what was tried without success.
- Your final message: the results table, proofs in a line each, and not-found targets. No long narrative.
