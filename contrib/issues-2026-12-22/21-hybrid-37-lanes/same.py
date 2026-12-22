"""usage: same.py hidden.txt found.txt: most groups on which the last found laning agrees with the hidden one, over renamings of lane pairs"""
import sys
from scipy.optimize import linear_sum_assignment
rd=lambda f:[list(map(int,x.split())) for x in [l for l in open(f) if 'SOL' in l][-1].split('|')[1:]]
a,b=rd(sys.argv[1]),rd(sys.argv[2]);n=len(a[0]);C=[[-sum(x[i]==y[j] for x,y in zip(a,b)) for j in range(n)] for i in range(n)]
r=linear_sum_assignment(C);print('agree on',-sum(C[i][j] for i,j in zip(*r)),'of',n*len(a))
