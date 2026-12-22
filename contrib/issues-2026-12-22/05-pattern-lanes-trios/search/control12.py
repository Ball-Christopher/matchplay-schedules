"""Control for rounds12: the library's 12-bowler round must be one of the listed types."""
import sys, json, pynauty
def cert(blocks):
    adj, nt, nw = {}, 12, 56; pat = [67, 68, 69]; blocks = sorted(blocks, key=len)
    for i, b in enumerate(blocks):
        for w in b:
            adj[nw] = [pat[i]]
            for t in w: adj[nt] = list(t) + [nw]; nt += 1
            nw += 1
    return pynauty.certificate(pynauty.Graph(70, adjacency_dict=adj, vertex_coloring=[set(range(12)), set(range(12, 56)), set(range(56, 67)), {67}, {68, 69}]))
C, S = {}, set()
for x in open('d12.txt'):
    a = x.split(); q = list(map(int, a[1:]))
    if a[0] == 'C': C[q[0]] = [tuple(q[1 + i:4 + i]) for i in range(0, 12, 3)]
D = [list(map(int, x.split()[1:])) for x in open('d12.txt') if x[0] == 'D']
S = {cert([[C[w] for w in b] for b in (d[:3], d[3:7], d[7:])]) for d in D}; print(len(S), 'types')
for f in sys.argv[1:]:
    d = json.load(open(f)); W = [[tuple(x - 1 for x in w[i:i + 3]) for i in range(0, 12, 3)] for w in d['weeks']]; a = 0; B = []
    for b in d['blocks']: B.append(W[a:a + b]); a += b
    print(f, 'listed' if cert(B) in S else 'NOT LISTED')
