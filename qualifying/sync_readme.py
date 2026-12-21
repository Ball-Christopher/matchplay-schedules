"""Copy the tables in results/tables.md into README.md, section by section. Run after build_schemes.py."""
import os
H = os.path.dirname(os.path.abspath(__file__))
T = open(os.path.join(H, "results/tables.md")).read().split("\n")
R = open(os.path.join(H, "README.md")).read().split("\n")

def span(L, h):
    i = L.index(h)
    return i, next((k for k in range(i + 1, len(L)) if L[k].startswith("#")), len(L))

for h in [l for l in T if l.startswith("#")]:
    (a, b), (i, j) = span(T, h), span(R, h)
    new = T[a:b]
    while new and not new[-1]:
        new.pop()
    R[i:j] = new + [""]
open(os.path.join(H, "README.md"), "w").write("\n".join(R))
