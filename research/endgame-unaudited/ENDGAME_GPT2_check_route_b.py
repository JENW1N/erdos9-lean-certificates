#!/usr/bin/env python3
"""Certificates for ENDGAME_GPT2_ROUTE_B.md (KERNEL-B).

The script verifies, with exact integer/rational arithmetic where applicable:
  * the audited near-Sidon histogram for the two-exchange shifts;
  * the q=5 incidence remaining at critical density;
  * the W=3-conditioned divisor field f = beta_15-beta_3;
  * the exact local convolution constant 9/65536;
  * finite-m convergence of the native vertex square to that constant.

Numerics certify the displayed algebra; the manuscript contains the asymptotic proof.
"""

from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import comb, log, sqrt


def beta(W: int, n: int) -> Fraction:
    """Only the two moduli used below are needed."""
    if W == 3:
        return Fraction(3, 2) if n % 3 else Fraction(0)
    if W == 15:
        return Fraction(15, 8) if n % 3 and n % 5 else Fraction(0)
    raise ValueError(W)


def f(n: int) -> Fraction:
    return beta(15, n) - beta(3, n)


def f8(n: int) -> int:
    """8*f(n), for fast exact vertex computations."""
    n %= 15
    if n % 3 == 0:
        return 0
    return -12 if n % 5 == 0 else 3


def check_local_field() -> None:
    # f = beta_3 * ((5/4)1_{5\nmid n}-1) and is a four-term divisor sum.
    for n in range(60):
        local = beta(3, n) * (
            Fraction(5, 4) * (1 if n % 5 else 0) - 1
        )
        divisor_polynomial = (
            Fraction(3, 8)
            - Fraction(3, 8) * (1 if n % 3 == 0 else 0)
            - Fraction(15, 8) * (1 if n % 5 == 0 else 0)
            + Fraction(15, 8) * (1 if n % 15 == 0 else 0)
        )
        assert f(n) == local == divisor_polynomial

    # Exact W=3 conditioning: zero mean in every residue class modulo 3.
    for a in range(3):
        assert sum(f(z) for z in range(a, 15, 3)) == 0
    assert sum(f(z) for z in range(15)) == 0
    assert sum(f(z) ** 2 for z in range(15)) / 15 == Fraction(3, 8)


def check_local_convolution() -> None:
    H = (1, 2, 4, 8)  # the complete orbit of 2 modulo 15
    A = [sum(f(z - r - s) for r in H for s in H) for z in range(15)]
    expected = [
        Fraction(-9, 2),
        Fraction(3, 4),
        Fraction(3, 4),
        Fraction(9, 8),
        Fraction(3, 4),
        Fraction(3, 4),
        Fraction(9, 8),
        Fraction(-9, 8),
        Fraction(3, 4),
        Fraction(9, 8),
        Fraction(3, 4),
        Fraction(-9, 8),
        Fraction(9, 8),
        Fraction(-9, 8),
        Fraction(-9, 8),
    ]
    assert A == expected
    assert sum(A) == 0
    assert sum(x * x for x in A) == Fraction(135, 4)
    constant = sum(x * x for x in A) / (15 * 128**2)
    assert constant == Fraction(9, 65536)


def shift_histogram(m: int) -> Counter[int]:
    pairs = list(combinations(range(1, m + 1), 2))
    sums = {A: (1 << A[0]) + (1 << A[1]) for A in pairs}
    hist: Counter[int] = Counter()
    for A in pairs:
        for B in pairs:
            if A[0] in B or A[1] in B:
                continue
            hist[sums[B] - sums[A]] += 1
    return hist


