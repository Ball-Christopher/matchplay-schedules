# How one 24-bowler draw supports two mixes

Four bowlers on a lane pair give six possible head-to-head comparisons. Choosing which comparisons count lets the four bowlers play different numbers of opponents that night. Each comparison is mutual, and every bowler must score against all 23 others exactly once over the season.

1. **Start with six fours weeks.** The [existing 24-bowler draw](../files/v24_0-1-7.json) supplies six weeks in which everyone plays three new opponents each night. That covers 18 opponents per bowler and leaves five apiece, or 60 missing pairs altogether.

2. **Fit those five opponents into three nights.** For the 2/0/7 mix, each bowler still needs one night with three opponents and two nights with one apiece. A lane can score all six comparisons, have one bowler play the other three, or host two independent matches. The middle option lets one bowler take their three-opponent night while the others take a one-opponent night. An exact-cover search combined these patterns so that all 60 missing pairs scored once and everyone bowled once each week.

3. **Keep the draw and change which encounters count.** Some pairs now share a lane more than once. Choosing which night to score a pair moves one matchup for both bowlers. A second search made those choices across all nine weeks until everyone had one night with one opponent, two with two, and six with three. On week 9, lane pair 5, bowler 21 plays 5, 7 and 14 in both versions. Counting 7 against 14 that night gives those two bowlers a two-opponent night in the 1/2/6 version.

The verifier checks both scoring columns directly from the printed draw, including all 276 pairs, each bowler’s mix, lane visits and bowling positions. [Draw](v24.md) · [Verifier](verify.py)
