"""usage: tri2w.py triples line design outfile : weeks for a triple + transversal design (design 0 = linear)"""
import sys; from season36 import *; from short_cp import designs
def weeks(P,D):
    W=[]
    for p in range(3):
        for h in range(9):
            w=[[] for _ in range(9)]
            for q in range(36): w[P[p][q]].append(q//9*9+add[q%9][h]+1)
            W.append(w)
    for d in D: W.append([[9*i+add[z][d[i]]+1 for i in range(4)] for z in range(9)])
    return "36 35 4 9 9 9 8\n"+"\n".join(" ".join(str(x) for g in w for x in g) for w in W)+"\n"
LIN=[(0,m,mul(3,m),mul(4,m)) for m in range(1,9)]
if __name__=="__main__":
    r=list(map(int,open(sys.argv[1]).readlines()[int(sys.argv[2])].split())); P=[r[1+36*p:37+36*p] for p in range(3)]
    k=int(sys.argv[3]); D=LIN if k==0 else designs()[k]
    open(sys.argv[4],"w").write(weeks(P,D))
