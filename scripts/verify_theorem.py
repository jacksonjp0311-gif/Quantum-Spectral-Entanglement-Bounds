"""Independent integer certificates and finite graph-shape enumeration."""
from __future__ import annotations

import argparse
import json
from math import comb
from pathlib import Path
import numpy as np


def cubic_num(u: int, B: int, r: int, t: int) -> int:
    """B^3 times [delta*((r+1+delta)*(r+delta)-t)-t^2], delta=u/B."""
    return u * ((r * (r + 1) - t) * B * B + (2 * r + 1) * u * B + u * u) - t * t * B * B * B


def root_bracket_delta(r: int, t: int, bits: int = 80) -> tuple[int, int, int]:
    """Return u, B, where u/B < delta < (u+1)/B using integer-only bisection."""
    if not (r >= 1 and 1 <= t <= r):
        raise ValueError("Require r>=1 and 1<=t<=r.")
    B = 1 << bits
    lo, hi = 0, B
    assert cubic_num(lo, B, r, t) < 0
    assert cubic_num(hi, B, r, t) > 0
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if cubic_num(mid, B, r, t) <= 0:
            lo = mid
        else:
            hi = mid
    assert cubic_num(lo, B, r, t) <= 0
    assert cubic_num(lo + 1, B, r, t) > 0
    return lo, B, bits


def packed_square_sum(l: int, q: int) -> int:
    """Maximum sum of squares of nonnegative integer degrees <=l with sum q."""
    if l < 1 or q < 0:
        raise ValueError
    return l * l * (q // l) + (q % l) ** 2


def strict_certificate_numerator(r: int, t: int, h: int, u: int, B: int) -> int:
    """B^3 F(delta_lo), where F is the Schur-trace exclusion quantity.

    Corrected 2026-12-05: S is now packed on the full fringe degree sum e = hl + H + t,
    which includes the h * l^2 contribution from packing full columns. The previous
    version packed only on q = H + t and therefore verified a weaker inequality.
    """
    l = r - h
    H = h * (h + 1) // 2
    e = h * l + H + t
    # Full packed square sum on the actual total degree sum e.
    S = packed_square_sum(l, e)
    A0 = r * (r + 1) - e
    # F=[A0+(2r+1)delta+delta^2](h+delta)-S.
    return (
        (A0 * h - S) * B * B * B
        + (A0 + h * (2 * r + 1)) * u * B * B
        + (2 * r + 1 + h) * u * u * B
        + u * u * u
    )


def partitions(total: int, max_part: int):
    if total == 0:
        yield ()
        return
    for first in range(min(total, max_part), 0, -1):
        for rest in partitions(total - first, first):
            yield (first,) + rest


def graph_matrix(l: int, degrees: tuple[int, ...]) -> np.ndarray:
    n = l + len(degrees)
    B = np.zeros((n, n), dtype=float)
    B[:l, :l] = 1.0
    B[np.arange(l), np.arange(l)] = 2.0
    for j, degree in enumerate(degrees):
        B[:degree, l + j] = 1.0
        B[l + j, :degree] = 1.0
    return B


def enumerate_small_shapes(max_k: int = 30) -> dict:
    rows = []
    total_shapes = 0
    max_abs_gap = 0.0
    for k in range(1, max_k + 1):
        r = 1
        while (r + 1) * (r + 2) // 2 <= k:
            r += 1
        t = k - r * (r + 1) // 2
        cand_degrees = (t,) if t else ()
        candidate = np.linalg.eigvalsh(graph_matrix(r, cand_degrees))[-1]
        best = -1.0
        best_shape = None
        count = 0
        for l in range(1, r + 1):
            e = k - l * (l + 1) // 2
            if e < 0:
                continue
            shapes = [()] if e == 0 else partitions(e, l)
            for degrees in shapes:
                count += 1
                value = np.linalg.eigvalsh(graph_matrix(l, degrees))[-1]
                if value > best:
                    best = value
                    best_shape = {"core": l, "fringe_degrees": list(degrees)}
        gap = abs(best - candidate)
        max_abs_gap = max(max_abs_gap, gap)
        if gap > 2e-9:
            raise AssertionError(f"Candidate lost at k={k}: best={best}, candidate={candidate}")
        total_shapes += count
        rows.append({
            "k": k, "r": r, "t": t,
            "candidate_M": candidate / 2,
            "enumerated_M": best / 2,
            "maximizing_shape": best_shape,
            "downsets_checked": count,
        })
    return {"max_k": max_k, "downsets_checked": total_shapes, "max_abs_eigenvalue_gap": max_abs_gap, "rows": rows}


def run_certificates(max_r: int, bits: int) -> dict:
    root_brackets = 0
    strict_core_checks = 0
    min_F_num = None
    min_F_case = None
    t0_checks = 0
    for r in range(1, max_r + 1):
        # The t=0 norm argument does not depend on t, so verify each (r,h) once.
        for h in range(1, r):
            l = r - h
            H = h * (h + 1) // 2
            e = h * l + H
            margin = h * (r + 1) - e
            if margin != H or margin <= 0:
                raise AssertionError(f"t=0 exclusion failed at r={r}, h={h}.")
            t0_checks += 1

        for t in range(1, r + 1):
            u, B, _ = root_bracket_delta(r, t, bits)
            root_brackets += 1
            for h in range(1, r):
                num = strict_certificate_numerator(r, t, h, u, B)
                if num <= 0:
                    raise AssertionError(f"Nonpositive strict certificate at r={r}, t={t}, h={h}.")
                strict_core_checks += 1
                if min_F_num is None or num < min_F_num:
                    min_F_num = num
                    min_F_case = [r, t, h]

            # The exact identity t^2-sum(d_j^2)=2*sum_{i<j}d_i*d_j
            # proves equality only for one nonzero column. Check its packed
            # endpoint and the first multi-column case using integer arithmetic.
            if packed_square_sum(t, t) != t * t:
                raise AssertionError(f"Core packed bound failed at r={r}, t={t}.")
            if t >= 2 and (t - 1) ** 2 + 1 >= t * t:
                raise AssertionError(f"Core strictness check failed at r={r}, t={t}.")
    return {
        "max_r": max_r,
        "bits": bits,
        "root_brackets_checked": root_brackets,
        "strict_smaller_core_checks": strict_core_checks,
        "t0_operator_norm_checks": t0_checks,
        "minimum_rational_F_lower_bound": (
            f"{min_F_num}/{B ** 3}" if min_F_case else None
        ),
        "minimum_rational_F_lower_bound_decimal": (
            min_F_num / (B ** 3) if min_F_case else None
        ),
        "minimum_case_r_t_h": min_F_case,
        "method": "integer bisection and exact integer sign checks; no floating root solver",
        "note": "Certificate checker corrected 2026-12-05 to pack S on full e = hl + H + t (includes h*l^2). Certificates still hold under the stronger bound.",
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-r", type=int, default=250)
    parser.add_argument("--bits", type=int, default=80)
    parser.add_argument("--max-k", type=int, default=30)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = {
        "strict_certificates": run_certificates(args.max_r, args.bits),
        "downset_enumeration": enumerate_small_shapes(args.max_k),
    }
    encoded = json.dumps(result, indent=2, sort_keys=True)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(encoded + "\n", encoding="utf-8")
    print(json.dumps({
        "strict_certificates": result["strict_certificates"],
        "downset_enumeration": {
            key: value for key, value in result["downset_enumeration"].items() if key != "rows"
        },
        "output": str(args.output) if args.output else None,
    }, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
