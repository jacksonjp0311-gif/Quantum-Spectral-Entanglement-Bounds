# Sharp Spectral Bounds for Quantum Entanglement: A Weighted-Graph Extremal Theorem

## A weighted-graph extremal theorem

**James Paul Jackson**  
**Version 1.0.0, 3 December 2026**

### Abstract

For a bipartite pure state, the partial-transpose spectrum is determined by its Schmidt coefficients: the positive values are the squares and pairwise products, while the negative values are the negatives of the pairwise products. We determine the maximum sum M_k of the k largest partial-transpose eigenvalues in every bipartite dimension. For the positive-spectrum range, a variational reduction yields a graph with loop-weight-2 diagonal entries and unit off-diagonal entries. We prove that the extremizer is a complete core plus one fringe vertex, and derive its value from a cubic equation. The middle range is constant, and the remaining range reduces exactly to the known loopless Ky Fan negativity extremum of Rowlinson, as presented for partial-transpose negativity by Jiang, Qiu, and Yu.

The result gives an exact threshold for absolute positivity under partial transpose (APPT) for two-level spectra only; it is not an APPT boundary for general spectra. Convexity and permutation symmetry then give a sharp upper envelope for each APPT Ky Fan head sum, which is a necessary condition, not a membership test. The two-qutrit special cases are already known from Song and Chen's 2025 *Physical Review A* paper and are reproduced here as checks, not claimed as new. The weighted-loop theorem is the proposed arbitrary-dimensional contribution. Priority beyond the searched sources remains subject to independent literature review.

### 1. Definitions and theorem

Let H = C^m tensor C^n, D = mn, d = min(m,n) >= 2, and T_r = r(r+1)/2. For a normalized pure state psi, let Gamma denote partial transpose on either fixed tensor factor. Define

    M_k(m,n) = max_psi sum_{i=1}^k lambda_i((|psi><psi|)^Gamma),
    1 <= k < D,

where eigenvalues are in nonincreasing order.

For q >= 1, let N_q be the maximum, over pure states of Schmidt rank at most d, of the sum of the q largest magnitudes among the negative eigenvalues of the partial transpose, with q no larger than T_d - d = d(d-1)/2. This is the pure-state Ky Fan q-negativity extremum.

**Theorem 1.** For every m,n with d >= 2 and every 1 <= k < D:

1. If k <= T_d, write k = T_r + t, 0 <= t <= r. For t = 0, set s = r+1. For t > 0, let s be the unique real root in (r+1,r+2) of

       s(s-1)(s-r-1) = t(s-r-1+t).

   Then M_k = s/2. If t > 0, the extremizer is the Perron vector of a loop-weight-2 complete core on r vertices plus one fringe vertex adjacent to t core vertices.
2. If T_d <= k <= D - d(d-1)/2, then M_k = (d+1)/2.
3. If k > D - d(d-1)/2, then

       M_k = 1 + N_(D-k).

At k=T_d the first two formulas agree. At k=D-d(d-1)/2 the middle value also equals 1+N_(d(d-1)/2). The decomposition covers all 1 <= k < D. For t > 0 in part 1, k <= T_d implies r+1 <= d.

The theorem is an exact spectral optimization for pure states. M_k is not asserted to be an entanglement monotone.

### 2. Pure-state spectrum and graph reduction

By local unitary invariance, write

    |psi> = sum_(i=1)^d x_i |ii>,  x_1 >= ... >= x_d >= 0,
    sum_i x_i^2 = 1.

The spectrum of (|psi><psi|)^Gamma is

    x_i^2  (1 <= i <= d),   +x_i x_j and -x_i x_j (i < j),

plus D-d^2 zeros. Thus there are T_d nonnegative eigenvalues counting multiplicity, d(d-1)/2 negative eigenvalues, and D-d^2 extra zeros.

For k <= T_d, select k terms from the triangular array

    w_ij = x_i x_j,  1 <= i <= j <= d.

The sum of the k largest entries is the maximum over all k-element selections. Since a finite maximum commutes with the maximum over the compact unit sphere, we may maximize over a selected set first. For any selected set S, let B_S be symmetric with diagonal entry 2 at a selected (i,i), off-diagonal entries 1 at selected (i,j), and zero elsewhere. Then

    sum_((i,j) in S) x_i x_j = x^T B_S x / 2.

