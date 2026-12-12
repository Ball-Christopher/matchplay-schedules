"""Verify the archived nine-lane trial and list its opponent discrepancies."""
from collections import Counter, defaultdict
from itertools import combinations
import json
from pathlib import Path


def main():
    data = json.loads(Path(__file__).with_name('v34_12w_9lanes_trial.json').read_text())
    assert (data['players'], data['weeks_count'], data['lane_pairs']) == (34, 12, 9)
    assert data['mix_1_2_3'] == [0, 3, 9]
    players = list(range(1, 35))
    counts = Counter()
    physical = set()
    nights = defaultdict(list)
    assert len(data['weeks']) == 12
    for week in data['weeks']:
        assert sorted(g['lane'] for g in week) == list(range(1, 10))
        assert sorted(p for g in week for p in g['group']) == players
        assert sorted(len(g['group']) for g in week) == [3] * 2 + [4] * 7
        for lane in week:
            available = set(combinations(sorted(lane['group']), 2))
            scored = [tuple(sorted(e)) for e in lane['scored']]
            assert set(scored) <= available and len(scored) == len(set(scored))
            physical.update(available)
            counts.update(scored)
            for p in lane['group']:
                nights[p].append(sum(p in e for e in scored))
    assert all(sorted(nights[p]) == [2] * 3 + [3] * 9 for p in players)
    assert sum(counts.values()) == 561 and len(counts) == data['distinct_opponent_pairs']
    pairs = set(combinations(players, 2))
    print(f'{len(counts)} of 561 opponent pairs scored on nine lane pairs in twelve weeks.')
    print('Missing:', sorted(pairs - counts.keys()))
    print('Repeated (with multiplicity):', sorted((e, n) for e, n in counts.items() if n > 1))
    print('Never on the same lane pair:', sorted(pairs - physical))


if __name__ == '__main__':
    main()
