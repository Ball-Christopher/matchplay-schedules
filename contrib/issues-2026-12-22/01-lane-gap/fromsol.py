import re
def sols(files,designs='reps20.txt'):
    D=[list(map(int,l.split())) for l in open(designs)]
    for f in files:
        for ln in open(f):
            if not ln.startswith('SOL'):continue
            h,lan=ln.split(' lanes ');h=h.split();d=int(h[1]);o=list(map(int,h[3:]));lan=lan.split()
            W=[]
            for t,w in zip(o,lan):
                W.append([p+1 for l in range(5) for p in range(20) if D[d][5*t+int(w[l])]>>p&1])
            yield d,o,W
