"""Shared helpers for the walking search: jobs for walk.cpp, and where things live."""
import json
import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
Q = HERE.parents[1] / "qualifying"
sys.path.insert(0, str(Q))
sys.dont_write_bytecode = True
BIN = os.environ.get("WALK_BIN", str(HERE / "walk"))
CORES = int(os.environ.get("CORES", 5))
NONE = 9999


def old_schemes():
    """The draws before this work: the archive once it exists, else the library."""
    p = Q / "archive/schemes-2026-12-13.json"
    return json.loads((p if p.exists() else Q / "schemes.json").read_text())["schemes"]


def lanes(draw):
    """lane[b][x] (0-based) for a draw; bowlers may be numbered from 0 or 1."""
    low = min(x for g in draw[0] for x in g)
    out = []
    for blk in draw:
        row = [0] * sum(map(len, blk))
        for p, g in enumerate(blk):
            for x in g:
                row[x - low] = p
        out.append(row)
    return out


def stats(L):
    B, N = len(L), len(L[0])
    steps = [[abs(L[b][x] - L[b - 1][x]) for b in range(1, B)] for x in range(N)]
    stay = [sum(d == 0 for d in s) for s in steps]
    aba = sum(L[b][x] == L[b - 2][x] for b in range(2, B) for x in range(N))
    return dict(worst=max(map(sum, steps)), longest=max(map(max, steps)), total=sum(map(sum, steps)),
                stays=sum(stay), maxstay=max(stay), aba=aba)


def job(id, L, M, K, W, Lmax, mode=0, stays=0, maxstay=0, aba=NONE, split=0, seeds=5, iters=1000000, seed=1,
        freeze=0, prefixes=()):
    flat = " ".join(str(v) for row in L for v in row)
    mask = sum(1 << b for b in prefixes)
    return (f"{id} {M} {K} {len(L)} {mode} {W} {Lmax} {stays} {maxstay} {aba} {split} {freeze} {mask} "
            f"{seeds} {int(iters)} {seed} {flat}")


def run(jobs):
    """Run jobs; return {id: [(worst, longest, total, lane[b][x]), ...]} for the runs that succeeded."""
    out = subprocess.run([BIN, str(CORES)], input="\n".join(jobs) + "\n", text=True, capture_output=True, check=True).stdout
    sizes = {j.split(" ", 4)[0]: (int(j.split()[1]) * int(j.split()[2])) for j in jobs}
    res = {i: [] for i in sizes}
    for line in out.splitlines():
        id, W, Lm, ok, wo, lo, to, *v = line.split()
        if ok == "1":
            v, n = list(map(int, v)), sizes[id]
            res[id].append((int(wo), int(lo), int(to), [v[i:i + n] for i in range(0, len(v), n)]))
    return res