Because B_S is entrywise nonnegative and symmetric, its largest eigenvalue has a nonnegative eigenvector, and the maximum of x^T B_S x/2 over normalized nonnegative x is lambda_max(B_S)/2. For the upper bound on M_k, first sort x and choose a maximizing k-cell set; the next paragraph shows that one can choose this set as a down-set. Therefore M_k is at most one half the largest spectral radius among down-set matrices. Conversely, fix any down-set S and take a nonnegative Perron vector of B_S as a Schmidt vector. The top-k cell sum for that vector is at least the sum over S, namely lambda_max(B_S)/2. Taking the largest down-set spectral radius proves the reverse inequality. Thus M_k equals one half the largest spectral radius among the down-set matrices.

It remains to restrict which selections S need be considered. Sort the terms by decreasing product x_i x_j. Within each equal-product block, use a linear extension of coordinatewise order on pairs: if i <= i' and j <= j', then x_i x_j >= x_(i') x_(j'), and every predecessor in a tie block is placed first. This gives a total order extending the coordinatewise partial order, so its first k terms form a down-set and still maximize the sum. This handles ties without changing the value. If Schmidt coefficients vanish, zero-valued tied cells are handled by the same extension; they do not affect the objective.

Let l be the number of selected diagonal cells. A down-set contains exactly the full triangular core on these l indices. A selected cell cannot have both indices outside the core, since its diagonal predecessor would then also be selected. The remaining cells are cross edges from the core to fringe columns. If the fringe degrees are d_1 >= d_2 >= ... >= 0, each lies in [0,l], and the cross-incidence matrix C has nested columns. The selected matrix has the form

    B = [ J_l + I_l     C
          C^T           0 ].

The number of selected entries is T_l + e, where e = sum_j d_j. Conversely, each such nested-column shape is a down-set and is an admissible selection. This completes the reduction, including ties and zero Schmidt coefficients.

### 3. The candidate core and its value

Write k = T_r+t. The candidate has an r-vertex core and, when t > 0, one fringe vertex with degree t:

    B_(r,t) = [ J_r + I_r    c
                c^T          0 ],

where c has t ones and r-t zeros. For t=0, B=J_r+I_r, whose largest eigenvalue is r+1.

For t>0, the Perron vector has a common value a on the t attached core vertices, b on the remaining r-t core vertices, and z on the fringe. With s = lambda_max(B_(r,t)), the eigenvalue equations are

    s a = t a + (r-t)b + a + z,
    s b = t a + (r-t)b + b,
    s z = t a.

Eliminating a,b,z gives

    s(s-1)(s-r-1) = t(s-r-1+t).

The same equation follows directly from the Schur complement. The core block is A=J_r+I_r and the fringe incidence vector c has c^T c=1^T c=t. Since s>r+1, the eigenvalue equation gives s=c^T(sI-A)^(-1)c. Using ((s-1)I-J_r)^(-1)=I/(s-1)+J_r/((s-1)(s-r-1)) yields s=t/(s-1)+t^2/((s-1)(s-r-1)), which rearranges to the displayed cubic.

Equivalently, with delta = s-r-1,

    delta[(r+1+delta)(r+delta)-t] = t^2.

The left side is strictly increasing for delta >= 0, is negative after moving t^2 to the left at delta=0, and is positive at delta=1 because t <= r. Hence there is a unique delta in (0,1), so s is the unique root in (r+1,r+2). The value is M_k=s/2.

### 4. Excluding every smaller core

This section proves the weighted-loop extremal claim. No core can have l>r, because T_(r+1)>T_r+t=k. Consider a competing down-set with core l=r-h, where 1 <= h < r. Let

    H = h(h+1)/2,   e = k-T_l = h l + H + t,
    q = H+t,        c0 = h+H.

