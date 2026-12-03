"""Exact SymPy checks of the key polynomial identities in the proof."""
from __future__ import annotations

import json
from pathlib import Path
import sympy as sp


def _zero_remainder(expr, relation, variable):
    numerator = sp.together(expr).as_numer_denom()[0]
    return sp.rem(sp.Poly(numerator, variable), sp.Poly(relation, variable)).is_zero


def run_symbolic_checks():
    r, h, t, delta, x = sp.symbols("r h t delta x")
    s = r + 1 + delta
    candidate_cubic = sp.expand(
        s * (s - 1) * (s - r - 1) - t * (s - r - 1 + t)
    )
    delta_cubic = sp.expand(
        delta * ((r + 1 + delta) * (r + delta) - t) - t**2
    )

    l = r - h
    H = h * (h + 1) / 2
    e = h * l + H + t
    S_left = h * l**2 + (H + t)**2
    F_left = sp.expand((s * (s - 1) - e) * (s - l - 1) - S_left)
    F_left_claim = sp.expand(
        2 * H * l + h * H - H**2 - (h + 2 * H) * t
        + (h * r + H) * delta + h * delta**2
    )

    a = (h + 1) / 2
    c = h + H
    t0 = r - c
    B0 = c**2 / h
    e0 = h * l + H + t0
    S0 = (h + 1) * l**2
    F0 = sp.expand((s * (s - 1) - e0) * (s - l - 1) - S0)
    F0_claim = sp.expand(h * (delta**2 + (r + a) * delta - r + B0))
    cubic_t0 = delta * ((r + 1 + delta) * (r + delta) - t0) - t0**2

    x_relation = x**2 + (r + a) * x - (r - B0)
    identity_lhs = t0**2 - x * ((r + 1 + x) * (r + x) - t0)
    identity_rhs = (
        r * (B0 + a - 1 - 2 * c) + B0 * a
        - x * (c - B0 - a + a**2)
    )

    g = delta_cubic
    derivative_claim = (2 * t + delta) / (
        (r + 1 + delta) * (r + delta) - t
        + delta * (2 * r + 1 + 2 * delta)
    )
    derivative_actual = -sp.diff(g, t) / sp.diff(g, delta)

    sqrt2, sqrt17, s4 = sp.sqrt(2), sp.sqrt(17), sp.symbols("s4")
    qutrit_M = [
        sp.Rational(3, 2), 1 + 1 / sqrt2, sp.Integer(2),
        (3 + sqrt17) / 4, s4 / 2, sp.Rational(3, 2),
        (1 + sqrt2) / 2, sp.Integer(1),
    ]
    qutrit_known = [
        sp.Rational(3, 11),
        2 * (1 + sqrt2) / (9 + 2 * sqrt2),
        sp.Rational(1, 2),
        (5 + sqrt17) / (10 + sqrt17),
        5 * x / (5 * x + 4),
        sp.Rational(6, 7),
        7 * (3 + 2 * sqrt2) / (23 + 14 * sqrt2),
        sp.Integer(1),
    ]
    qutrit_calculated = [
        sp.simplify((j * qutrit_M[j - 1]) / (9 * qutrit_M[j - 1] - (9 - j)))
        for j in range(1, 9)
    ]
    qutrit_rows_1_to_4_and_6_to_8 = all(
        sp.simplify(qutrit_calculated[j - 1] - qutrit_known[j - 1]) == 0
        for j in (1, 2, 3, 4, 6, 7, 8)
    )
    s4_poly = s4 * (s4 - 1) * (s4 - 3) - (s4 - 2)
    x_from_s4 = s4 / (s4 - 2)
    x_poly_after_substitution = sp.together(
        x_from_s4**3 - x_from_s4**2 - 5 * x_from_s4 + 1
    ).as_numer_denom()[0]
    x_root_relation = sp.rem(
        sp.Poly(x_poly_after_substitution, s4), sp.Poly(s4_poly, s4)
    ).is_zero
    qutrit_row5_relation = sp.simplify(
        qutrit_calculated[4] - 5 * x_from_s4 / (5 * x_from_s4 + 4)
    ) == 0

    checks = {
        "original_cubic_equals_delta_cubic": sp.simplify(candidate_cubic - delta_cubic) == 0,
        "F_left_identity_modulo_candidate_cubic": _zero_remainder(F_left - F_left_claim, delta_cubic, delta),
        "F_t0_identity_modulo_candidate_cubic": _zero_remainder(F0 - F0_claim, cubic_t0, delta),
        "t0_comparison_identity_modulo_x_equation": _zero_remainder(
            identity_lhs - identity_rhs, x_relation, x
        ),
        "implicit_derivative_formula": sp.simplify(derivative_actual - derivative_claim) == 0,
        "published_qutrit_head_formulas_rows_1_to_4_and_6_to_8": qutrit_rows_1_to_4_and_6_to_8,
        "qutrit_row5_cubic_root_relation": x_root_relation and qutrit_row5_relation,
    }
    if not all(checks.values()):
        failed = [name for name, passed in checks.items() if not passed]
        raise AssertionError(f"Failed symbolic identity checks: {failed}")
    return {"status": "PASS", "engine": f"SymPy {sp.__version__}", "checks": checks}


if __name__ == "__main__":
    result = run_symbolic_checks()
    destination = Path(__file__).resolve().parents[1] / "results" / "symbolic_checks.json"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2, sort_keys=True))
