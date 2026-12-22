def rd(f):
    L=open(f).read().split('\n');V,n,R=map(int,L[0].split());W=[]
    for l in L[1:R+1]:
        x=list(map(int,l.split()))[1:];i=0;w=[]
        while i<len(x):w.append(x[i+1:i+1+x[i]]);i+=1+x[i]
        W.append(w)
    return V,W
