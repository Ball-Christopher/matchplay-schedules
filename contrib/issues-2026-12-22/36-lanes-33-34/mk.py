import sys
f,w,pre=sys.argv[1:4]
L=open(f).read().split('\n');V,n,R=map(int,L[0].split());G=[]
for l in L[1:R+1]:
    x=list(map(int,l.split()))[1:];i=0
    while i<len(x):G.append(x[i+1:i+1+x[i]]);i+=1+x[i]
W=[];S=[]
for l in open(w):
    t=l.split()
    (W if t[0]=='W' else S).append(list(map(int,t[1:])))
for i,s in enumerate(S):
    ws=sorted((W[k] for k in s),key=lambda x:(-len(x),x))
    open(f'{pre}{i}.txt','w').write(f'{V} {n} {R}\n'+''.join(f"{len(k)} "+' '.join(f"{len(G[g])} "+' '.join(map(str,G[g])) for g in k)+'\n' for k in ws))
