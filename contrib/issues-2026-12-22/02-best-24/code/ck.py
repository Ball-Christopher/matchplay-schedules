import sys
from itertools import combinations
from collections import Counter
C=Counter()
for f,s in ((sys.argv[1],int(sys.argv[2])),):
    for k,l in enumerate(open(f)):
        r=list(map(int,l.split()))[s:]; c=Counter(); part=all(sum(r[6*w:6*w+6])==2**24-1 for w in range(23)); cl=0
        for b in ((0,6),(6,12),(12,18),(18,23)):
            q=Counter(p for w in range(*b) for m in r[6*w:6*w+6] for p in combinations([x for x in range(24) if m>>x&1],2)); cl+=sum(v>1 for v in q.values()); c.update(q)
        C[part,cl==0,tuple(sorted(Counter(c.values()).items()))]+=1
for a,b in C.most_common(8): print(b,a)
print(len(C))
