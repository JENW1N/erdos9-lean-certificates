#!/usr/bin/env python3
"""Exact/numerical checks for ENDGAME_GPT8_SQUAD10_WALSH_BREAKER.md.

These checks verify algebra and finite identities only; they are not substitutes
for the proofs in the manuscript.
"""

from fractions import Fraction
from itertools import combinations, product
from math import comb, cos, pi, sin
import random


def e_s_from_t(t, s):
    """Elementary symmetric e_s on t plus signs and 4-t minus signs."""
    total = 0
    for neg in range(max(0, s - t), min(s, 4 - t) + 1):
        total += (-1) ** neg * comb(4 - t, neg) * comb(t, s - neg)
    return total


TABLE = [[e_s_from_t(t, s) for s in range(5)] for t in range(5)]
assert TABLE == [
    [1, -4, 6, -4, 1],
    [1, -2, 0, 2, -1],
    [1, 0, -2, 0, 1],
    [1, 2, 0, -2, -1],
    [1, 4, 6, 4, 1],
]
assert [sum(row) for row in TABLE] == [0, 0, 0, 0, 16]


# Dual layer distributions from Theorem 3.1.
dual = {
    0: {4: Fraction(1)},
    1: {0: Fraction(1, 2), 4: Fraction(1, 2)},
    2: {1: Fraction(1, 3), 2: Fraction(1, 2), 4: Fraction(1, 6)},
    3: {0: Fraction(1, 8), 2: Fraction(3, 4), 4: Fraction(1, 8)},
    4: {t: Fraction(comb(4, t), 16) for t in range(5)},
}
expected_C = [Fraction(1), Fraction(1, 2), Fraction(1, 6),
              Fraction(1, 8), Fraction(1, 16)]
for k in range(5):
    mu = dual[k]
    assert sum(mu.values()) == 1
    assert mu.get(4, 0) == expected_C[k]
    for s in range(1, k + 1):
        assert sum(w * TABLE[t][s] for t, w in mu.items()) == 0


# Primal coefficient vectors in the e_s basis.
primal = {
    0: [Fraction(1)],
    1: [Fraction(1, 2), Fraction(1, 8)],
    2: [Fraction(1, 6), Fraction(1, 12), Fraction(1, 12)],
    3: [Fraction(1, 8), Fraction(3, 32), Fraction(1, 16), Fraction(1, 32)],
    4: [Fraction(1, 16)] * 5,
}
expected_values = {
    0: [1, 1, 1, 1, 1],
    1: [Fraction(0), Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), 1],
    2: [Fraction(1, 3), 0, 0, Fraction(1, 3), 1],
    3: [0, 0, 0, Fraction(1, 4), 1],
    4: [0, 0, 0, 0, 1],
}
for k, coeffs in primal.items():
    vals = [sum(coeffs[s] * TABLE[t][s] for s in range(k + 1))
            for t in range(5)]
    assert vals == expected_values[k]
    assert coeffs[0] == expected_C[k]
    assert all(vals[t] >= (1 if t == 4 else 0) for t in range(5))


def cexp(angle):
    return complex(cos(2 * pi * angle), sin(2 * pi * angle))


def check_kernel(m, theta, eps):
    zs = [cexp((2 ** (j + 1)) * theta) for j in range(m)]
    pairs = list(combinations(range(m), 2))
    F = sum(zs)
    F2 = sum(z * z for z in zs)
    R = sum(eps[j] * zs[j] for j in range(m))
    R2 = sum(eps[j] * zs[j] * zs[j] for j in range(m))
    G = sum(zs[i] * zs[j] for i, j in pairs)

    lhs = 0j
    for A in pairs:
        for B in pairs:
            roles = [-eps[a] for a in A] + [eps[b] for b in B]
            L = sum(roles)
            e2 = (L * L - 4) // 2
            zA = zs[A[0]] * zs[A[1]]
            zB = zs[B[0]] * zs[B[1]]
            lhs += zB * zA.conjugate() * e2
    rhs = ((R * R - F2) * G.conjugate()).real - abs(F * R - R2) ** 2
    assert abs(lhs.imag) < 1e-7
    assert abs(lhs.real - rhs) < 1e-7 * max(1.0, abs(rhs))


random.seed(20260721)
for m in range(2, 9):
    for _ in range(12):
        theta = random.random()
        eps = [random.choice([-1, 1]) for _ in range(m)]
        check_kernel(m, theta, eps)


# Ordered intersection census.
for m in range(2, 15):
    pairs = list(combinations(range(m), 2))
    diag = sum(1 for A in pairs for B in pairs if A == B)
    one = sum(1 for A in pairs for B in pairs if len(set(A) & set(B)) == 1)
    assert diag == comb(m, 2)
    assert one == m * (m - 1) * (m - 2)


# On the genuine mask the physical coefficient of -|FR-R2|^2 is +4.
for Aeps in product([-1], repeat=2):
    for Beps in product([1], repeat=2):
        assert -(sum(Aeps) * sum(Beps)) == 4

print("ENDGAME_GPT8_check_walsh_breaker: all assertions PASS")
