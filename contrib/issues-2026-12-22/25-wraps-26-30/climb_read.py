def read(fn):
    """problems in lanefast's input format -> [(weeks, (v, R, n))]"""
    t = list(map(int, open(fn).read().split())); i = 0; P = []
    while i < len(t):
        v, R, n = t[i:i+3]; i += 3; W = []
        for _ in range(R):
            k = t[i]; i += 1; w = []
            for _ in range(k): s = t[i]; w.append(tuple(t[i+1:i+1+s])); i += 1 + s
            W.append(w)
        P.append((W, (v, R, n)))
    return P
