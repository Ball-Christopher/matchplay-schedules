# 26 bowlers in nine weeks (mix 1/0/8): no symmetry at all · 22-23 December 2026

**Result: a draw can't have any symmetry of order two, even one that ignores the weeks.** The [13 December work](../../asymmetric-2026-12-13/README.md#odd-prime-orders-at-26-and-38) had already ruled out every odd prime order, also ignoring weeks. Any symmetry group other than the identity contains one of prime order. So **the only renaming of the bowlers that keeps the foursomes of an exact draw is the identity**.

No draw was found, and the season is still open. The best trial is still 317 of 325 couples. A draw would have to be found without symmetry.

All seven order-two cases left open by [issue 27](../27-mixed-sizes/README.md) are now complete, each by two programs with different methods and authors.

## What a draw looks like

A draw uses only full foursomes and separate doubles matches: 52 foursomes and 13 matches. The foursomes are a set where every couple except the 13 doubles couples meets once (a 4-GDD of type 2^13). Each week has an odd number of matches, so the weeks hold either 5 matches once and 1 eight times, or 3 twice and 1 seven times. Every week fits on seven lane pairs.

## Proof

**Counting.** Take a symmetry of order two that fixes f bowlers and swaps the rest in couples. The foursomes determine the doubles, so the doubles follow. Let q be the number of foursomes made of two swapped couples.

- A foursome with exactly two fixed bowlers also holds a swapped couple. One with a single fixed bowler moves, so these come in pairs. A fixed bowler's doubles partner is fixed.
- [`rules.py`](rules.py) tries every f from 0 to 24 against these rules. It leaves f = 0, 2 and 4, plus two shapes that fall by hand:
  - **f = 6**, with one foursome of four fixed bowlers: those four need doubles partners among the other two fixed bowlers.
  - **f = 8**, with three or four such foursomes. Any two foursomes share at most one bowler, so three of them need at least nine bowlers. With four, every bowler is in two of them, which makes eight shared bowlers, but four foursomes have only six ways to pair up.
- That leaves ten types: f = 0 or 2 with q = 0, 2, 4 or 6, and f = 4 with q = 0 or 2.

**Search.** [`seeds.py`](seeds.py) starts each type and keeps one from each class of equivalent partial sets. [`inv.cpp`](inv.cpp) completes them all as an exact cover on orbits of couples. It ignores the weeks, so each type covers every way of fixing or moving weeks. Every solution is then tested for nine weeks, with no symmetry assumed.

| f | q | Starting cases | Nodes | Solutions | Different sets | Most weeks that fit together | Draws |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 2,099 | 10 million | 81 | 3 | 3 | 0 |
| 0 | 2 | 4,620 | 13 million | 28 | 6 | 3 | 0 |
| 0 | 4 | 61,123 | 1.11 billion | 751 | 87 | 4 | 0 |
| 0 | 6 | 115,947 | 9.17 billion | 2,292 | 156 | 4 | 0 |
| 2 | 0 | 7,716 | 0.97 billion | 5,058 | 25 | 3 | 0 |
| 2 | 2 | 34,649 | 0.14 billion | 516 | 95 | 3 | 0 |
| 2 | 4 | 57,824 | 9.67 billion | 14,754 | 1,154 | 3 | 0 |
| 2 | 6 | 138,215 | 10.63 billion | 9,908 | 591 | 5 | 0 |
| 4 | 0 | 305 | 0.53 billion | 3,572 | 219 | 3 | 0 |
| 4 | 2 | 60,756 | 5.40 billion | 12,777 | 4,159 | 3 | 0 |

That is 37.6 billion nodes, 49,737 solutions and 6,490 different sets (some appear under two types). All 423 runs printed their own COMPLETE line, and each solution file has the number of lines its log gives. With the order-three sets, exactly **9,875 foursome sets have any symmetry**, and none makes a season.

## The seven cases issue 27 left open

"Route nodes" are from the second program, below.

| Fixed bowlers | Fixed weeks | Weeks with extra doubles | Types here | Route jobs | Route nodes | Result |
|---:|---:|---|---|---:|---:|---|
| 0 | 1 | a swapped pair | f 0, q 6 | 1 | 3.6 million | complete, no draw |
| 0 | 3 | fixed | f 0, q 4 | 7 | 12.0 million | complete, no draw |
| 0 | 5 | fixed | f 0, q 2 and 4 | 9 | 11.2 million | complete, no draw |
| 0 | 5 | a swapped pair | f 0, q 2 and 4 | 2 | 1.1 million | complete, no draw |
| 0 | 9 | fixed | f 0, q 0 and 2 | 4 | 6.9 million | complete, no draw |
| 2 | 1 | fixed | f 2, q 4 | 1 | 8.1 million | complete, no draw |
| 2 | 1 | a swapped pair | f 2, q 6 | 1 | 1.3 million | complete, no draw |

