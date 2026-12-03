from __future__ import annotations

import math
import sys
from pathlib import Path
import unittest
import numpy as np
import sympy as sp

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from hildebrand import is_appt_spectrum, hildebrand_matrices
from symbolic_checks import run_symbolic_checks
from verify_theorem import (
    cubic_num, enumerate_small_shapes, graph_matrix, root_bracket_delta,
)


def partial_transpose(rho, m, n):
    return rho.reshape(m, n, m, n).transpose(0, 3, 2, 1).reshape(m * n, m * n)


def pure_projector_pt(schmidt, m, n):
    d = len(schmidt)
    vec = np.zeros(m * n, dtype=complex)
    for i, x in enumerate(schmidt):
        vec[i * n + i] = x
    return partial_transpose(np.outer(vec, vec.conj()), m, n)


def candidate_schmidt(d, D, k):
    Td = d * (d + 1) // 2
    neg = d * (d - 1) // 2
    if k <= Td:
        r = 1
        while (r + 1) * (r + 2) // 2 <= k:
            r += 1
        t = k - r * (r + 1) // 2
        deg = (t,) if t else ()
        A = graph_matrix(r, deg)
        vals, vecs = np.linalg.eigh(A)
        x = np.abs(vecs[:, -1])
        x /= np.linalg.norm(x)
        return np.pad(x, (0, d - len(x)))
    if k <= D - neg:
        return np.ones(d) / math.sqrt(d)
    q = D - k
    a = 1
    while (a + 1) * a // 2 <= q:
        a += 1
    b = q - a * (a - 1) // 2
    A = np.zeros((a + (1 if b else 0),) * 2)
    if a:
        A[:a, :a] = 1.0
        np.fill_diagonal(A, 0.0)
    if b:
        A[:b, a] = 1.0
        A[a, :b] = 1.0
    vals, vecs = np.linalg.eigh(A)
    x = np.abs(vecs[:, -1])
    x /= np.linalg.norm(x)
    return np.pad(x, (0, d - len(x)))


