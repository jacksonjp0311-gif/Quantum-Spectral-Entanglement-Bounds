# Hybrid exact APPT spectral classifier

Supplement to the Quantum Spectral Entanglement Bounds research by James Paul Jackson. This is a computational implementation of established criteria and the repository's existing conservative graph screen, not a new APPT characterization.

## Scope and use

Run `python tools/hybrid_appt.py --self-test` (standard-library Python). For a JSON input with dimensions `m`, `n` and descending normalized `eigenvalues` as rational strings:

```json
{"m":3,"n":3,"eigenvalues":["124/773","122/773","120/773","104/773","97/773","68/773","54/773","42/773","42/773"]}
```

`python tools/hybrid_appt.py spectrum.json --noise-bits 24`

For smaller subsystem dimension 2 or 3, the classifier returns exact APPT or NON_APPT with all principal minors as rational certificates. Beyond dimension 3, it uses the existing one-sided graph screen: NON_APPT or INCONCLUSIVE. A positive APPT result is not a general absolute-separability certificate. Inputs must be exact normalized rational spectra; no floating-point rounding is silently accepted.

## Mathematical basis

Hildebrand, *Positive partial transpose from spectra*, Phys. Rev. A 76, 052325 (2007), [arXiv](https://arxiv.org/abs/quant-ph/0502170), Corollaries 2 and 4, Eq. (5), supplies the complete LMI criteria for qubit–qudit and qutrit–qudit systems. A real symmetric matrix is positive semidefinite exactly when all principal minors are nonnegative. For a 3×3 matrix this requires seven determinants per LMI. Both matrices must pass. All determinants here use rational arithmetic.

For global white noise admixture t, the spectrum becomes (1−t)λ+t I/D (componentwise t/D), with D=mn. Each LMI becomes H(t)=(1−t)H(0)+(2t/D)I. Its eigenvalues are affine in t; the APPT set along this line is a closed interval ending at 1. Exact bisection therefore certifies the transition with dyadic endpoints, and its width is at most 2^−bits. If already APPT, the threshold is exactly zero. This calculation is for global mixing only, not independent local depolarizing channels.

## Verified examples

The original graph-screen miss is the spectrum (124,122,120,104,97,68,54,42,42)/773. Its first LMI determinant is −74668/773³; the second determinant is +47804/773³. The Schmidt vector proportional to (3,2,1) supplies the direct witness −1/5411. The exact global-noise bracket is [182173/16777216, 182174/16777216], approximately 1.085835695% to 1.085841656%. The lower endpoint is NON_APPT, the upper APPT.

Neither LMI is redundant: spectra (195,190,173,164,161,154,127,116,16)/1296 and (100,93,91,86,74,65,59,31,24)/623 pass only the first and only the second respectively. Their unnormalized determinant pairs are (216888,−160788) and (−16756,10472), with all proper principal minors positive.

## Reproducibility

The self-test checks pure and uniform spectra, dimension boundaries, exact input validation, both one-matrix counterexamples, the graph miss and certified threshold. It also compares 4,800 synthetic spectra over six dimension pairs against independently written closed-form integer inequalities using seed 20261206. All passed. The unchanged root-free screen self-test passed its 40,796 sampled root comparisons. These are finite software checks, not a substitute for Hildebrand's proof. No runtime speedup or worldwide novelty is claimed. The existing paper and release archives remain unchanged; this is a separate source supplement.