If its fringe degrees are d_j, define S = sum_j d_j^2. The fringe degrees sum to the full edge count outside the core, e = hl + H + t, not to q. Among nonnegative integer degrees at most l with sum e, convexity gives the packed bound

    S <= l^2 floor(e/l) + (e mod l)^2
       = h l^2 + l^2 floor(q/l) + (q mod l)^2,

where the second form uses e = hl + q. The case analysis below uses this bound.

Suppose the competing graph has spectral radius lambda >= s, with s=r+1+delta. Since s>l+1, the core Schur complement is positive definite. If y is the core part of a Perron vector, then

    ((lambda-1)I_l - J_l)y = (1/lambda) C C^T y.

The inverse identity

    ((lambda-1)I_l-J_l)^(-1)
      = I_l/(lambda-1) + J_l/((lambda-1)(lambda-l-1))

To see the trace step explicitly, set A_lambda=(lambda-1)I_l-J_l. The Schur equation says lambda A_lambda y=CC^T y. Hence lambda is an eigenvalue of the positive semidefinite matrix A_lambda^(-1/2)CC^T A_lambda^(-1/2), and is at most its trace. Since tr(CC^T)=e and 1^TCC^T1=S, the inverse identity and the trace bound on the largest eigenvalue imply

    lambda(lambda-1) <= e + S/(lambda-l-1).

The left side increases in lambda and the right side decreases for lambda>l+1. Thus it suffices to show

    F = (s(s-1)-e)(s-l-1)-S > 0.                 (1)

There is also the simpler norm bound. The smallest eigenvalue of A_lambda is lambda-l-1, so

    lambda <= ||A_lambda^(-1/2)CC^T A_lambda^(-1/2)||
           <= e/(lambda-l-1),

which gives

    lambda(lambda-l-1) <= e.                     (2)

**Case t=0.** Here s=r+1 and e=hl+H. The difference in (2) is

    s(s-l-1)-e = h(r+1) - (h(r-h)+H) = H > 0.

This excludes every smaller core.

**Case t>0 and H >= t.** Again,

    s(s-l-1)-e = H-t + (r+1+h)delta + delta^2 > 0,

so (2) excludes the competitor.

**Case r <= c0+h/2 and H<t.** First, r+1 <= 4H. Set u=t^2/(r+1)^2. The increasing function

    g(x) = x[(r+1+x)(r+x)-t]

satisfies g(u) <= t^2 because

    (2r+1)u+u^2 <= 2t^2/(r+1) <= r+1+t.

The displayed bound follows directly from 0<t<=r: 2t^2/(r+1) <= 2t <= r+1+t. Separately, r+1 <= 4H implies that the quadratic t^2-(r+1)t+(r+1)H is nonnegative: its discriminant is (r+1)(r+1-4H) <= 0. Hence t^2/(r+1) >= t-H. Thus delta >= u, and

    (r+1)delta >= t^2/(r+1) >= t-H.

Indeed, the margin in (2) is H-t+(r+1+h)delta+delta^2, which is at least h delta+delta^2>0.

**Case r > c0+h/2.** Let t0=r-c0. Then 2t0>h. Put a=H/h=(h+1)/2.

For 1 <= t <= t0, q=H+t <= l and the packed bound is S=h l^2+(H+t)^2. Substitution into (1) gives

    F_left = 2Hl+hH-H^2-(h+2H)t+(hr+H)delta+h delta^2.

Implicit differentiation of the cubic gives

    delta' = (2t+delta) /
      ((r+1+delta)(r+delta)-t + delta(2r+1+2delta))
      < (2r-2c0+1)/(r^2+c0).

The bound uses t<=t0 and 0<delta<1. Also,

    (r+a+2)(2r-2c0+1)
      <= 2r^2+3r-(a+2)(2a+1)
      < 3(r^2+c0)
      <= (1+2a)(r^2+c0).

Here c0>=a+1 and a>=1. Consequently

    F_left' = -(h+2H)+(hr+H+2h delta)delta' < 0.

For t >= t0, write u=t-t0. Packing gives S <= h l^2+l^2+u^2, and hence

    F >= F_right
      = 2Hl+h(H-t)+t^2-l^2-(t-t0)^2+(hr+H)delta+h delta^2.

