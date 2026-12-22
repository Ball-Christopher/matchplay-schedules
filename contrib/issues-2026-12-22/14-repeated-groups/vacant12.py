"""12 with one slot empty: every choice of the empty bowler in the new v12, on every measure, beside the current v12_vacant.  Writes the chosen one."""
import json,sys
from itertools import combinations
from collections import Counter
sys.path.insert(0,'../../../tools/polish'); from metrics import metrics
R='../../../3way/'
def m(W,vac,B):
    P=[p for p in range(1,13) if p!=vac];T=len(W);r={}
    at=[{p:i//3 for i,p in enumerate(w)} for w in W];ps=[{p:i%3 for i,p in enumerate(w)} for w in W];G=[[frozenset(w[i:i+3])-{vac} for i in range(0,12,3)] for w in W]
    met=Counter();sp=[];E=[]
    for w in G:
        e={frozenset(c) for g in w for c in combinations(g,2)};E.append(e);met.update(e);x=[met[frozenset(c)] for c in combinations(P,2)];sp.append(max(x)-min(x))
    r['couples meet']=sorted(set(x)); f=lambda a,b,ts,N:sum(max(0,q-(-(-len(ts)//N)))+max(0,len(ts)//N-q) for p in P for q in [Counter(a[t][p] for t in ts)[i] for i in range(N)])
    r['season lane visits off']=f(at,0,range(T),4); r['season positions off']=f(ps,0,range(T),3)
    a=0;ex=0;cl=0
    for b in B: ex+=f(at,0,range(a,a+b),4); c=Counter(e for t in range(a,a+b) for e in E[t]); cl+=sum(x-1 for x in c.values()); a+=b
    r['patterns']='+'.join(map(str,B)); r['repeat meetings on a pattern']=cl; r['lane visits off within patterns']=ex
    r['same lane pair next week']=sum(at[t][p]==at[t-1][p] for t in range(1,T) for p in P); r['couples in consecutive weeks']=sum(len(E[t]&E[t-1]) for t in range(1,T))
    r['trios repeated']=sum(c-1 for g,c in Counter(g for w in G for g in w if len(g)==3).items()); r['couples left as a pair twice']=sum(c-1 for g,c in Counter(g for w in G for g in w if len(g)==2).items())
    r['worst prefix spread']=max(sp[:-1]); r['sum of prefix spreads']=sum(sp); r['weeks at spread 2']=sp.count(2)
    gl=gp=0
    for p in P:
        l=[0]*4;q=[0]*3
        for t in range(T): l[at[t][p]]+=1;q[ps[t][p]]+=1;gl=max(gl,max(l)-min(l));gp=max(gp,max(q)-min(q))
    r['worst running lane gap']=gl;r['worst running position gap']=gp;r['mean lane change']=round(sum(abs(at[t][p]-at[t-1][p]) for t in range(1,T) for p in P)/(11*(T-1)),2)
    r['weeks the empty slot is on each lane pair']=[sum(at[t][vac]==l for t in range(T)) for l in range(4)]; r['empty slot, same lane pair next week']=sum(at[t][vac]==at[t-1][vac] for t in range(1,T))
    M=metrics(dict(weeks=W,k=3,vacant=vac,blocks=B)); assert M['patt_exc']==ex and M['stay']==r['same lane pair next week'] and M['rep3']==r['trios repeated']
    r['_ps']=sp; return r
old=json.load(open(R+'v12_vacant.json'));new=json.load(open('../05-pattern-lanes-trios/v12.json'));W=new['weeks'];B=new['blocks']
o=m(old['weeks'],12,[4,4,3]); C={p:m(W,p,B) for p in range(1,13)}
for p in C: print(p,{k:C[p][k] for k in ('lane visits off within patterns','same lane pair next week','couples in consecutive weeks','trios repeated','sum of prefix spreads','mean lane change','couples left as a pair twice','weeks the empty slot is on each lane pair','empty slot, same lane pair next week')})
p=min(C,key=lambda p:(C[p]['worst prefix spread'],C[p]['lane visits off within patterns'],C[p]['same lane pair next week'],C[p]['trios repeated'],C[p]['couples left as a pair twice'],C[p]['sum of prefix spreads'],p))
sw=lambda x:12 if x==p else p if x==12 else x; V=[[sw(x) for x in w] for w in W]; n=m(V,12,B); print('empty slot: bowler',p)
for k in o: print(f'  {k:42}{o[k]!s:>22}{n[k]!s:>22}') if k!='_ps' else None
note=f"v12 of 22 December 2026 (contrib/issues-2026-12-22/05-pattern-lanes-trios) with bowler {p} made the empty slot, renumbered to 12."
d={'players':12,'group':3,'rounds':1,'lambda':2,'weeks':V,'blocks':B,'lane_balance_exact':True,'lane_off_bowlers':0,'lane_counts':{str(q):[sum(w.index(q)//3==l for w in V) for l in range(4)] for q in range(1,13)},'position_counts':{str(q):[sum(w.index(q)%3==l for w in V) for l in range(3)] for q in range(1,13)},'prefix_spread':n['_ps'],'method':note,'vacant':12}
json.dump(d,open('draws/v12_vacant.json','w'),indent=1)
open('draws/v12_vacant.toml','w').write("# 11 players, 3 per lane pair (one slot empty each week: player 12), every couple meets 2 time(s);\n# lane pairs exact; empty slot rotates over the lane pairs; positions balanced.\n# Oil-pattern blocks (consecutive weeks): 3 + 4 + 4 = 11 weeks; no couple meets twice on one pattern.\n# "+note+"\n# Groups of 3 in lane-pair order from first_lane up; within a group: left lane 1st, right lane 1st, left lane 2nd.\n[schedule]\nweeks = [\n"+''.join('  '+json.dumps(w)+',\n' for w in V)+']\n')
