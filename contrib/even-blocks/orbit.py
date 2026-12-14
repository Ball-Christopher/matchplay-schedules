"""Expand the six translated words and seat each triple by matching."""

from make import number, save


def expand(words):
    draw = [[[] for _ in range(10)] for _ in range(10)]
    for i, w in enumerate(words.split()):
        for t, v in enumerate(map(int, w)):
            for shift in range(5):
                draw[t][5 * (v // 5) + (v + shift) % 5].append(i * 5 + shift)
    # For three consecutive blocks, match groups to bowlers once per
    # position. Removing each matching leaves a regular bipartite graph.
    for start in range(0, 9, 3):
        groups = [g for block in draw[start : start + 3] for g in block]
        for pos in range(2):
            match = {}

            def augment(j, seen, groups=groups, pos=pos, match=match):
                for x in groups[j][pos:]:
                    if x in seen:
                        continue
                    seen.add(x)
                    if x not in match or augment(match[x], seen):
                        match[x] = j
                        return True
                return False

            for j in range(30):
                if not augment(j, set()):
                    raise ValueError("no matching")
            for x, j in match.items():
                g = groups[j]
                g.insert(pos, g.pop(g.index(x)))
    return draw


if __name__ == "__main__":
    d = expand("4067328519 5304879216 5187263490 4682509371 4815672930 8601423957")
    for cut in range(10):
        save(number(d[cut:] + d[:cut]))
