# Literature check: uniform and mixed resolvable schedules with block sizes {2,3,4}

Scope: v = 11..40 players, every pair together exactly once, weekly groups of size 2, 3 or 4, optional lane balance.
Method: web search plus reading Schuster 2013 and Dinitz-Ling-Danziger 2009 in full text. Citations were checked on 22 December 2026 against publisher records, zbMATH and author copies ([what was checked and how](../contrib/issues-2026-12-22/30-citations/README.md)). One claim is still marked (snippet): it was seen only in a search result, so read the paper before citing it.

## 1. Uniformly resolvable designs (URD): every class has a single block size

Notation: r_k = number of classes of block size k. At each point, sum of (k-1)*r_k = v-1.

**URD({2,3}), Rees 1987 (proved).** Exists with r2, r3 > 0 iff v = 0 (mod 6), r2 = v-1-2*r3, and 1 <= r3 <= v/2 - 1. Exceptions: (v, r3) = (6, 2) and (12, 5).
- (v, r3) = (12, 5) has r2 = 1, so it is NKTS(12), and NKTS(12) is known not to exist. Rees's abstract gives the nonexistence of NKTS(6) and NKTS(12) as the reason for the two exceptions. Later papers credit it to A. Kotzig and A. Rosa, "Nearly Kirkman systems", Proc. 5th Southeastern Conf. on Combinatorics, Graph Theory and Computing, Boca Raton (1974) 607-614 (no DOI; paper itself not seen). So NKTS(v) (r2 = 1) exists for all v = 0 (mod 6) except 6 and 12.
- For v <= 40 this covers v = 12, 18, 24, 30, 36, all r3 in 1..v/2-1, except (12,5).
- Rees, "Uniformly resolvable pairwise balanced designs with blocksizes two and three", J. Combin. Theory Ser. A 45(2) (1987) 207-225, doi:10.1016/0097-3165(87)90015-X.
- Statement as quoted in Schuster 2013, Thm 1.7.

**URD({2,4}), Dinitz-Ling-Danziger 2009 and Schuster (proved except where listed).** Exists with r2, r4 > 0 iff v = 0 (mod 4) and r2 = v-1-3*r4 (r2 >= 1).
- Exceptions: (v, r2) = (8, 1) and (20, 1).
- The cited theorem leaves only (v, r2) = (24, 2), with r4 = 7, open for v <= 40. The other open cases in its list are all v >= 68. The [local computer-assisted proof](tools/uniform/check017/packing24/README.md) rules out (24, 2).
- Statement as quoted in Schuster 2013, Thm 1.8.
- **Update:** H. Wei and G. Ge, "Some more uniformly resolvable designs with block sizes 2 and 4", Discrete Math. 340(9) (2017) 2243-2249, doi:10.1016/j.disc.2017.04.021 (read), cut the open cases from 1338 to 16. The (12n, 2) cases still open there are n in {2, 9, 10, 11, 13, 14, 17}. n = 2 is v = 24 with r4 = 7, now [ruled out by computer](tools/uniform/check017/packing24/README.md).
- J.H. Dinitz, A.C.H. Ling, P. Danziger, "Maximum uniformly resolvable designs with block sizes 2 and 4", Discrete Math. 309 (2009) 4716-4721, doi:10.1016/j.disc.2008.05.040.
- The r2 = 1 cases are 4-RGDDs of type 2^(v/2), mostly settled by G. Ge and A.C.H. Ling, "Asymptotic results on the existence of 4-RGDDs and uniform 5-GDDs", J. Combin. Des. 13(3) (2005) 222-237, doi:10.1002/jcd.20020.