def check_near_sidon() -> None:
    for m in (8, 9, 10, 11, 12):
        hist = shift_histogram(m)
        M = 6 * comb(m, 4)
        n1 = (m - 1) * (m**3 - 13 * m**2 + 66 * m - 112) // 4
        n2 = (m - 4) * (m**2 - 6 * m + 11)
        n3 = (m - 4) * (m - 5)
        observed = Counter(hist.values())
        assert max(hist.values()) == 3
        assert observed == Counter({1: n1, 2: n2, 3: n3})
        assert sum(hist.values()) == M
        assert sum(r * r for r in hist.values()) == M + 2 * (m - 4) ** 2 * (m + 1)

        # q=5 is not sparse: this is a critical-scale incidence, while the
        # BD2 upper bound remains valid.  The asymptotic density is 13/64.
        N5 = sum(r for h, r in hist.items() if h % 5 == 0)
        assert N5 <= 4 * m**3 * (Fraction(m, 4) + 1)


def exact_vertex_ratio(m: int, eta: float = 0.17) -> tuple[Fraction, Fraction, Fraction]:
    """Exact full/central vertex ratios, compressed by the four mod-15 classes.

    We sum over the four support counts rather than over all 2^m vertices.  If
    val2 is accumulated below, then val2 = 2*sum_B (8f)(iota(u)-S_B), so
    |U_2 f|^2 = val2^2/256.
    """
    H = (1, 2, 4, 8)
    class_sizes = [
        sum(pow(2, a, 15) == r for a in range(1, m + 1)) for r in H
    ]
    choices = [[comb(n, c) for c in range(n + 1)] for n in class_sizes]
    top = (pow(2, m + 1, 15) + 1) % 15
    width = sqrt(eta * m * log(m))
    full_sum = 0
    central_sum = 0
    central_count = 0

    for c0 in range(class_sizes[0] + 1):
        for c1 in range(class_sizes[1] + 1):
            for c2 in range(class_sizes[2] + 1):
                for c3 in range(class_sizes[3] + 1):
                    counts = (c0, c1, c2, c3)
                    multiplicity = (
                        choices[0][c0]
                        * choices[1][c1]
                        * choices[2][c2]
                        * choices[3][c3]
                    )
                    residue = (top + sum(c * r for c, r in zip(counts, H))) % 15
                    val2 = 0
                    for i, r in enumerate(H):
                        for j, s in enumerate(H):
                            ordered_distinct = counts[i] * counts[j]
                            if i == j:
                                ordered_distinct -= counts[i]
                            val2 += ordered_distinct * f8(residue - r - s)
                    square_scaled = multiplicity * val2 * val2
                    full_sum += square_scaled
                    weight = sum(counts)
                    if abs(weight - m / 2) <= width:
                        central_sum += square_scaled
                        central_count += multiplicity

    denominator = 256 * (1 << m) * m**4
    return (
        Fraction(full_sum, denominator),
        Fraction(central_sum, denominator),
        Fraction(central_count, 1 << m),
    )


def check_vertex_convergence() -> None:
    target = Fraction(9, 65536)
    rows = []
    for m in (20, 40, 80):
        full, central, central_mass = exact_vertex_ratio(m)
        rows.append((m, full, central, central_mass))
        assert central_mass > Fraction(3, 4)
        assert full > target and central > target
    assert rows[0][1] > rows[1][1] > rows[2][1] > target
    assert rows[0][2] > rows[1][2] > rows[2][2] > target
    assert rows[-1][2] < Fraction(23, 20) * target

    print("m   full V/m^4       central V/m^4    central mass")
    for m, full, central, mass in rows:
        print(f"{m:2d}  {float(full):.12f}  {float(central):.12f}  {float(mass):.9f}")
    print(f"limit = 9/65536 = {float(target):.12f}")


def check_genuine_normalization() -> None:
    # Ordered disjoint labels times a 1/16 native mask cylinder.
    for m in range(4, 30):
        M = 6 * comb(m, 4)
        genuine = Fraction(M, 16)
        assert genuine / m**4 < Fraction(1, 64)
    # The leading coefficient is exactly 1/64 (not 1/256).
    assert Fraction(6, 24 * 16) == Fraction(1, 64)


if __name__ == "__main__":
    check_local_field()
    check_local_convolution()
    check_near_sidon()
    check_genuine_normalization()
    check_vertex_convergence()
    print("ALL KERNEL-B CHECKS PASS")
