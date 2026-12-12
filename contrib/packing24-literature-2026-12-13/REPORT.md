# Literature scan: seven K4-factors on 24 points

13 December 2026. The computer results themselves were not checked here, except for the part of B described in section 2.

The paper that came out of this is at https://github.com/Ball-Christopher/packing24.

How each source was seen:
- **[read]** full text obtained, and the relevant parts read (not every page).
- **[abstract]** abstract or database review only.
- **[snippet]** text shown by a search engine only.
- **[computed]** worked out here from published data.

## 1. Verdicts

| Claim | Verdict | Confidence |
|---|---|---|
| A. No URD(24;{2,4}) with r_4 = 7, r_2 = 2 | **Listed as open** in 2009, 2010 and 2013. No later resolution found. One 2017 paper could not be read and must be checked. | About 90% that it is not in print |
| B(i). Every set of 7 edge-disjoint K4-factors leaves 8 triangles | **Nothing found.** This is the new part of B, and A follows from it. | About 85-90% |
| B(ii). Exactly three 4-RGDDs of type 3^8, groups 72, 504, 168 | **Implied by known work** (Spence 1996, with Kramer-Magliveras-Mathon 1989). Probably already tabulated in the 1989 paper. Do not claim it as new. | Implication: very high. Explicit in print: likely, not confirmed. |
| C. No 6 K4-factors + 2 triangle factors + 1 perfect matching | **Nothing found**, either as a result or as an open problem | About 85% |
| D. Minimum prefix spread 2 | **Nothing found** under any name. Follows from B(i). | About 90% |

The percentages are judgement, not calculation.

## 2. Claim B(ii) is a corollary of the S(2,4,25) classification

Take a 4-GDD of type 3^8, add one new point, and join it to each group. The result is a Steiner system S(2,4,25). The reverse also works: delete a point. So a 4-RGDD of type 3^8 is the same thing as an S(2,4,25) with a chosen point p, plus a partition of the 42 blocks missing p into 7 classes, each covering the other 24 points. The 1989 paper's term for this appears to be a "near-resolution".

Published facts:
- Kramer, Magliveras and Mathon (1989): exactly 16 S(2,4,25) have a nontrivial group [abstract]. Their abstract says they tabulate parallel classes and near-resolutions for each, and that one design "has three mutually orthogonal near-resolutions", giving a known elliptic semiplane [snippet].
- Spence (1996): exactly two more, with trivial group, so 18 in all [abstract]. The Reid-Rosa survey gives the group orders as 504, 150, 63, 21, 9 (x3), 6, 3 (x8), 1 (x2) [read].

Check made here [computed], using the 18 designs on V. Krcadinac's page (https://web.math.pmf.unizg.hr/~krcko/results/steiner.html). All 25 points of all 18 designs were tried, with exhaustive search for resolutions:
- Only one design and one point work: the design with group order 504, at the point its group fixes.
- That point has 28 near-parallel classes and 11 near-resolutions.
- The 11 fall into three orbits of sizes 7, 1 and 3, with stabilisers of order **72, 504 and 168**. These are exactly the orders in claim B.
- Exactly one set of three near-resolutions is mutually orthogonal, which matches the 1989 abstract.

Consequences:
- The three 4-RGDDs are three resolutions of **one** 4-GDD of type 3^8. The paper should say so.
- This is a good independent check on the project's search, using someone else's classification.
- It says nothing about leaves other than 8 triangles, so it does not prove A or B(i).

## 3. Claim A

Listed as open:
- Dinitz, Ling, Danziger (2009), p. 4721 [read]: "The existence of a MURD(24) is unknown". MURD(24) is exactly this design (Lemma 1.1 gives r_4 = 7, r_2 = 2). Theorems 1.2 and 4.7 list u = 2 as a possible exception. They also note that a resolvable 4-GDD of type 3^8 exists.
- Schuster and Ge (2010), Theorem 1.8 [read]: (v, r2) = (12n, 2) with n = 2 is a possible exception.
- Schuster (2013), Theorem 1.8 [read]: same list. The project notes quote it correctly.

