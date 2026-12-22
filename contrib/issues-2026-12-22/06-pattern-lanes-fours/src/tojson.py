import sys,json
r=list(map(int,open(sys.argv[1]).read().split())); v,W,nb=r[:3]; B=r[3:3+nb]; d=r[3+nb:]
json.dump(dict(players=v,group=4,rounds=1,**{"lambda":3},weeks=[d[i*v:i*v+v] for i in range(W)],blocks=B),open(sys.argv[2],"w"))
