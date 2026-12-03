"""Check every two- and three-player deletion from the published LMR36 groups.

Keep all twelve weeks and every surviving player in their original group.
Repeated couples form a matching, so their scoring choices are independent.
Run with Python 3; no solver is needed.
"""
from collections import Counter, defaultdict
from itertools import combinations
import json
from pathlib import Path


def classify(weeks, removed, repeats):
    players = set(range(1, 37)) - set(removed)
    degrees = {p: [] for p in players}
    for week in weeks:
        for group in week:
            survivors = players.intersection(group)
            if len(survivors) == 1:
                return 'singleton', ()
            for p in survivors:
                degrees[p].append(len(survivors) - 1)

    def mix(p, skip=None):
        counts = Counter(d - (w == skip) for w, d in enumerate(degrees[p]))
        if counts[0]:
            return None
        return tuple(counts[k] for k in (1, 2, 3))

    choices = None
    for (a, b), times in repeats.items():
        options = set()
        if a in players and b in players:
            for t in times:
                candidate = mix(a, t)
                if candidate is not None and candidate == mix(b, t):
                    options.add(candidate)
        elif a in players or b in players:
            options.add(mix(a if a in players else b))
        else:
            continue
        choices = options if choices is None else choices & options
        if not choices:
            return 'incompatible mixes', ()
    return 'feasible', tuple(sorted(choices))


if __name__ == '__main__':
    source = Path(__file__).parent / 'draws/v36_12w_0-1-11.json'
    weeks = [[entry['group'] for entry in row] for row in json.loads(source.read_text())['weeks']]
    occurrences = defaultdict(list)
    for t, week in enumerate(weeks):
        assert sorted(p for group in week for p in group) == list(range(1, 37))
        for group in week:
            for pair in combinations(sorted(group), 2):
                occurrences[pair].append(t)
    assert len(occurrences) == 630 and all(len(ts) <= 2 for ts in occurrences.values())
    repeats = {pair: ts for pair, ts in occurrences.items() if len(ts) == 2}
    assert sorted(p for pair in repeats for p in pair) == list(range(1, 37))
    for k in (2, 3):
        cases = Counter(classify(weeks, gone, repeats)[0]
                        for gone in combinations(range(1, 37), k))
        print(f'{36-k} bowlers: {sum(cases.values())} deletions, {dict(cases)}')
        assert cases['feasible'] == 0
