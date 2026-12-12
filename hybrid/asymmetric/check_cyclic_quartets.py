"""Exhaust cyclic quartet sets for 38 in 13 weeks and 26 in nine, zero stars.

With --census /path/to/13_4_2.gz also test all partner-symmetric quartet sets
at 26. Week assignments in both tests are unrestricted. Standard library only.
"""
import argparse
from collections import Counter, defaultdict
from itertools import combinations
from math import gcd
import gzip


def cyclic_starters(v):
    half = v // 2

    def normal(block):
        return min(tuple(sorted((x - a) % v for x in block)) for a in block)

    choices = defaultdict(list)
    for tail in combinations(range(1, v), 3):
        block = (0, *tail)
        if normal(block) != block:
            continue
        differences = {min(b - a, v + a - b) for a, b in combinations(block, 2)}
        if half in differences or len(differences) != 6:
            continue
        mask = sum(1 << d for d in differences)
        for d in differences:
            choices[d].append((mask, block))

    units = [u for u in range(1, v) if gcd(u, v) == 1]
    seen = set()

    def extend(left, blocks):
        if not left:
            key = min(tuple(sorted(normal([x * u % v for x in b]) for b in blocks))
                      for u in units)
            if key not in seen:
                seen.add(key)
                yield key
            return
        first = (left & -left).bit_length() - 1
        for mask, block in choices[first]:
            if left & mask == mask:
                yield from extend(left ^ mask, blocks + [block])

    yield from extend((1 << half) - 2, [])


def signed_lifts(blocks):
    # One binary label per incidence. Complementing a block exchanges its two
    # lifted quartets. Complementing a point exchanges that pair's two bowlers.
    roots = list(range(13 + len(blocks)))
    basis = {}

    def root(a):
        while a != roots[a]:
            a = roots[a]
        return a

    def constrain(bits, rhs):
        while bits:
            pivot = bits.bit_length() - 1
            if pivot not in basis:
                basis[pivot] = bits, rhs
                return True
            row, value = basis[pivot]
            bits ^= row
            rhs ^= value
        return rhs == 0

    occurrences = defaultdict(list)
    for i, block in enumerate(blocks):
        for j, a in enumerate(block):
            left, right = root(a), root(13 + i)
            if left != right:
                roots[left] = right
                constrain(1 << (4 * i + j), 0)
        for j, k in combinations(range(4), 2):
            occurrences[block[j], block[k]].append((1 << (4 * i + j)) | (1 << (4 * i + k)))
    assert len(occurrences) == 78
    for x, y in occurrences.values():
        if not constrain(x ^ y, 1):
            return
    free = [j for j in range(4 * len(blocks)) if j not in basis]
    for values in range(1 << len(free)):
        labels = sum(((values >> i) & 1) << j for i, j in enumerate(free))
        for pivot, (row, rhs) in sorted(basis.items()):
            if (row & labels).bit_count() % 2 != rhs:
                labels |= 1 << pivot
        yield [tuple(a + 13 * (((labels >> (4 * i + j)) & 1) ^ flip)
                     for j, a in enumerate(block))
               for i, block in enumerate(blocks) for flip in (0, 1)]


def resolutions(v, quartets):
    half, rounds = v // 2, (v + 1) // 3
    groups = quartets + [(a, a + half) for a in range(half)]
    edges = Counter(e for group in groups for e in combinations(sorted(group), 2))
    assert len(edges) == v * (v - 1) // 2 and set(edges.values()) == {1}
    masks = [sum(1 << a for a in group) for group in groups]
    incident = [[i for i, g in enumerate(groups) if a in g] for a in range(v)]

    def weeks(left, used, pairs):
        if not left:
            yield used
            return
        choices = min(([i for i in incident[a] if masks[i] & left == masks[i]
                        and (len(groups[i]) == 4 or pairs < half - rounds + 1)]
                       for a in range(v) if left >> a & 1), key=len)
        for i in choices:
            yield from weeks(left ^ masks[i], used | (1 << i), pairs + (len(groups[i]) == 2))

    candidates = list(weeks((1 << v) - 1, 0, 0))
    by_group = [sum(1 << j for j, row in enumerate(candidates) if row >> i & 1)
                for i in range(len(groups))]
    conflicts = []
    for row in candidates:
        blocked = 0
        for i in range(len(groups)):
            if row >> i & 1:
                blocked |= by_group[i]
        conflicts.append(blocked)

    def season(left, available):
        if not left:
            return True
        choices = min((by_group[i] & available for i in range(len(groups)) if left >> i & 1),
                      key=int.bit_count)
        while choices:
            bit = choices & -choices
            choices ^= bit
            j = bit.bit_length() - 1
            if season(left ^ candidates[j], available & ~conflicts[j]):
                return True
        return False

    return len(candidates), season((1 << len(groups)) - 1, (1 << len(candidates)) - 1)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--census')
    args = parser.parse_args()
    for v in (38, 26):
        results = Counter()
        for starters in cyclic_starters(v):
            blocks = [tuple((x + t) % v for x in b) for b in starters for t in range(v)]
            results[resolutions(v, blocks)] += 1
        print(v, 'cyclic starter families by (possible weeks, season exists)', sorted(results.items()))
    if args.census:
        counts = Counter()
        with gzip.open(args.census, 'rt') as stream:
            for line in stream:
                points, size, *fields = line.split()
                assert (points, size, len(fields)) == ('13', '26', 26)
                masks = [int(word, 16) for word in fields]
                if any((a & b).bit_count() > 2 for a, b in combinations(masks, 2)):
                    continue
                blocks = [tuple(i for i in range(13) if m >> i & 1) for m in masks]
                counts['projected designs'] += 1
                for i, quartets in enumerate(signed_lifts(blocks)):
                    counts['designs with lifts'] += int(i == 0)
                    n, exists = resolutions(26, quartets)
                    counts[f'lifts with {n} possible weeks'] += 1
                    counts['completed seasons'] += int(exists)
        print('26 partner-symmetric quartet sets', dict(counts))


if __name__ == '__main__':
    main()
