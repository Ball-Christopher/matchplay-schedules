# Literature scan: asymmetric 25 in nine weeks

19 December 2026. A web search for the problem in [OPEN_ISSUES](../../OPEN_ISSUES.md) (25 bowlers, nine weeks, each week five foursomes, a trio and a pair, every couple scored exactly once, every bowler on 1/1/7), and for close variants. It builds on [hybrid/LITERATURE.md](../../hybrid/LITERATURE.md) and the [24-bowler scan](../packing24-literature-2026-12-13/REPORT.md), which are not repeated here.

How each source was seen: **[read]** relevant part of the full text read; **[abstract]**; **[snippet]** search-engine text only.

## The problem in design-theory terms

Decompose the edges of K₂₅ into nine spanning subgraphs F₁…F₉, where in each Fᵢ every vertex has degree 1, 2 or 3 and the components can be packed into groups of sizes 4,4,4,4,4,3,2 (two components may share a group, for example two separate matches on one lane pair). Each vertex has degree 1 in one factor, 2 in one and 3 in seven. Equivalently it is a resolvable covering of pairs by groups of sizes {2,3,4}, together with a choice of one scored occurrence for each pair, under a degree condition.

## Verdict

**Nothing found on this problem or on any variant with partly scored groups.** No paper was found where only some pairs inside a block count, or where each point must have the same degree profile across classes. Confidence about 85%. The asymmetric relaxation seems to be new.

## Nearest work, and why it does not settle the question

| Area | What is known | Why it does not apply |
|---|---|---|
| Uniformly resolvable designs, block sizes {2,3}, {2,4}, {3,4} (Rees 1987; Dinitz–Ling–Danziger 2009; Schuster 2013; Wei–Ge 2017) | Existence spectra, already in hybrid/LITERATURE.md | Every pair in a block counts, and each class has one block size. Not possible at 25 in nine weeks |
| Class-uniformly resolvable designs (Lamken–Rees–Vanstone 1991; Danziger–Stevens, EJC 11 (2004) R23 [read]) | Same block-size mix in every class; necessary conditions and extremal bounds | Bounds are derived for **two** block sizes only. Our weeks use three, and all pairs in a block count. Nothing on 25 |
| CURDs with one large block and the rest pairs (Cordova, Diesl, Roth, Trenk, arXiv:2606.27519, June 2026 [abstract]) | Necessary conditions; constructions for 26 and 82 points | Block profile m¹2ⁿ, not 4⁵3¹2¹; whole blocks count |
| Resolvable coverings by quadruples (Lamken–Mills–Rees 1998; related "maximal resolvable packings and minimal resolvable coverings" [snippet]) | RC(v,4) for v ≡ 0 mod 4 except 12 and a few large cases | Needs v ≡ 0 mod 4. The library already uses these for 24 and 36. Nothing for v ≡ 1 mod 4 with smaller blocks allowed |
| Uniformly resolvable decompositions into small graphs: paths P₂/P₃/P₄ (Lo Faro–Milici–Tripodi, arXiv:1406.4279), C₄ and K₁,₃ (Gionfriddo–Küçükçifçi–Milici–Yazıcı, arXiv:1506.06618), 3-stars and triangles (Küçükçifçi–Milici–Tuza), resolvable K₄−e designs (Ge, Ling, Colbourn and others, via Gionfriddo–Lo Faro arXiv:1503.00446) [abstract] | Spectra where each class is a factor of one graph type | Closest in spirit: factors made of small subgraphs, not whole blocks. But each class uses a single graph, the degree profile is not controlled, and no group-packing condition |
| Steiner system S(2,4,25) (18 designs; Kramer–Magliveras–Mathon 1989, Spence 1996) | Not resolvable (needs v ≡ 4 mod 12) | Our draws use 43 full foursomes, not 50 blocks. Not a route to an exact draw by itself |
| Social golfer problem and incomplete round robins (e.g. greedy SGP/Oberwolfach, arXiv:2007.10704; Wessel–Spieksma arXiv:2607.17901) | "At most once" heuristics and fairness of incomplete formats | Not exact coverage. No partial scoring inside a group |

## What this means

- The 294 lower bound and the exclusions in [asymmetric-2026-12-15](../asymmetric-2026-12-15/README.md) appear to be new. A write-up would have no direct precedent to compare against. Cite the URD, CURD and resolvable-covering work above as the closest context.
- The nearest established framework is "resolvable decompositions of K_v into small graphs". A paper could present the problem as a mixed-graph, degree-balanced version of it.
- Not checked: the Handbook of Combinatorial Designs chapters on resolvable coverings and Howell designs, MathSciNet (no access), and any non-English sources.

## Addendum, 20 December: another model's answer

