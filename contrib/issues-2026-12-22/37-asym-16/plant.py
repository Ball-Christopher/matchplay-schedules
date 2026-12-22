"""Positive control for words.c mode -1: take 3-miss draws (near3.txt), rename weeks and lane pairs in every way
that puts one missed couple on a couple the search starts from, and let the search's own list of starts find it."""
import sys,subprocess,os
from itertools import combinations,permutations
reps=[l.split()[4] for l in open('miss2_log.txt') if l.startswith('missing')]
for d in open("near3.txt").read().strip().split("\n\n"):
    wk=[[list(map(int,g.split())) for g in l.split("|")] for l in d.split("\n")]
    W=["".join(str(next(p for p in range(4) if b in w[p])) for w in wk) for b in range(1,17)]
    mis=[(a,b) for a,b in combinations(range(16),2) if not any(p==q for p,q in zip(W[a],W[b]))]
    print(len(mis),"missing",mis); seen=set(); hit=0; runs=0
    for cp in permutations(range(6)):
        for sp in permutations("0123"):
            X=["".join(sp[int(x[c])] for c in cp) for x in W]
            if not any({X[a],X[b]}=={"001123",r} for a,b in mis for r in reps): continue
            k=frozenset(X)
            if k in seen: continue
            seen.add(k)
            o=subprocess.run(["nice","-n","10","./words","6","4",",".join(["4444"]*6),"3","-1","1"],env=dict(os.environ,WITHIN=",".join(X)),capture_output=True,text=True,timeout=300).stdout
            runs+=1; sol=[l for l in o.split("\n") if l.startswith("SOL")]
            if sol: hit+=1; print("found from start; same draw:",frozenset(sol[0].split()[1:])==k,flush=True); break
        if hit: break
    print("runs",runs,"found",hit,flush=True)
