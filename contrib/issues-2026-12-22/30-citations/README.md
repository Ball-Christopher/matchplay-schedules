# Citations check · 22 December 2026

**Result.** All eight entries marked "(snippet)" or "(memory)" in `hybrid/LITERATURE.md` now have confirmed publication details and a source for their claim. Eight statements there needed correcting or narrowing, and a ninth looks out of date. None affects a schedule. The other library files need small fixes to references, including two wrong author initials. One claim, newly added, is still marked (snippet).

[LITERATURE.md](LITERATURE.md) is ready to replace `hybrid/LITERATURE.md`. Edits for the other files are at the end.

## How each source was seen

- **Details**: authors, title, journal, volume, pages and DOI, from Crossref or zbMATH unless noted.
- **Claim**: what the entry says is proved. "Full text" means the relevant part was read in the publisher's open copy or the author's own copy. "Quoted in" means another paper or a review states the result and the original was not seen.

Everything was checked on 22 December 2026.

## The marked entries

| Entry | Was | Details | Claim | Claim source |
|---|---|:-:|:-:|---|
| Kotzig and Rosa 1974: no NKTS(12) | snippet | yes (zbMATH) | yes | Abstract of Rees 1987. Also quoted in Brouwer's preprint "Optimal packings of K4's into a Kn" and in Rees, Rosa and Wallis, "Maximal sets of triangle-factors", both crediting Kotzig and Rosa. Original not seen |
| Lamken, Rees and Vanstone 1991: introduced CURDs | memory | yes | yes | zbMATH review; Dinitz and Ling, full text |
| Colbourn, Rosa and Stinson 1991 | snippet | yes | **corrected** | Abstract on the Cambridge page: v ≥ 96, not v > 96 |
| Miller et al. 2021, adjacent group sizes | snippet | **title corrected**, authors added | **corrected** | Abstract; the 2025 follow-up in full text |
| Schellenberg, van Rees and Vanstone 1977: BTD(n) exists iff n ≠ 2 | snippet | yes (zbMATH; pages 303–317, though two papers print 303–318) | yes | Quoted in Chee, Kiah and Wang 2013 and in Chee, Kiah, Ling and Wang (Thm 3.5). Original not seen |
| Lamken 1993: GBTD(3, m) exists iff m ≠ 2 | snippet | yes | yes | zbMATH review (spectrum completely determined); exact statement quoted in the same two papers |
| GBTD(4, m) exists iff m ≠ 2, 3 | snippet, "check authorship" | yes: Chee, Kiah and **Wang** | yes | Full text, Theorem 3 |
| Shan 2009: near-GBTDs, block sizes 4 and 5 | snippet | yes | yes | zbMATH review, and Wang and Yan 2012 (full text) |

## Entries with a missing or partial reference

| Entry | Details | Claim | Claim source |
|---|:-:|:-:|---|
| Rees 1987, {2,3} | yes, DOI added | yes | Abstract; exact statement in Schuster 2013, Thm 1.7 |
| Wei and Ge 2017, {2,4} | yes, volume and pages added | not rechecked | Already marked as read. ScienceDirect refused access today |
| Ge and Ling 2005 | yes, title and DOI added | **narrowed** | Abstract leaves finitely many possible exceptions, so "mostly settled by" |
| Schuster 2009 | yes, title and DOI added | yes | Full text: Examples A.6 and A.7 are 24-point designs with r4 = 3 and 5 |
| Schuster and Ge 2010 | yes, pages added | yes | Full text; Example A.15 found in the online supplement |
| Schuster 2013 | yes, issue added | yes | Full text: Theorems 1.7–1.12 and 3.27, Lemmas 3.1 and 3.2 |
| Dinitz, Ling and Danziger 2009 | yes | yes | Abstract, and Schuster 2013, Thm 1.8 |
| Lo Faro, Milici and Tripodi | yes, journal version added | yes | Abstract: paths, not complete blocks |
| Danziger and Stevens 2001 | yes, DOI added | **narrowed** | Abstract: mainly sizes {2,3} |
| Danziger and Stevens 2004, I and II | yes, DOIs added | **narrowed** | Full text: the {3,4} families are in part I and are group divisible designs; part II's results are for {2,3} |
| Dinitz and Ling, extremal {2,3} families (no reference given) | **found**: J. Combin. Des. 16 (2008) | yes, stated exactly | Full text |
| Lamken 1990 | yes, pages added | yes | Abstract |
| Rasmussen and Trick 2008 | **added** | **wrong** | Author's copy, introduction |
| Swartz and Tang 2025 | **added** (one paper, not several) | **wrong** | Author's copy |
| Bhandari | **added**, no year on the page | **wrong** | Full text |
| Kirkman squares, Howell designs, generalized Howell designs | no paper named | none made | Listed only as related topics; left as they are |

