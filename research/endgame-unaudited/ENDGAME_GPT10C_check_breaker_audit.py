#!/usr/bin/env python3
"""Independent exact checks for ENDGAME_GPT10C_BREAKER_AUDIT.md.

The script deliberately does not import any of the source checkers.  It checks
the ultrasharp C4 rational certificate, the two vertex multiplicity identities
on exact Gaussian-integer fields, and the polynomial exponent ledger in the
GPT-6 pocket estimate.  The cited MMR and Vaughan inputs are theorem inputs,
not numerical claims, and are audited textually in the manuscript.
"""

from fractions import Fraction as F
from itertools import combinations


def cadd(z, w):
    return z[0] + w[0], z[1] + w[1]


def cmul_conj(z, w):
    # (a+ib)(c-id)
    return z[0] * w[0] + z[1] * w[1], z[1] * w[0] - z[0] * w[1]


def norm2(z):
    return z[0] * z[0] + z[1] * z[1]


def exact_c4_certificate():
    alpha = F(18166889563441, 10**14)
    rho = F(60277507518876, 10**14)
    s = F(152715676124304, 10**14)

    gap = 2 * alpha - rho * rho
    assert gap == F(2955406481039, 625000000000000000000000000)
    assert F(1, 211476832039793) < gap
    assert F(1, 211476832039792) >= gap

    x = s * s / 4
    term = F(1)
    i0_partial = F(1)
    for k in range(1, 9):
        term *= x / (k * k)
        i0_partial += term
    t9 = term * x / 81
    ratio = x / 100
    i0_upper = i0_partial + t9 / (1 - ratio)
    i0_simple = F(1673750511250158, 10**15)
    assert 0 < ratio < 1
    assert i0_upper < i0_simple

    y = s * rho
    term = F(1)
    exp_partial = F(1)
    for k in range(1, 16):
        term *= y / k
        exp_partial += term
    exp_simple = F(2510625766875247, 10**15)
    assert exp_partial > exp_simple
    assert exp_simple - F(3, 2) * i0_simple == F(1, 10**14)
    print("PASS C4-ULTRA: exact rate, event inclusion, and 10^-14 margin")


def field_value(x):
    return ((37 * x + 11) % 17 - 8, (19 * x + 5) % 13 - 6)


def native_vertex_identity(m=7, kept=(2, 3, 4)):
    f = {x: field_value(x) for x in range(1 << m)}
    kept = set(kept)

    vertex = (0, 0)
    for u in range(1 << m):
        if u.bit_count() - 2 not in kept:
            continue
        support = [a for a in range(m) if (u >> a) & 1]
        deletion_sum = (0, 0)
        for a, b in combinations(support, 2):
            deletion_sum = cadd(deletion_sum, f[u ^ (1 << a) ^ (1 << b)])
        vertex = cadd(vertex, (norm2(deletion_sum), 0))

    diagonal = (0, 0)
    one_exchange = (0, 0)
    two_exchange = (0, 0)
    for x in range(1 << m):
        k = x.bit_count()
        if k not in kept:
            continue
        ones = [a for a in range(m) if (x >> a) & 1]
        zeros = [a for a in range(m) if not ((x >> a) & 1)]
        diagonal = cadd(diagonal, (len(list(combinations(zeros, 2))) * norm2(f[x]), 0))
        for a in ones:
            for b in zeros:
                y = x ^ (1 << a) ^ (1 << b)
                prod = cmul_conj(f[x], f[y])
                one_exchange = cadd(one_exchange, ((m - k - 1) * prod[0], (m - k - 1) * prod[1]))
        for A in combinations(ones, 2):
            for B in combinations(zeros, 2):
                y = x
                for a in A + B:
                    y ^= 1 << a
                two_exchange = cadd(two_exchange, cmul_conj(f[x], f[y]))

    rhs = cadd(diagonal, cadd(one_exchange, two_exchange))
    assert vertex == rhs
    assert vertex[1] == one_exchange[1] == two_exchange[1] == 0
    print("PASS VERTEX-NATIVE: C(m-k,2), m-k-1, 1 on exact complex field")


def multitorus_overlap_identity(m=6, kept=(2, 3, 4)):
    f = {x: field_value(x) for x in range(1 << m)}
    kept = set(kept)
    pairs = list(combinations(range(m), 2))

    lhs = (0, 0)
    for A in pairs:
        for B in pairs:
            if len(set(A) & set(B)) != 1:
                continue
            avec = sum(1 << a for a in A)
            bvec = sum(1 << b for b in B)
            for x in range(1 << m):
                if x.bit_count() not in kept:
                    continue
                # Orthogonality requires y=x+1_A-1_B coordinatewise.  This
                # is Boolean exactly when the unique A\B bit is 0 and B\A is 1.
                a = next(iter(set(A) - set(B)))
                c = next(iter(set(B) - set(A)))
                if ((x >> a) & 1) or not ((x >> c) & 1):
                    continue
                y = x ^ (1 << a) ^ (1 << c)
                lhs = cadd(lhs, cmul_conj(f[x], f[y]))

    one = (0, 0)
    for a in range(m):
        for c in range(m):
            if a == c:
                continue
            for x in range(1 << m):
                if x.bit_count() not in kept:
                    continue
                if ((x >> a) & 1) or not ((x >> c) & 1):
                    continue
                y = x ^ (1 << a) ^ (1 << c)
                one = cadd(one, cmul_conj(f[x], f[y]))
    rhs = ((m - 2) * one[0], (m - 2) * one[1])
    assert lhs == rhs
    assert lhs[1] == rhs[1] == 0
    print("PASS VERTEX-LIFT: unrestricted overlap coefficient m-2 exactly")


def pocket_exponent_ledger():
    # Delta=gamma-B>0 and delta=Delta/8 in GPT-6.
    Delta = F(37, 20)
    delta = Delta / 8
    main = F(4) - Delta + 2 * delta
    residual_before_log = F(4) - Delta + delta
    residual_after_log = residual_before_log + Delta / 8
    stable_headline = F(4) - Delta / 2
    assert main == residual_after_log == F(4) - 3 * Delta / 4
    assert main < stable_headline < 4
    print("PASS GPT6-POCKET: both bridge terms gain 3(gamma-B)/4; headline gain 1/2 is valid")


if __name__ == "__main__":
    exact_c4_certificate()
    native_vertex_identity()
    multitorus_overlap_identity()
    pocket_exponent_ledger()
    print("ENDGAME_GPT10C breaker audit: ALL EXACT CHECKS PASS")
