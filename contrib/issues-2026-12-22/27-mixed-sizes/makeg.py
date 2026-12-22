"""cfgs/*.json (from actions26.py) -> cfgs/*.g, the input of solve.cpp"""
import json, glob
for f in glob.glob('cfgs/*.json'):
    d = json.load(open(f)); open(f[:-5] + '.g', 'w').write(f"{len(d['gens'])}\n" + '\n'.join(' '.join(map(str, g)) for g in d['gens']) + '\n')
