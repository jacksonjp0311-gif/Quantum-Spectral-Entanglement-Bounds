"""Finite Hildebrand LMI criterion for local Schmidt dimension 2 or 3.

The implementation follows Theorem 1 of Hildebrand (2005 preprint / PRA 2007).
It enumerates all strict product-order chambers in log-Schmidt coordinates.
For d > 3, use a reviewed implementation of the full criterion instead.
"""
from __future__ import annotations

from itertools import combinations
import numpy as np


def _chamber_rankings(d: int):
    if d == 2:
        pairs = [(0, 0), (0, 1), (1, 1)]
        exponents = [(2,), (1,), (0,)]
    elif d == 3:
        pairs = [(0, 0), (0, 1), (0, 2), (1, 1), (1, 2), (2, 2)]
        # x_1=e^(u+v), x_2=e^v, x_3=1, with u,v>0.
        exponents = [(2, 2), (1, 2), (1, 1), (0, 2), (0, 1), (0, 0)]
    else:
        raise ValueError("This independent Hildebrand implementation supports d=2 or d=3.")

    breaks = set()
    for p, q in combinations(range(len(exponents)), 2):
        da = exponents[p][0] - exponents[q][0]
        db = exponents[p][1] - exponents[q][1] if d == 3 else 0
        if d == 2:
            continue
        if db:
            slope = -da / db
            if slope > 0:
                breaks.add(slope)
    ordered = sorted(breaks)
    samples = []
    if not ordered:
        samples = [1.0]
    else:
        samples.append(ordered[0] / 2)
        samples.extend((left + right) / 2 for left, right in zip(ordered, ordered[1:]))
        samples.append(ordered[-1] + max(1.0, ordered[-1]))

    rankings = set()
    for q in samples:
        values = [a if d == 2 else a + b * q for (a, *rest) in exponents
                  for b in ([0] if d == 2 else [rest[0]])]
        ranking = tuple(sorted(range(len(pairs)), key=lambda z: values[z], reverse=True))
        rankings.add(ranking)
    return pairs, sorted(rankings)


def hildebrand_matrices(eigenvalues, m: int, n: int):
    """Yield Lambda+Lambda^T for every Hildebrand product-order chamber."""
    vals = np.asarray(eigenvalues, dtype=float)
    vals = np.sort(vals)[::-1]
    d = min(m, n)
    D = m * n
    if len(vals) != D:
        raise ValueError("The spectrum length must equal m*n.")
    if np.min(vals) < -1e-12:
        raise ValueError("A state spectrum must be nonnegative.")
    if abs(float(vals.sum()) - 1.0) > 1e-9:
        raise ValueError("A state spectrum must have trace one.")
    pairs, rankings = _chamber_rankings(d)
    offdiag = [p for p in pairs if p[0] < p[1]]
    for ranking in rankings:
        rank_plus = {pairs[index]: rank + 1 for rank, index in enumerate(ranking)}
        off_order = [pairs[index] for index in ranking if pairs[index][0] < pairs[index][1]]
        rank_minus = {pair: rank + 1 for rank, pair in enumerate(off_order)}
        L = np.zeros((d, d), dtype=float)
        for i, j in pairs:
            L[i, j] = vals[D - rank_plus[(i, j)]]
        for i, j in offdiag:
            L[j, i] = -vals[rank_minus[(i, j)] - 1]
        yield L + L.T


def is_appt_spectrum(eigenvalues, m: int, n: int, tol: float = 1e-10) -> bool:
    """Return the exact Hildebrand LMI decision up to the supplied float tolerance."""
    return all(np.linalg.eigvalsh(A)[0] >= -tol for A in hildebrand_matrices(eigenvalues, m, n))


def appt_min_lambda_for_two_level(M_k: float, D: int, k: int, beta: float) -> float:
    """Closed-form minimum eigenvalue for rho=(I-beta Q)/(D-beta k)."""
    return (1.0 - beta * M_k) / (D - beta * k)

