# own derivation: f fixed bowlers; Q foursomes all fixed; T with two fixed + a swapped couple; O with one fixed; R with none (q of them two swapped couples)
D={4:1,6:1,8:2,10:5,12:9,14:14,16:20,18:25,20:30,22:37,24:42}  # most foursomes on f points, any two sharing at most one
for f in range(0,26,2):
    N=(26-f)//2
    for Q in range(0,60):
        T=f*(f-2)//2-6*Q
        if T<0: break
        O=8*f-4*Q-2*T; R=52-Q-T-O
        if O<0 or R<0 or O%2: continue
        for q in range(0,R+1):
            d=N-T-2*q
            if d<0: break
            if (R-q)%2 or (N-d)%2: continue
            print('f',f,'Q',Q,'T',T,'O',O,'R',R,'q',q,'d',d,'' if Q<=D.get(f,0) else '<- too many all-fixed foursomes for f points')