Since 2t0-h>0 and delta increases with t, F_right increases. Both expressions agree at t0. Therefore every value in this case is bounded below by their common value at t0.

At t0, direct substitution gives

    F(t0)=h[delta^2+(r+a)delta-r+B0],  B0=c0^2/h=h(1+a)^2.

If r<=B0 this is positive. Otherwise let x>0 solve

    x^2+(r+a)x=r-B0.

The cubic function g above satisfies the exact identity

    t0^2-g(x)
      = r[B0+a-1-2c0] + B0 a
        - x[c0-B0-a+a^2] > 0.

Indeed, B0+a-1-2c0 = h(a^2-1)+a-1 >= 0, while

    c0-B0-a+a^2 = a[(a-1)-h(1+a)] < 0.

Thus delta>x, and F(t0)>0. This proves (1) for every smaller core.

The finite integer certificates in `scripts/verify_theorem.py` evaluate F at a rational lower bracket for delta, with S packed on the full sum e = hl + H + t as above. For r <= 250 they check all 5,208,250 smaller-core cases (1 <= t <= r, 1 <= h < r) and find every certified lower bound positive. The smallest certified rational lower bound is approximately 0.023718376793, at (r,t,h) = (250,248,1); its exact rational value is recorded in `results/strict_certificates.json`. An earlier version of the checker packed S on q = H + t only, which certifies a weaker inequality; its reported minimum is superseded. These finite checks support, but do not replace, the analytic argument above.

For l=r, we have e=t and S<=t^2, with equality only when all t edges lie in one fringe column. The candidate cubic gives

    (s(s-1)-t)(s-r-1)=t^2.

Therefore F>=0, with equality only for the one-fringe candidate. The extremal shape and value in part 1 follow.

### 5. Middle and tail ranges

The sum of all nonnegative eigenvalues of the pure partial transpose is

    (1 + (sum_i x_i)^2)/2 <= (d+1)/2,

by Cauchy-Schwarz. The largest k sum cannot exceed this quantity while k is no larger than the count of nonnegative eigenvalues, D-d(d-1)/2. A maximally entangled state of Schmidt rank d has each Schmidt coefficient 1/sqrt(d) and attains (d+1)/2 as soon as all T_d positive eigenvalues are included. Zeros can then be included at no cost through the full nonnegative count. This proves part 2.

For k>D-d(d-1)/2, set q=D-k. The top k sum equals the trace 1 minus the sum of the q smallest (most negative) eigenvalues:

    sum of top k eigenvalues = 1 + sum of q largest values x_i x_j, i<j.

The maximization of this final sum is exactly N_q. By the pure-state Ky Fan negativity reduction, it is half the maximal spectral radius of a simple loopless graph with q edges. Rowlinson's theorem says that, when q=binom(a,2)+b with 0<=b<a, the extremal graph is a clique on a vertices plus one spike joined to b clique vertices. Jiang, Qiu, and Yu give the resulting exact cubic for this quantum quantity. This proves part 3 and identifies the overlap with prior work.

At q=binom(d,2), the full negative tail is maximized by the uniform Schmidt vector and N_q=(d-1)/2, so the high-range expression agrees with the plateau endpoint.

### 6. Two-level spectra and APPT

Let Q be an orthogonal projector of rank k and 0<=beta<=1. Define

    rho = (I-beta Q)/(D-beta k).

This is a density matrix with one eigenvalue on ran(Q) and another on its orthogonal complement. The partial transpose is

    rho^Gamma = (I-beta Q^Gamma)/(D-beta k).

For any normalized pure vector phi,

    lambda_max(Q^Gamma)
      = max_phi Tr(Q (|phi><phi|)^Gamma).

Maximizing first over Q and then over phi, Ky Fan's variational principle gives

    max_rank-k Q lambda_max(Q^Gamma) = M_k.

The maximum is attained by choosing Q onto the k largest eigenvectors of the partial transpose of an extremizing pure state. Hence

    min_rank-k Q lambda_min(rho^Gamma)
      = (1-beta M_k)/(D-beta k).

All rank-k Q are global-unitary conjugates of one another for this two-level spectrum. Therefore rho is APPT if and only if beta<=1/M_k. This is a PPT statement after every global unitary, not a separability statement.