**URD({3,4}), Schuster and Ge (proved).** Necessary conditions (Schuster 2013, Thm 1.9): v = 0 (mod 12), r4 odd, r3 = (v-1-3*r4)/2, and r_k > 1 implies v >= k^2. Hence r3 = 1 (mod 3).
- v = 12: r4 = 1 (r3 = 4) exists, since a 3-RGDD of type 4^3 plus its groups gives an RGDD(3,4;12). r4 = 3 (r3 = 1) does NOT exist. Rees-type exceptions are listed only for v = 12.
- v = 24: all admissible (r3, r4) = (10,1), (7,3), (4,5), (1,7) exist.
  - Explicit v = 24 designs are printed in E. Schuster, "Uniformly resolvable designs with index one and block sizes three and four - with three or five parallel classes of block size four", Discrete Math. 309(8) (2009) 2452-2465, doi:10.1016/j.disc.2008.05.057, Examples A.6 (r4 = 3) and A.7 (r4 = 5). The Schuster-Ge online resource (Des. Codes Cryptogr. 57, 2010), Example A.15, gives URD({2,4}; 24) with r2 = 5. All three were transcribed (`tools/uniform/out/`). `v24_5-0-6` uses the A.15 design; `v24_0-7-3` and `v24_0-4-5` use alternative designs found by z3, which gave better lanes (added 24 Nov 2026).
- v = 36: all admissible (r3, r4) = (16,1), (13,3), (10,5), (7,7), (4,9), (1,11) exist (Schuster 2013, Lemmas 3.1 and 3.2, from Theorems 1.10-1.12).
- r3 = 1 needs v >= 24 (Thm 1.11); r4 = 3, 5, 7 exist for all v = 0 (mod 12) except v = 12 (Thm 1.12).
- Overall (Schuster 2013, Thm 3.27): all admissible URD({3,4}; v) with v < 200 exist, except v = 12 with r4 = 3, and possibly v in {84, 108, 120, 132, 156} for a few large r4.
- **Later:** H. Wei and G. Ge, "Uniformly resolvable designs with block sizes 3 and 4", Discrete Math. 339(3) (2016) 1069-1085, doi:10.1016/j.disc.2015.10.042, is reported to remove these last cases, leaving v = 12 with r4 = 3 as the only exception (snippet). It makes no difference for v <= 40.
- E. Schuster, "Small uniformly resolvable designs for block sizes 3 and 4", J. Combin. Des. 21(11) (2013) 481-523, doi:10.1002/jcd.21361.
- E. Schuster and G. Ge, "On uniformly resolvable designs with block sizes 3 and 4", Des. Codes Cryptogr. 57(1) (2010) 45-69, doi:10.1007/s10623-009-9348-1.

**URD({2,3,4}) with all three sizes present: nothing found in the literature.**
- Present-day search found no paper on URDs with three block sizes of complete blocks.
- The Lo Faro-Milici-Tripodi paper "Uniformly resolvable decompositions of K_v into paths on two, three and four vertices" (Discrete Math. 338(12) (2015) 2212-2219, doi:10.1016/j.disc.2015.05.030; arXiv:1406.4279) is about paths P2, P3, P4, not triples and quadruples. It is NOT relevant to this problem.
- Necessary condition (my own deduction, not from a paper): all three sizes present forces v = 0 (mod 12), so only v = 12, 24, 36 are in range.
- Easy construction (my own deduction): any URD({3,4}; v) with r4 >= 2 gives URD({2,3,4}; v) by splitting j of its 4-classes into 3j pair classes. Each K4 has three perfect matchings, so r2 = 3j, 1 <= j <= r4-1. This gives all (r2, r3, r4) with r2 = 0 (mod 3), r4 >= 1 at v = 24 and 36.
- Cases with r2 not divisible by 3 would need either the {2,4} or {2,3} results combined, or a computer search. Nothing found.

## 2. Mixed-class resolvable PBDs (classes may contain several block sizes)

