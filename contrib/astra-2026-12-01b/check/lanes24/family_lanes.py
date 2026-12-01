import json, sys, lanes as L
for k in (0, 1):
    d = json.load(open(f"class{k}_design.json"))
    L.validate(d)
    print(f"class {k}: CP-SAT >=12", L.cpsat_max(d, at_least=12, time_limit=300), flush=True)
    print(f"class {k}: CP-SAT >=13", L.cpsat_max(d, at_least=13, time_limit=1800), flush=True)
