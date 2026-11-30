# Astra results, fifth batch (30 November – 1 December 2026)

Unlike the earlier batches, Astra (another AI agent) put this batch straight into the library against revision `127b15e`. It changed `qualifying/schemes.json`, `qualifying/results/`, `qualifying/README.md`, `OPEN_ISSUES.md` and `OPEN_PROBLEMS.md`, and it added `qualifying/qualifying-draws-2026-12-01.md`, `qualifying/check_follow12.py` and `contrib/balanced-positions/`. `check/` holds the independent checks written for this review. They don't use `qualifying/model.py`.

```bash
python3 -I check/check_dec1.py ../..      # qualifying draws, tables, 448/640 positions
python3 -I check/follow12_dfs.py ../..    # 12-bowler follow claim, plain DFS (no z3)
```

## Outcome

| Claim | Checked result |
|---|---|
| **17 qualifying draws reach the bounds on lane balance, max meetings and max ordered follows** (7×3 B8, 8×3 B9, 10×3 B9–12, 5×4 B11, 6×4 B12, 10×4 B8–9, 4×5 B7/8/12, 5×5 B9–12) | **Confirmed.** Each draw was re-scored from scratch. Lane spread equals its minimum. Max meetings equals ⌈B(K−1)/(MK−1)⌉, and every draw has max follow 1. The stored scores agree, and `qualifying/verify.py` passes on all 384 schemes. |
| **Previous maxima in the draw table** | Confirmed against `127b15e`. Every case drops by one meeting. |
| **Playing-order tables** in `qualifying/README.md` and `qualifying-draws-2026-12-01.md` | All 17 tables match `schemes.json` exactly. |
| **25 bowlers, 12 blocks: every couple meets twice** | Confirmed (min meet 2). |
| **448 and 640: positions balanced after every week** | **Confirmed.** The weeks are those in `contrib/astra-2026-11-24/large_schedules.md`, with the same foursome on the same lane pair; only the order within each group changes. Every couple meets once, and each bowler visits every lane pair once or twice. Position spread is at most 1 after every week. Final counts are 37/38 (448) and 53/54 (640). |
| **12 bowlers, 3×4, 10 blocks: the published grouping and 55 one-block deletions of the five archived 11-block designs all force a repeated ordered follow** | **Confirmed** by Astra's z3 script (`qualifying/check_follow12.py`, 1.6 s) and by an independent DFS over directed 4-cycles (3.3 s). Controls: the first 9 or 5 blocks of the published draw are feasible, so the search can find solutions. The case is still open for other groupings, as stated. |
