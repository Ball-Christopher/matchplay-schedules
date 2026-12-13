#!/bin/zsh
# 24 bowlers: for each way of sharing the 7 invariant weeks between the patterns, make a few
# gen_rot designs and test each pattern for zero-excess lanes (hunt.py).
cd "$(dirname "$0")"
for d in "0 4 3" "1 3 3" "2 3 2" "3 3 1" "3 4 0" "1 4 2" "2 4 1" "2 2 3" "0 5 2" "1 5 1" "3 2 2"; do
  echo "split $d"; uv run --with ortools==9.15.6755 python hunt.py 8 ${=d} 1 4 15 hs24_${d// /}
done
