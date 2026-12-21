"""Run the library's verify.py on every draw, in a temporary copy."""
import json, os, shutil, subprocess, sys, tempfile
H = os.path.dirname(os.path.abspath(__file__))
with tempfile.TemporaryDirectory() as t:
    shutil.copy(f"{H}/../../../verify.py", t); [os.makedirs(f"{t}/{x}") for x in ("3way", "4way")]
    for sub in ("draws", "other"):
        for f in sorted(os.listdir(f"{H}/{sub}")):
            d = json.load(open(f"{H}/{sub}/{f}")); q = f"{t}/{f[:4]}/{f[5:-5]}"; shutil.copy(f"{H}/{sub}/{f}", q+".json")
            open(q+".toml", "w").write("weeks = [\n"+"".join(f"  {json.dumps(w)},\n" for w in d["weeks"])+"]\n")
    print(subprocess.run([sys.executable, "verify.py"], cwd=t, capture_output=True, text=True).stdout)