## What changed

1. **Venue balance in the sports-scheduling papers.** The file said it appears there for groups of a single size. None of the three deals with it. Rasmussen and Trick cover home and away games and say they leave out balanced tournament designs. Swartz and Tang assign partners and opponents, not courts. Bhandari never mentions lanes. This makes the file's conclusion, that nothing was found on lane balance with mixed sizes, no weaker.
2. **Mixed {3,4} classes: "found no existence theorem" was too strong.** Delete a point from a resolvable (v+1, 4, 1) design and every week has one trio and the rest fours, at v = 15, 27 and 39. Danziger and Stevens (2004, part I, Thm 4.7) cover it if their group size is taken as 1. That reading is mine, but the argument is elementary. The library already has two such draws, `v27_0-1-8_mixed` and `v39_0-1-12_mixed`.
3. **Equal weeks at each group size: "nothing found" was too strong** for the same reason. In those designs every player is in exactly one trio.
4. **Social golfer with adjacent sizes: "It has no exact design theory" was wrong.** The paper's abstract says solutions come from combinatorial designs, and the follow-up does this up to 150 players. The title in the file was also wrong.
5. **CURD theory "sparse and mostly asymptotic or extremal" was too strong.** The pair-to-triple ratios 3:1 (Danziger and Stevens 2001) and 3m:1 for m > 1 (Keranen, Rees and Ling 2004) are completely settled. Both from the abstract of the latter.
6. **CURD families for {3,4}** are group divisible designs, not CURDs in general.
7. **Colbourn, Rosa and Stinson**: v ≥ 96. The search engine showed "v > 96" from the scanned text; the abstract on the publisher's page, McMaster's record and OpenAlex all have ≥.
8. **Ge and Ling** settled most, not all, of the r2 = 1 cases. This makes no difference for v ≤ 40.
9. **The {3,4} list of open cases at v ≥ 84** appears to be out of date (next section).

The summary at the end of the file also still called {2,4} at v = 24 with r2 = 2 unresolved, although section 1 says the local computer proof rules it out. The copy now agrees with section 1. That proof was not rechecked here.

## Not confirmed

- **Wei and Ge 2016** (Discrete Math. 339, 1069–1085), which I added. The details are confirmed. The claim, that v = 12 with r4 = 3 is the only exception for {3,4}, was seen only in search results. ScienceDirect, ACM and ResearchGate refused access and no paper quoting it was found, so it keeps the (snippet) marker. It makes no difference for v ≤ 40.
- **Originals not seen**: Kotzig and Rosa 1974, Schellenberg et al. 1977, Lamken, Rees and Vanstone 1991, and Lamken 1993. Their results are confirmed from reviews or later papers.
- **Ge, Lam, Ling and Shen 2005** (METHODS, reference 6): details only. The abstract wasn't available. The facts METHODS cites it for (24 golfers, 7 weeks; NKTS orders) are confirmed in Miller, Valkov and Abel.
- **Gordon and Stinson, Example 1.44** (`hybrid/asymmetric/follow-ups-2026-12-02.md`): the CiteSeerX link returned a web page, not the PDF.
- **The AI and tensor sources** at the end of `DIFFICULTY.md` were not checked. They aren't about schedules.
- MathSciNet was not searched.

## Proposed edits to other files

**METHODS.md, section 12 references**

