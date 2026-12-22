"""36 in fours: lane gap 2 all season with the published groups. See README.
B1, T, B2, B3: only the lanes of the 8 transversal weeks T are new."""
import sys,json
sys.dont_write_bytecode=True
sys.path.insert(0,'../../prefix-2026-12-13')
from build import cycle_block,faces,add,sub,mul
from ortools.sat.python import cp_model
CY=((0,3,1,2),(0,2,3,1),(0,1,2,3))
B=[cycle_block(c,faces()) for c in CY]
def prof(b):
    out=[]
    for j in range(4):
        c=[sum(9*j+0 in w[l] for w in b) for l in range(9)]   # bowler (j,0)
        for x in range(9):                                      # equivariance
            for l in range(9): assert sum(9*j+x in w[add(l,x)] for w in b)==c[l]
        assert sorted(c)==[0]+[1]*7+[2]
        out.append((c.index(2),c.index(0)))
    return out
P=[prof(b) for b in B]
for i,p in enumerate(P): print('block',i,'(doubled,missing) by layer',p)
T=[[[9*j+add(c,mul(j,s)) for j in range(4)] for c in range(9)] for s in range(1,9)]
def solve(a,limit=300,skip=True):
    m=cp_model.CpModel()
    x=[[[m.new_bool_var('') for l in range(9)] for g in range(9)] for w in T]
    for w in range(8):
        for i in range(9):
            m.add_exactly_one(x[w][i]); m.add_exactly_one(x[w][g][i] for g in range(9))
    for p in range(36):
        for l in range(9):
            v=[x[w][next(g for g in range(9) if p in T[w][g])][l] for w in range(8)]
            if skip and l==add(p%9,a[p//9]): m.add(sum(v)==0)
            else: m.add_at_most_one(v)
    s=cp_model.CpSolver(); s.parameters.num_workers=2; s.parameters.max_time_in_seconds=limit
    r=s.solve(m); print(s.status_name(r),round(s.wall_time,1),s.num_branches,flush=True)
    if r in(2,4): return [[T[w][next(g for g in range(9) if s.value(x[w][g][l]))] for l in range(9)] for w in range(8)]
if __name__=='__main__':
    print('control, no skip rule'); assert solve(None,60,False)
    for r in range(3):
        i,j,k=r,(r+1)%3,(r+2)%3
        if not all(P[i][q][1]==P[j][q][0] and P[j][q][1]==P[k][q][0] and P[k][q][1]==P[i][q][0] for q in range(4)):
            i,j,k=i,k,j
            assert all(P[i][q][1]==P[j][q][0] and P[j][q][1]==P[k][q][0] for q in range(4))
        print('order',i,'T',j,k)
        t=solve([q[0] for q in P[i]])
        if t: json.dump([B[i],t,B[j],B[k]],open('raw36_%d.json'%i,'w'))