**Claim label: Exact, two-level spectra only.** The equivalence APPT <=> beta<=1/M_k is an exact boundary for spectra with at most two distinct eigenvalues, in every dimension m x n. It is not an APPT boundary for spectra with three or more distinct eigenvalues. For such spectra, Section 7 gives only necessary one-coordinate conditions; see also Section 9.

### 7. Sharp APPT head-sum envelope

Let rho be any APPT state with ordered eigenvalues lambda_1>=...>=lambda_D>=0. Fix j and put k=D-j. Let A=sum_(i=1)^j lambda_i. Average the spectrum over permutations within the first j positions and within the last k positions. APPT is convex and invariant under global unitary conjugation, so the averaged two-level spectrum remains APPT and has the same head sum A. It has the form from Section 6 with

    beta = 1 - j(1-A)/(kA).

The exact threshold beta<=1/M_k implies

    A <= Lambda_j := j M_k/(D M_k-k).            (3)

The denominator is positive because M_k>=1 (a product pure state gives top-k sum 1) and k<D. Equality is attained by the boundary spectrum with beta=1/M_k, namely

    lambda_1=...=lambda_j = 1/(D-k/M_k),
    lambda_(j+1)=...=lambda_D = (1-1/M_k)/(D-k/M_k).

Thus (3) is the sharp maximum of the sum of the j largest eigenvalues over APPT states. It is a one-coordinate envelope: the proof does not assert that one state attains every Lambda_j simultaneously, nor that these inequalities characterize APPT membership.

### 8. Two-qutrit check against known results

For D=9 and d=3, the formula gives the following APPT head-sum maxima. Song and Chen's Corollary 17 proves these same eight maxima and identifies the extremizers; the table is a reproduction and consistency check, not a novelty claim.

| j | k=9-j | M_k | Lambda_j | Known extremizer spectrum |
|---:|---:|---|---|---|
| 1 | 8 | 3/2 | 3/11 | (3,1^8)/11 |
| 2 | 7 | 1+1/sqrt(2) | 2(1+sqrt(2))/(9+2sqrt(2)) | ((1+sqrt(2))^2,1^7)/(9+2sqrt(2)) |
| 3 | 6 | 2 | 1/2 | (2^3,1^6)/12 |
| 4 | 5 | (3+sqrt(17))/4 | (5+sqrt(17))/(10+sqrt(17)) | (((5+sqrt(17))/4)^4,1^5)/(10+sqrt(17)) |
| 5 | 4 | s_4/2 | 5x/(5x+4) | (x^5,1^4)/(5x+4) |
| 6 | 3 | 3/2 | 6/7 | (3^6,1^3)/21 |
| 7 | 2 | (1+sqrt(2))/2 | 7(3+2sqrt(2))/(23+14sqrt(2)) | ((3+2sqrt(2))^7,1^2)/(23+14sqrt(2)) |
| 8 | 1 | 1 | 1 | (1^8,0)/8 |

Here s_4 is the unique root in (3,4) of s(s-1)(s-3)=s-2, and x is the real root greater than 2 of x^3-x^2-5x+1=0. Exponents in the spectrum column denote multiplicity. Exact substitution verifies the equality between the two parameterizations in rows j=2,4,5,7.

### 9. Interpretation, limitations, and open checks

The theorem concerns an extremal spectral sum, not a computational protocol. It does not imply a speedup for a quantum algorithm. The exact APPT threshold of Section 6 is stated for two-level spectra only. The APPT corollaries do not settle absolute separability; in dimensions above the low-dimensional equivalence cases, PPT and separability differ. The head-sum bound is necessary and sharp in each coordinate but is not a full APPT membership characterization.

**Relation to Tran's disproof of the AKW conjecture.** Ahiable, Kothakonda, and Winter [5] conjectured that the maximum purity of APPT spectra equals the maximum over their linear inner polytope. Tran [6] addresses this conjecture in two ways. Theorem A of [6] proves that the conjectured central value is the exact APPT purity maximum for m x n systems with n >= m >= 3 and n >= 2m^2-4 (m even) or n >= 2m^2-m-4 (m odd), with a unique maximizing ordered spectrum. The proof uses an outer polytope defined by two head-tail inequalities. Theorem B of [6] gives, for every m >= 10 and n in {4m-2, 4m}, an explicit full-rank APPT boundary spectrum whose purity strictly exceeds the inner-polytope maximum, so the conjecture fails in both of its branches. Those counterexample spectra have three distinct eigenvalues.

