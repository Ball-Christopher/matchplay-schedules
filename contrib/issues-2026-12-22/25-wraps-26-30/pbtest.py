import itertools,random
from ptwin import pbeq
from pysat.solvers import Solver
for t in range(300):
    n=random.randint(1,7);L=[(i+1,random.randint(1,4)) for i in range(n)];k=random.randint(1,12);c,_=pbeq(L,k,n);s=Solver('cadical195',bootstrap_with=c)
    for v in itertools.product((0,1),repeat=n):
        assert s.solve(assumptions=[(i+1)*(1 if x else -1) for i,x in enumerate(v)])==(sum(x*w for x,(_,w) in zip(v,L))==k)
print('ok')
