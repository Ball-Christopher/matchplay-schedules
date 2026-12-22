#!/bin/zsh
# Reruns every complete search the README relies on, with a limit of 300 s each, and prints the exit code (0 = reached its own end).
# "none" is printed only after the last case. dfs2 = main program; dfs = the older one with a fixed branching order, as a second look.
cd "$(dirname "$0")"
one(){ nice -n 10 ./$@ & p=$!; ( sleep 300; kill $p 2>/dev/null ) & q=$!; wait $p; e=$?; kill $q 2>/dev/null; echo "   $@ | exit $e"; }
echo "controls (must be FOUND)"
one dfs2 4 2 3 2 0 1 0; one dfs2 5 2 4 3 0 1 0; one dfs2 3 3 4 5 0 2 9 2; one dfs2 6 3 3 2 0 1 0; one dfs2 8 2 3 1 0 1 0 1; one dfs2 5 3 4 4 0 1 0; one dfs2 3 3 5 9 0 2 12
one dfs2 6 5 3 3 0 1 0 2 6 6; one dfs2 5 5 3 3 0 2 15 2 7 8; one dfs2 7 4 4 3 0 1 0 2 8 8; one dfs2 7 3 4 3 0 1 0 2 6 6; one dfs2 5 4 4 4 0 1 0; one dfs2 7 5 4 3 0 1 0
echo "questions, whatever the links and takeover gap"
for a in "4 3 3 2 0 1 0" "4 4 3 2 0 2 12" "4 5 3 2 0 2 24" "6 5 3 2 0 1 0" "3 4 4 5 0 2 24" "3 5 4 5 0 3 34" "5 3 4 3 0 1 0" "5 4 4 3 0 1 0" "3 3 5 8 0 2 12" "7 5 4 2 0 1 0"; do one dfs2 ${=a}; one dfs ${=a}; done
echo "questions with the takeover gap (and links) no worse"
for a in "4 2 3 2 0 1 0 1" "5 2 4 3 0 1 0 1" "5 5 3 2 0 2 15 2 7 8" "8 2 3 1 0 1 0 1 1 2" "5 5 4 3 0 2 30 3 15 15" "7 4 4 2 0 1 0 2 8 8" "7 3 4 2 0 1 0 2 6 6"; do one dfs2 ${=a}; one dfs ${=a}; done
one dfs2 6 4 4 3 0 1 0 2 9 10
one dfs2 7 3 5 3 0 1 0 2 10 10
one dfs2 4 3 6 8 0 2 7 2