**The gap: Wei and Ge (2017)**, "Some more uniformly resolvable designs with block sizes 2 and 4". The project notes miss this paper. Its abstract says it cuts the open cases from 1338 to 16 [snippet].
- Schuster's list contains exactly 3 + 1318 + 17 = 1338 cases, including (24,2) [computed].
- Miller, Valkov and Abel (preprint v2, 2025), Lemma 9, still list nine open 4-RGDDs of type 2^n, and Lemma 13 gives r_2 = 4 for those orders [read].
- If those nine account for all the r_2 = 1 cases, 16 - 9 = 7 cases of the form (12n, 2) were left, out of 17. This is an inference.
- **I could not confirm that n = 2 is one of the seven.** It is the smallest and has no room for recursive constructions, so it probably is. A construction there would contradict claim A.

Forward citations: the papers found citing Wei-Ge 2017 are Miller-Valkov-Abel (2026) and Stinson's "In the frame" (2023). Neither settles v = 24 [read]. The titles of all papers OpenAlex lists as citing the 2009, 2010 and 2013 papers were scanned; they concern other graphs (stars, paths, cycles, suns) or block sizes {3,4}.

Nearest precedent: Kreher, Ling, Rees and Lam (2003) enumerated the 4-GDDs of type 2^10 and found none has a parallel class [abstract]. That is the v = 20 exception, settled by the same kind of computation.

## 4. Claim B(i)

Best contrast to cite: Chang, Dukes and Feng (2021), Lemma 3.1 [read in arXiv version]: every 2-regular graph on 24 vertices is the leave of some maximum packing of K_24 by K4s. So all these leaves occur without resolvability, and B(i) says only 8C_3 survives when the packing is resolvable. That also means A cannot be proved from leaves alone.

Other things checked, with no classification found:
- Resolvable maximum packings, RP(24,4). Ge-Lam-Ling-Shen (2005) and Reid-Rosa section 11 cover existence only [abstract; read].
- Social golfer 6-4-7. Liu, Loffler and Hofstedt (2019) report solving it [read]. Their "48 solutions" are partial assignments for the second row used to split the search, **not** a count of solutions. Miller-Valkov-Abel give 7 rounds from an RGDD(24,4,3), with no count.
- OEIS has A107431 (maximum rounds) and A187567 (number of S(2,4,n), giving 18 at n = 25). No golfer solution counts were found.
- Coding form: a 6-ary code of length 7, 24 words, minimum distance 6, each symbol four times per position. The two-distance tables (arXiv:1906.09645) stop at q = 5 [read]. The Bogdanova-Todorov (2007) paper on alphabets of five and six is about equidistant codes, which these are not [snippet].
- Kaski-Ostergard (2009) classify the resolutions of S(2,4,28), the neighbouring case: 7 resolutions [read in the survey].

## 5. Claims C and D

C: no paper found on uniformly resolvable designs with complete blocks of sizes 2, 3 and 4 together. Lo Faro-Milici-Tripodi (2015) has a similar title but concerns paths. C is not a consequence of B, because it has only 6 K4-factors.

D: "prefix spread" seems to be the project's own term, so a paper should define it. If leaves are always 8C_3, six 4-cycles never occur. By Chang-Dukes-Feng, 6C_4 does occur for non-resolvable packings.

## 6. What a short paper should cite

Verified entries are in `refs.bib`. The main ones:
1. Dinitz-Ling-Danziger 2009: definition of MURD and the open case.
2. Wei-Ge 2017: latest status. **Read before submitting.**
3. Spence 1996 and Kramer-Magliveras-Mathon 1989: S(2,4,25) and near-resolutions.
4. Chang-Dukes-Feng 2021: all 2-regular leaves on 24 points.
5. Schuster 2013 and Schuster-Ge 2010: URD notation and the list of exceptions.
6. Kreher-Ling-Rees-Lam 2003: the v = 20 analogue.
7. Ge-Lam-Ling-Shen 2005, Ge-Ling 2005, Rees 1987, Reid-Rosa 2010, Kaski-Ostergard 2009.

Notation: URD({2,4}; v) with r_2, r_4; MURD(v); k-RGDD of type g^u; RP(v,4); leave; near-resolution.

Suggested safe wording: "Dinitz, Ling and Danziger left the existence of a MURD(24) open; we show by computer that none exists." Add the 2017 status once it has been read.

## 7. Not accessed or not checked

