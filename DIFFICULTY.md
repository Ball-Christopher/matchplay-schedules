# How hard is each open issue? (15 December 2026)

This ranks every item in [OPEN_ISSUES.md](OPEN_ISSUES.md) by how hard it looks to close, with a verified draw or a proof. It is a judgement call, not a measurement. It differs from [TRACTABILITY.md](TRACTABILITY.md) (Astra, 12 December), which orders work by how promising a first attempt is.

The ranking weighs four things:

- **What closing it needs.** A draw is a witness: one is enough. A proof that none exists usually means an exhaustive search. Where every search so far has failed, a proof is the likely ending.
- **What has already failed.** This covers symmetric searches ruled out, near-misses that need large repairs, and structured families exhausted.
- **Where the literature stands.** Some qualifying cases are open cases in design theory in their own right, with no lanes involved.
- **Size and freedom.** How many bowlers and weeks there are, and how much slack the counting leaves.

Difficulty is not the same as value. Several of the hardest items would change nothing for a bowler. For example, a qualifying draw with "never meet twice" instead of "meet at most twice" changes almost nothing in practice.

## Scale

| Level | Meaning |
|---|---|
| 5 | A recognised open problem in design theory, or as hard as one |
| 4 | Research-hard. Structured searches are exhausted, and the answer is probably a proof that it can't be done, or an unstructured search far bigger than any run so far |
| 3 | A real search with a credible plan. A witness probably exists, or a bound is within reach |
| 2 | Engineering: a known method, not yet run or run only briefly |
| 1 | Routine: build it |

## League: the five hardest

| Rank | Issue | Level | Why it is hard |
|---:|---|:-:|---|
| 1 | **Asymmetric 25 and 26 bowlers in 9 weeks** | 4–5 | The best trials score 294/300 and 317/325. Finishing the 294s means changing at least five physical weeks and eleven full foursomes, and the 317 at least six weeks. At 25 the scored groups must have no symmetry at all, so the usual trick of searching symmetric designs is gone. At 26 the symmetry must have order a power of two, and the odd orders and the partner swap are already ruled out. Closing it probably needs either a lucky unstructured search or a nonexistence enumeration much larger than the 24-bowler paper's. |
| 2 | **Asymmetric 37 and 38 bowlers in 13 weeks** | 4 | There is no 13-week trial yet. 37 has 14 possible scoring patterns. At both sizes, symmetries of prime order 5 or more are ruled out, and removing bowlers from the 40-bowler round fails by at least five intact foursomes. Symmetries of order 2 and 3 are the remaining structured avenues. These are bigger than 25 and 26, but more structure is left to exploit. |
| 3 | **24 bowlers in 9 weeks on 1/2/6 with mixed weeks** | 4 | Undecided. Uniform weeks were settled by exhaustive enumeration, the packing24 paper. Mixed weeks multiply that search space. Symmetries of order 7 and 9, Z3×Z3, and one action each of Z8 and S3 are ruled out; other S3, Z6 and Q8 actions timed out. 2/0/7 with mixed weeks does exist, which keeps hope alive. |
| 4 | **Regular hybrid: 31 in 11 weeks** | 4 | 25 in 10 and 31 in 13 were found on 22 December 2026 with symmetries that also move the weeks. For 31 in 11, every symmetry group of more than three elements is ruled out ([cases](contrib/issues-2026-12-22/23-hybrid-25-31/README.md)), which leaves order two, order three, or none. |
| 5 | **88 in fours, every couple once, exact lanes** | 3–4 | The groups are not the problem: resolvable 4-designs on 88 points exist in many forms. The lanes are. The Z₂₁ × 4 + 4 template found nothing. It is the only open size below 160, so it is isolated rather than part of a hard family. A lane search on a fixed design (SAT or exact cover per design) might well find one. |

Next in line: 33 and 34 bowlers on nine lane pairs in 12 weeks (level 4; every small repair is excluded), and a proof that perfect lane balance within each pattern is impossible for trios at 18–36 or fours at 36 (level 4 as a proof, but improving the counts is only level 3).

## Qualifying: the five hardest

Every one of these is a "never meet twice" target: no repeat couple, which is the social golfer problem with lane balance added. The best known social golfer lengths come from Miller, Valkov and Abel (2025), Tables B4–B5.

