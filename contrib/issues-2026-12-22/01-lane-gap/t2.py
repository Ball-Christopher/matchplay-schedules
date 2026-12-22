from blocklanes import *
from join36 import *
E=load(['lib.txt']);rng=random.Random(3);c=Counter()
for k in range(12):
    e=rng.choice(E)
    for s in range(9):
        b=realise(e,(CY[0],list(range(9)),0,s));r=lanes(b,[p%9 for p in range(36)],3);c[r[0],r[3]>0]+=1
print('common D over starters x shifts',c)
# which D are possible? relax: only layers in J have the common lane, others free of a prescription
def part(b,J,limit=5):
    return lanes(b,[p%9 if p//9 in J else -1 for p in range(36)],limit)[0]
for J in ((0,),(0,2),(0,1),(0,1,2),(1,3)):
    print(J,Counter(part(realise(rng.choice(E),(CY[0],list(range(9)),0,rng.randrange(9))),J) for _ in range(5)),flush=True)
