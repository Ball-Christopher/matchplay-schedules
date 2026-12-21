"""Any lanes at all: which designs have a week order with running spread <= 2 for 12 bowlers, and the most couples meeting in consecutive weeks
in such an order. With the lemma (moves kept + couples meeting >= 6 a change of week) this gives 24 a round."""
from check_brute import five
from itertools import combinations
for i, d in enumerate(five):
    met = [[any(a in g and b in g for g in w) for a, b in combinations(range(12), 2)] for w in d]
    opp = [[sum(x and y for x, y in zip(a, b)) for b in met] for a in met]; seen = {}
    def go(o, c, m):
        if len(o) == 11: seen[m] = seen.get(m, 0)+1; return
        for w in range(11):
            if w not in o:
                n = [x+y for x, y in zip(c, met[w])]
                if max(n)-min(n) <= 2: go(o+[w], n, m+(opp[o[-1]][w] if o else 0))
    go([], [0]*66, 0); print(f"design {i}: orders by couples meeting in consecutive weeks:", dict(sorted(seen.items())), flush=True)
