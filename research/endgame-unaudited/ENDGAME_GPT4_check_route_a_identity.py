#!/usr/bin/env python3
"""Independent finite checks for ENDGAME_GPT4_ROUTE_A.md.

The script uses only finite Fourier analysis.  Floating point is used solely to
check identities already proved in the manuscript; it is not proof input.
"""

from __future__ import annotations

import cmath
import itertools
import math
import random


TOL = 3.0e-8
CHECKS = 0


def check(condition: bool, label: str) -> None:
    global CHECKS
    CHECKS += 1
    if not condition:
        raise AssertionError(label)


def e(x: float) -> complex:
    return cmath.exp(2j * math.pi * x)


def v2(n: int) -> int:
    if n == 0:
        return 10**9
    ans = 0
    while n % 2 == 0:
        n //= 2
        ans += 1
    return ans


def character_table(r: int) -> list[dict[int, complex]]:
    """All primitive Dirichlet characters modulo 2**r, on odd residues."""
    q = 1 << r
    if r == 2:
        return [{1: 1.0 + 0j, 3: -1.0 + 0j}]
    period = 1 << (r - 2)
    chart: dict[int, tuple[int, int]] = {}
    value = 1
    for t in range(period):
        chart[value] = (0, t)
        chart[(-value) % q] = (1, t)
        value = (5 * value) % q
    check(len(chart) == q // 2, f"unit chart r={r}")
    chars: list[dict[int, complex]] = []
    for parity in (0, 1):
        for k in range(1, period, 2):
            table = {}
            for u, (sign, t) in chart.items():
                table[u] = ((-1) ** (parity * sign)) * e(k * t / period)
            chars.append(table)
    check(len(chars) == q // 4, f"primitive count r={r}")
    z = 1 + q // 2
    check(all(abs(chi[z] + 1) < TOL for chi in chars), f"z selector r={r}")
    return chars


def poly_value(coeff: dict[int, complex], theta: float) -> complex:
    return sum(value * e(n * theta) for n, value in coeff.items())


def residue_sums(coeff: dict[int, complex], q: int, beta: float) -> list[complex]:
    ans = [0j] * q
    for n, value in coeff.items():
        ans[n % q] += value * e(n * beta)
    return ans


def shifted_grid_check(r: int, seed: int) -> None:
    q = 1 << r
    rng = random.Random(seed)
    support = [n for n in range(1, 4 * q) if n & 1]
    c = {n: complex(rng.uniform(-1, 1), rng.uniform(-1, 1)) for n in support}
    d = {n: complex(rng.uniform(-1, 1), rng.uniform(-1, 1)) for n in support}
    beta = rng.uniform(-0.03, 0.03)
    h = 2 * rng.randrange(-q, q + 1)
    lhs = 0j
    for a in range(1, q, 2):
        theta = a / q + beta
        lhs += e(h * theta) * poly_value(c, theta) * poly_value(d, theta).conjugate()
    sc = residue_sums(c, q, beta)
    sd = residue_sums(d, q, beta)
    rhs_residue = 0j
    for u in range(q // 2):
        dc = sc[u] - sc[u + q // 2]
        dd = sd[(u + h) % q] - sd[(u + h + q // 2) % q]
        rhs_residue += dc * dd.conjugate()
    rhs_residue *= (q / 2) * e(h * beta)
    scale = max(1.0, abs(lhs), abs(rhs_residue))
    check(abs(lhs - rhs_residue) <= TOL * scale, f"shifted residue r={r}")

    chars = character_table(r)
    tc = []
    td = []
    for chi in chars:
        tc.append(sum(value * e(n * beta) * chi[n % q].conjugate() for n, value in c.items()))
        td.append(sum(value * e(n * beta) * chi[n % q].conjugate() for n, value in d.items()))
    rhs_char = 0j
    for i, chi in enumerate(chars):
        for j, psi in enumerate(chars):
            jac = sum(chi[u] * psi[(u + h) % q].conjugate() for u in range(1, q, 2))
            rhs_char += tc[i] * td[j].conjugate() * jac
    rhs_char *= (4 / q) * e(h * beta)
    check(abs(lhs - rhs_char) <= TOL * scale, f"shifted character r={r}")

    pure_lhs = sum(abs(poly_value(c, a / q + beta)) ** 2 for a in range(1, q, 2))
    pure = 2 * sum(abs(value) ** 2 for value in tc)
    check(abs(pure_lhs - pure) <= TOL * max(1.0, pure_lhs, pure), f"pure primitive r={r}")


def unitary_kernel_check(r: int, h: int) -> None:
    q = 1 << r
    phi = q // 2
    chars = character_table(r)
    matrix = []
    for chi in chars:
        row = []
        for psi in chars:
            jac = sum(chi[u] * psi[(u + h) % q].conjugate() for u in range(1, q, 2))
            row.append(jac / phi)
        matrix.append(row)
    size = len(chars)
    for i in range(size):
        for j in range(size):
            gram = sum(matrix[i][k] * matrix[j][k].conjugate() for k in range(size))
            target = 1.0 if i == j else 0.0
            check(abs(gram - target) < TOL, f"unitary r={r} h={h} i={i} j={j}")
    for i, chi in enumerate(chars):
        diagonal = sum(chi[u] * chi[(u + h) % q].conjugate() for u in range(1, q, 2))
        residue = h % q
        target = phi if residue == 0 else (-phi if residue == q // 2 else 0)
        check(abs(diagonal - target) < TOL, f"diagonal J r={r} h={h} i={i}")
        row_square = sum(abs(phi * value) ** 2 for value in matrix[i])
        check(abs(row_square - phi**2) < TOL * phi**2, f"J row rms r={r} h={h} i={i}")


def log5_discrete_log_check(r: int) -> None:
    """Check the exact truncated Postnikov logarithm on 1+4 Z / 2**r."""
    modulus = 1 << (r - 2)
    q = 1 << r
    coefficients: dict[int, int] = {}
    for j in range(1, 4 * r + 8):
        valuation = 2 * j - 2 - v2(j)
        if valuation >= r - 2:
            continue
        odd = j >> v2(j)
        integer_part = (1 << (2 * j - 2 - v2(j))) % modulus
        coefficient = integer_part * pow(odd, -1, modulus) % modulus
        if j % 2 == 0:
            coefficient = (-coefficient) % modulus
        coefficients[j] = coefficient
    unit = sum(coefficients.values()) % modulus
    check(unit % 2 == 1, f"log(5)/4 unit r={r}")
    unit_inverse = pow(unit, -1, modulus)
    logs: dict[int, int] = {}
    value = 1
    for t in range(modulus):
        logs[value] = t
        value = value * 5 % q
    for x in range(modulus):
        y = (1 + 4 * x) % q
        polynomial = sum(a * pow(x, j, modulus) for j, a in coefficients.items()) % modulus
        polynomial = polynomial * unit_inverse % modulus
        check(polynomial == logs[y], f"Postnikov log r={r} x={x}")


def family_collision_check(m: int, r: int) -> None:
    q = 1 << r
    positions = range(1, m + 1)
    labels = []
    divisible = 0
    high_divisible = 0
    for A in itertools.combinations(positions, 2):
        remaining = [x for x in positions if x not in A]
        for B in itertools.combinations(remaining, 2):
            labels.append((A, B))
            h = sum(1 << b for b in B) - sum(1 << a for a in A)
            if h % q == 0:
                divisible += 1
            if min(A + B) >= r:
                check(h % q == 0, f"high collision m={m} r={r} A={A} B={B}")
                high_divisible += 1
    total_formula = math.comb(m, 2) * math.comb(m - 2, 2)
    high = m - r + 1
    high_formula = math.comb(high, 2) * math.comb(high - 2, 2) if high >= 4 else 0
    check(len(labels) == total_formula, f"family total m={m} r={r}")
    check(high_divisible == high_formula, f"high family m={m} r={r}")
    check(divisible >= high_divisible, f"collision lower bound m={m} r={r}")


def primitive_orthogonality_check(r: int) -> None:
    q = 1 << r
    chars = character_table(r)
    for x in range(1, q, 2):
        for y in range(1, q, 2):
            lhs = sum(chi[x] * chi[y].conjugate() for chi in chars)
            target = (q / 4) * ((1 if x == y else 0) - (1 if (x - y) % q == q // 2 else 0))
            check(abs(lhs - target) < TOL, f"primitive orthogonality r={r} x={x} y={y}")


def main() -> None:
    for r in range(2, 8):
        primitive_orthogonality_check(r)
        for seed in range(3):
            shifted_grid_check(r, 1000 * r + seed)
    for r in range(3, 8):
        q = 1 << r
        for h in (0, 2, 4, q // 2, q, q + 2):
            unitary_kernel_check(r, h)
    for r in range(3, 11):
        log5_discrete_log_check(r)
    for m, r in ((8, 3), (10, 4), (12, 6)):
        family_collision_check(m, r)
    print(f"PASS: {CHECKS} independent finite assertions")


if __name__ == "__main__":
    main()
