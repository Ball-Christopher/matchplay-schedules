"""Hand bound for f>=7: every swapped couple must meet all f fixed bowlers. Adds up, over the n couples,
the fixed bowlers they can meet. Moved week: fixed bowlers sit 0 or 2 in the trio, 0 in the pair, rest in
foursomes; every fixed couple sharing a group costs a different surplus edge (6 in all)."""
import itertools
for f in range(7,25,2):
    n=(25-f)//2
    opt=set()
    for t in(0,2):
        for p in itertools.combinations_with_replacement(range(5),5):
            if sum(p)+t==f:opt.add((sum(i*(4-i)for i in p)+t*(3-t),sum(i*(i-1)//2 for i in p)+(t==2)))
    for F in(1,3,5,7,9):
        O=(9-F)//2;best=None
        for c in itertools.combinations_with_replacement(sorted(opt),O):
            ff=sum(x[1]for x in c)
            if ff<=6:best=max(best or 0,sum(x[0]for x in c)+2*(n+6-ff))
        print(f,F,'needs',f*n,'at most',best,'EXCLUDED'if best is None or best<f*n else'open')