The three cases issue 27 had completed (f = 4 with three fixed weeks, and f = 0 with seven, or with one and its extra doubles there) are confirmed by both programs too. The last is the biggest route job, at 87 million nodes. Issue 27's hand counting gives the same ten cases as `rules.py`, and `routes26.py` reaches the same list by a third route.

**Second program.** `routes_copy.cpp` is [issue 32's `routes.cpp`](../32-asym-25/README.md) (another agent's method and code) with wider tables. [`routes26.py`](routes26.py) writes its 32 inputs. It needs minutes where `inv.cpp` needed hours, so **use it first for any other order-two question**. It only covers symmetries that keep the weeks.

**A fault in `routes.cpp`, fixed here.** When no couple is singled out in advance, it picks the scarcest group for the first couple and also sorts identical weeks. Together these can lose cases when that group's week has identical twins. It affected one of the 32 jobs (f = 2, one fixed week, extra doubles in a swapped pair), where 4 of 15 starting routes were kept. After the fix that job searched 1.34 million nodes instead of 0.43 million, still with no draw. Issue 32's own proof isn't affected: all its jobs for (1,1), (3,1) and (3,3) single out a couple, which uses a different path.

## Controls

- **20 bowlers.** `inv.cpp` finds exactly five foursome sets, the known number for type 2^10, all of which have symmetry. That count is from a search summary quoting Kreher, Ling, Rees and Lam (2003); the paper wasn't read. At 14 bowlers it finds one set.
- **f = 0, q = 0.** It finds three sets, the number found on 13 December from the published list of 2,461 designs.
- **Order-three sets.** Of the 3,403 sets from 13 December, 18 also have a symmetry of order two. All 18 are in the lists here, under the right types ([`cross.py`](cross.py)).
- **Sets with several symmetries.** All 6,490 sets turn up under every type their symmetries belong to.
- **Fast against plain code.** `inv.cpp` and the simpler `inv_slow.cpp` gave the same solutions on one slice in 2,000 of two types.
- **Week test.** [`weeks.py`](weeks.py) finds the 13 weeks of the 38-bowler draw from its bare list of groups. A separate program from 13 December (`weeks.cpp`) also finds no draw in all 49,737 solutions.
- **Route program with doubles.** Given 5 to 8 or 10 of the 16 couples of the published 32-bowler draw (1/0/10), it rebuilds complete draws. `lift.py` turned 150 of them back into weeks, and every couple meets once ([`routes_control.py`](routes_control.py)). That draw fixes every week and no bowler.

- **Second reading (23 December, main session).** The counting was derived again separately ([`count2.py`](count2.py)): the same ten types, plus the shapes at f = 6 and 8, which fail for the reasons above. Separate code ([`sets2.cpp`](sets2.cpp)) confirms that all 6,490 sets are valid, and that none has more than four weeks of six foursomes and one match that share nothing; a season needs seven. 31 of the 32 route jobs were run again, including all seven open cases, with the same node counts and no draw. The 87-million-node job wasn't repeated. The 37.6-billion-node search wasn't repeated either.

**Not checked:** The types that can't keep the weeks (f = 2 with q = 0 or 2, and f = 4 with q = 0) have one search program. No control has doubles, fixed bowlers and swapped weeks all together, because no such draw is known.

## What is left

Only draws with no symmetry of any kind. Issue 27's rough estimate expects 0.006 seasons in all, which is weak evidence. No search without symmetry was run here, and no new trial was made. Searches that build in a symmetry can now be dropped for this size.

Published lists: a web search found the count for 2^10 and nothing for 2^13.

## Reproduce

```sh
c++ -O3 -march=native -std=c++17 -o inv inv.cpp
P="uv run -q --with pynauty python"
python3 rules.py
$P seeds.py 26 0 4 15000 > d26_0_4.txt          # bowlers, f, q, starting cases wanted
./inv d26_0_4.txt sol.txt [part parts]          # about 2.5 million nodes a second
$P weeks.py 26 0 9 sol.txt                      # bowlers, f, weeks
c++ -std=c++17 -O3 -march=native routes_copy.cpp -o routes_wide     # -DSLOTS=11 for the 32-bowler control
python3 routes26.py 2 1 > j; G0=1 ./routes_wide -1 < j              # f, fixed weeks; all jobs must say COMPLETE and leaves 0
```

[`results.txt`](results.txt) has the final line of every run. [`sets.txt`](sets.txt) lists the 6,490 sets, one per line: f, q, the size of the symmetry group, then one foursome from each swapped pair, with bowlers as letters (a and b swap, c and d swap, and so on; the last f letters stay).