def candidate_M(d, D, k):
    x = candidate_schmidt(d, D, k)
    spec = np.sort(np.linalg.eigvalsh(pure_projector_pt(x, d, D // d)))[::-1]
    return float(spec[:k].sum())


def downset_cells(d, k):
    cells = []
    for l in range(1, d + 1):
        core = l * (l + 1) // 2
        e = k - core
        if e < 0:
            continue
        degree_lists = [()] if e == 0 else [
            p for p in __import__("verify_theorem").partitions(e, l)
            if len(p) <= d - l
        ]
        for degrees in degree_lists:
            chosen = [(i, j) for i in range(l) for j in range(i, l)]
            for col, degree in enumerate(degrees):
                j = l + col
                chosen.extend((i, j) for i in range(degree))
            if len(chosen) == k:
                cells.append(chosen)
    return cells


def two_qutrit_spectra():
    root5 = float([z for z in sp.nroots(sp.Symbol("x")**3 - sp.Symbol("x")**2 - 5*sp.Symbol("x") + 1)
                  if abs(sp.im(z)) < 1e-12 and float(sp.re(z)) > 2][0])
    rt2, rt17 = math.sqrt(2), math.sqrt(17)
    return [
        np.array([3] + [1] * 8, float) / 11,
        np.array([1 + rt2] * 2 + [1] * 7, float) / (9 + 2 * rt2),
        np.array([2] * 3 + [1] * 6, float) / 12,
        np.array([(5 + rt17) / 4] * 4 + [1] * 5, float) / (10 + rt17),
        np.array([root5] * 5 + [1] * 4, float) / (5 * root5 + 4),
        np.array([3] * 6 + [1] * 3, float) / 21,
        np.array([3 + 2 * rt2] * 7 + [1] * 2, float) / (23 + 14 * rt2),
        np.array([1] * 8 + [0], float) / 8,
    ]


class PackageTests(unittest.TestCase):
    def test_exact_symbolic_identities(self):
        result = run_symbolic_checks()
        self.assertEqual(result["status"], "PASS")
        self.assertTrue(all(result["checks"].values()))

    def test_integer_cubic_brackets(self):
        for r in range(1, 15):
            for t in range(1, r + 1):
                u, B, _ = root_bracket_delta(r, t, 40)
                self.assertLessEqual(cubic_num(u, B, r, t), 0)
                self.assertGreater(cubic_num(u + 1, B, r, t), 0)

    def test_all_small_downsets(self):
        result = enumerate_small_shapes(14)
        self.assertEqual(result["max_k"], 14)
        self.assertGreater(result["downsets_checked"], 14)
        self.assertLess(result["max_abs_eigenvalue_gap"], 2e-9)

    def test_partial_transpose_spectrum(self):
        rng = np.random.default_rng(20261203)
        for m, n in [(2, 3), (3, 3), (2, 4)]:
            d = min(m, n)
            x = np.sort(rng.random(d))[::-1]
            x /= np.linalg.norm(x)
            direct = np.linalg.eigvalsh(pure_projector_pt(x, m, n))
            expected = [v for a in x for v in [a * a]]
            expected += [z for i in range(d) for j in range(i + 1, d)
                         for z in [x[i] * x[j], -x[i] * x[j]]]
            expected += [0.0] * (m * n - d * d)
            self.assertTrue(np.allclose(direct, np.sort(expected), atol=1e-10))

    def test_ties_and_zero_schmidt_coefficients_have_downset_representatives(self):
        import itertools
        for d in range(2, 5):
            values = list(itertools.combinations_with_replacement(range(4), d))
            for weak in values:
                x = np.array(weak[::-1], dtype=float)
                if not np.any(x):
                    continue
                all_terms = sorted((x[i] * x[j] for i in range(d) for j in range(i, d)), reverse=True)
                for k in range(1, d * (d + 1) // 2 + 1):
                    target = sum(all_terms[:k])
                    best_downset = max(
                        (sum(x[i] * x[j] for i, j in shape) for shape in downset_cells(d, k)),
                        default=-1.0,
                    )
                    self.assertAlmostEqual(target, best_downset, delta=1e-12)

    def test_hildebrand_two_qutrit_values(self):
        spectra = two_qutrit_spectra()
        for j, spectrum in enumerate(spectra, start=1):
            with self.subTest(j=j):
                self.assertTrue(is_appt_spectrum(spectrum, 3, 3))
                self.assertGreater(len(list(hildebrand_matrices(spectrum, 3, 3))), 0)
        self.assertFalse(is_appt_spectrum(np.array([1.0] + [0.0] * 8), 3, 3))

    def test_hildebrand_qubit_criterion(self):
        # For 2 x n, Hildebrand reduces to lambda_1 <= lambda_(D-1)+2 sqrt(lambda_(D-2)lambda_D).
        good = np.array([0.30, 0.20, 0.18, 0.12, 0.10, 0.10])
        bad = np.array([0.60, 0.10, 0.10, 0.08, 0.07, 0.05])
        for spectrum in (good, bad):
            rhs = spectrum[-2] + 2 * math.sqrt(spectrum[-3] * spectrum[-1])
            self.assertEqual(is_appt_spectrum(spectrum, 2, 3), spectrum[0] <= rhs + 1e-10)

    def test_extremizing_projectors_in_3_by_3(self):
        rng = np.random.default_rng(113)
        d, D = 3, 9
        for k in range(1, D):
            x = candidate_schmidt(d, D, k)
            Ppt = pure_projector_pt(x, d, d)
            vals, vecs = np.linalg.eigh(Ppt)
            Q = vecs[:, -k:] @ vecs[:, -k:].conj().T
            M = float(np.sort(vals)[-k:].sum())
            beta = 1.0 / M
            rho = (np.eye(D) - beta * Q) / (D - beta * k)
            mineig = np.linalg.eigvalsh(partial_transpose(rho, d, d))[0]
            self.assertAlmostEqual(mineig, 0.0, delta=3e-9)
            self.assertTrue(is_appt_spectrum(np.linalg.eigvalsh(rho), d, d))
            for _ in range(3):
                Z = rng.normal(size=(D, k)) + 1j * rng.normal(size=(D, k))
                U, _ = np.linalg.qr(Z)
                Qr = U @ U.conj().T
                rhor = (np.eye(D) - beta * Qr) / (D - beta * k)
                self.assertGreaterEqual(np.linalg.eigvalsh(partial_transpose(rhor, d, d))[0], -3e-9)
            if beta < 1 - 1e-10:
                beta_above = min(1.0, beta + 0.01)
                rho_above = (np.eye(D) - beta_above * Q) / (D - beta_above * k)
                self.assertLess(np.linalg.eigvalsh(partial_transpose(rho_above, d, d))[0], 0.0)

    def test_random_mixed_density_spectra_against_hildebrand(self):
        rng = np.random.default_rng(20261204)
        checked = 0
        for m, n in [(2, 2), (2, 3), (3, 3)]:
            D = m * n
            for _ in range(5):
                Z = rng.normal(size=(D, D)) + 1j * rng.normal(size=(D, D))
                rho = Z @ Z.conj().T
                rho /= np.trace(rho)
                eigenvalues = np.linalg.eigvalsh(rho)
                appt = is_appt_spectrum(eigenvalues, m, n)
                for _ in range(3):
                    W = rng.normal(size=(D, D)) + 1j * rng.normal(size=(D, D))
                    U, _ = np.linalg.qr(W)
                    conjugate = U @ np.diag(eigenvalues) @ U.conj().T
                    pt_min = np.linalg.eigvalsh(partial_transpose(conjugate, m, n))[0]
                    if appt:
                        self.assertGreaterEqual(pt_min, -5e-9)
                    checked += 1
        self.assertEqual(checked, 45)

    def test_two_qutrit_head_sums_match_published_extremizers(self):
        spectra = two_qutrit_spectra()
        heads = [sum(s[:j]) for j, s in enumerate(spectra, start=1)]
        d, D = 3, 9
        formula = []
        for j in range(1, 9):
            k = D - j
            M = candidate_M(d, D, k)
            formula.append(j * M / (D * M - k))
        self.assertTrue(np.allclose(heads, formula, atol=2e-9))


if __name__ == "__main__":
    unittest.main()

