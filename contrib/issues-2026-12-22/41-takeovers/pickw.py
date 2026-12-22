from words import *
i,f,secs=sys.argv[1],sys.argv[2],float(sys.argv[3]);M=SCH[i]["M"];C=[]
for l in open(f):
    if l.startswith("ZERO"):
        d=draw(l.split()[1:],M);C.append((ck(d),d))
C.sort(key=lambda c:c[0]);print(len(C),"current",ck(current(i)));caps=list(key(current(i))[0][0])
seen=[]
for r,d in C:
    if r[:7] in seen:continue
    seen.append(r[:7])
    if len(seen)>4:break
    k,d2,e=sa(i,d,secs,3,1,caps=caps);print(r,"->",k)
    if k[0]==0:
        q=order(d2,caps);print("seated",q is not None and save(i,q,"symex.c: symmetric, complete search"))
