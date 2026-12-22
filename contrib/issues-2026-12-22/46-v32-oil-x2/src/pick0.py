"""One run of order.cpp. Returns weeks over spread 2, same-lane moves, consecutive couples, mean walk."""
import subprocess, re
def order(f, o, rs, mv, seed=1):
    t = subprocess.run(["nice", "work/order", f, str(seed), str(rs), str(mv), "2", "1", o], capture_output=True, text=True).stdout
    q = re.search(r"excess (\d+) same lane (\d+) consecutive couples (\d+) mean walk ([\d.]+)", t); return int(q[1]), int(q[2]), int(q[3]), float(q[4])