Chris passed on another model's answer to the self-contained problem statement. What it adds:

- **Its "Theorem 1" is already known.** Every week is five foursomes, a trio and a pair. There are 43 full foursomes and a diamond, with a paw (6 K3 + 3 P3 trios) or a star (7 K3 + 2 P3). This is in [asymmetric-2026-12-13](../asymmetric-2026-12-13/README.md#scoring-patterns-at-25-and-37) (`profiles.py`). Its counting is correct and a little shorter (n₁ + n₂ summed over pieces is 50).
- **Its side note on deleting three bowlers from the 28-bowler round** (39 full foursomes, 19 bowlers on 0/3/6) is consistent with the existing deletion bounds and adds nothing.
- **Its "Theorem 2", new here: the 43 full foursomes cannot all be blocks of an S(2,4,25).** The written proof has a gap. It assumes every triangle of the leftover edges, and every scored piece, lies inside one of the seven leftover blocks. In a linear space a triangle can use three different blocks, and a piece can cross from one block to another at a shared point. The statement is true all the same. [`steiner_subset.py`](steiner_subset.py) enumerates the seven ways the seven leftover blocks can overlap. For each it asks CP-SAT whether their 42 edges split into 9 pairs, the trios, a diamond and a paw or star, with every bowler's night counts. Weeks are ignored. All 14 cases are infeasible. With the trio counts released, the minimum number of path trios is 5 in every case that is feasible at all, against at most 3 allowed. A one-block control and a two-block control are feasible, as expected.
- Its CP-SAT script was not included in what was passed on. It was described as never run.

Consequence: a solution can't be built by choosing 43 blocks of one of the 18 Steiner systems S(2,4,25) and rescoring the rest. Partial embeddings (fewer of the 43 being Steiner blocks) are untested.

Run: `uv run --with ortools python steiner_subset.py`

## Addendum, 20 December: a third model's answer

Nothing new. Its weekly identity (u = 2·#one-opponent + #two-opponent is odd, at least 7, and sums to 75) is a restatement of the known profile count. Its 12 season profiles are the known forced structure (43 full foursomes, a diamond, a star or paw, 6–7 triangles) split by week. Its "equivalent formulation" has two errors:

- It calls the target "SQS(25) minus 7 blocks". An SQS is a Steiner quadruple system, a different object, and none exists on 25 points. Read as S(2,4,25), the reduction is false: the 43 foursomes cannot all be Steiner blocks (previous addendum).
- It requires eight weeks of five full foursomes and one of three, with leave degrees 6,6,6,3,…. That assumes the diamond and the star or paw share a week, and that the three high bowlers are distinct. All eight known 294 draws put them in different weeks: in [the star draw](../asymmetric-2026-12-15/294.md), the star is in week 4 and the diamond in week 8.

## Addendum, 20 December: the first model's follow-up

- It concedes the gap in its Steiner proof and gives a repaired case analysis. That agrees with `steiner_subset.py` but adds nothing to it.
- **Correction, accepted:** at least 16 clean bowlers holds only in the star case. With a paw, the six unscored meetings touch up to 11 bowlers, so only 14 are guaranteed.
- **New and correct:** the bowlers touched by the unscored meetings can only coincide across a one-opponent role and a two-opponent role. Every clean bowler takes their one-opponent night in a pair group. So with a star and no coincidences, the 16 clean bowlers fill 16 of the 18 pair seats, and the diamond's two low corners fill the other two. (Its "7, 8 or 9 pairs inside the clean set" should be 7 or 8 in that case.)
- **Error:** it says the affine-plane construction reaches 298. That figure is a ceiling (at most 298), not a draw.
- A testable template: the last week scores all six unscored couples at once (four foursomes on the clean set, the diamond's corners as the pair, the star leaves as the trio, the four path ends as a foursome). Not tried.

## Addendum, 20 December: a fourth answer

Nothing new. It re-derives the known inventory (five foursomes, a trio and a pair every week; 43 full foursomes, a diamond, and a paw with 3 path trios or a star with 2), with a clean degree-count proof. Two consequences are correct but routine:
- at least 4 weeks (paw) or 5 (star) are "full" weeks of 34 scored couples, so week 1 can be fixed as a full week when breaking symmetry;
- the total number of one-opponent seats in foursomes is odd.

Its list of weekly scored-couple totals has a slip. When the diamond is in a full-trio week and the paw or star is in a path week, the totals are {34⁵, 33³, 31} (paw) and {34⁶, 33², 30} (star), not {34⁵, 33², 32²} and {34⁶, 33, 32, 31}.

## Addendum, 20 December: the first model, third reply (truncated)

The parts checked are correct, and the framing is useful. Let R be the 42 couples scored outside the 43 full foursomes. Every piece (pair, trio, diamond, star or paw) lies inside one connected component of R. Counting each bowler's one-opponent and two-opponent incidences inside a component gives two linear equations per component.
- A normal 4-bowler component is a K₄ and uses one path trio. A normal 6-bowler component is the triangular prism, not K₃,₃.
- So the star case has at most two K₄ components and the paw case at most three.
- The "K₄-merge" inequality is valid: within any set A, the pairs of A sharing a full foursome over the weeks number at most the couples of A outside R.

Not checked: its proof that a 7-bowler component holding both the diamond and the star is impossible, its component-count limits, and the unique paw layout (7, 6, 4, 4, 4). This points to a proof route alongside Fable's: list the possible leave graphs R (42 edges, degrees 3²²6³ or 3²³6¹9¹) up to isomorphism, then test the 43-foursome packing for each with the K₄-merge inequalities.

**Size of the leftover-graph route (estimate, 20 December).** A leftover graph R with its pieces amounts to matching each bowler's one-opponent role with a two-opponent role, plus choosing the three high roles. Dividing by the symmetries of the unlabelled pieces gives roughly 3 × 10⁹ structures in the star case and 7 × 10¹⁰ in the paw case, before any week assignment. That's an order-of-magnitude count, not an exact isomorphism count. Each would then need its own 43-foursome packing test, which is the hard part of the whole problem. Not tractable as a direct enumeration. The weekly version (a 9 × 9 count of how many bowlers have their one-opponent night in week s and their two-opponent night in week t) is far smaller, but each pattern still needs a hard packing test: [Fable's grid pattern](../fable-asym25-2026-12-19/README.md#5-the-grid-with-everything-else-free) was undecided after 15 minutes.

## Addendum, 20 December: the first model's status summary

Mostly a correct summary of what is here, with the corrections applied. New claims, none independently checked yet:
- At most 41 of the 43 full foursomes can be blocks of one S(2,4,25) (42 ruled out). This was by case analysis and CP-SAT, with a positive control.
- Component-size profiles of the leftover graph: 46 (star) and 77 (paw). A 7-bowler component holding both the diamond and the star is ruled out by the K₄-merge inequality.
- Its simulated annealing reached only 278, and failed to pack 43 edge-disjoint foursomes into nine weeks even with everything else ignored. Note that all eight known 294 draws reuse two couples between full foursomes, so no edge-disjoint packing of the 43 is known at all. `../k4-packing-2026-12-20/pack43.py` tests that subproblem directly.

## Addendum, 20 December: Steiner-system packings (first model)

Its exhaustive results inside the F₂₅ Steiner system, and its second Z₇-invariant Steiner system, are consistent with what is here. For 300 they add nothing new, because 43 Steiner blocks are already ruled out. Not independently checked. Its explicit type II packing was checked ([../k4-packing-2026-12-20](../k4-packing-2026-12-20/README.md)). The three strengthened packing targets (types I, IIa, IIb) with no Steiner assumption were each run for 15 minutes with CP-SAT: all undecided.

## Addendum, 20 December: Steiner colourings (first model)

- Its construction is correct as stated. In a 10-colouring of an S(2,4,25) every class has 5 blocks. Deleting one class P_j, plus two blocks of another class that cover P_j's five missing points, leaves 43 blocks in weeks 5×8, 3. The three bowlers left on 6 all sit out the short week, and two of them never share a block. So the other model's "type I tight" packing target is probably satisfiable by Steiner blocks. It can't serve as an impossibility proof unless it is strengthened, for example with the diamond's low corners and the star/paw partners, as in `../k4-packing-2026-12-20/pack43_strong.py`.
- The claim that one of the 18 systems has chromatic index 10 (Meszka; survey #DS18) was not checked. The pasted links were search redirects.
- Its rigidity results inside the F₂₅ system and its local searches (best 278–280) add nothing for 300.
- Overall, packing-only conditions look too weak for a short proof. Constructions from Steiner systems nearly satisfy them, yet can't complete to a draw.

## Addendum, 20 December: the other eight Steiner systems (first model)

Its result is that the 8 Steiner systems with automorphism group order ≥ 6 all fail its tightened packing test. That adds nothing for 300, since 43 Steiner blocks are already ruled out. Its one-line proof that no Z₉-invariant S(2,4,25) exists is correct. The order-3 element's fixed points form a closed set of size ≡ 1 mod 3: 1, 4 or 13, and 13 is too big for a subdesign of 25. That fixed set is the union of the orbits of size 1 and 3, so the size-9 orbits cover 24 or 21 points, neither a multiple of 9. The table itself was not checked. Further work on Steiner systems isn't useful for this problem.
