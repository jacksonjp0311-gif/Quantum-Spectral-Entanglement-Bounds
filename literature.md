# Literature and priority review

**Search date:** 3 December 2026  
**Scope:** The exact pure-state partial-transpose sum, its graph reduction, APPT head sums, and nearby spectral / graph-extremal work.

## Findings relevant to priority

### Hildebrand: the APPT spectral criterion is prior work

Hildebrand's *PPT from spectra* gives necessary and sufficient linear matrix inequalities on the eigenvalues for a positive operator to remain PPT under every tensor decomposition / global unitary placement. Its rank-one partial-transpose spectrum lemma is also the source of the values x_i^2 and +/- x_i x_j. This package uses that established spectral structure; it does not claim the APPT criterion itself.

### Song and Chen: exact two-qutrit head sums are known

Song and Chen, *Physical Review A* 112, 022409 (published 5 August 2025), Corollaries 16-17, identify extremal APPT two-qutrit states and prove that for each j=1,...,8 the maximum sum of the j largest eigenvalues is attained at the listed state zeta_j. Those are exactly the eight low-dimensional cases reproduced in Section 8 of the paper. The two-qutrit result is not a contribution of v1.0.0.

**Bibliographic correction:** the mission labels arXiv:2409.14347 as “Wang and Chen.” The arXiv record and paper title page name Zhiwei Song and Lin Chen, and its Corollaries 16-17 contain the cited two-qutrit statements. This package uses the primary source's author names.

### Jiang, Qiu, and Yu: the loopless negative tail is known

Their September 2026 arXiv v1 paper reduces the maximum pure-state Ky Fan k-negativity to a simple graph with k edges, invokes Rowlinson's theorem, and gives the core-plus-spike structure and its cubic. Since the sum of the k largest partial-transpose eigenvalues beyond the nonnegative spectrum is 1 plus a sum of the largest magnitudes among the omitted negative eigenvalues, the high-k tail in this package is the same known loopless extremum. We credit it explicitly.

The article is a preprint (arXiv:2609.06617v1 in the records checked on 3 December 2026); no journal publication was found in this focused search. Its Sec. III addresses negative-spectrum Ky Fan negativity. The present positive-spectrum variational problem introduces diagonal weight 2 and triangular cells, so it is not the same graph problem.

### Rowlinson and neighboring looped-graph work

Rowlinson's 1988 theorem solves the ordinary loopless fixed-edge maximal-index problem. It proves the clique-plus-spike graph for q = binom(a,2)+b, 0<=b<a. This yields the known tail and is cited as such.

The closest looped-graph sources found are:

- Liu and Liu's *The majorization theorem of extremal pseudographs* studies spectral extremizers for a prescribed degree sequence in connected pseudographs, where loops and multiple edges are allowed. It does not directly fix the number of edges while optimizing over all degree sequences.
- Shetty and Bhat K. study spectral-radius bounds for graphs formed by adding self-loops to a simple graph, including equality conditions for a complete graph on the looped vertices plus isolated vertices. Their constraints and objective are not the fixed-cost extremum here.
- Friedland studies maximal eigenvalues of 0-1 matrices with a prescribed number of ones, with related symmetric zero-diagonal cases. Cheng and Weng later report a solution for general 0-1 matrices with a specified number of ones. The candidate adjacency matrices here have diagonal entries 2 and off-diagonal entries 1, so those 0-1 results are nearby but do not apply verbatim.

The present optimization can be stated as a fixed-edge maximum spectral radius problem for simple pseudographs with at most one loop per vertex and at most one edge per unordered vertex pair, using the standard adjacency convention that a loop contributes 2 on the diagonal. The focused searches did not locate this exact constraint class and formula. This is evidence for a contribution hypothesis, not proof of originality. Before journal submission, a specialist should inspect the cited pseudograph and matrix-extremal papers and conduct a broader database search.

## Additional source context