| Rank | M×K, blocks | Level | Why it is hard |
|---:|---|:-:|---|
| 1 | **9×5, 11 blocks** (45 bowlers) | 5 | With no repeats, every couple meets exactly once. That is a resolvable 2-(45, 5, 1) design. 45 is the smallest value for which the existence of such a design is still open, and it is a long-standing case in the literature. The lane balance comes on top. The best social golfer solution for 45 in fives has 9 rounds. |
| 2 | **10×5, 12 blocks** (50) | 5 | Each bowler would meet 48 of the other 49, three rounds past the best known social golfer solution (9 rounds, from RITD(10,2;5) + G(1)). |
| 3 | **10×5, 10 and 11 blocks** | 4–5 | One and two rounds past the literature at 50 bowlers. A draw would be a new social golfer record before lanes are even considered. |
| 4 | **9×5, 10 blocks** | 4–5 | One round past the literature: the best known for 45 in fives is 9, from RTD(5,9). |
| 5 | **6×5 at 7, 7×5 at 8, 8×5 at 9** | 4 | Each is one round past the best known social golfer solution (6, 7 and 8 rounds, against upper bounds of 7, 8 and 9). Each would also reach the upper bound, which is the hardest place for these problems. |

Two cases look harder than they used to:

- **10×4, 11 blocks** (40 bowlers) has groups that certainly exist: the resolvable 4-design on 40 points has 13 rounds. But the lanes have already been ruled out on all 176 PG(3,3) designs and the 12-block draw, so it needs a 40-point design that doesn't come from PG(3,3). Level 3–4.
- **9×4, 11 blocks** and **6×4, 7 blocks** also have known groups: RGDD(36,4,3) with 11 rounds, and RGDD(24,4,3) with 7. Their difficulty is all in the lanes. Level 3, and those designs are an untried seed as far as the repository records.

## Every open issue, by level

### League

| Level | Issues |
|:-:|---|
| 4–5 | Asymmetric 25 and 26 in 9 weeks |
| 4 | Asymmetric 37 and 38 in 13 weeks · 24 in 9 weeks on 1/2/6, mixed weeks · regular hybrid 31 in 11 · 33 and 34 on nine lane pairs · a proof that 0 off within patterns is impossible (trios 18–36, fours 36) |
| 3–4 | 88 in fours, exact lanes |
| 3 | Hybrid 38 in 15 or 14 weeks (one orbit short; 14 symmetry orders ruled out) · exact lanes in two- and three-meeting seasons · regular 13 in 19 weeks, three meetings · hybrid 37 with exact lanes in 14 weeks (needs new groups) · lane gap 2 all season at 20 and 36 (at 20, new groups) · a 24 round with 4 patterns, gap 2 and no repeated foursome · two rounds at 4-way 36 (8 against bound 7) · trios oil round 2s with no repeated trio, or a proof · an exact-lane round 2 for `3w36-oil-x2` · better hybrid and asymmetric lanes (36 at 12–14 weeks, 24 at 8, new coverings for 20, 23 and 24) · 16 in 6 weeks on 4 lane pairs · 20 in 8 with no wraps on 7 lane pairs · same-lane-pair bounds once groups are free · better within-pattern counts and the season-lanes trade-off curve · within-round lanes for multi-meeting seasons |
| 2 | Hybrid 26 in 12 weeks (barely searched) · shorter two-meeting seasons (17 in 15, 23 in 17, 26 in 19: not searched) · mixed sizes not yet found · fewer wrapped lanes at 26 and 30 · a same-lane-pair bound with fixed groups (small exhaustive search) · oil patterns and positions in the two-round files · regrouping the files left as they were · joint search of prefix order and lanes |
| 1 | Vacancy and two-round files for 24 · confirming citations in `hybrid/LITERATURE.md` |

### Qualifying

| Level | Issues |
|:-:|---|
| 5 | 9×5 at 11 · 10×5 at 12 |
| 4–5 | 10×5 at 10 and 11 · 9×5 at 10 |
| 4 | 6×5 at 7 · 7×5 at 8 · 8×5 at 9 |
| 3–4 | 10×4 at 11 (40 bowlers, no repeat; not from PG(3,3)) |
| 3 | 10×5 at 9 (the groups exist, from RITD(10,2;5) + G(1); lanes are the question) · 9×4 at 11 · 6×4 at 7 · "meet at most twice" at 4×5 at 9, 5×4 at 12, 6×5 at 11 and 12 · takeover questions at six blocks with four per pair (can four pairs reach 3, six reach 2, eight or ten reach 1) · bounds for sharing a pair above the even share, and the four 4-block cases still at 4 · 12 bowlers at 10 blocks with one ordered follow (small enough for an exhaustive search) |
| 2 | Less walking with takeovers kept, and tighter walking bounds |

