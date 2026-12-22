"""usage: s2w.py screenfile outprefix N : full schedules (standard block, bowler x misses lane x) for the N best by excess+2V"""
import sys; from season36 import *
R=[l.split() for f in sys.argv[1].split(',') for l in open(f) if len(l.split())>9]; R.sort(key=lambda r:int(r[1])+2*int(r[0]))
w3=mul(3,1)
for k,r in enumerate(R[:int(sys.argv[3])]):
    d=r[3:]; rows=[d[i*36:i*36+36] for i in range(27)]
    for m in range(1,9):
        s=[0,m,mul(3,m),mul(4,m)]; 
        # lane = z + lam(m), bowler (i,z+s_i) offset lam-s_i != 0 distinct: lam = m*t, t not in {0,1,3,4}
        w=[None]*9
        for z in range(9): w[add[z][mul(2,m)]]=[9*i+add[z][s[i]]+1 for i in range(4)]
        rows.append([x for g in w for x in g])
    open(f"{sys.argv[2]}{k}.txt","w").write("36 35 4 9 9 9 8\n"+"\n".join(" ".join(map(str,x)) for x in rows)+"\n"); print(k,r[:3])
