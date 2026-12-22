"""Many random week sortings for lanefast. usage: gen30.py design.json EX count seed out.in  (ex = at most EX weeks of ten groups)"""
import json, sys, random
from res32 import resolve, flat, delete
src, EX, N, seed, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]; rng = random.Random(seed)
bl = [g for w in flat(json.load(open(src))) for g in w]; pairs = [g for g in bl if len(g) == 2]; f = open(out, 'w'); k = u = 0
while k < N and u < 50:
    b = delete(bl, rng.choice(pairs)); rng.shuffle(b); W = resolve(b, 30, EX, 20, seed=rng.randrange(1 << 30))
    if not W: u += 1; continue
    k += 1; f.write('30 11 9\n' + ''.join(f'{len(w)} ' + ' '.join(f'{len(g)} ' + ' '.join(map(str, g)) for g in w) + '\n' for w in W)); f.flush()
print(k, 'sorted', u, 'failed')
