CYC=[(2,2,2),(3,3),(4,2),(6,)]
def base(t):
    h=set();s=0
    for k in CYC[t]:
        for i in range(k):h|={(s+i,s+i),(s+(i+1)%k,s+i)}
        s+=k
    c=[(i,j) for i in range(6) for j in range(6) if (i,j) not in h]
    return [x[0] for x in c],[x[1] for x in c]
