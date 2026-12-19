# Check of this folder (Claude, 20 December 2026)

- `room_285.json`: `check_season.py --partial` gives 285 of 300. Every week is five foursomes, a trio and a pair.
- **Clean players (README):** correct. In an exact draw the only unscored meetings are the star's three (or the paw's two), the diamond's one and one per path trio, six in all. They touch at most 9 players (star) or 11 (paw). Everyone else never shares a group twice and scores every meeting.
- **Low-night pattern, "20 lines and 5 stubs":** this assumes the five low nights spent in partial foursomes belong to five different players. A star leaf (or the paw's pendant bowler, or one of its two-opponent bowlers) could also be one of the diamond's two-opponent bowlers. That bowler would then have no seat in a pair or trio. The pattern needs that case added, or a proof that it can't happen.
- **"At least five weeks have five full foursomes and a triangle":** true in the star case (two path weeks and at most two partial-foursome weeks). In the paw case it is only at least four, when the three path trios and the two partial foursomes are all in different weeks.
- Not checked: the order-7 exclusion (done by hand), the route counts (325 and 189), the slope-week infeasibility and the undecided CP-SAT runs.
