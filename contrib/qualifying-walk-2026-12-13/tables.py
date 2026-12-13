"""Rewrite the printed draw tables in qualifying/README.md and qualifying-draws-2026-12-01.md
from schemes.json.   python3 tables.py"""
import json
import re

from common import Q

S = {s["id"]: s for s in json.loads((Q / "schemes.json").read_text())["schemes"]}
README = {"Eight-block draw for 21 bowlers": [("M7_K3_B8", 0, 8)],
          "Nine-block draw for 24 bowlers": [("M8_K3_B9", 0, 9)],
          "Eleven-block draw for 30 bowlers": [("M10_K3_B11", 0, 11)],
          "Ten-block draw for 32 bowlers": [("M8_K4_B12", 0, 10), ("M8_K4_B12", 10, 12)],
          "Ten-block draw for 36 bowlers": [("M9_K4_B10", 0, 10)],
          "Ten-block draw for 40 bowlers": [("M10_K4_B10", 0, 10)],
          "Eleven-block draw for 40 bowlers": [("M10_K4_B11", 0, 11)],
          "Seven and eight blocks for 50 bowlers": [("M10_K5_B8", 0, 8)]}


def table(id, lo, hi):
    d = S[id]["draw"]
    M = len(d[0])
    out = ["| Block | " + " | ".join(f"Pair {p}" for p in range(1, M + 1)) + " |", "|---|" + "---|" * M]
    out += [f"| {b + 1} | " + " | ".join(" ".join(map(str, g)) for g in d[b]) + " |" for b in range(lo, hi)]
    return out


def rewrite(path, spec):
    lines = path.read_text().split("\n")
    out, i, todo = [], 0, None
    while i < len(lines):
        h = re.match(r"^### (.*)$", lines[i])
        if h:
            todo = list(spec.get(h.group(1).strip(), []))
        if todo and lines[i].startswith("| Block |"):
            out += table(*todo.pop(0))
            while i < len(lines) and lines[i].startswith("|"):
                i += 1
            continue
        out.append(lines[i])
        i += 1
    path.write_text("\n".join(out))


rewrite(Q / "README.md", README)
draws = {}
for line in (Q / "qualifying-draws-2026-12-01.md").read_text().split("\n"):
    m = re.match(r"^### (\d+) lane pairs of (\d), (\d+) blocks$", line)
    if m:
        M, K, B = map(int, m.groups())
        draws[m.group(0)[4:]] = [(f"M{M}_K{K}_B{B}", 0, B)]
rewrite(Q / "qualifying-draws-2026-12-01.md", draws)
print("tables rewritten")
