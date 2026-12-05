# Root-free APPT spectral screening

James Paul Jackson · December 5, 2026 · companion utility to the existing preprint.

## Guarantee and limitation

Let D=mn, d=min(m,n), and let A be the sum of the largest j eigenvalues of an ordered normalized spectrum. Set k=D-j and beta=1-j(1-A)/(kA). If the spectrum is APPT, averaging the head and tail separately preserves APPT by convexity and unitary invariance. By Ky Fan's principle this averaged two-level spectrum requires beta M_k <= 1, where M_k is defined in the white paper.

Crucially, it suffices to use **any valid pure-state graph witness** giving a lower bound L_k <= M_k. Therefore beta L_k>1 certifies non-APPT even if the proposed weighted-loop extremality theorem remains under review. A non-rejection is INCONCLUSIVE, never a full APPT certificate or an absolute-separability result.

## Integer tests

Write beta=b/a in lowest terms, b>=0 and a>0. If b=0 there is no rejection.

Positive range k<=d(d+1)/2: write k=r(r+1)/2+t, 0<=t<=r. The complete core with one fringe of degree t has largest eigenvalue s satisfying s(s-1)(s-r-1)=t(s-r-1+t), with s=r+1 for t=0 and r+1<s<r+2 otherwise. Its witness value is s/2. For t>0 set x=2a. If x<=(r+1)b reject; if x>=(r+2)b do not reject. In the intermediate interval reject precisely when

    x(x-b)(x-(r+1)b) - t b^2(x-(r+1-t)b) < 0.

This is the cubic residual at x/b multiplied by b^3. The residual is strictly increasing for s>=r+1. For t=0 just compare x<(r+1)b.

Middle plateau: the maximally entangled pure state gives L_k=(d+1)/2; reject when (d+1)b>2a.

Negative tail: q=D-k=r(r-1)/2+t, 0<=t<r. Use the known loopless clique-plus-fringe witness (Rowlinson 1988; Jiang, Qiu and Yu, arXiv:2609.06617, credited in the white paper). The adjacency spectral radius s satisfies s(s+1)(s-r+1)=t(s-r+1+t). The largest eigenvalue is r-1 for t=0, or in (r-1,r) otherwise, by strict monotonicity of the residual there. The witness value is 1+s/2. Set x=2a-2b. For t=0 compare x<(r-1)b. Otherwise reject when x<=(r-1)b, do not reject when x>=rb, and in the intermediate interval reject precisely when

    x(x+b)(x-(r-1)b) - t b^2(x-(r-1-t)b) < 0.

All comparisons are exact integer signs, including equality. No numerical cubic solve or floating eigenvalue computation is required in screening. The test checks each head coordinate; rational bit complexity grows with input precision. No speedup relative to a full Hildebrand test has been measured.

## Run

```bash
python tools/root_free_appt.py --self-test
python tools/root_free_appt.py spectrum.json
```

Example spectrum.json:

```json
{"m":3,"n":3,"eigenvalues":["7/45","7/45","7/45","7/45","7/45","1/18","1/18","1/18","1/18"]}
```

The result is NON_APPT with j=5, k=4, head sum 7/9, beta=9/14. The other coordinates are not needed for that certificate. Inputs must be descending, nonnegative, and exactly normalized. Decimal or fraction strings preserve exact input values; floating point inputs are rejected.

## Verification

Standard-library Python self-test completed 40,796 sampled root comparisons (20,600 positive and 20,196 tail), along with exact boundary, maximally mixed, pure-state and example checks. Independent CLI/function smoke rejected the example and invalid normalization. Root comparisons are numerical regression checks, not proofs of graph extremality. The derivation above is a direct algebraic corollary of valid graph witnesses; worldwide priority and the underlying extremal theorem remain open to specialist review. No historical proof or evidence was modified.