A quick check on the "meet at most twice" cases: Delsarte's linear-programming bound for codes doesn't settle any of them. Each bowler's lane pairs form a word, and meeting at most twice means any two words agree in at most two places. The bound allows 28 words where 4×5 at 9 needs 20, 25 where 5×4 at 12 needs 20, and 81 and 72 where 6×5 at 11 and 12 need 30. That stays true even with each lane pair used equally in every block. So those cases need a search or a sharper argument, not this bound.

## OpenAI's arithmetic tensor geometry: could it help?

**Short answer: no, not for these problems.** It is worth knowing about, but it answers a different kind of question.

**What it is.** In two OpenAI manuscripts, "Euclidean geometry in the asymptotic spectrum of tensors" (24 November 2026) and "Arithmetic tensor geometry" (9–11 December 2026, in the [openai/math](https://github.com/openai/math) repository):

- **Placed tensors and prices.** Each index of a tensor is put at a point in space. The tensor then gets a "price" from Strassen's asymptotic spectrum. The price can't go up under local linear maps, adds over tensor products, and behaves well over direct sums.
- **The main theorem.** There is one consistent price under which a shared one-bit index between two points costs their distance. A bit shared among several points costs the mean width of their convex hull, which is half the perimeter for a triangle.
- **What the arithmetic version adds.** It shows the bound survives approximation: a small error, plus an error divisible by a power of two. That lets the authors take field traces in number theory.
- **What it is used for.** The claimed applications are lower bounds on how much "wiring" a network needs to build a tensor. That gives circuit lower bounds, a matrix multiplication exponent for division-free programs, an exponential sunflower bound, and in the December batch the extended Riemann hypothesis, abc, and transcendence results.
- **Status.** All of this is unreviewed model output. The repository describes itself as raw research output, about 42% of top-line results are Lean-checked, and some earlier results were withdrawn. The commentaries I found are themselves AI-written preprints.

**Why it doesn't fit our problems:**

1. **It is asymptotic.** Every bound is about large tensor powers, with o(n) slack. Our questions are single finite instances: one 45-point design, one 9-week season for 25 bowlers. An asymptotic price can't tell whether such an instance exists, any more than Keevash's or Wilson's existence theorems settle 45 in fives.
2. **It bounds resources, not existence.** It says how much wiring any network needs to produce a tensor. Our hard questions are whether a combinatorial object exists at all. They can be written as tensor problems (a schedule is a 0/1 tensor over bowlers, weeks and lane pairs), but the price of that tensor doesn't separate "exists" from "doesn't exist".
3. **The only combinatorial result is the sunflower bound.** That is an extremal bound for large families, the same family of ideas as cap-set and slice-rank bounds. For pair-packing questions like ours, plain counting already gives the sharp upper bound (for example at most 11 rounds for 45 in fives). The difficulty is entirely in whether that bound can be reached, which these methods don't address.

**What does help with these questions:**

- Exhaustive search with symmetry reduction, and SAT or exact cover on lanes once the groups are fixed. This is what settled the 24-bowler paper and the PG(3,3) case.
- Known design constructions as seeds: RGDD(36,4,3), RGDD(24,4,3), and RITD(10,2;5) + G(1).
- Code bounds where a case reduces to words, as with the ternary code that settled 15 bowlers on three pairs. Delsarte's bound is too weak for the open cases above, as the check shows.

One indirect idea is worth keeping: OpenAI's pipeline Lean-checks its proofs. Our nonexistence results rest on computer searches checked by a second, separately written program. That is the standard for this kind of result, and formalising it wouldn't add much for the effort.

Sources: [openai/math](https://github.com/openai/math) ([history](https://github.com/openai/math/blob/main/history.md)) · Eto, [Reading OpenAI's proof of the extended Riemann hypothesis](https://hexagonmath.org/2612.01637v1) and [abc commentary](https://hexagonmath.org/2612.01760v1) · Zhou, [Asymptotic spectral geometry and the complexity of tensors](https://arxiv.org/abs/2611.38525) · Miller, Valkov and Abel, [Combinatorial solutions to the Social Golfer Problem](https://arxiv.org/abs/2507.23376) · the open (45, 5, 1) case: [Abel and Greig](https://ajc.maths.uq.edu.au/pdf/15/ocr-ajc-v15-p177.pdf) and [Table 3 here](https://arxiv.org/pdf/1306.4664).