- **Class-uniformly resolvable designs (CURDs).** Each class has the same multiset of block sizes. Introduced by E.R. Lamken, R. Rees and S. Vanstone, "Class-uniformly resolvable pairwise balanced designs with block sizes two and three", Discrete Math. 92 (1991) 197-209, doi:10.1016/0012-365X(91)90281-6.
  - Sizes {2,3}: D. Wevrick and S.A. Vanstone, J. Combin. Des. 4(3) (1996) 177-202, doi:10.1002/(SICI)1520-6610(1996)4:3<177::AID-JCD2>3.0.CO;2-C, sort them by a:b, the ratio of pairs to triples, and give asymptotic results for some ratios. P. Danziger and B. Stevens, "Class-uniformly resolvable designs", J. Combin. Des. 9(2) (2001) 79-99, doi:10.1002/1520-6610(2001)9:2<79::AID-JCD1000>3.0.CO;2-B, settle (a,b) = (3,1) and tabulate what is known up to 200 points. M.S. Keranen, R.S. Rees and A.C.H. Ling, "An infinite class of fibres in CURDs with block sizes two and three", J. Combin. Des. 12(1) (2004) 46-71, doi:10.1002/jcd.10053, settle (3m,1) for all m > 1. Other ratios are only partly known.
  - With groups (pairs inside a group never meet): Danziger and Stevens, "Class-uniformly resolvable group divisible structures I: Resolvable group divisible designs" and "II: Frames", Electron. J. Combin. 11(1) (2004) R23 and R24, doi:10.37236/1776 and doi:10.37236/1777. Part I has infinite families for sizes {2,3} and {3,4}; part II is for {2,3}.
- **Extremal CURDs, sizes {2,3}.** J.H. Dinitz and A.C.H. Ling, "Two new infinite families of extremal class-uniformly resolvable designs", J. Combin. Des. 16(3) (2008) 213-220, doi:10.1002/jcd.20165. With p2 pairs and p3 triples in each class, v is at most (3*p3)^2 and, if p2 > 1, at most p2^2. The first bound is reached for all p3 >= 1. The second is reached for p2 = 0 (mod 3), except possibly p2 = 12, and for p2 = 2 (mod 6) (Danziger-Stevens).
- **Resolvable PBD with block sizes {3,4} or {2,3,4}, mixed classes: found no general existence theorem.** One easy family does exist. Delete a point from a resolvable (v+1, 4, 1) design, which needs v = 3 (mod 12): v = 15, 27, 39. Every class then has one triple and the rest quadruples (Danziger-Stevens R23, Thm 4.7, with g = h = 1; reading it that way is my own deduction). The library's `v27_0-1-8_mixed` and `v39_0-1-12_mixed` are of this kind.
- Non-resolvable background: Colbourn, Rosa and Stinson, "Pairwise balanced designs with block sizes three and four", Canad. J. Math. 43(4) (1991) 673-704, doi:10.4153/CJM-1991-039-9. For given numbers of triples and quadruples on v points, the necessary conditions are sufficient for all v >= 96. Not directly relevant, since the designs need not be resolvable.
- **Fairness condition (each player has equal numbers of weeks at each group size): no general result found.** The deletion family above has it: each player met the deleted point exactly once, so sits in exactly one triple. CURDs in general do not give it. Every class has the same block-size profile, but individual players can still differ in which sizes they sit in.
- **Social golfer with unequal groups.** A. Miller, M. Barr, W. Kavanagh, I. Valkov and H.C. Purchase, "Breakout group allocation schedules and the social golfer problem with adjacent group sizes", Symmetry 13(1) (2021) 13, doi:10.3390/sym13010013. Group sizes differ by at most one, every round has the same number of groups of each size, and the pair condition is "at most once", not "exactly once". Solutions come from design theory. A. Miller, I. Valkov and R.J.R. Abel, Symmetry 18(2) (2026) 269, doi:10.3390/sym18020269, arXiv:2507.23376, give the best known up to 150 players, many of them by deleting points from resolvable designs, transversal designs and URDs. Nothing found for exact pair coverage with sizes {2,3,4} mixed in a class.

