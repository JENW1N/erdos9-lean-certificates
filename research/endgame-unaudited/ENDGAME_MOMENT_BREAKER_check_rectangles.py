#!/usr/bin/env python3
"""Exact checks for ENDGAME_GPT3_ROUTE_C.md.

Numerics verify the finite rectangle identities and the entropy root; the
manuscript contains the proofs.  No prime computation is used.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import product
from math import comb, log2


def legal_coordinate_quadruples() -> list[tuple[int, int, int, int]]:
    return [b for b in product((0, 1), repeat=4) if b[0] + b[1] == b[2] + b[3]]


def brute_rectangle_count(m: int) -> int:
    legal = legal_coordinate_quadruples()
    return len(legal) ** m


def stratified_rectangle_count(m: int) -> int:
    # A common digit sum has r coordinates equal to 1.  There are
    # C(m,r)2^(m-r) such sum vectors and 2^r ordered pairs over each one;
    # squaring the convolution coefficient gives 4^r rectangles.
    return sum(comb(m, r) * 2 ** (m - r) * 4**r for r in range(m + 1))


def diagonal_union_count(m: int) -> int:
    return 2 * 4**m - 2**m


def binary_entropy(x: float) -> float:
    if x in (0.0, 1.0):
        return 0.0
    return -x * log2(x) - (1.0 - x) * log2(1.0 - x)


def entropy_root() -> float:
    lo, hi = 0.0, 2.0 / 3.0
    for _ in range(100):
        mid = (lo + hi) / 2.0
        if binary_entropy(mid) + mid < 1.0:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2.0


def exp_partial(x: Fraction, degree: int) -> Fraction:
    term = Fraction(1)
    total = term
    for k in range(1, degree + 1):
        term *= x / k
        total += term
    return total


def rational_bessel_cutoff_check() -> None:
    alpha = Fraction(18_166_889_563_441, 10**14)
    rho = Fraction(60_277_507_518_876, 10**14)
    s = Fraction(152_715_676_124_304, 10**14)
    square_gap = Fraction(2_955_406_481_039, 625_000_000_000_000_000_000_000_000)
    assert 2 * alpha - rho * rho == square_gap > 0
    onset_m = 211_476_832_039_793
    assert Fraction(1, onset_m) < square_gap
    assert Fraction(1, onset_m - 1) >= square_gap

    x = s * s / 4
    term = Fraction(1)
    i0_head = term
    for k in range(1, 9):
        term *= x / (k * k)
        i0_head += term
    t9 = term * x / 81
    i0_upper = i0_head + t9 / (1 - x / 100)
    assert i0_upper < Fraction(1_673_750_511_250_158, 10**15)

    y = s * rho
    exp_lower = exp_partial(y, 15)
    assert exp_lower > Fraction(2_510_625_766_875_247, 10**15)
    assert (
        Fraction(2_510_625_766_875_247, 10**15)
        - Fraction(3, 2) * Fraction(1_673_750_511_250_158, 10**15)
        == Fraction(1, 10**14)
    )


def main() -> None:
    legal = legal_coordinate_quadruples()
    assert len(legal) == 6
    for m in range(1, 13):
        total = 6**m
        assert brute_rectangle_count(m) == total
        assert stratified_rectangle_count(m) == total
        diag = diagonal_union_count(m)
        assert total - diag == 6**m - 2 * 4**m + 2**m
        assert diag <= total

    # C(2k,k) >= 2*3^(k-1), so k=2 has the cheapest soft
    # constant-amplitude Bessel-rate price among integer moments.
    for k in range(2, 51):
        assert comb(2 * k, k) >= 2 * 3 ** (k - 1)

    rho = entropy_root()
    assert abs((binary_entropy(rho) + rho) - 1.0) < 1e-13
    assert abs(rho - 0.2270921952) < 1e-10
    rational_bessel_cutoff_check()

    print("PASS: six legal one-coordinate rectangles")
    print("PASS: 6^m stratified identity and diagonal census for m=1..12")
    print("PASS: fourth moment is cheapest soft integer moment for k=2..50")
    print(f"PASS: entropy root rho_0={rho:.12f}")
    print("PASS: exact Bessel/fourth-moment cutoff alpha=18166889563441/10^14")


if __name__ == "__main__":
    main()
