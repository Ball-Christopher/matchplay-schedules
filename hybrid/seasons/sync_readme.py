"""Rebuild the seasons table in README.md from the season files, using docs/schedules.json.

Run after tools/build_pages.py:  python3 hybrid/seasons/sync_readme.py
"""
import json
import pathlib
import re

here = pathlib.Path(__file__).resolve().parent
S = [e for e in json.loads((here.parents[1] / "docs/schedules.json").read_text()) if e["kind"].startswith("season")]
S.sort(key=lambda e: (e["bowlers"], e["lambda"], len(e["weeks"]), e["k"], e["file"]))
rows = []
for e in S:
    f = e["file"].split("/")[-1]
    off = f"{len(e['lane_off'])} off" if e["lane_off"] else "exact"
    rows.append(f"| {e['bowlers']} | {e['lambda']} | {len(e['weeks'])} | {' + '.join(map(str, e['blocks']))} | "
                f"{'asymmetric' if e['k'] == 'a' else 'hybrid'} | {'/'.join(map(str, e['mix']))} | {e['lanes']} | {off} | "
                f"{e['wrapped'] or ''} | [{f}]({f}.json) |")
p = here / "README.md"
s = p.read_text()
s, n = re.subn(r"There are \d+ seasons, \d+ of them", f"There are {len(S)} seasons, {sum(not e['lane_off'] for e in S)} of them", s)
assert n == 1
lines = s.split("\n")
at = [i for i, l in enumerate(lines) if re.search(r"\| \[v\d+_\d+w[^\]]*\]\(", l)]
assert at == list(range(at[0], at[-1] + 1))
lines[at[0]:at[-1] + 1] = rows
p.write_text("\n".join(lines))
print(len(rows), "seasons")
