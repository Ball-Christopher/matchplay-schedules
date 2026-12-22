"""12: the 304 rounds of rounds12 as sources (weeks, blocks 3+4+4), one file each, no lanes yet"""
import json
C={};D=[]
for x in open('tmp/d12.txt'):
    a=x.split()
    if a[0]=='C': C[a[1]]=[int(i)+1 for i in a[2:]]
    elif a[0]=='D': D.append(a[1:])
print(len(D)); json.dump([[C[i] for i in d] for d in D],open('tmp/r12.json','w'))
import sys
one=json.load(open('../05-pattern-lanes-trios/v12.json'))['weeks']; k=0
for t,d in enumerate(D):
    ps=[d[:3],d[3:7],d[7:]]; 
    for o in ((0,1,2),(1,0,2),(1,2,0)):
        R=[C[i] for j in o for i in ps[j]]; bl=[0]*3+[1]*4+[2]*4+[i+3 for i,j in enumerate(o) for _ in ps[j]]
        open(f'tmp/t12_{t}_{"".join(map(str,o))}','w').write('\n'.join(['12 4 11 '+' '.join(map(str,bl))]+[' '.join(map(str,w)) for w in one+R]+['0 0 0 0 3 2 0 0 0 0 0'])+'\n')
