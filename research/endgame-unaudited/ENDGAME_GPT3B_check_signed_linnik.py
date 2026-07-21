#!/usr/bin/env python3
"""Finite checks for ENDGAME_GPT3B_SIGNED_LINNIK.md.

These checks validate identities and constants only; they are not proofs.
"""

import cmath
import math
from itertools import combinations


def mobius_sieve(n):
    mu = [1] * (n + 1)
    prime = [True] * (n + 1)
    for p in range(2, n + 1):
        if prime[p]:
            for k in range(p, n + 1, p):
                prime[k] = False if k != p else prime[k]
                mu[k] *= -1
            pp = p * p
            for k in range(pp, n + 1, pp):
                mu[k] = 0
    return mu


def labels(m):
    pairs = list(combinations(range(1, m + 1), 2))
    out = []
    for b in pairs:
        for c in pairs:
            if set(b).isdisjoint(c):
                h = sum(1 << j for j in b) - sum(1 << j for j in c)
                out.append((b, c, h))
    return out


def conductor_coefficients(U, L):
    mu = mobius_sieve(U)
    gamma = {}
    for q in range(1, U + 1, 2):
        gamma[q] = sum(
            mu[d] * (L - math.log(d)) / d
            for d in range(q, U + 1, q)
            if d % 2
        )
    return gamma, mu


def check_conductor_expansion():
    U = 9
    L = 20.0
    period = math.lcm(*range(1, U + 1, 2))
    gamma, mu = conductor_coefficients(U, L)
    for n in range(period):
        lhs = sum(
            mu[d] * (L - math.log(d))
            for d in range(1, U + 1, 2)
            if n % d == 0
        )
        rhs = 0j
        for q, g in gamma.items():
            rhs += g * sum(
                cmath.exp(2j * math.pi * a * n / q)
                for a in range(q)
                if math.gcd(a, q) == 1
            )
        assert abs(lhs - rhs) < 2e-9
    assert all(abs(gamma[q]) < 1e-12 for q in gamma if mobius_sieve(U)[q] == 0)


def check_signed_linnik_square():
    U = 9
    L = 20.0
    m = 5
    fam = labels(m)
    period = math.lcm(*range(1, U + 1, 2))
    gamma, mu = conductor_coefficients(U, L)
    z = [cmath.exp(2j * math.pi * (i * i + 1) / 17) for i in range(len(fam))]

    vals = []
    for n in range(period):
        total = 0j
        for coeff, (_, _, h) in zip(z, fam):
            nn = n + h
            p = sum(
                mu[d] * (L - math.log(d))
                for d in range(1, U + 1, 2)
                if nn % d == 0
            )
            total += coeff * p
        vals.append(abs(total) ** 2)
    lhs = sum(vals) / period

    rhs = 0.0
    for q, g in gamma.items():
        for a in range(q):
            if math.gcd(a, q) != 1:
                continue
            s = sum(
                coeff * cmath.exp(2j * math.pi * a * h / q)
                for coeff, (_, _, h) in zip(z, fam)
            )
            rhs += (abs(g) ** 2) * (abs(s) ** 2)
    assert abs(lhs - rhs) < 2e-7 * max(1.0, rhs)


def check_native_phase_alignment():
    m = 7
    q = 31
    a = 3
    fam = labels(m)
    norm = math.sqrt(len(fam))
    for x in range(1 << m):
        nx = 1 + sum(((x >> (j - 1)) & 1) * (1 << j) for j in range(1, m + 1))
        total = 0j
        masks = 0
        for b, c, h in fam:
            if all(((x >> (j - 1)) & 1) == 0 for j in b) and all(
                ((x >> (j - 1)) & 1) == 1 for j in c
            ):
                masks += 1
                total += (
                    cmath.exp(-2j * math.pi * a * h / q)
                    * cmath.exp(2j * math.pi * a * (nx + h) / q)
                    / norm
                )
        expected = masks * cmath.exp(2j * math.pi * a * nx / q) / norm
        assert abs(total - expected) < 2e-10


def check_actual_type_i_coefficient():
    q = 15
    U = q
    X = 1 << 20
    mu = mobius_sieve(U)
    total = 0j
    count = 0
    for n in range(X + 1, 2 * X, 2):
        t = sum(
            mu[d] * math.log(n / d)
            for d in range(1, U + 1, 2)
            if n % d == 0
        )
        total += t * cmath.exp(-2j * math.pi * n / q)
        count += 1
    actual = total / count
    # The dyadic mean of log(n/X) on [X, 2X) is 2 log(2) - 1.
    predicted = mu[q] * (math.log(X / q) + 2 * math.log(2) - 1) / q
    assert abs(actual - predicted) < 0.003


if __name__ == "__main__":
    check_conductor_expansion()
    check_signed_linnik_square()
    check_native_phase_alignment()
    check_actual_type_i_coefficient()
    print("ALL SIGNED-LINNIK CHECKS PASS")
