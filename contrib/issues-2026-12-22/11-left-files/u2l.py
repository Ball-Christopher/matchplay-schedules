"""all24u output line -> season text + layout. usage: u2l.py set line out"""
import json,sys
r,k=int(sys.argv[1]),int(sys.argv[2]);rep=json.load(open('../../../hybrid/tools/uniform/check017/packing24/seven.json'))[r]
for l in open(sys.argv[4]):
    x=list(map(int,l.split()))
    if x[:4]!=[int(a) for a in sys.argv[5].split(',')]: continue
    at=x[4:46]
    W=rep['fours']+[rep['leave']]
    with open(sys.argv[3]+'.txt','w') as f:
        print(24,8,8,file=f)
        for w in W: print(len(w),*[y for g in w for y in [len(g)]+[p-1 for p in g]],file=f)
    with open(sys.argv[3]+'.lan','w') as f:
        print(x[0],file=f)
        for w in range(7):
            for l2 in range(8):
                z=[g for g in range(6) if at[w*6+g]==l2];print(len(z),*z,file=f)
        for l2 in range(8): print(1,l2,file=f)
