"""even18.py SEED COUNT M1 M2 : even 8- and 7-week parts; first turn whole patterns' lane pairs and lay the two joining weeks (parts stay even), then free lane swaps"""
import random,subprocess,sys,os
sd,N,M1,M2=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3],sys.argv[4]; random.seed(sd)
R=[list(map(int,l.split())) for l in open('tmp/f18_0').read().strip().split('\n')]; A=[];B=[]
for l in open('tmp/even18.txt'):
    a=l.split(); w=list(map(int,a[1:])); (A if a[0]=='A' else B).append([w[i:i+18] for i in range(0,len(w),18)])
tr=lambda ws:[frozenset(w[i:i+3]) for w in ws for i in range(0,18,3)]
W=dict(pat='10',fin='20',stay='1',opp='1',ssp='0.5',walk='0.01',gap='10',rain='0',spr='60',FIXN='1'); X2=dict(W,fin='30',stay='4',opp='4',ssp='1.5',walk='0.03',gap='15'); F=R[18:20]
def run(p,o,M,a,b,env): return subprocess.run(['nice','-n','10','./sa',p,'1',M,a,b,o],env=dict(os.environ,**env),capture_output=True,text=True).stdout.strip().split('\n')[-1]
while N:
    a,b=random.choice(A),random.choice(B); t=tr(a)+tr(b)+tr(F)
    if len(t)>len(set(t)): continue
    N-=1; o=random.randrange(4); f=F if o&1 else F[::-1]; X=(a,b) if o&2 else (b,a); bl=[0]*7+[1]*5+[2]*7+[3]*len(X[0])+[4]*len(X[1]); n=f'tmp/ev18_{sd}_{N}'
    hd='18 6 17 '+' '.join(map(str,bl)); lim='0 0 0 0 3 2 0 0 0 0 0'
    open(n,'w').write('\n'.join([hd]+[' '.join(map(str,w)) for w in R[1:18]+f+X[0]+X[1]]+[lim])+'\n')
    l=run(n,n+'.e',M1,'12','0.8',dict(W,EVEN='1',JOIN='1'))
    if not (' fin=0' in l or ' fin=1' in l): continue
    subprocess.run([sys.executable,'w2p.py',n,n+'.p',n+'.e']); q=run(n+'.p',n+'.o',M2,'5','0.8',X2)
    print(n,q,'| even stage',*[x for x in l.split() if x[:3] in('fin','pat')],flush=True)
