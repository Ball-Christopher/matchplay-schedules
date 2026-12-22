for s in $(ls seasons | grep ^r | sed 's/.json//'); do for n in 7 8; do python3 lin.py seasons/$s.json $n > in_t$1; echo $s $n $(./lanecover 0 99 1 < in_t$1); done; done
