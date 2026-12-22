# Working rules for the open-issue agents · 22 December 2026

Each agent takes one row of [OPEN_ISSUES.md](../../OPEN_ISSUES.md), up to ten at a time. Nothing goes into the library until it has been checked in the main session.

**Where to work**
- Write only inside your own folder, `contrib/issues-2026-12-22/<NN-slug>/`. Everything else in the repository is read-only.
- Many library scripts write in place (`build_schemes.py`, `relink.py`, `tools/polish/*`, `build_pages.py`, `x2write.py`). Copy what you need into your folder and point it there. Never run them against the library.
- No git commands that change anything. No pushes, no web publishing.
- `teams/` belongs to another study. Leave it alone.

**The machine is shared**
- 18 cores and 64 GB between up to ten agents and the owner's other projects. Use at most 2 cores and 5 GB (CP-SAT: `num_workers = 2`), and start every long run with `nice -n 10`.
- About 2 hours of wall time in all. The machine is busy, so judge searches by work done (nodes, moves, restarts), not seconds. Every search needs its own time limit. Stop everything you started before you finish, by process id, and nobody else's. Never use `pkill`, `killall` or any other signal by name or pattern, even for your own program: names like `fast` and `tune.sh` are used in several folders. Record each process id when you start a run. Put scratch files in your own folder and delete the ones not worth keeping at the end.
- OR-Tools: `uv run -q --with ortools python ...`.

**How to work**
- Read the row's links and what has already been tried first. Don't repeat a search that already failed unless yours differs in a way you can name.
- Prefer an idea (a structure, symmetry, counting argument or bound) to a longer blind search. A proof that something can't be done closes an issue as well as a draw does.
- "Undecided at the time limit" is not "impossible". Say which cases were completed and which weren't.
- Test every solver model or proof program with a positive control: a relaxed or known-solvable case it must solve.
- Check any draw with code written separately from the search, and with the library's own verifier where one exists. Compare it with the current file on every measure the library scores, including the ones that got worse.

**Make searches fast**
- Write any search that runs longer than a minute in C or C++ (`-O3 -march=native`), not Python. macOS clang has no `bits/stdc++.h`.
- Use bitmasks for sets of bowlers, couples and lane pairs, with popcount and precomputed compatibility tables. Update scores incrementally, never from scratch, after each move.
- For exact searches: branch on the most constrained choice, break symmetry, and once a case is ruled out, remove every equivalent case. Prune with a counting bound early.
- For annealing: check that the starting temperature fits the size of a typical move, watch the acceptance rate, and prefer several independent restarts to one long run.
- Profile for a few seconds before a long run, and note moves or nodes per second in the README. Keep a slow, simple version to check the fast one against on a small case.

**What to leave behind**
- `README.md` in your folder: the result first, then method, checks, what was tried and failed, and what is left. Plain English, exact numbers.
- Any draws as JSON in the library's format, the scripts, and the checker. No logs over 1 MB, no binaries.

**Final message** (under 300 words)
1. Verdict: solved, improved, proved impossible, bound tightened, or no progress.
2. The key numbers, before and after, and anything that got worse.
3. What was checked and how, and what wasn't.
4. The one next step most worth trying, or "not worth more time" with the reason.
