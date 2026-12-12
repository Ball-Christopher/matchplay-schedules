"""Check the archived 33-bowler trials and the bound for direct deletions."""
from collections import Counter
from itertools import combinations
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def check(path):
    draw = json.loads(path.read_text())
    players = range(1, 34)
    assert (draw['players'], draw['weeks_count'], draw['lane_pairs']) == (33, 12, 9)
    assert len(draw['weeks']) == 12
    counts = Counter()
    degrees = {p: Counter() for p in players}
    for week in draw['weeks']:
        assert sorted(g['lane'] for g in week) == list(range(1, 10))
        assert sorted(p for g in week for p in g['group']) == list(players)
        for lane in week:
            group = lane['group']
            assert 2 <= len(group) <= 4
            edges = [tuple(sorted(pair)) for pair in lane['scored']]
            assert len(set(edges)) == len(edges)
            assert set(edges) <= set(combinations(sorted(group), 2))
            counts.update(edges)
            for p in group:
                degree = sum(p in edge for edge in edges)
                assert 1 <= degree <= 3
                degrees[p][degree] += 1

    mixes = {str(p): [freq[i] for i in (1, 2, 3)] for p, freq in degrees.items()}
    assert sum(counts.values()) == 528
    assert len(counts) == draw['distinct_opponent_pairs']
    if 'individual_mixes' in draw:
        assert mixes == draw['individual_mixes']
        assert all(sum(i * n for i, n in enumerate(mix, 1)) == 32 for mix in mixes.values())
        assert sum(n - 1 for n in counts.values()) == draw.get('repeat_appearances', 0)
    else:
        assert all(mix == draw['mix_1_2_3'] == [0, 4, 8] for mix in mixes.values())
    print(path.name, len(counts), 'distinct pairs;', dict(Counter(map(tuple, mixes.values()))))


def check_deletion_bound():
    parent = HERE.parents[1] / 'hybrid/asymmetric/draws/v36_12w_0-1-11.json'
    groups = [set(g['group']) for w in json.loads(parent.read_text())['weeks'] for g in w]
    bounds = Counter()
    for triple in combinations(range(1, 37), 3):
        removed = set(triple)
        if any(removed <= g for g in groups):
            continue  # A singleton would have no opponent.
        forced = set()
        for g in groups:
            if len(g & removed) == 2:
                forced.update(g - removed)
        bounds[len(forced)] += 1
    assert min(bounds) == 5
    print('Direct deletions without singletons, by number forced into doubles:', sorted(bounds.items()))


if __name__ == '__main__':
    for path in sorted(HERE.glob('v33_12w_9lanes_*.json')):
        check(path)
    check_deletion_bound()
