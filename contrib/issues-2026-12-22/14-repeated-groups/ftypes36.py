"""36, five patterns: joining weeks with a Z_3 x Z_3 symmetry of their own.  Types of F (two fixed weeks) and how many ways each goes into the couples round 1's last pattern leaves free."""
import os,json,random,subprocess,sys
from itertools import combinations
random.seed(int(sys.argv[1])); add=lambda x,y:(x%3+y%3)%3+3*((x//3+y//3)%3)
def week(i,d,a,b):
    j,k,l=[q for q in range(4) if q!=i]; w=[]
    for x in range(9): w+=[9*j+x+1,9*k+add(x,a)+1,9*l+add(x,b)+1]
    done=set()
    for x in range(9):
        if x not in done:
            t=[x,add(x,d),add(add(x,d),d)]; done|=set(t); w+=[9*i+y+1 for y in t]
    return w
E=lambda w:{frozenset(c) for q in range(0,36,3) for c in combinations(w[q:q+3],2)}
one=json.load(open('../05-pattern-lanes-trios/v36.json'))['weeks']
for t in range(int(sys.argv[2])):
    while 1:
        A=(random.randrange(4),random.choice([1,3,4,5]),random.randrange(9),random.randrange(9)); B=(random.randrange(4),random.choice([1,3,4,5]),random.randrange(9),random.randrange(9))
        F=[week(*A),week(*B)]
        if not E(F[0])&E(F[1]): break
    R=F+[F[0]]*33; bl=[0]*12+[1]*11+[2]*14+[3]*33
    open('tmp/ft','w').write('\n'.join(['36 12 35 '+' '.join(map(str,bl))]+[' '.join(map(str,w)) for w in one+R])+'\n')
    for r in os.environ.get('RS','01'):
        o=subprocess.run(['nice','-n','10','./embed','tmp/ft','0',sys.argv[3],f'tmp/f36_{t}_'],capture_output=True,text=True,env=dict(os.environ,WANT='30',**({} if r=='n' else {'RAIN':r}))).stdout.strip()
        if 'ons 0:' not in o: print(t,A,B,r,o,flush=True)
    continue
    print(A,B,subprocess.run(['./embed','tmp/ft','999','300000000'],capture_output=True,text=True).stdout.split(':')[0],flush=True)
