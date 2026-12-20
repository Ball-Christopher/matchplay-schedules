import json, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../qualifying"))
import model
from connect import connect
S = {s['id']: s for s in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../qualifying/schemes.json")))['schemes']}
def report(name, draw):
    e = model.evaluate(draw)
    print(name)
    print("  ten fields", list(e['score']) if isinstance(e['score'], (list, tuple)) else e['score'])
    print("  connect   ", connect(draw))
    print("  takeovers ", model.succession(draw), " sharing", model.sharing(draw))
    print("  walk      ", model.walk(draw))
if __name__ == "__main__":
    sid, path = sys.argv[1], sys.argv[2:]
    pub = [[[x - 1 for x in pr] for pr in blk] for blk in S[sid]['draw']]
    report(f"published {sid}", pub)
    for p in path: report(p, json.load(open(p)))
