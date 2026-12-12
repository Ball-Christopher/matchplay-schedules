import glob,collections
bad=0;tot=0
for r in sorted(glob.glob('out/[A-Z][0-9].res')):
    c=collections.Counter(int(l.split()[0]) for l in open(r[:-4]+'.p6'))
    d=collections.Counter(int(l.split()[0]) for l in open(r[:-4]+'.p7'))
    u=set(open(r[:-4]+'.p6')); assert len(u)==sum(c.values())
    for l in open(r):
        w=l.split(); tot+=1
        if c[int(w[0])]!=int(w[5]) or d[int(w[0])]!=int(w[6]): bad+=1
print('triples',tot,'mismatching',bad)
