"""Anneal every set of week shapes for the round types in counts.py.  python3 sweep.py RESTARTS MOVES SEED  (needs tmp/one, tmp/shapes.json)
Appends the rounds found to tmp/found<SEED>.txt: weeks, fours, sorted fours per bowler / week / week ..."""
import json, subprocess, sys, collections
RE, IT, seed = sys.argv[1:4]
for w, F, ms in json.load(open('tmp/shapes.json')):
    if (w, F) not in {(5,8), (6,3), (6,6), (7,1), (7,4), (8,2)}: continue
    for m in ms:
        inp = f"{w}\n" + "\n".join(' '.join(map(str, x)) for x in m)
        r = subprocess.run(['nice', '-n', '10', 'tmp/one', seed, RE, IT, '1.2', '0.25'], input=inp, capture_output=True, text=True)
        c = collections.Counter(l.split()[0] for l in r.stdout.splitlines())
        print(w, F, sorted(collections.Counter(map(tuple, m)).items()), r.stderr.strip(), dict(c), flush=True)
        open(f'tmp/found{seed}.txt', 'a').write(''.join(f"{w} {F} {l}\n" for l in r.stdout.splitlines()))
