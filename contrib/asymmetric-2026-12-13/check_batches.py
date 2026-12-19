"""Replay three-fixed searches and compare every count with unordered_counts.tsv."""

import argparse
import csv
import subprocess
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from fnmatch import fnmatch
from pathlib import Path

HERE = Path(__file__).parent


def search(executable, args, data):
    command = [executable, *args]
    output = subprocess.check_output(command, input=data, text=True)
    counts = Counter()
    blocked = []
    for line in output.splitlines():
        if line.startswith("blocked "):
            blocked.append(line)
            continue
        fields = line.split()
        assert fields[0] in ("batch", "star", "paw") and len(fields) == 14
        counts["inputs"] += int(fields[2])
        counts["mover_fours"] += int(fields[5])
        counts["all_high"] += int(fields[8])
        counts["complete"] += int(fields[11])
        counts["survive"] += int(fields[13])
    counts["blocked"] = len(blocked)
    return counts, blocked


def replay(pool, executable, path, jobs):
    data = path.read_text()
    rows = data.splitlines(keepends=True)
    mode = path.name.split("-")[0]
    parts = []
    if mode in ("single", "sixes"):
        for row in rows:
            parts.append(pool.submit(search, executable, ["--twins"], row))
    else:
        flag = {"batch": "--batch-twins", "expand": "--expand"}[mode]
        shards = 1 if jobs == 1 else 4 * jobs
        for i in range(shards):
            args = [flag, str(i), str(shards)]
            parts.append(pool.submit(search, executable, args, data))
    total = Counter()
    blocked = []
    for part in parts:
        counts, lines = part.result()
        assert counts.pop("inputs") == (1 if mode in ("single", "sixes") else len(rows))
        total.update(counts)
        blocked.extend(lines)
    total["inputs"] = len(rows)
    return total, blocked


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("executable", type=Path)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--jobs", default=1, type=int)
    parser.add_argument("--only", help="restrict replay to filenames matching a glob")
    args = parser.parse_args()
    assert args.jobs > 0
    with (HERE / "unordered_counts.tsv").open() as source:
        table = list(csv.DictReader(source, delimiter="\t"))
    paths = {p.name for p in args.directory.glob("*.in")}
    assert sorted(paths) == sorted(r["file"] for r in table)
    expected = (HERE / "blocked.txt").read_text().splitlines()
    found = []
    complete = 0
    with ThreadPoolExecutor(args.jobs) as pool:
        for row in table:
            name = row.pop("file")
            if args.only and not fnmatch(name, args.only):
                continue
            path = args.directory / name
            counts, lines = replay(pool, args.executable.resolve(), path, args.jobs)
            row.pop("raw")  # The completion search starts from reduced inputs.
            assert counts == {k: int(v) for k, v in row.items()}, (name, counts, row)
            complete += counts["inputs"]
            found.extend(lines)
            print(name, counts["complete"], "complete projections checked", flush=True)
    assert complete and Counter(found) <= Counter(expected)
    if not args.only:
        assert complete == 800 and sorted(found) == sorted(expected)
    print(f"Matched {complete} inputs and {len(found)} blocked lists.")


if __name__ == "__main__":
    main()
