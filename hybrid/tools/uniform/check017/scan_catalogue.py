"""Try both open uniform 24-bowler mixes from every library triple of fours weeks."""
from itertools import combinations
import json
from pathlib import Path
import subprocess
import tempfile

from check import mask


def fours_weeks(path):
    result = set()
    for row in json.loads(path.read_text())['weeks']:
        if isinstance(row[0], int):
            groups = [row[i:i + 4] for i in range(0, len(row), 4)]
        else:
            groups = [g for g in row if g]
        if len(groups) != 6 or not all(isinstance(g, list) and len(g) == 4 for g in groups):
            continue
        assert sorted(x for g in groups for x in g) == list(range(1, 25))
        result.add(tuple(sorted(map(mask, groups))))
    return result


def clash_free(a, b):
    return all((g & h).bit_count() <= 1 for g in a for h in b)


def main():
    here = Path(__file__).resolve().parent
    root = here.parents[3]
    anchors = set()
    prefixes = []
    for directory in [root / 'hybrid/files', root / '4way']:
        for path in sorted(directory.glob('v24*.json')):
            for triple in combinations(sorted(fours_weeks(path)), 3):
                if all(clash_free(a, b) for a, b in combinations(triple, 2)):
                    anchors.add(triple)
        prefixes.append(len(anchors))
    print(f'{prefixes[0]} hybrid triples; {prefixes[1] - prefixes[0]} additional matchplay triples.', flush=True)
    rows = [' '.join(str(g) for w in triple for g in w) for triple in sorted(anchors)]
    with tempfile.TemporaryDirectory() as tmp:
        exe = Path(tmp) / 'completions'
        subprocess.run(['c++', '-std=c++20', '-O3', str(here / 'completions.cpp'), '-o', str(exe)], check=True)
        subprocess.run([str(exe), '--catalogue'], input='\n'.join([str(len(rows)), *rows]),
                       text=True, check=True)


if __name__ == '__main__':
    main()
