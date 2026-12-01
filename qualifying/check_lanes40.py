"""Test eleven-block subsets with unrestricted lanes. Run with python3 qualifying/check_lanes40.py."""
import itertools
import json
from pathlib import Path
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent


def geometry_subsets():
    archive = HERE.parent / '4way/tools/ext40/fable40/pg33_z5.jsonl'
    for line in archive.read_text().splitlines():
        design = json.loads(line)

        def shift_group(group, shift):
            return [layer + 8 * ((offset + shift) % 5) for layer, offset in group]

        fixed = [[shift_group(g, t) for g in week for t in range(5)] for week in design['fixed']]
        moving = [[shift_group(g, t) for g in week] for week in design['orbit'] for t in range(5)]
        weeks = fixed + moving

        def shift_week(index, shift):
            if index < 3:
                return index
            orbit, offset = divmod(index - 3, 5)
            return 3 + 5 * orbit + (offset + shift) % 5

        for omitted in itertools.combinations(range(13), 2):
            # A simultaneous shift only renumbers players and reorders the retained blocks.
            equivalents = [tuple(sorted(shift_week(i, t) for i in omitted)) for t in range(5)]
            if omitted == min(equivalents):
                yield [w for i, w in enumerate(weeks) if i not in omitted]


def check():
    library = json.loads((HERE / 'schemes.json').read_text())['schemes']

    def draw(blocks):
        selected = next(s['draw'] for s in library if s['id'] == f'M10_K4_B{blocks}')
        return [[[p - 1 for p in g] for g in w] for w in selected]

    ten = draw(10)
    # Repeating one week gives balanced lanes and embeds a known ten-lane cover.
    cases = [ten + ten[:1], *itertools.combinations(draw(12), 11), *geometry_subsets()]
    data = '\n'.join(' '.join(str(p) for w in case for g in w for p in g) for case in cases)
    with tempfile.TemporaryDirectory() as tmp:
        exe = Path(tmp) / 'lanes'
        subprocess.run(['c++', '-std=c++17', '-O3', HERE / 'check_lanes40.cpp', '-o', exe], check=True)
        result = subprocess.run([exe], input=f'{len(cases)}\n{data}\n', text=True,
                                capture_output=True, check=True)
    expected = ['feasible'] + ['impossible'] * (len(cases) - 1)
    if result.stdout.splitlines() != expected:
        raise ValueError('Lane feasibility results differ from the documented result')
    print(f'Positive control passed. All 12 qualifying subsets and {len(cases) - 13} geometry representatives ruled out.')


if __name__ == '__main__':
    check()