1. `*J. Combin. Des.* 22 (2014).` → `*J. Combin. Des.* 23(4) (2015) 151–182.` (Online 2014, printed April 2015.)
2. No change. Proposition 2.1 is the right number.
3. `*Des. Codes Cryptogr.* 3 (1992) 33–61.` → `*Des. Codes Cryptogr.* 3(1) (1993) 33–61. [doi:10.1007/BF01389354](https://doi.org/10.1007/BF01389354).`
4. Add `[doi:10.1007/s10623-007-9154-6](https://doi.org/10.1007/s10623-007-9154-6).`
5. `D. Miller, I. Valkov, R. J. R. Abel` → `A. Miller, I. Valkov, R. J. R. Abel` (Alice Miller), and add the published version: `*Symmetry* 18(2) (2026) 269. [doi:10.3390/sym18020269](https://doi.org/10.3390/sym18020269).` The version read was the arXiv one.
6. No change.
7. `M. Schüler, A. Schürmann` → `R. Schüler, A. Schürmann` (Robert Schüler), and add `[doi:10.1002/jcd.21929](https://doi.org/10.1002/jcd.21929).`
8. Add the link `https://www.mckendree.edu/academics/scholars/issue13/bhandari.htm`.

Replace the line after the list with:

> References 1, 2 and 5 were read in full. The results quoted from 3 and 4 were confirmed on 22 December 2026 from a zbMATH review and from reference 2. Only the publication details of 6 were confirmed. The facts it is cited for are in 5.

In the table, the results given for [1], [2], [3], [4] and [5] match the sources.

**OPEN_PROBLEMS.md**

- Line 26: `*J. Combin. Des.* 9 (2001),` → `*J. Combin. Des.* 9(6) (2001) 385–400,`. The count of five is in the abstract, and Krčadinac's paper does cite it.
- Line 49: `Chee et al. (2014)` → `Chee et al. (2015)`. The bound (at most 12 codewords) is their Proposition 3.1.
- Line 197: `*J. Combin. Des.* 22 (2014)` → `*J. Combin. Des.* 23 (2015)`.

**DIFFICULTY.md**

- Line 36: `Miller, Valkov and Abel (2025), Tables B4–B5` → `Miller, Valkov and Abel (2025), Tables B4–B7`. B4 and B5 stop at 34 players. The entries used here for 35, 36 and 40 are in B6, and those for 45 and 50 are in B7.
- Line 40, the resolvable (45, 5, 1) design: Abel and Greig (1997) and Huber (2013, Table 3) both list 45 as unsettled. Whether it is still open in 2026 was not checked, so say "listed as open in 2013".

**hybrid/README.md**, line 296

- `Some citations came from search snippets and need confirming before anything is published.` → `Citations checked on 22 December 2026; one claim is still marked (snippet).`

**hybrid/asymmetric/brief-2026-12-03.md**

- Line 77: mark as done, with a link to this folder.
- Line 152: `431–451` → `431–450`. The abstract confirms that RC(v, 4) exists for v = 24 and 36: the only exception is v = 12, and the possible ones start at 104.

**OPEN_ISSUES.md**, line 65, and **DIFFICULTY.md**, line 60: the citations issue can be closed.

## Links used

- Chee, Kiah and Wang: https://doi.org/10.37236/2717 · Chee, Kiah, Ling and Wang: https://arxiv.org/abs/1304.0278 · Wang and Yan: https://www.combinatorics.org/ojs/index.php/eljc/article/view/v19i2p28
- Schuster 2013, and Schuster and Ge 2010 with its supplement: author's pages at www.people.imise.uni-leipzig.de · Schuster 2009: www.imise.uni-leipzig.de/Static/Archiv/2009/schuster-e-2009-2452-a.pdf
- Dinitz and Ling, and Dinitz, Ling and Danziger: https://site.uvm.edu/jdinitz/ · Danziger and Stevens: https://doi.org/10.37236/1776 and https://doi.org/10.37236/1777
- Brouwer: https://ir.cwi.nl/pub/6853/6853D.pdf · Rees, Rosa and Wallis: https://ajc-new.maths.uq.edu.au/pdf/9/ocr-ajc-v9-p67.pdf
- Miller, Valkov and Abel: https://arxiv.org/abs/2507.23376 · Rasmussen and Trick: https://mat.tepper.cmu.edu/trick/survey.pdf · Swartz and Tang: https://www.sfu.ca/~tswartz/papers/pb_design.pdf
- Krčadinac: https://web.math.pmf.unizg.hr/~krcko/pub/s4-37.pdf · Abel and Greig: https://ajc.maths.uq.edu.au/pdf/15/ocr-ajc-v15-p177.pdf · Huber: https://arxiv.org/abs/1306.4664 · Schüler and Schürmann: https://arxiv.org/abs/2212.02865
- Abstracts and reviews: api.crossref.org, api.openalex.org, api.semanticscholar.org (Rees 1987), api.zbmath.org
