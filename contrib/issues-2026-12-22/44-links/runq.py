"""queue.py WORKERS SCALE ID...: ladder.py over a list of draws, WORKERS at a time."""
import sys
from concurrent.futures import ThreadPoolExecutor
import subprocess,os
H=os.path.dirname(os.path.abspath(__file__))
with ThreadPoolExecutor(int(sys.argv[1])) as e:list(e.map(lambda i:subprocess.run([sys.executable,H+"/ladder.py",sys.argv[2],i]),sys.argv[3:]))
