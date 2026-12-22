import sys; from season36 import *
for n,line in enumerate(open(sys.argv[1])):
    r=list(map(int,line.split())); t=[0,r[2],r[3]]; M=[r[4+4*m:8+4*m] for m in range(8)]; P=[r[36+36*p:72+36*p] for p in range(3)]
    W=[]
    for p in range(3):
        for h in range(9):
            w=[[] for _ in range(9)]
            for i in range(4):
                for x in range(9): w[add[add[P[p][9*i+x]][h]][t[p]]].append(9*i+add[x][h]+1)
            W.append(w)
    for a,b,c,l in M:
        w=[[] for _ in range(9)]
        for z in range(9): w[add[z][l]]=[1+z]+[9*i+add[z][s]+1 for i,s in ((1,a),(2,b),(3,c))]
        W.append(w)
    open(f"{sys.argv[2]}{n}.txt","w").write("36 35 4 9 9 9 8\n"+"\n".join(" ".join(str(x) for g in w for x in g) for w in W)+"\n")
