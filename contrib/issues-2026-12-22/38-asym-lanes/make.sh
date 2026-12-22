#!/bin/bash
# writes the three draws from the layout lines in layouts/
M="(Claude, 22 December 2026)"
python3 finish.py layouts/20.txt v20_7w_0-2-5.json "New foursomes with a symmetry of order two that swaps ten pairs of bowlers, found by annealing; lanes picked from every layout with 3 bowlers off $M"
python3 finish.py layouts/24.txt v24_8w_0-1-7.json "The published foursomes, new lanes picked from every layout with 3 bowlers off over every way into weeks $M"
python3 finish.py layouts/23.txt v23_8w_0-2-6.json "A new 24-bowler covering (symmetry of order three) minus one bowler, lanes picked from every layout with 2 bowlers off $M"
