"""symlib.py FILE ... : in/NAMEL.txt/.sym with the library's own lanes and the symmetry they already follow (whole group, one generator)."""
import sys, json, pynauty
from pathlib import Path
import prep, aut
from sym import comp, order
for a in sys.argv[1:]:
    d = json.loads(Path(f'../../../{a}.json').read_text()); v, k = d['players'], d['group']; n = v // k; r = len(d['weeks']); f = dict(d); f.pop('vacant', None)
    g = pynauty.autgrp(aut.G(f, True))[0]; b = max(g, key=lambda p: order(tuple(p))); ph = b[:v]; ps = [x - (v + r + r * n) for x in b[-n:]]
    nm = a.replace('way/v', 'w') + 'L'; prep.prep(d, f'in/{nm}.txt'); open(f'in/{nm}.sym', 'w').write(f"{order(tuple(b))}\n{' '.join(map(str, ph))}\n{' '.join(map(str, ps))}\n"); print(nm, order(tuple(b)), ps)
