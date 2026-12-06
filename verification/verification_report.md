# Independent verification report

**Package:** Quantum-Spectral-Entanglement-Bounds-v1.0.0  
**Audit cutoff:** 3 December 2026  
**Scope:** Pure-state Ky Fan sums of partial-transpose eigenvalues, the two-level APPT threshold, and the sharp APPT head-sum envelope.

## Gate summary

| Gate | Result | Evidence and limit |
|---|---|---|
| Pure partial-transpose spectrum | PASS | Direct construction agrees with the Schmidt-product spectrum in seeded 2x3, 3x3, and 2x4 cases. |
| Variational graph reduction, ties, and zero coefficients | PASS | Proof in Section 2; exhaustive small integer vectors for d=2,3,4 include ties and zeros and admit objective-preserving down-set representatives. |
| Weighted-loop extremal proof | PASS | Written proof handles the cubic candidate and every smaller-core case; strict exclusions are analytic. This is not a machine-checked formal proof. |
| Symbolic derivation identities | PASS | Seven exact SymPy checks cover the cubic transformation, both branch identities, t0 comparison identity modulo its defining quadratic, implicit derivative, and all eight published two-qutrit head-sum formulas. See `results/symbolic_checks.json`. |
| Integer root bracketing and finite strict certificates | PASS | `scripts/verify_theorem.py --max-r 250 --bits 80` checks 31,375 cubic brackets, 5,208,250 smaller-core numerators, and 31,125 unique t=0 norm margins by integer arithmetic. The checker packs S on the full fringe degree sum e = hl + H + t. The minimum certified rational lower bound is approximately 0.023718376793, at (r,t,h)=(250,248,1); its exact rational certificate is recorded in `results/strict_certificates.json`. This supersedes the earlier artifact minimum, which came from packing S on q = H + t only. |
| Small down-set extremal enumeration | PASS | 2,034 Ferrers degree-list shapes through k=30; largest-eigenvalue comparisons use floating-point linear algebra, with maximum observed gap 0. |
| Two-level APPT threshold projectors | PASS | In 3x3, explicit extremizing projectors attain zero minimum partial-transpose eigenvalue for k=1,...,8; 24 random rank-k projectors satisfy the threshold; supercritical beta cases are tested where beta<1. |
| Hildebrand criterion cross-check | PASS | Independent implementation for d=2,3; all eight known two-qutrit extremizers pass, the pure product spectrum fails APPT, and the d=2,n=3 criterion agrees with its closed form. |
| Random mixed-state/unitary checks | PASS | 15 fixed-seed Ginibre density matrices across 2x2, 2x3, and 3x3; 45 random unitary conjugations checked. For spectra Hildebrand classifies as APPT, each sampled partial transpose is positive within tolerance. Sampling covers only these finite instances. |
| Published two-qutrit head-sum values | PASS | All eight exact cases are reproduced and checked against Corollary 17. They are prior work. The cited arXiv identifier 2409.14347 lists Zhiwei Song and Lin Chen as authors; “Wang and Chen” in the mission is a bibliographic mismatch, corrected in this package. |
| Loopless tail overlap | PASS | Identified as the already-known Rowlinson/Jiang–Qiu–Yu Ky Fan negativity result; no novelty claim is made for it. |
| Priority clearance for arbitrary-dimensional weighted-loop theorem | HOLD | Focused source review found no exact match, but cannot establish worldwide priority. Specialist graph-theory and quantum-information review remains necessary. |
| Lean or other proof assistant verification | HOLD | No machine-checked proof is included. SymPy identities are symbolic algebra checks, not formal theorem proving. |
| Absolute separability or quantum speedup | OUT OF SCOPE | No claim about solving absolute separability, characterizing the full APPT set, or obtaining a general quantum-computing speedup. |

## Reproduction

Run from the package root with Python 3.12+ and `requirements.txt` installed:

```text
python -m unittest discover -s tests -v
python scripts/verify_theorem.py --max-r 250 --bits 80 --max-k 30 --output results/strict_certificates.json
python scripts/symbolic_checks.py
python scripts/build_documents.py
python scripts/make_manifest.py
```

The full test suite passed 10 tests. It checks integer root brackets for r<=14, all enumerated down-sets through k=14, tied and zero Schmidt coefficients for d<=4, direct partial-transpose spectra, APPT projectors, mixed-state spot checks, and the published qutrit cases. The larger certificate command separately verifies the stated finite range through r=250.

## Publication recommendation

**HOLD public submission pending independent specialist review.** The written argument and reproducible checks support the theorem as stated, and the known low-dimensional and loopless results are credited. Before journal submission, ask a graph spectral-extremal specialist to review the smaller-core exclusion and conduct a broader priority search for fixed-cost weighted-loop results. A proof-assistant development is optional further assurance, not completed work in this release.

The result is local and reviewable. No GitHub repository, public release, or remote publication was created.
