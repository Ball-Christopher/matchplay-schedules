P="uv run -q --with ortools python finish.py"
N="Round 2 is the same round with its bowlers renamed and its lane pairs renamed inside each pattern, so every pattern stays even; its first week was chosen so that positions stay within 1 (contrib/issues-2026-12-22/14-repeated-groups)."
$P 24 tmp/n24_021 tmp/N24_021_3 v24_oil_x2 "$N"; $P 30 tmp/n30_120 tmp/N30_120_1 v30_oil_x2 "$N"; $P 36 tmp/n36_012 tmp/N36_012_2 v36_oil_x2 "$N"; $P 18 tmp/n18_210 tmp/N18_210_1 v18_oil_x2 "$N"
$P 12 tmp/t12_111_120 tmp/o12_111_120 v12_x2 "Round 2 is another round from the complete list of 12-bowler rounds in three patterns (05-pattern-lanes-trios), renamed and laid so that its patterns have 24 visits off, the fewest possible (contrib/issues-2026-12-22/14-repeated-groups)."
