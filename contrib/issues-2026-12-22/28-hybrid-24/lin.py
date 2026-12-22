import json,sys
W=json.load(open(sys.argv[1]))['weeks'];print(len(W),sys.argv[2])
for w in W:print(len(w),*[f"{len(g)} {' '.join(map(str,g))}" for g in w])
