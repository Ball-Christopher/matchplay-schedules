"""refine.py NAME TAG... : take the best END lines of out/TAG_NAME, and anneal order (and lanes, gently) from each with a strong no-worse penalty. Writes out/R_NAME."""
import sys, subprocess, os
name = sys.argv[1]; top = int(os.environ.get('TOP', 8)); L = {}
head = open(f'in/{name}.txt').read().split('\n')[:2]; v = int(head[0].split()[0])
for t in sys.argv[2:]:
    for x in open(f'out/{t}_{name}'):
        if x[:3] in ('END', 'BES'):
            f = x.split('|'); a = f[0].split()
            if a[9] == '0' or int(a[9]) <= int(head[1].split()[7]): L[tuple(a[2:9])] = (float(a[1]) if x[:3] == 'END' else float(a[1]), f)
S = sorted(L.values(), key=lambda z: z[0])[:top]; out = open(f'out/R_{name}', 'w'); best = None
for i, (e, f) in enumerate(S):
    w = f[2].split(); h = head[0].split(); b = f[1].split()[1:]
    if b != ['0']: h[5:] = b
    open(f'in/_r.txt', 'w').write(' '.join(h) + '\n' + head[1] + '\n' + '\n'.join(' '.join(w[j:j + v]) for j in range(0, len(w), v)) + '\n')
    env = dict({q: z for q, z in os.environ.items() if q != 'SYM'}, PX=os.environ.get('PX', '2')); q = subprocess.run(['nice', '-n', '10', './joint5', 'in/_r.txt', str(100 + i), '3', os.environ.get('N', '2e6'), '2', '.1', '3', '.1', os.environ.get('WST', '1.5'), '.35', '.003', '1', '0'], env=env, capture_output=True, text=True)
    B = [x for x in q.stdout.split('\n') if x.startswith('BEST')]; out.write('\n'.join(x for x in q.stdout.split('\n') if x[:3] in ('BES', 'END')) + '\n')
    if B:
        z = min(B, key=lambda x: float(x.split()[1])); print(i, f'{e:.1f}', '->', z.split('|')[0])
