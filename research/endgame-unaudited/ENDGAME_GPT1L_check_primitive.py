#!/usr/bin/env python3
"""Numerical checks for ENDGAME_GPT1L_PRIMITIVE_TRANSFER.md.

The script verifies finite instances only; the manuscript contains the proofs.
"""

from __future__ import annotations

import cmath
import random


def close(x: complex, y: complex, tol: float = 1e-8) -> bool:
    return abs(x - y) <= tol * max(1.0, abs(x), abs(y))


def bitsign(u: int, j: int) -> int:
    return -1 if ((u >> j) & 1) else 1


def unit_coordinates(q: int):
    """Return u -> (sign exponent, 5-adic exponent) for U(2^r), r >= 3."""
    order = q // 4
    table = {}
    x = 1
    for k in range(order):
        table[x] = (0, k)
        table[(-x) % q] = (1, k)
        x = (x * 5) % q
    assert len(table) == q // 2
    return table


def character(q: int, sign_parity: int, a: int, u: int) -> complex:
    coords = unit_coordinates(q)
    eps, k = coords[u % q]
    return ((-1) ** (sign_parity * eps)) * cmath.exp(
        2j * cmath.pi * a * k / (q // 4)
    )


def run(q: int, seed: int) -> int:
    assert q >= 8 and (q & (q - 1)) == 0
    rng = random.Random(seed)
    units = list(range(1, q, 2))
    reps = list(range(1, q // 2, 2))
    half_units = list(range(1, q // 2, 2))
    z = {u: complex(rng.uniform(-1, 1), rng.uniform(-1, 1)) for u in units}

    def additive(a: int) -> complex:
        return sum(z[u] * cmath.exp(2j * cmath.pi * a * u / q) for u in units)

    d_q = sum(abs(z[u] - z[u + q // 2]) ** 2 for u in half_units)
    add_all = sum(abs(additive(a)) ** 2 for a in units)
    add_reps = sum(abs(additive(a)) ** 2 for a in reps)

    primitive = 0.0
    for sign_parity in (0, 1):
        for a in range(q // 4):
            if a % 2 == 0:
                continue
            t = sum(z[u] * character(q, sign_parity, a, u) for u in units)
            primitive += abs(t) ** 2

    # For q=8, the cyclic parameter has order 2 and both a=1 characters are primitive.
    assert close(add_all, (q / 2) * d_q)
    assert close(add_reps, (q / 4) * d_q)
    assert close(primitive, (q / 4) * d_q)
    assert close(add_all, 2 * primitive)

    t = q.bit_length() - 2
    walsh_sets = []
    for mask in range(1 << (t - 1)):
        js = [t]
        for j in range(1, t):
            if mask & (1 << (j - 1)):
                js.append(j)
        walsh_sets.append(js)

    walsh_energy = 0.0
    coeff_rows = []
    for js in walsh_sets:
        omega = {
            u: __import__("functools").reduce(
                lambda x, j: x * bitsign(u, j), js, 1
            )
            for u in units
        }
        p_j = sum(z[u] * omega[u] for u in units)
        walsh_energy += abs(p_j) ** 2
        row = []
        for a in reps:
            row.append(
                (2 / q)
                * sum(
                    omega[u] * cmath.exp(-2j * cmath.pi * a * u / q)
                    for u in units
                )
            )
        coeff_rows.append(row)
        reconstructed = sum(row[i] * additive(a) for i, a in enumerate(reps))
        assert close(reconstructed, p_j)
        assert close(sum(abs(v) ** 2 for v in row), 1.0)

    assert len(walsh_sets) == q // 4
    assert close(walsh_energy, primitive)
    for i, row in enumerate(coeff_rows):
        for j, other in enumerate(coeff_rows):
            inner = sum(row[k] * other[k].conjugate() for k in range(len(reps)))
            assert close(inner, 1.0 if i == j else 0.0)

    return 10


def main() -> None:
    checks = 0
    for q, seed in ((8, 17), (16, 23), (32, 41), (64, 59)):
        checks += run(q, seed)
        print(f"q={q}: PASS")
    print(f"{checks}/40 grouped checks PASS")


if __name__ == "__main__":
    main()