| Source | Current record checked | Relevance and boundary |
| --- | --- | --- |
| Hildebrand, *PPT from spectra* | arXiv quant-ph/0502170v1; published PRA 76, 052325 (2007) | Necessary-and-sufficient APPT spectral LMIs and the rank-one partial-transpose spectrum |
| Song & Chen, *Extreme points...* | PRA 112, 022409 (2025); DOI 10.1103/7pnp-qgrq; arXiv:2409.14347 | Known exact APPT two-qutrit head-sum maxima, Corollary 17 |
| Jiang, Qiu & Yu, *Spectral bounds...* | arXiv:2609.06617v1, submitted 6 Sep 2026 | Exact pure-state Ky Fan negativity for every k via loopless Rowlinson extremal graphs |
| Rowlinson, *On the maximal index...* | LAA 110 (1988), 43-53 | Classical ordinary graph fixed-edge maximum spectral radius |
| Liu & Liu, *The majorization theorem of extremal pseudographs* | LAA 459 (2014), 13-22 | Spectral extremizers for prescribed degree sequences in pseudographs with loops and multiple edges |
| Shetty & Bhat K., *Degree based energy and spectral radius of a graph with self-loops* | AKCE Int. J. Graphs Comb. 21 (2024), 181-188 | Bounds and equality cases for graphs with a specified subset of self-loops |
| Friedland, *The maximal eigenvalue of 0-1 matrices with prescribed number of ones* | LAA 69 (1985), 33-69 | Fixed-one matrix spectral extremal results; related but not the same diagonal-weight model |
| Cheng & Weng, *A matrix realization of spectral bounds* | JCTB (2025), DOI below | General 0-1 matrix fixed-one extremum; candidate matrices have diagonal weight 2 |
| Ahiable, Kothakonda & Winter, *The geometry of absolute separability...* | arXiv:2608.03390v2, updated 18 Sep 2026 | General APPT / absolute-separability spectral geometry and convex polytope results; not the same objective |
| Tran, *Purity maxima...* | arXiv:2611.01492v1, submitted 1 Nov 2026 | Exact APPT purity maxima for large n (Theorem A) and explicit three-eigenvalue APPT boundary spectra that disprove the Ahiable-Kothakonda-Winter maximum-purity conjecture for m >= 10, n in {4m-2, 4m} (Theorem B); directly relevant APPT context. This package's exact APPT threshold covers two-level spectra only and cannot see those counterexamples; see whitepaper Section 9 |
| Abellanet-Vidal et al., *Bounding the entanglement...* | Quantum 10, 2260 (published 6 Nov 2026), arXiv:2604.02420v4 | Spectral bounds on entanglement activatable by global unitaries; related spectrum-entanglement framing, different theorem |

### Tran: AKW maximum-purity conjecture disproved

Tran (arXiv:2611.01492v1) proves the exact APPT purity maximum for n >= m >= 3 in large-n ranges (Theorem A) and, using an exact criterion for full-rank spectra with three distinct eigenvalues, constructs APPT boundary spectra for every m >= 10 at n = 4m-2 and n = 4m whose purity exceeds the inner-polytope maximum, disproving both cases of the Ahiable-Kothakonda-Winter conjecture (Theorem B). The objective differs from this package's Ky Fan head sums, but the results bear on its APPT corollaries. The exact threshold here is stated for two-level spectra only, which cannot contain Tran's three-eigenvalue counterexamples, and the head-sum envelope is only a necessary condition. The whitepaper discusses this in Section 9. No comparison between the head-sum envelope and Tran's head-tail inequalities is claimed.

## Version and review status

- Hildebrand: peer-reviewed journal publication identified.
- Song and Chen: peer-reviewed *Physical Review A* publication identified.
- Jiang, Qiu, and Yu: arXiv v1 in the version record checked; no peer-reviewed publication identified as of the audit date.
- Ahiable, Kothakonda, and Winter: arXiv v2 in the record checked; peer-review status not established by that record.
- Tran: arXiv v1 in the record checked; peer-review status not established by that record.
- Abellanet-Vidal et al.: peer-reviewed *Quantum* publication identified.
- Rowlinson: published journal article.

## Priority assessment

**Candidate novelty status: HOLD for formal priority clearance.** The mathematical theorem is independently proved in this package. The arbitrary-dimensional loop-weight-2 top-spectrum formula appears distinct from the negative-spectrum Rowlinson result and extends beyond the published two-qutrit values. However, a focused web review cannot establish worldwide priority. The package therefore states the contribution as a candidate result and does not make a first-ever claim.

## Bibliographic links

1. Hildebrand: https://arxiv.org/abs/quant-ph/0502170
2. Song and Chen: https://doi.org/10.1103/7pnp-qgrq and https://arxiv.org/abs/2409.14347
3. Jiang, Qiu, and Yu: https://arxiv.org/abs/2609.06617
4. Rowlinson: https://doi.org/10.1016/0024-3795(83)90131-3
5. Ahiable, Kothakonda, and Winter: https://arxiv.org/abs/2608.03390
6. Tran: https://arxiv.org/abs/2611.01492
7. Abellanet-Vidal et al.: https://doi.org/10.22331/q-2026-11-06-2260
8. M. Liu and B. Liu, *The majorization theorem of extremal pseudographs*, Linear Algebra Appl. 459 (2014), 13-22: https://doi.org/10.1016/j.laa.2014.06.043
9. S. S. Shetty and A. Bhat K., *Degree based energy and spectral radius of a graph with self-loops*, AKCE Int. J. Graphs Comb. 21 (2024), 181-188: https://doi.org/10.1080/09728600.2024.2315516
10. S. Friedland, *The maximal eigenvalue of 0-1 matrices with prescribed number of ones*, Linear Algebra Appl. 69 (1985), 33-69: https://doi.org/10.1016/0024-3795(85)90068-0
11. Y.-J. Cheng and C.-W. Weng, *A matrix realization of spectral bounds*, J. Combin. Theory Ser. B (2025): https://doi.org/10.1016/j.jctb.2025.04.006
