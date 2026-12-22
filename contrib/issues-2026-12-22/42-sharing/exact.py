"""Is there any draw with worst sharing one lower and the meeting fields no worse?  exact.py SECONDS [+k] ids   (CP-SAT, 1 worker)
Only balanced visits, most meetings, repeats and fewest meetings are asked for (no links, takeover gap or bowling order), so
INFEASIBLE rules out every draw. With "three" also the follows (three to a pair) and the limits on
stays and quick returns. With "gap" the worst takeover gap and the links may not get worse either. +0 asks for the present value: the control, which must be solvable. Results: logs/exact.jsonl"""
from run import *
from ortools.sat.python import cp_model
import itertools as I
def solve(i,t,secs,full=False,three=False):
    s=SCH[i];M,K,B=s["M"],s["K"],s["B"];n=M*K;q,r=divmod(B,M);c=q*q*M+2*q*r;sc=dict(zip(s["score"],key(current(i))[0][0]));m=cp_model.CpModel()
    x=[[[m.NewBoolVar("") for b in range(B)] for p in range(M)] for a in range(n)];e=[[m.NewBoolVar("") for p in range(M)] for a in range(n)]
    for a in range(n):
        for b in range(B):m.AddExactlyOne(x[a][p][b] for p in range(M))
        for p in range(M):m.Add(sum(x[a][p])==q+e[a][p]) if r else m.Add(sum(x[a][p])==q)
        m.Add(x[a][a//K][0]==1)                              # bowlers numbered by their first pair
    for p in range(M):
        for b in range(B):m.Add(sum(x[a][p][b] for a in range(n))==K)
    # pairs are numbered by block 1; within a pair, order the bowlers by block 2; bowler 0 goes to pair 2 if anyone leaves pair 1
    for a in range(n-1):
        if a//K==(a+1)//K:m.Add(sum(p*x[a][p][1] for p in range(M))<=sum(p*x[a+1][p][1] for p in range(M)))
    R=[];fo={};FR=[]
    for a,b in I.combinations(range(n),2):
        y=[]
        for t_ in range(B):
            z=m.NewBoolVar("");y.append(z)
            for p in range(M):m.AddBoolOr([x[a][p][t_].Not(),x[b][p][t_].Not(),z]);m.AddBoolOr([z.Not(),x[a][p][t_].Not(),x[b][p][t_]])
        mt=sum(y)
        if three:                                            # three to a pair: everyone follows one of the other two, round the ring
            u=[m.NewBoolVar("") for _ in y];v=[m.NewBoolVar("") for _ in y];fo[a,b],fo[b,a]=u,v
            for t_ in range(B):m.Add(u[t_]+v[t_]==y[t_])
            for w in(u,v):
                m.Add(sum(w)<=sc["max_follow"])
                if sc["max_follow"]>1:g=m.NewIntVar(0,B,"");m.Add(g>=sum(w)-1);FR.append(g)
        if sc["max_meet"]==1:m.AddAtMostOne(y)
        else:
            m.Add(mt<=sc["max_meet"]);ex=m.NewIntVar(0,sc["max_meet"]-1,"");m.Add(ex>=mt-1);R.append(ex)
        if sc["neg_min_meet"]:m.Add(mt>=-sc["neg_min_meet"])
        if not r:m.Add(c-mt<=t)
        if r:
            j=[]
            for p in range(M):w=m.NewBoolVar("");m.AddBoolOr([e[a][p].Not(),e[b][p].Not(),w]);j.append(w)
            m.Add(c+sum(j)-mt<=t)
        if full:                                             # takeover gap no worse
            g=[]
            for p in range(M):
                for u in range(B):
                    for v in range(B):
                        if u!=v:
                            w=m.NewBoolVar("");f=x[a][p][u];h=x[b][p][v];m.AddBoolOr([f.Not(),h.Not(),w]);m.AddImplication(w,f);m.AddImplication(w,h);g.append(w if u>v else -w)
            G=key(current(i))[1]["succession"]["succ_max"];m.Add(sum(g)<=G);m.Add(sum(g)>=-G)
    if three:
        assert K==3
        for a in range(n):
            for t_ in range(B):m.AddExactlyOne(fo[a,b][t_] for b in range(n) if b!=a);m.AddExactlyOne(fo[b,a][t_] for b in range(n) if b!=a)
        if FR:m.Add(sum(FR)<=sc["follow_repeats"])
        for k,g in((1,GATE[i][0]),(2,GATE[i][1])):           # stays and quick returns inside the library's limits
            w=[]
            for a in range(n):
                for p in range(M):
                    for t_ in range(k,B):z=m.NewBoolVar("");m.AddBoolOr([x[a][p][t_].Not(),x[a][p][t_-k].Not(),z]);w.append(z)
            m.Add(sum(w)<=g)
    if R:m.Add(sum(R)<=sc["repeats"])
    if full and q==0:                                        # links no worse
        l=model.links(current(i))
        for p in range(M):
            for p2 in range(p):
                w=[]
                for a in range(n):z=m.NewBoolVar("");m.AddBoolOr([e[a][p].Not(),e[a][p2].Not(),z]);m.AddImplication(z,e[a][p]);m.AddImplication(z,e[a][p2]);w.append(z)
                m.Add(sum(w)>=l["min_link"]);m.Add(sum(w)<=l["max_link"])
    z=cp_model.CpSolver();z.parameters.num_workers=1;z.parameters.max_time_in_seconds=secs;st=z.StatusName(z.Solve(m))
    d=None
    if st in("OPTIMAL","FEASIBLE"):d=[[[a for a in range(n) if z.Value(x[a][p][b])] for p in range(M)] for b in range(B)]
    return st,round(z.UserTime(),1),z.NumBranches(),d
if __name__=="__main__":
    secs=float(sys.argv[1]);A=sys.argv[2:];k=1;full="gap" in A or "three" in A;three="three" in A;A=[a for a in A if a!="three"];A=[a for a in A if a!="gap"]
    if A[0]=="+0":k=0;A=A[1:]
    for i in A:
        t=model.sharing(current(i))["share_max"]-k;st,u,br,d=solve(i,t,secs,full,three)
        if d and full:
            o=key(d)
            if o[1]["score"][:2]:print("   found: gap",o[1]["succession"]["succ_max"],"ten",o[0][0],"stays",o[1]["walk"]["stays"],o[1]["walk"]["quick_returns"],"gate",GATE[i])
        if d:assert model.sharing(d)["share_max"]<=t
        L=dict(id=i,t=t,gap_and_links=full,follows_and_moves=three,status=st,seconds=u,branches=br,draw=d);open(H+"/logs/exact.jsonl","a").write(json.dumps(L)+"\n");print(i,"even",SCH[i]["sharing"]["share_target"],"sharing <=",t,"with gap, links" if full else "",st,u,"s",br,flush=True)
