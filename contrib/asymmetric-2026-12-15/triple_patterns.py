"""Give eight_triples.cpp one representative of each triple pattern and its symmetries."""

# A player in each final foursome pairs the weeks in which they appear
# in triples. The 12 resulting edges come from three perfect matchings.
from pynauty import Graph, autgrp, certificate


def pair(U):
    if not U:
        yield ()
        return
    i = U[0]
    for j in U[1:]:
        for rest in pair(tuple(x for x in U if x != i and x != j)):
            yield ((i, j),) + rest


def starters():
    m = list(pair(tuple(range(8))))
    a = m[0]
    seen = set()
    for b in m:
        if set(b) & set(a):
            continue
        for c in m:
            if set(c) & (set(a) | set(b)):
                continue
            d = {
                8 + 4 * i + j: [20 + i, *e]
                for i, M in enumerate([a, b, c])
                for j, e in enumerate(M)
            }
            h = certificate(
                Graph(
                    23,
                    adjacency_dict=d,
                    vertex_coloring=[
                        set(range(8)),
                        set(range(8, 20)),
                        set(range(20, 23)),
                    ],
                )
            )
            if h in seen:
                continue
            seen.add(h)
            yield [sum(1 << (j - 8) for j in d if i in d[j]) for i in range(8)]


for s in starters():
    d = {
        8 + j: [20 + j // 4, *[i for i, v in enumerate(s) if v >> j & 1]]
        for j in range(12)
    }
    g = Graph(
        23,
        adjacency_dict=d,
        vertex_coloring=[set(range(8)), set(range(8, 20)), set(range(20, 23))],
    )
    gen, count, *_ = autgrp(g)
    a = [tuple(range(23))]
    for x in a:
        for y in gen:
            z = tuple(x[t] for t in y)
            if z not in a:
                a.append(z)
    assert len(a) == count
    print(*s, len(a) - 1, *(x for row in a[1:] for x in row[:20]))
