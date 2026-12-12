"""Check both 24-player mixes from a complete set of starting triples. Save completed batches on request."""

import argparse
import json
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory

from boards import HERE, build

BATCH = 256


def solve(exe, rows, path, i):
    proc = subprocess.run(
        [exe], input=b"".join(rows), stdout=subprocess.PIPE, check=False
    )
    if proc.returncode == 2 and path:
        path.with_suffix(f".{i}.witness").write_bytes(proc.stdout)
    if proc.returncode:
        raise RuntimeError(
            proc.stdout.decode() or f"search exited with {proc.returncode}"
        )
    counts = tuple(
        map(
            int, re.findall(rb"(\d+) (?:starts|six-week|seven-week|0/1/7)", proc.stdout)
        )
    )
    if len(counts) != 4 or counts[0] != len(rows):
        raise ValueError(proc.stdout)
    return counts


def save(path, state):
    tmp = path.with_suffix(path.suffix + ".tmp")
    fields = {k: v for k, v in state.items() if k != "batches"}
    header = json.dumps(fields, indent=2)[:-2]
    rows = ",\n".join("    " + json.dumps(r) for r in state["batches"])
    tmp.write_text(header + ',\n  "batches": [\n' + rows + "\n  ]\n}\n")
    tmp.replace(path)


def scan(exe, data, workers, path, reference):
    rows = data.splitlines(keepends=True)
    batches = [rows[i : i + BATCH] for i in range(0, len(rows), BATCH)]
    state = {
        "sha256": sha256(data).hexdigest(),
        "batch_size": BATCH,
        "columns": ["starts", "six", "seven", "controls"],
        "batches": [None] * len(batches),
    }
    if any(state[key] != reference[key] for key in ("sha256", "batch_size", "columns")):
        raise ValueError("generated starts differ from the saved enumeration")
    if path and path.exists():
        saved = json.loads(path.read_text())
        results = saved.pop("batches")
        if saved != {k: v for k, v in state.items() if k != "batches"} or len(
            results
        ) != len(batches):
            raise ValueError("checkpoint does not match this list of triples")
        state["batches"] = results
    done = state["batches"]
    with ThreadPoolExecutor(max_workers=workers) as pool:
        running = {
            pool.submit(solve, exe, batch, path, i): i
            for i, batch in enumerate(batches)
            if done[i] is None
        }
        for result in as_completed(running):
            i = running[result]
            done[i] = list(result.result())
            if path:
                save(path, state)
            print(f"Batch {i + 1}/{len(batches)}", done[i], flush=True)
    if state != reference:
        raise ValueError("batch counts differ from saved results")
    return tuple(map(sum, zip(*done)))


def cross_check(tmp, data, exe, log):
    # Compare labelled counts, then verify a sample with the older recursive
    # completion algorithm, which does not build a graph of candidate weeks.
    labelled = subprocess.check_output([build(tmp, "recount")])
    print(labelled.decode(), end="", flush=True)
    direct = re.findall(rb"(\d+) monochromatic", labelled)
    reduced = re.findall(rb"(\d+) labelled third weeks", log)
    if len(direct) != 4 or direct != reduced:
        raise ValueError("direct and orbit counts disagree")
    rows = data.splitlines(keepends=True)
    sample = b"".join(
        b"".join(rows[i : i + 5])
        for i in (0, 24524, 40812, 65520, 127034, 180128, 216331)
    )
    slow = subprocess.check_output([build(tmp, "check"), "3"], input=sample)
    if slow != subprocess.check_output([exe], input=sample):
        raise ValueError("recursive and clique counts disagree")
    print("Recursive cross-check", slow.decode(), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=1)
    parser.add_argument(
        "--checkpoint", type=Path, help="resume or create a local progress file"
    )
    parser.add_argument(
        "--symmetric",
        action="store_true",
        help="run the earlier symmetric triple check",
    )
    parser.add_argument(
        "--cross-check",
        action="store_true",
        help="also count labelled starts directly and compare two completion methods",
    )
    args = parser.parse_args()
    if args.symmetric and args.cross_check:
        parser.error("--cross-check applies to the unrestricted search")
    name = "symmetric" if args.symmetric else "ramsey"
    reference = json.loads((HERE / (name + "_results.json")).read_text())
    with TemporaryDirectory() as tmp:
        exe = build(tmp, "cliques")
        generator = "symmetric_starts.py" if args.symmetric else "ramsey.py"
        proc = subprocess.run(
            [sys.executable, HERE / generator], capture_output=True, check=True
        )
        print(proc.stderr.decode(), end="", flush=True)
        if args.cross_check:
            cross_check(tmp, proc.stdout, exe, proc.stderr)
        counts = scan(exe, proc.stdout, args.workers, args.checkpoint, reference)
        print(dict(zip(reference["columns"], counts)))


if __name__ == "__main__":
    main()
