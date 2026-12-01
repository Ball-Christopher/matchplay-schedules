import itertools
rot = lambda w: w if w < 3 else 3 + 5*((w-3)//5) + ((w-3) % 5 + 1) % 5
reps = set(); orbit_of = {}
for p in itertools.combinations(range(13), 2):
    orb = set(); q = p
    for _ in range(5):
        orb.add(tuple(sorted(q))); q = (rot(q[0]), rot(q[1]))
    orbit_of[p] = min(orb); reps.add(min(orb))
print('pair orbits under Z5:', len(reps), 'x 176 =', 176*len(reps))
designs = [l.split() for l in open('pg33_designs.txt')]
n = 0
with open('case_pg.txt', 'w') as f, open('case_pg_index.txt', 'w') as ix:
    for di, d in enumerate(designs):
        blocks = [d[40*w:40*w+40] for w in range(13)]
        for p in itertools.combinations(range(13), 2):
            keep = [blocks[w] for w in range(13) if w not in p]
            f.write('\n'.join(' '.join(b) for b in keep) + '\n')
            ix.write(f'{n} design={di} drop={p} rep={orbit_of[p]}\n'); n += 1
print('cases', n)
