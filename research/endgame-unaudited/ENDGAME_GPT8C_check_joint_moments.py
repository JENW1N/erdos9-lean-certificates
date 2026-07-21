#!/usr/bin/env python3
"""Numerical/exact checks for ENDGAME_GPT8C_JOINT_MOMENTS.md.

The manuscript proofs are independent of this script.  This file only verifies
the finite combinatorics, rational 0.185 certificate, and reported Bessel root.
"""

from fractions import Fraction
from itertools import product
from math import comb, factorial
import random


def profile(x: int, y: int, m: int) -> int:
    out = 0
    place = 1
    for a in range(m):
        out += (((x >> a) & 1) + ((y >> a) & 1)) * place
        place *= 3
    return out


def carry_free_energy(values: list[int], m: int) -> int:
    conv = [0] * (3**m)
    for x, fx in enumerate(values):
        for y, fy in enumerate(values):
            conv[profile(x, y, m)] += fx * fy
    return sum(v * v for v in conv)


def check_energy() -> None:
    rng = random.Random(20260721)
    for m in range(1, 8):
        ones = [1] * (2**m)
        assert carry_free_energy(ones, m) == 6**m
        for _ in range(20):
            values = [rng.randrange(-3, 4) for _ in range(2**m)]
            energy = carry_free_energy(values, m)
            mass = sum(v * v for v in values)
            # E <= (3/2)^m mass^2, cleared to exact integers.
            assert energy * (2**m) <= (3**m) * (mass**2)


def check_rational_certificate() -> None:
    partial_3 = Fraction(26977, 16384)
    term_4 = Fraction(729, 4194304)
    i0_upper = partial_3 + term_4 * Fraction(400, 391)
    assert i0_upper == Fraction(168786337, 102498304)
    assert i0_upper < Fraction(33, 20)

    assert Fraction(37, 100) - Fraction(76, 125) ** 2 == Fraction(21, 62500)
    x = Fraction(114, 125)
    exp_lower = sum((x**j) / factorial(j) for j in range(5))
    assert exp_lower == Fraction(606230959, 244140625)
    assert exp_lower > Fraction(99, 40)


def check_constant_field_rates() -> None:
    rates = []
    for k in range(2, 20):
        r_k = Fraction(comb(2 * k, k), 2**k)
        rates.append(r_k)
        assert r_k >= Fraction(3, 2) ** (k - 1)
        if k > 2:
            assert r_k / rates[-2] == Fraction(2 * k - 1, k)


def check_bessel_root() -> None:
    try:
        import mpmath as mp
    except ImportError:
        print("mpmath unavailable: exact checks passed; Bessel-root check skipped")
        return
    mp.mp.dps = 40
    target = mp.log(mp.mpf(3) / 2)

    def rate_at_s(s):
        rho = mp.besseli(1, s) / mp.besseli(0, s)
        return rho * s - mp.log(mp.besseli(0, s)), rho

    s = mp.findroot(lambda z: rate_at_s(z)[0] - target, (mp.mpf("1.4"), mp.mpf("1.7")))
    rate, rho = rate_at_s(s)
    alpha = rho * rho / 2
    assert abs(rate - target) < mp.mpf("1e-30")
    assert abs(alpha - mp.mpf("0.18166889563440382883")) < mp.mpf("1e-19")
    print(f"Bessel root: s={mp.nstr(s, 14)}, rho={mp.nstr(rho, 14)}, alpha={mp.nstr(alpha, 14)}")


def main() -> None:
    check_energy()
    check_rational_certificate()
    check_constant_field_rates()
    check_bessel_root()
    print("ENDGAME_GPT8C checks: ALL PASS")


if __name__ == "__main__":
    main()
