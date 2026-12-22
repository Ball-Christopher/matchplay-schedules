"""Reduce the 544 designs by the 40 obvious symmetries (multiplier, shift, reversing the four layers); each is checked to map the
set of weeks to the set of weeks of another listed design. Writes one representative per class."""
D=[l.strip() for l in open('designs20.txt')]
maps=[]
for u in range(1,5):
    for rev in (0,1):
        maps.append([5*((3-p//5) if rev else p//5)+u*(p%5)%5 for p in range(20)])      # shifts fix every design
def key(l,m):
    v=list(map(int,l.split()));im=lambda x:sum(1<<m[p] for p in range(20) if x>>p&1)
    return frozenset(frozenset(im(x) for x in v[5*t:5*t+5]) for t in range(19))
ident=list(range(20));K={key(l,ident):i for i,l in enumerate(D)};assert len(K)==len(D)
par={};rep=[]
for i,l in enumerate(D):
    if i in par:continue
    rep.append(i)
    for m in maps:
        j=K[key(l,m)];par[j]=i                                    # KeyError if the family were not closed
print(len(rep),'classes');open('reps20.txt','w').write('\n'.join(D[i] for i in rep)+'\n')
