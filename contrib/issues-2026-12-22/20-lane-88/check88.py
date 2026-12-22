"""Check from the weeks alone; shares no code with the search. usage: python3 check88.py index1_88.json"""
import json,sys
d=json.load(open(sys.argv[1]));W=d['weeks'];N=88
assert len(W)==29 and all(sorted(w)==list(range(1,N+1)) for w in W),'weeks'
M=[[0]*(N+1) for _ in range(N+1)];L=[[0]*22 for _ in range(N+1)];P=[[0]*4 for _ in range(N+1)];pre=0
for t,w in enumerate(W,1):
    for i,x in enumerate(w):
        L[x][i//4]+=1;P[x][i%4]+=1
        for y in w[i//4*4:i//4*4+4]:
            if y!=x:M[x][y]+=1
    pre=max(pre,max(max(P[x])-min(P[x]) for x in range(1,N+1)))
assert all(M[x][y]==(x!=y) for x in range(1,N+1) for y in range(1,N+1)),'meetings'
assert all(sorted(L[x])==[1]*15+[2]*7 for x in range(1,N+1)),'lanes'
assert all(sorted(P[x])==[7,7,7,8] for x in range(1,N+1)),'positions'
print('OK: 3828 couples once each; every bowler 15 lane pairs once and 7 twice; positions 7-8; worst position spread after any week',pre)
