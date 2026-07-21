#!/usr/bin/env python3
"""Exact checks for ENDGAME_CODEX_C_ROUTEC.md; verification only."""

from fractions import Fraction
from math import comb


def exp_partial(x: Fraction, degree: int) -> Fraction:
    term = Fraction(1)
    total = term
    for j in range(1, degree + 1):
        term *= x / j
        total += term
    return total


def main() -> None:
    # Carry-free class census: sum_sigma 4^k = 6^m.
    for m in range(1, 31):
        census = sum(comb(m, k) * 2 ** (m - k) * 4**k for k in range(m + 1))
        assert census == 6**m

    # Higher moment coefficient census and the r=2 optimality inequality.
    for r in range(2, 101):
        assert comb(2 * r, r) >= 2 * 3 ** (r - 1)
        if r > 2:
            assert comb(2 * r, r) > 2 * 3 ** (r - 1)

    alpha_twice = Fraction(91, 250)
    rho0 = Fraction(6033, 10000)
    assert alpha_twice - rho0 * rho0 == Fraction(2911, 100_000_000)

    # I_0(3/2) < 527/320 from the geometric tail after j=2.
    i0_upper = Fraction(527, 320)
    assert i0_upper == (
        Fraction(1)
        + Fraction(9, 16)
        + Fraction(81, 1024)
        + Fraction(81, 1024 * 15)
    )

    x0 = rho0 * Fraction(3, 2)
    assert x0 == Fraction(18099, 20000)
    lower = exp_partial(x0, 5)
    rhs = Fraction(3, 2) * i0_upper
    expected_lower = Fraction(
        316279618550431464696833, 128000000000000000000000
    )
    expected_gap = Fraction(
        79618550431464696833, 128000000000000000000000
    )
    assert lower == expected_lower
    assert rhs == Fraction(1581, 640)
    assert lower - rhs == expected_gap > 0

    print("ENDGAME_CODEX_C_check_routec: ALL EXACT CHECKS PASS")


if __name__ == "__main__":
    main()
