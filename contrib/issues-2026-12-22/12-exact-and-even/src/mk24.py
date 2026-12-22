"""For the 84 rounds of ../02-best-24/rounds.txt: symmetries (bowlers, keeping weeks and patterns as sets), one of each cyclic group up
to conjugacy, written as inputs for ../06-pattern-lanes-fours/src/eqv.cpp."""
import pynauty,sys,os
os.makedirs('e24',exist_ok=True)
def aut(g):
    ad={}
    for w in range(23):
        ad[162+w]=[185+min(w//6,3)]
        for j in range(6): ad[24+6*w+j]=[x for x in range(24) if g[6*w+j]>>x&1]+[162+w]
    G=pynauty.Graph(189,adjacency_dict=ad,vertex_coloring=[set(range(24)),set(range(24,162)),set(range(162,185)),set(range(185,189))])
    gens=[tuple(x[:24]) for x in pynauty.autgrp(G)[0]]
    e=tuple(range(24)); H={e}; fr=[e]
    while fr:
        n=[]
        for h in fr:
            for s in gens:
                y=tuple(s[i] for i in h)
                if y not in H: H.add(y); n.append(y)
        fr=n
    return H
mul=lambda a,b:tuple(a[x] for x in b)
def order(a):
    k=1;x=a
    while x!=tuple(range(24)): x=mul(a,x);k+=1
    return k
tau={2:['0 1 3 2 5 4','1 0 3 2 5 4','0 1 2 3 5 4'],3:['1 2 0 4 5 3','1 2 0 3 4 5']}
for n,l in enumerate(open('../02-best-24/rounds.txt')):
    r=list(map(int,l.split())); g=r[2:]; H=aut(g); els=[a for a in H if order(a) in(2,3)]; seen=set(); reps=[]
    for a in sorted(els):
        if a in seen: continue
        reps.append(a)
        for h in H:
            inv=[0]*24
            for i,x in enumerate(h): inv[x]=i
            c=mul(mul(h,a),inv); seen.add(c)
            if order(a)==3: seen.add(mul(c,c))
    print(n,'repeats',r[0],'group',len(H),'elements of order 2 / 3 up to conjugacy',[order(a) for a in reps],flush=True)
    for k,a in enumerate(reps):
        o=order(a)
        with open(f'e24/{n:02d}_{r[0]:02d}_{o}_{k}.txt','w') as f:
            f.write('24 23 4 6 6 6 5\n')
            for w in range(23): f.write(' '.join(str(x+1) for j in range(6) for x in range(24) if g[6*w+j]>>x&1)+'\n')
            f.write(' '.join(str(x+1) for x in a)+'\n'); f.write('\n'.join(tau[o])+'\n')
