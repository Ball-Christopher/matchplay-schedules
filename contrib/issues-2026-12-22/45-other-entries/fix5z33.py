"""10x5 at 9: Z3xZ3 with five fixed bowlers, one fixed lane pair, nine blocks in one orbit."""
def z(i,d): return ((i//3+d[0])%3)*3+(i%3+d[1])%3
print('case z33:5x1+5x9/1+9/1x9 2')
for d in ((1,0),(0,1)):
    print(*range(5),*[5+9*l+z(i,d) for l in range(5) for i in range(9)]);print(0,*[1+z(i,d) for i in range(9)]);print(*[z(i,d) for i in range(9)])
