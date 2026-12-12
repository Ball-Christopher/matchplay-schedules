# After a kill: drop partial lines and any packing rows of triples not yet recorded as finished.
import glob,os
for r in glob.glob('out/[A-Z][0-9].res'):
    L=open(r).read(); L=L[:L.rfind('\n')+1]; open(r,'w').write(L)
    ls=L.split('\n')[:-1]; last=int(ls[-1].split()[0]) if ls else -1
    for e,n in(('.p6',76),('.p7',None),('.claim2',None)):
        p=r[:-4]+e
        if os.path.exists(p):
            x=[l for l in open(p).read().split('\n')[:-1] if int(l.split()[0])<=last]
            open(p,'w').write(''.join(l+'\n' for l in x))
