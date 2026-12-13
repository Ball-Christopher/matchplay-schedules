"""Walking is measured along a line of lane pairs.  Run: python3 test_walk.py"""
from model import evaluate, walk


def test_no_wrap():
    # ten pairs of two; bowler 0 goes from pair 1 to pair 10 and back
    a = [[2 * p, 2 * p + 1] for p in range(10)]
    b = [list(g) for g in a]
    b[0][0], b[9][0] = b[9][0], b[0][0]
    w = walk([a, b, a])
    assert w["longest_move"] == 9          # pair 1 to pair 10 is 9 pairs, not 1
    assert w["worst_walk"] == 18
    assert w["total_walk"] == 36           # two bowlers each walk 9 there and 9 back
    assert w["stays"] == 36 and w["quick_returns"] == 20
    assert evaluate([a, b, a])["walk"] == w


if __name__ == "__main__":
    test_no_wrap()
    print("walk test passed")