- **Wei-Ge 2017, full text.** ScienceDirect returned 403 and an archived copy was blocked by this session's permissions, so it was left there. It is marked as free to read, so a person can open https://doi.org/10.1016/j.disc.2017.04.021. Look for whether (24,2) or u = 2 is among the 16 remaining cases.
- **Kramer-Magliveras-Mathon 1989, full text** (https://doi.org/10.1016/0012-365X(89)90357-9). Look at the near-resolution table: 11 for one design, or three up to isomorphism, would make B(ii) explicitly known.
- Spence 1996, Ge-Lam-Ling-Shen 2005, Kreher-Ling-Rees-Lam 2003 and Wei-Ge 2016: abstract or snippet only.
- Danziger-Mendelsohn 1996 "Uniformly resolvable designs" and the Handbook chapters on URDs, RGDDs and packings: not read. No update page for the Handbook was found.
- MathSciNet and Google Scholar were not searched. zbMATH, Crossref and OpenAlex were. Semantic Scholar mostly rate-limited; one Bulletin of the ICA item it lists as citing Wei-Ge 2017 was not identified.
- Warwick Harvey's old golfer results page could not be reached.
- The Chang-Dukes-Feng supplementary file for n = 24 was not opened.
- Theses: one keyword search, nothing relevant found.

## 8. Corrections for `hybrid/LITERATURE.md`

- Add Wei-Ge 2017. The list quoted there is the 2013 one and most of its large cases are now closed.
- Add Wei-Ge 2016, which settles {3,4} completely: the only exception is v = 12, r_3 = 1 [snippet]. The v >= 84 cases listed there as possible exceptions are out of date.
- "Class-uniformly resolvable designs" (Danziger, Stevens) is J. Combin. Des. 9 (2001) 79-99. Only the two "group divisible structures" papers are in Electron. J. Combin. 11 (2004).

## 9. Addendum: the papers since read (main Claude session, 13 December 2026)

PDFs were obtained and the relevant parts read. This replaces the gaps listed in section 7 for these papers.

- **Wei-Ge 2017, Theorems 1.5 and 5.1:** (v, r2) = (12n, 2) remains a possible exception for n in {2, 9, 10, 11, 13, 14, 17}. So (24, 2) was open in 2017. Claim A takes the 16 open cases to 15.
- **Kramer-Magliveras-Mathon 1989, section 7 and Table 6 (p. 150):** near-resolutions exist only for Design 1, at one point. There are 11, in orbits of size 1, 7 and 3. The orbit of 3 is mutually orthogonal. So the three packings of B(ii) **are explicitly in print**, for the 16 designs with a nontrivial group.
- **Spence 1996:** abstract and introduction read. Two further designs with trivial group, 18 in all. Section 2 found no near-resolutions in those two.
- **Kreher-Ling-Rees-Lam 2003:** five 4-GDDs of type 2^10, none with a parallel class, found by three independently written programs.
- **Ge-Lam-Ling-Shen 2005:** keyword search only. Nothing on a classification or on leaves at 24 points.

The 11 near-resolutions were matched to the two computer searches by direct isomorphism test: 7 are the order-72 packing, 1 the order-504 packing, 3 the order-168 packing (`../packing24-check-2026-12-13/match.py`).

## 10. Addendum: the handbook chapter (13 December, later)

Stinson's chapter "Packings" (CRC Handbook of Combinatorial Designs, first edition, 1996, Section IV.33) has now been read, all five pages.

- **Theorem 33.21** says that when k divides v but k-1 does not divide v-1, a resolvable packing with as many blocks as the Johnson bound allows is equivalent to a resolvable k-GDD with groups of one size. For v = 24 and k = 4 that size is 3. Read as a statement about every packing, it contains claim B(i), and claim A follows. The chapter gives no proof and no source.
- **Read that way it is false in general.** Dinitz, Ling and Danziger (2009), Lemma 2.1, construct a MURD(36). Its 11 classes of quadruples attain the bound, and their leave is two 18-cycles [computed]. `hybrid/files/v36_2-0-11.json` is another example, with one 36-cycle [computed].
- So the chapter doesn't settle 24 points, and no general argument could. For k = 4 the statement does hold when v = 4 or 8 mod 12.
- Dinitz, Ling and Danziger say in one sentence that a resolvable 4-GDD of type 3^8 exists and that the existence of a MURD(24) is unknown (p. 4721) [read].
- Table 33.19 gives v/3 triangles as the leave of an optimal packing for v = 0 or 3 mod 12. Chang, Dukes and Feng show that other leaves occur for v = 24, so the table lists one example.

Not read: the second edition of the handbook (2007).
