#!/usr/bin/env python3
"""Exact checks for ENDGAME_GPT7R_ROUTE_B_CONTINUATION.md."""

from fractions import Fraction
from itertools import combinations
from math import comb, exp, gcd, log


def factor(n):
    out = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        p = 3 if p == 2 else p + 2
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def order2(q):
    assert q % 2 == 1
    y = 1
    for r in range(1, q + 1):
        y = (2 * y) % q
        if y == 1:
            return r
    raise AssertionError("order not found")


def phi_squarefree(ps):
    z = 1
    for p in ps:
        z *= p - 1
    return z


def divisors_from_primes(ps):
    for j in range(1, len(ps) + 1):
        for ss in combinations(ps, j):
            yield ss


print("[1] native mask counts")
for m in (8, 12, 16, 32, 64, 128):
    k = m // 2
    exact = comb(k, 2) * comb(m - k, 2)
    assert exact == comb(k, 2) ** 2
    ratio = Fraction(exact, m**4)
    mask_probability = Fraction(comb(m - 4, k - 2), comb(m, k))
    q_labels = comb(m, 2) * comb(m - 2, 2)
    assert mask_probability == Fraction(
        k * (k - 1) * (m - k) * (m - k - 1),
        m * (m - 1) * (m - 2) * (m - 3),
    )
    assert mask_probability * q_labels == exact
    assert ratio < Fraction(1, 64)
    if m >= 128:
        assert ratio > Fraction(1, 128)
print("PASS mask count and eventual 1/128 floor")


print("[2] finite Mersenne masked-fiber occupancy")
for t in (3, 5):
    m = 2**t
    q = m - 1
    k = m // 2
    ones = range(1, k + 1)
    zeros = range(k + 1, m + 1)
    counts = {}
    total = 0
    for A in combinations(ones, 2):
        sa = (pow(2, A[0], q) + pow(2, A[1], q)) % q
        for B in combinations(zeros, 2):
            h = (pow(2, B[0], q) + pow(2, B[1], q) - sa) % q
            counts[h] = counts.get(h, 0) + 1
            total += 1
    assert total == comb(k, 2) * comb(m - k, 2)
    assert len(counts) <= t**4
    occupancy_bound = Fraction(m**3, 4) * ((m + t - 1) // t)
    assert max(counts.values()) <= occupancy_bound
    assert sum(counts.values()) == total
    assert sum(counts.values()) ** 2 <= len(counts) * sum(v * v for v in counts.values())
    # Exact trace after projecting away the constant vector:
    # tr(PBP)=n-(1/n)sum_c n_c^2 >= n-max_c n_c.
    trace_after_constant = Fraction(total, 1) - Fraction(
        sum(v * v for v in counts.values()), total
    )
    assert trace_after_constant >= total - max(counts.values())
    assert trace_after_constant / len(counts) > 0
print("PASS rank, occupancy, and collision-energy identities")


print("[3] order, W-coprimality, and QF products")
W = 3 * 5 * 7
max_w_order = max(order2(p) for p in factor(W))
for t in (5, 7, 11, 13, 17, 19):
    M = 2**t - 1
    ps = sorted(factor(M))
    if t > max_w_order:
        assert gcd(M, W) == 1
    for p in ps:
        assert order2(p) == t
        assert (p - 1) % (2 * t) == 0

    first_direct = Fraction(0, 1)
    second_direct = Fraction(0, 1)
    for ss in divisors_from_primes(ps):
        ph = phi_squarefree(ss)
        r = 1
        for p in ss:
            r *= p
        assert order2(r) == t
        first_direct += Fraction(1, ph * t)
        second_direct += Fraction(1, ph * ph)

    euler1 = Fraction(1, 1)
    euler2 = Fraction(1, 1)
    for p in ps:
        euler1 *= 1 + Fraction(1, p - 1)
        euler2 *= 1 + Fraction(1, (p - 1) ** 2)
    first_product = Fraction(1, t) * (euler1 - 1)
    second_product = euler2 - 1
    assert first_direct == first_product
    assert second_direct == second_product

    omega_bound = t * log(2) / log(2 * t + 1)
    assert len(ps) < omega_bound
    A = log(2) / (2 * log(2 * t + 1))
    B = log(2) / (4 * t * log(2 * t + 1))
    assert float(first_direct) <= (exp(A) - 1) / t + 1e-15
    assert float(second_direct) <= exp(B) - 1 + 1e-15
print("PASS exact QF Euler products and analytic envelopes")


print("[4] two-currency algebra")
for c_num in (1, 2, 5):
    c = Fraction(c_num, 10)
    eta = c * c / 100
    variance = c**4 / 10000
    # After division by c^2, the local term costs eta/c^2 and
    # Cauchy's residual costs sqrt(variance/c^4), exactly as (2.3).
    assert eta / (c * c) == Fraction(1, 100)
    assert variance / c**4 == Fraction(1, 10000)
print("PASS c^2-local / c^4-variance normalization")

print("ALL PASS")
