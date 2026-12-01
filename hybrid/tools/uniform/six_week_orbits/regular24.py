"""Search both 24-bowler hybrids over all regular player actions (Python 3.10+)."""
from itertools import combinations, permutations, product


def table(size, multiply):
    return tuple(tuple(multiply(a, b) for b in range(size)) for a in range(size))


def semidirect(normal, acting, action):
    n = len(normal)
    return table(n * len(acting), lambda a, b: n * acting[a // n][b // n]
                 + normal[a % n][action[a // n][b % n]])


def automorphisms(group):
    n = len(group)
    for tail in permutations(range(1, n)):
        p = (0,) + tail
        if all(p[group[a][b]] == group[p[a]][p[b]] for a in range(n) for b in range(n)):
            yield p


def groups24():
    cyclic = lambda n: table(n, lambda a, b: (a + b) % n)
    direct = lambda a, b: semidirect(a, b, [range(len(a))] * len(b))
    two, three, four = map(cyclic, [2, 3, 4])
    # D8 and Q8 have normal forms r^i s^j with s r s^-1 = r^-1.
    def twisted(square):
        return table(8, lambda a, b: 4 * ((a // 4) ^ (b // 4)) +
                     ((a % 4 + (-1)**(a // 4) * (b % 4) + square * (a // 4) * (b // 4)) % 4))

    for name, g in [('C8', cyclic(8)), ('C4xC2', direct(four, two)),
                    ('C2^3', table(8, int.__xor__)), ('D8', twisted(0)), ('Q8', twisted(2))]:
        autos = list(automorphisms(g))
        seen = set()
        for signs in product(range(2), repeat=8):
            if signs in seen or any(signs[g[a][b]] != (signs[a] ^ signs[b])
                                    for a, b in product(range(8), repeat=2)):
                continue
            seen.update(tuple(signs[i] for i in p) for p in autos)
            action = [(0, 2, 1) if s else (0, 1, 2) for s in signs]
            yield f'C3 by {name} ({sum(s << i for i, s in enumerate(signs))})', semidirect(three, g, action)
        seen.clear()
        for p in autos:
            if p in seen or all(p[i] == i for i in range(8)) or any(p[p[p[i]]] != i for i in range(8)):
                continue
            for q in autos:
                inverse = [q.index(i) for i in range(8)]
                seen.update(tuple(q[r[inverse[i]]] for i in range(8)) for r in (p, tuple(p[j] for j in p)))
            yield f'{name} by C3', semidirect(g, three, [range(8), p, tuple(p[j] for j in p)])
    perms = list(permutations(range(4)))
    yield 'S4', table(24, lambda a, b: perms.index(tuple(perms[a][j] for j in perms[b])))


def subgroups(g):
    known = {frozenset({0})}
    todo = list(known)
    while todo:
        h = todo.pop()
        yield h
        for a in set(range(24)) - h:
            closure = set(h)
            queue = [a]
            while queue:
                x = queue.pop()
                if x not in closure:
                    closure.add(x)
                    queue.extend(g[x][y] for y in (*h, a))
            k = frozenset(closure)
            if k not in known:
                known.add(k)
                todo.append(k)


def mask(points):
    return sum(1 << p for p in points)


def orbit_choices(g, size, max_weeks):
    # A full group orbit of blocks is usable only if it repeats no couple.
    blocks = []
    visited = set()
    for tail in combinations(range(1, 24), size - 1):
        base = (0,) + tail
        if base in visited:
            continue
        orbit = {tuple(sorted(row[x] for x in base)) for row in g}
        visited.update(b for b in orbit if 0 in b)
        neighbors = [x for b in orbit if 0 in b for x in b if x]
        if len(neighbors) == len(set(neighbors)):
            blocks.append((orbit, mask(neighbors)))

    choices = {}
    for h in subgroups(g):
        t = 24 // len(h)
        if t > max_weeks:
            continue
        by_player = [[] for _ in g]
        for orbit, opponents in blocks:
            if len(orbit) % t or len(orbit) // t > 24 // size:
                continue
            remaining = orbit.copy()
            while remaining:
                b = next(iter(remaining))
                part = {tuple(sorted(g[a][x] for x in b)) for a in h}
                remaining -= part
                # If two weeks in the development reuse a block, they repeat a pair.
                if len(part) * t != len(orbit):
                    continue
                points = [x for block in part for x in block]
                if len(points) != len(set(points)):
                    continue
                option = (mask(points), opponents, tuple(sorted(part)))
                for x in points:
                    by_player[x].append(option)

        def cover(free, used, week):
            if not free:
                choices.setdefault((t, used), week)
                return
            first = (free & -free).bit_length() - 1
            for points, opponents, part in by_player[first]:
                if points & free == points and not opponents & used:
                    cover(free ^ points, used | opponents, week + part)
        cover((1 << 24) - 1, 0, ())
    return choices


def complete(g, choices, target):
    full = (1 << 24) - 2
    def search(size, left, free, start, result):
        if not left:
            if size == 4:
                return result if free == 0 else None
            return search(size + 1, target[size - 1], free, 0, result)
        for i in range(start, len(choices[size])):
            (t, opponents), week = choices[size][i]
            if t <= left and opponents & free == opponents:
                found = search(size, left - t, free ^ opponents, i + 1, result + [week])
                if found is not None:
                    return found
        return None
    bases = search(2, target[0], full, 0, [])
    if bases is None:
        return None
    weeks = sorted({tuple(sorted(tuple(sorted(row[x] for x in b)) for b in w))
                    for w in bases for row in g})
    assert [sum(len(w[0]) == k for w in weeks) for k in (2, 3, 4)] == list(target)
    assert all(sorted(x for b in w for x in b) == list(range(24)) for w in weeks)
    meetings = [pair for w in weeks for b in w for pair in combinations(b, 2)]
    assert len(meetings) == len(set(meetings)) == 276
    return weeks


def main():
    groups = list(groups24())
    assert len(groups) == 15
    for name, g in groups:
        choices = {k: sorted(orbit_choices(g, k, limit).items()) for k, limit in [(2, 2), (3, 2), (4, 7)]}
        for target in [(1, 2, 6), (2, 0, 7), (0, 1, 7)]:
            found = complete(g, choices, target)
            print(name, target, found if found else 'none', flush=True)


if __name__ == '__main__':
    main()
