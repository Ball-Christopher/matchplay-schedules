"""Recount the 20-bowler schedules directly from their weekly seats."""
from collections import Counter
from itertools import combinations
import json
from pathlib import Path
import tomllib

HERE = Path(__file__).resolve().parent
LIB = HERE.parents[1] / '4way'


def recount(path):
    data = json.loads(path.read_text())
    weeks = data['weeks']
    assert weeks == tomllib.loads(path.with_suffix('.toml').read_text())['schedule']['weeks']
    assert len(weeks) == 19
    players = range(1, 21)
    meetings = Counter(dict.fromkeys(combinations(players, 2), 0))
    positions = {p: [0] * 4 for p in players}
    lanes = {p: [0] * 5 for p in players}
    foursomes = set()
    spreads, worst, off = [], [], 0
    for week in weeks:
        assert sorted(week) == list(players)
        for seat, p in enumerate(week):
            lanes[p][seat // 4] += 1
            positions[p][seat % 4] += 1
        for start in range(0, 20, 4):
            group = tuple(sorted(week[start:start + 4]))
            foursomes.add(group)
            meetings.update(combinations(group, 2))
        spreads.append(max(meetings.values()) - min(meetings.values()))
        gaps = [max(row) - min(row) for row in lanes.values()]
        worst.append(max(gaps))
        off += sum(g >= 3 for g in gaps)
        if path.parent == HERE:
            assert all(max(row) - min(row) <= 1 for row in positions.values())
    assert len(foursomes) == 95 and set(meetings.values()) == {3}
    assert worst[-1] == 1
    if path.parent == HERE:
        assert data['prefix_spread'] == spreads
        assert data['lane_counts'] == {str(p): lanes[p] for p in players}
        assert data['position_counts'] == {str(p): positions[p] for p in players}
        assert max(spreads) == 2 and max(worst) == 3
        assert spreads[:5] == spreads[-6:-1] == [1] * 5
        expected = (7, 25, 8) if path.stem == 'v20_revised' else (7, 39, 9)
        assert (spreads.count(2), off, worst.count(3)) == expected
        if path.stem == 'v20_revised':
            for start, end in [(0, 5), (5, 10), (10, 14), (14, 19)]:
                edges = [pair for week in weeks[start:end] for i in range(0, 20, 4)
                         for pair in combinations(sorted(week[i:i + 4]), 2)]
                assert len(set(edges)) == len(edges)
    high = sum(g >= 3 for g in worst)
    if path.parent == LIB:
        expected = (3, 4, 12, 89) if path.stem == 'v20' else (2, 4, 13, 106)
        assert (max(spreads), max(worst), high, off) == expected
    print(path.parent.name, path.name, "peak spreads", max(spreads), max(worst),
          "weeks at gap >= 3", high, "bowler-weeks", off)
    return foursomes


if __name__ == '__main__':
    recount(LIB / 'v20.json')
    oil = recount(LIB / 'v20_oil.json')
    alternative = recount(HERE / 'v20.json')
    assert oil == alternative
    revised = recount(HERE / 'v20_revised.json')
    assert revised != oil
