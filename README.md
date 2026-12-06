# Sharp Spectral Bounds for Quantum Entanglement: A Weighted-Graph Extremal Theorem

> **Public research preprint (v1.0.0).** Published with author approval for independent specialist review. Worldwide priority and formal verification remain HOLD. Historical local-release statements below record the original audit, not the current publication status. Original ZIP SHA-256: 3beaa1cb21c9073eef330d2a115a4b66e9e12a92c60e9b694c8cf1bf1eaa2ad7.


**Research package v1.0.0**  
**Author:** James Paul Jackson  
**Audit date:** 3 December 2026  
**Release state:** Local research release; awaiting human review

This package audits an exact maximum for sums of the largest eigenvalues of the partial transpose of a bipartite pure state. The proof turns the optimization into a finite extremal problem for a symmetric matrix with diagonal weight 2 and off-diagonal weight 1. The maximizing shape is a complete core with one partially attached fringe vertex. The negative-spectrum tail is the already-known loopless Rowlinson graph problem.

The central theorem is proved in the paper included here. Independent code supplies exact integer root brackets and strict exclusion certificates, exhaustive small-shape comparisons, Hildebrand criterion checks, and explicit projector constructions. Numerical evidence is supporting evidence only; it is not a substitute for the analytic proof.

## Main result

Let D = mn and d = min(m,n) >= 2. For 1 <= k < D, define

    M_k = max_{||psi||=1} sum of the k largest eigenvalues of (|psi><psi|)^Gamma.

For k <= T_d = d(d+1)/2, write k = T_r + t with 0 <= t <= r. If t = 0, set s = r+1. If t > 0, let s be the unique root in (r+1,r+2) of

    s(s-1)(s-r-1) = t(s-r-1+t).

Then M_k = s/2. The maximizing Schmidt vector is the normalized Perron vector of the matrix with a loop-weight-2 complete core on r vertices and one fringe vertex joined to t core vertices. For T_d <= k <= D - d(d-1)/2, M_k = (d+1)/2. For larger k, M_k = 1 + N_(D-k), where N_q is the known maximum sum of the q largest negative-eigenvalue magnitudes.

The package proves the pure-state statement and derives two consequences for two-level spectra and APPT head sums. It does not solve absolute separability, characterize every APPT spectrum, or imply a general quantum-computing speedup.

## Package map

| Path | Contents |
| --- | --- |
| whitepaper.md | Editable mathematical source |
| whitepaper.docx | Editable formatted paper |
| whitepaper.pdf | Publication-style reading copy |
| literature.md | Priority, versions, and scope review |
| scripts/verify_theorem.py | Integer root brackets, graph-shape enumeration, strict certificates |
| scripts/symbolic_checks.py | Exact SymPy identity checks for the algebraic proof |
| scripts/hildebrand.py | Independent Hildebrand LMI criterion for d = 2 and d = 3 |
| scripts/build_zip.py | Reproducible package archive builder |
| tests/ | Reproducible numerical and algebraic checks |
| data/two_qutrit_reference.csv | Exact known two-qutrit extremizers and head-sum values |
| results/ | Integer certificates, symbolic checks, and comparison results |
| verification/verification_report.md | Independent gate-by-gate results and limitations |
| graphics/core_fringe.png | Scientific diagram for the README and paper |
| graphics/core_fringe.svg | Editable vector source for the diagram |
| SHA256SUMS.txt | File checksums; this manifest excludes itself |

## Reproduce

Run from the package root with Python 3.12 or later and the dependencies in requirements.txt:

    python -m unittest discover -s tests -v
    python scripts/verify_theorem.py --max-r 250 --bits 80 --max-k 30 --output results/strict_certificates.json
    python scripts/symbolic_checks.py
    python scripts/build_documents.py
    python scripts/make_manifest.py
    python scripts/build_zip.py