## 3. Lane or court balance

- **Single block size.** BTD(n) (pairs, n lanes, n*(2n-1) array): exists iff n != 2 (Schellenberg, van Rees, Vanstone, "The existence of balanced tournament designs", Ars Combin. 3 (1977) 303-317; no DOI, some papers give 303-318). The same statement as GBTD(2, m) below, with m = n.
- GBTD(k, m) means a resolvable (km, k, k-1)-BIBD arranged m x (km-1) with each point at most k times per row. GBTD(2, m) exists iff m != 2. GBTD(3, m) exists for all m != 2 (E.R. Lamken, "Existence results for generalized balanced tournament designs with block size 3", Des. Codes Cryptogr. 3(1) (1993) 33-61, doi:10.1007/BF01389354). GBTD(4, m) exists iff m >= 1, m != 2, 3 (Y.M. Chee, H.M. Kiah and C. Wang, "Generalized balanced tournament designs with block size four", Electron. J. Combin. 20(2) (2013) P51, doi:10.37236/2717, Thm 3, completing J. Yin, J. Yan and C. Wang, Des. Codes Cryptogr. 46(2) (2008) 211-230, doi:10.1007/s10623-007-9154-6). No GBTD(k, 2) exists for any k >= 2 (Chee-Kiah-Wang, Prop. 1.1).
- Lamken, "Generalized balanced tournament designs", Trans. Amer. Math. Soc. 318(2) (1990) 473-490, doi:10.1090/S0002-9947-1990-0978380-6.
- Related: Kirkman squares (doubly resolvable STS), Howell designs, generalized Howell designs, near-GBTDs. X. Shan, "Near generalized balanced tournament designs with block sizes 4 and 5", Sci. China Ser. A 52(9) (2009) 1927-1938, doi:10.1007/s11425-009-0023-9: they exist for every m with block size 4, and for block size 5 except possibly m = 15, 32, 40, 45.
- **Mixed block sizes with lane balance: nothing found.** None of the GBTD, Howell, Kirkman-square or sports-scheduling sources I located handles groups of different sizes. The sports-scheduling sources I looked at do not treat it either, even for a single group size:
  - R.V. Rasmussen and M.A. Trick, "Round robin scheduling - a survey", European J. Oper. Res. 188(3) (2008) 617-636, doi:10.1016/j.ejor.2007.05.046, covers home and away games between pairs of teams and says it leaves out balanced tournament designs.
  - T.B. Swartz and B. Tang, "Tournament design in doubles pickleball", Int. J. Racket Sports Sci. 7(1) (2025) 40-45, doi:10.30827/ijrss.34548, assigns partners and opponents, not courts.
  - K. Bhandari, "A software solution to the unsolved problem of scheduling bowling tournaments", [McKendree University Scholars, issue 13](https://www.mckendree.edu/academics/scholars/issue13/bhandari.htm) (no year shown), asks only that no two teams meet twice. It never mentions lanes.

  So the lane-balance requirement with {2,3,4} appears to be an open or at least un-surveyed problem. It is best treated as a computational (SAT/ILP/search) task.

## Summary of what is proved

- {2,3}: exists iff v = 0 (mod 6) with r2 + 2*r3 = v-1, r2 >= 1, except (6,2) and (12,5) in r3.
- {2,4}: v = 0 (mod 4), r2 + 3*r4 = v-1, r2 >= 1; exceptions (8,1) and (20,1); the only case at v <= 40 left open in the literature, v = 24 with r2 = 2, is ruled out by the local computer proof (section 1).
- {3,4}: v = 12, 24, 36 have all admissible (r3, r4) except 12 with r3 = 1; r4 is always odd.
- {2,3,4} and mixed classes: no general existence theorem found. The {3,4} to {2,3,4} splitting trick is available, and deleting a point gives mixed {3,4} classes at v = 15, 27, 39.
- Lane balance with mixed sizes: nothing found.
