"""Check 26 in nine weeks with simultaneous swap of the 13 doubles partners.

Pass the census file 13_4_2.gz from https://zenodo.org/records/8262681.
The derivation of the projected block and week conditions is in the brief.
"""
import gzip
import sys
from collections import Counter
from itertools import combinations


def weekly_partitions(blocks):
    disjoint = [(i, j) for i, j in combinations(range(26), 2)
                if not blocks[i] & blocks[j]]
    triples = [(i, j, k) for i, j in disjoint for k in range(j + 1, 26)
               if not (blocks[i] | blocks[j]) & blocks[k]]
    by_block = [[] for _ in blocks]
    for triple in triples:
        for i in triple:
            by_block[i].append(sum(1 << j for j in triple))

    def partition(remaining):
        if not remaining:
            yield ()
            return
        i = (remaining & -remaining).bit_length() - 1
        for triple in by_block[i]:
            if remaining & triple == triple:
                for tail in partition(remaining ^ triple):
                    yield (triple, *tail)

    for i, j in disjoint:
        pair = (1 << i) | (1 << j)
        for tail in partition(((1 << 26) - 1) ^ pair):
            yield (pair, *tail)


def main(path):
    counts = Counter()
    with gzip.open(path, 'rt') as designs:
        for line in designs:
            points, size, *words = line.split()
            assert (points, size, len(words)) == ('13', '26', 26)
            blocks = [int(word, 16) for word in words]
            assert all(b < 1 << 13 and b.bit_count() == 4 for b in blocks)
            assert all(sum((b & mask) == mask for b in blocks) == 2
                       for i, j in combinations(range(13), 2)
                       for mask in [(1 << i) | (1 << j)])
            counts['designs'] += 1
            if any((a & b).bit_count() > 2 for a, b in combinations(blocks, 2)):
                continue
            counts['intersection at most two'] += 1
            if next(weekly_partitions(blocks), None) is not None:
                counts['weekly partition'] += 1
    for label in ('designs', 'intersection at most two', 'weekly partition'):
        print(f'{label}: {counts[label]}')


if __name__ == '__main__':
    main(sys.argv[1])
