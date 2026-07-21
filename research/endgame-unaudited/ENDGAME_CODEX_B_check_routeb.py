#!/usr/bin/env python3
"""Exact checks for ENDGAME_CODEX_B_ROUTEB.md.

This script verifies the native upper-vertex expansion on a small cube and
computes the mod-3 obstruction by an exact binomial census.
"""

from fractions import Fraction
from math import comb, floor, log, sqrt


def popcount(x: int) -> int:
    return x.bit_count()


def vertex_expansion_check(m: int = 7) -> None:
    # Deterministic signed integer field; all layers are included.
    f = {x: ((37 * x + 11) % 17) - 8 for x in range(1 << m)}

    vertex = 0
    for u in range(1 << m):
        support = [a for a in range(m) if (u >> a) & 1]
        deletion_sum = 0
        for i, a in enumerate(support):
            for b in support[i + 1 :]:
                deletion_sum += f[u ^ (1 << a) ^ (1 << b)]
        vertex += deletion_sum * deletion_sum

    diagonal = 0
    one_exchange = 0
    two_exchange = 0
    for x in range(1 << m):
        ones = [a for a in range(m) if (x >> a) & 1]
        zeros = [a for a in range(m) if not ((x >> a) & 1)]
        k = len(ones)
        diagonal += comb(m - k, 2) * f[x] * f[x]
        for a in ones:
            for b in zeros:
                y = x ^ (1 << a) ^ (1 << b)
                one_exchange += (m - k - 1) * f[x] * f[y]
        for ia, a in enumerate(ones):
            for a2 in ones[ia + 1 :]:
                for ib, b in enumerate(zeros):
                    for b2 in zeros[ib + 1 :]:
                        y = x ^ (1 << a) ^ (1 << a2) ^ (1 << b) ^ (1 << b2)
                        two_exchange += f[x] * f[y]

    assert vertex == diagonal + one_exchange + two_exchange
    print(f"vertex expansion m={m}: PASS ({vertex})")


def chi3_value(residue: int) -> int:
    return 0 if residue % 3 == 0 else (1 if residue % 3 == 1 else -1)


def mod3_vertex_census(m: int, eta: float = 0.17) -> Fraction:
    # Coordinates in the manuscript are a=1,...,m.  There are floor(m/2)
    # even exponents and ceil(m/2) odd exponents.
    n_even = floor(m / 2)
    n_odd = m - n_even
    d = m + 2
    base = (pow(2, d - 1, 3) + 1) % 3
    radius = sqrt(eta * m * log(m))
    total = 0
    for e in range(n_even + 1):
        for o in range(n_odd + 1):
            if abs((e + o) - m / 2) > radius:
                continue
            residue = (base + e - o) % 3
            if residue == 0:
                value = comb(e, 2) - comb(o, 2)
            elif residue == 1:
                value = e * o - comb(e, 2)
            else:
                value = comb(o, 2) - e * o
            total += comb(n_even, e) * comb(n_odd, o) * value * value
    return Fraction(total, (1 << m) * m**4)


def obstruction_check() -> None:
    target = Fraction(1, 1536)
    print(f"mod-3 asymptotic target = {float(target):.12f} (=1/1536)")
    for m in (20, 40, 80, 160, 320):
        ratio = mod3_vertex_census(m)
        print(f"  m={m:3d}: {float(ratio):.12f}")
    # The finite values need not be monotone, but the last census is already
    # close enough to catch normalization or pair-type mistakes.
    assert abs(float(mod3_vertex_census(320)) - float(target)) < 8e-5
    print("mod-3 obstruction normalization: PASS")


def local_euler_factor_check() -> None:
    for p in (3, 5, 7, 11, 101):
        a = Fraction(1, p - 2)
        b = 2 * a + a * a
        assert 1 + b == (1 + a) ** 2
        assert b == Fraction(2 * p - 3, (p - 2) ** 2)
    print("squared singular-series local factors: PASS")


if __name__ == "__main__":
    vertex_expansion_check()
    local_euler_factor_check()
    obstruction_check()