The present paper does not address purity maxima. The two-level slice of Section 6 contains no spectrum with three distinct eigenvalues, so its exact threshold cannot see Tran's counterexamples and neither confirms nor contradicts Theorem B. The head-sum envelope (3) is a necessary condition, valid for every APPT spectrum, including Tran's boundary spectra. It cannot detect or locate those spectra, because it is not a membership test. We have not compared (3) with Tran's head-tail family, and we make no claim about which constraint is stronger. Spectra with three or more distinct eigenvalues remain outside the exact part of this paper's APPT results.

The loopless tail formula and the two-qutrit head-sum cases are known. The arbitrary-dimensional loop-weight-2 core/fringe theorem is the proposed contribution. The graph problem is the fixed-edge extremum for simple pseudographs with at most one loop per vertex, where each loop contributes 2 to the adjacency diagonal. The literature includes fixed-degree pseudograph extremizers, bounds for looped graphs, and fixed-one 0-1 matrix results, but the focused review found no exact statement for this constraint class. A final priority determination requires a broader expert search. No Lean proof is supplied; machine verification is not claimed.

### References

[1] R. Hildebrand, "Positive partial transpose from spectra," *Physical Review A* 76, 052325 (2007), arXiv:quant-ph/0502170v1, https://arxiv.org/abs/quant-ph/0502170.

[2] Z. Song and L. Chen, “Extreme points of sets of absolutely separable and positive partial transpose states,” *Physical Review A* 112, 022409 (2025), https://doi.org/10.1103/7pnp-qgrq; arXiv:2409.14347, https://arxiv.org/abs/2409.14347.

[3] W.-J. Jiang, J.-T. Qiu, and X.-D. Yu, “Spectral bounds for the partial transpose,” arXiv:2609.06617v1 (2026), especially Sec. III, Theorem 1, https://arxiv.org/abs/2609.06617.

[4] P. Rowlinson, "On the maximal index of graphs with a prescribed number of edges," *Linear Algebra and its Applications* 110 (1988), 43-53, https://doi.org/10.1016/0024-3795(83)90131-3.

[5] J. Ahiable, N. B. T. Kothakonda, and A. Winter, “The geometry of absolute separability and other convex matrix properties from spectrum,” arXiv:2608.03390v2 (2026), https://arxiv.org/abs/2608.03390.

[6] A. T. Tran, “Purity maxima, absolute separability, and spectral volumes of absolutely PPT states,” arXiv:2611.01492v1 (2026), https://arxiv.org/abs/2611.01492.

[7] J. Abellanet-Vidal, G. Muller-Rigat, A. Rico, and A. Sanpera, “Bounding the entanglement of a state from its spectrum,” *Quantum* 10, 2260 (2026), https://doi.org/10.22331/q-2026-11-06-2260; arXiv:2604.02420v4.

[8] M. Liu and B. Liu, "The majorization theorem of extremal pseudographs," *Linear Algebra and its Applications* 459 (2014), 13-22, https://doi.org/10.1016/j.laa.2014.06.043.

[9] S. S. Shetty and A. Bhat K., "Degree based energy and spectral radius of a graph with self-loops," *AKCE International Journal of Graphs and Combinatorics* 21 (2024), 181-188, https://doi.org/10.1080/09728600.2024.2315516.

[10] S. Friedland, "The maximal eigenvalue of 0-1 matrices with prescribed number of ones," *Linear Algebra and its Applications* 69 (1985), 33-69, https://doi.org/10.1016/0024-3795(85)90068-0.

[11] Y.-J. Cheng and C.-W. Weng, "A matrix realization of spectral bounds," *Journal of Combinatorial Theory, Series B* (2025), https://doi.org/10.1016/j.jctb.2025.04.006.
