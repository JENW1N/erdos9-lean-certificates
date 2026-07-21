#!/usr/bin/env python3
"""Finite checks for ENDGAME_SQUAD10_PD_SOFT_WALL.md.

Corroborative only.  The Gaussian/spherical argument in the manuscript is analytic.
"""

from __future__ import annotations

import cmath
import math
import random


TOL = 3e-10


def walsh_two_bit(n: int, j: int, t: int) -> int:
    return -1 if (((n >> j) & 1) ^ ((n >> t) & 1)) else 1


def direct_coeff(j: int, t: int, k: int) -> complex:
    q = 1 << (t + 1)
    return sum(
        walsh_two_bit(n, j, t) * cmath.exp(-2j * math.pi * k * n / q)
        for n in range(q)
    ) / q


def formula_coeff(j: int, t: int, k: int) -> complex:
    q = 1 << (t + 1)
    if k % 2 == 0:
        return 0j
    z = cmath.exp(-2j * math.pi * k / q)
    return (4 / q) * (1 - z ** (1 << j)) / (
        (1 - z) * (1 + z ** (1 << j))
    )


def check_coefficients() -> int:
    assertions = 0
    for t in range(2, 9):
        q = 1 << (t + 1)
        rows: list[list[complex]] = []
        for j in range(1, t):
            row = []
            for k in range(q):
                a = direct_coeff(j, t, k)
                b = formula_coeff(j, t, k)
                assert abs(a - b) < TOL, (j, t, k, a, b)
                if k % 2 == 0:
                    assert abs(a) < TOL
                row.append(b)
                assertions += 2

            # Fourier inversion at every residue.
            for n in range(q):
                rebuilt = sum(
                    row[k] * cmath.exp(2j * math.pi * k * n / q)
                    for k in range(q)
                )
                assert abs(rebuilt - walsh_two_bit(n, j, t)) < 2e-9
                assertions += 1
            rows.append(row)

        # The eligible rows are exactly orthonormal.
        for a, ra in enumerate(rows):
            for b, rb in enumerate(rows):
                gram = sum(ra[k] * rb[k].conjugate() for k in range(q))
                target = 1.0 if a == b else 0.0
                assert abs(gram - target) < 2e-9, (t, a, b, gram)
                assertions += 1

        adjacent = rows[-1]
        expected = 2 / (q * math.sin(math.pi / q))
        assert abs(abs(adjacent[1]) - expected) < TOL
        assert abs(adjacent[1]) >= 2 / math.pi - TOL
        leverage = sum(abs(row[1]) ** 2 for row in rows)
        assert leverage >= 4 / math.pi**2 - TOL
        assertions += 3
    return assertions


def count_family(m: int) -> int:
    lo = math.ceil(m / 4)
    hi = math.floor(m / 2)
    return sum(t - 1 for t in range(lo, hi + 1))


def check_counts() -> int:
    assertions = 0
    for m in (40, 80, 160, 320, 640):
        total = m * (m - 1) // 2
        ratio = count_family(m) / total
        assert abs(ratio - 3 / 16) < 5 / m
        assertions += 1
    return assertions


def check_family_parseval() -> int:
    """Discrete quadrature is exact because frequency differences are < grid size."""
    assertions = 0
    rng = random.Random(20260721)
    for m in range(5, 9):
        n_cube = 1 << m
        coeff = [complex(rng.randrange(-3, 4), rng.randrange(-3, 4)) for _ in range(n_cube)]
        mass = sum(abs(z) ** 2 for z in coeff)
        pairs = [
            (j, t)
            for t in range(math.ceil(m / 4), math.floor(m / 2) + 1)
            for j in range(1, t)
        ]
        # iota(x)=constant+sum x_j 2^j has difference range <2^(m+1).
        grid = 1 << (m + 2)
        energy = 0.0
        for r in range(grid):
            theta = r / grid
            for j, t in pairs:
                p = 0j
                for x, a in enumerate(coeff):
                    # x indexes bits 1,...,m via the reduced coordinate.
                    sign = -1 if (((x >> (j - 1)) & 1) ^ ((x >> (t - 1)) & 1)) else 1
                    freq = 2 * x  # fixed affine offset is immaterial in modulus.
                    p += a * sign * cmath.exp(2j * math.pi * freq * theta)
                energy += abs(p) ** 2 / grid
        assert abs(energy - len(pairs) * mass) < 2e-7 * max(1.0, energy)
        assertions += 1
    return assertions


def main() -> None:
    assertions = check_coefficients() + check_counts() + check_family_parseval()
    print(
        "PASS:",
        assertions,
        "checks (two-bit DFT, inversion, row Gram, leverage, counts, family Parseval)",
    )


if __name__ == "__main__":
    main()