The exact certificate run checks the cubic root bracket with integer arithmetic and checks positivity of the rational lower bound for every smaller-core competitor for r <= 250. The small-shape run enumerates every Ferrers down-set in the tested range and compares largest eigenvalues numerically. The test suite does not claim a Lean formalization.

## Validation snapshot

| Gate | Status | Scope |
| --- | --- | --- |
| Analytic derivation | PASS | Proof in Sections 2-5 of the paper; all boundary ranges handled |
| Strict smaller-core exclusion | PASS | Exact integer certificates through r = 250, all 1 <= t <= r and 1 <= h < r |
| Symbolic identities | PASS | Seven exact SymPy checks, including all published two-qutrit head-sum formulas; not formal proof assistant verification |
| Small down-set enumeration | PASS | All 2,034 tested Ferrers degree-list shapes for k <= 30 |
| Pure partial-transpose spectra | PASS | Direct matrix comparison on seeded small cases |
| Projector/APPT threshold | PASS | Explicit equality projectors plus random subspace checks in small dimensions |
| Hildebrand criterion cross-check | PASS | All 8 known two-qutrit extremizers, qubit closed form, and seeded d = 2,3 spectra |
| Mixed-state unitary spot checks | PASS | 15 seeded density matrices, 45 random conjugates |
| Prior-art scope | HOLD | Exact two-qutrit cases and loopless tail are prior results; worldwide novelty clearance remains open |
| Lean proof | HOLD | No machine-checked Lean proof is included |
| General absolute-separability conclusion | OUT OF SCOPE | No such claim is made |

See verification/verification_report.md for exact commands, counts, and assumptions.

## Known prior results and contribution boundary

Song and Chen's *Physical Review A* paper gives the exact maximum of the sum of the k largest eigenvalues for APPT two-qutrit states, for k = 1,...,8 (Corollary 17). This package reproduces all eight values and extremizers. Jiang, Qiu, and Yu prove the all-k pure-state Ky Fan negativity bound by Rowlinson's ordinary loopless extremal graph theorem. Consequently, the tail M_k = 1 + N_(D-k) is not claimed as new. Hildebrand's necessary-and-sufficient APPT LMI criterion is also established prior work.

The candidate contribution is the arbitrary-dimensional top-positive-spectrum formula and its weighted-loop extremal proof. Equivalently, the graph subproblem is the maximum spectral radius of a simple pseudograph with k edges, at most one loop per vertex, and the standard diagonal weight 2 for each loop. The focused literature review found closely related looped-graph, pseudograph, and fixed-one matrix results, but no exact match to this constraint class. This is a qualified priority assessment, not proof of worldwide originality. See literature.md.

## Scope and limitations

- PPT means positivity after one fixed partial transpose. APPT means PPT after every global unitary conjugation.
- APPT is weaker than absolute separability in dimensions where the two sets differ.
- Corollary B gives a sharp envelope for one Ky Fan head sum at a time. It is not a membership test for APPT and does not assert that one spectrum attains every head-sum maximum simultaneously.
- N_q is an already-published loopless-graph extremum.
- The numerical checks cover finite cases only. The general theorem rests on the written proof, not on sampling.
- No claim is made about a general quantum-computing speedup.

## Sources

See literature.md for full records and URLs. Core sources are Hildebrand (2007), Song and Chen (2025), Jiang, Qiu, and Yu (2026 preprint), and Rowlinson (1988).

---

Prepared for independent review and published as a public research preprint at https://github.com/jacksonjp0311-gif/Quantum-Spectral-Entanglement-Bounds. The historical local-release audit above predates that publication.

## Root-free screening supplement (December 5, 2026)

[Exact rational APPT graph-witness screening](ROOT_FREE_SCREENING.md) checks every head-sum coordinate without solving a cubic numerically. Rejection certifies non-APPT; non-rejection is inconclusive. The guarantee uses valid graph witnesses and does not depend on unreviewed extremality. Run `python tools/root_free_appt.py --self-test` (40,796 sampled root comparisons passed). No measured speedup or complete APPT classification is claimed.
