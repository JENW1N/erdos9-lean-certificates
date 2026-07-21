#!/usr/bin/env python3
"""Finite checks for ENDGAME_GPT5B_BAND_MODE.md.

The script verifies the exact orbit formula for H(a/r,0), the limiting
Gauss-period constants, and the low-degree Fourier law of the normalized
squared reproducing kernel on small instances.  It is a verification aid,
not a substitute for the proofs.
"""

from cmath import exp, pi
from itertools import product


def e(x):
    return exp(2j * pi * x)


def ord2(r):
    x = 1
    for h in range(1, r):
        x = (2 * x) % r
        if x == 1:
            return h
    raise AssertionError("order not found")


def h_direct(r, a, m):
    z = [e(a * pow(2, j, r) / r) for j in range(1, m + 1)]
    return sum(z[i] * z[j] for i in range(m) for j in range(i + 1, m))


def h_orbit(r, a, m):
    h = ord2(r)
    z = lambda j: e(a * pow(2, j, r) / r)
    eta = sum(z(j) for j in range(1, h + 1))
    k, b = divmod(m, h)
    rem = sum(z(j) for j in range(1, b + 1))
    f = k * eta + rem
    return 0.5 * (f * f - f + z(1) - z(m + 1)), eta, h


def check_orbits():
    primes = [3, 5, 7, 11, 13, 17, 19, 23, 31, 47, 127]
    for r in primes:
        h = ord2(r)
        lambdas = []
        for a in range(1, r):
            for m in range(1, 4 * h + 3):
                lhs = h_direct(r, a, m)
                rhs, eta, _ = h_orbit(r, a, m)
                assert abs(lhs - rhs) < 2e-10 * max(1, m * m)
            _, eta, _ = h_orbit(r, a, h)
            assert abs(eta) > 1e-10
            lambdas.append(abs(eta) ** 2 / (8 * h * h))
        assert min(lambdas) > 0
        assert max(lambdas) <= 0.125 + 1e-12
        print(
            f"r={r:2d} h={h:2d}: orbit identity PASS; "
            f"kernel lambda range [{min(lambdas):.8g}, {max(lambdas):.8g}]"
        )

    raw_127 = 4 * abs(h_orbit(127, 1, 7)[1]) ** 2 / (8 * 7 * 7)
    alpha_live = 18167 / 100000
    assert raw_127 > alpha_live
    assert raw_127 / 4 < 1 / 8 < alpha_live
    print(
        f"r=127,a=1: raw={raw_127:.9f} > alpha={alpha_live:.5f}; "
        f"kernel center={raw_127/4:.9f} < 1/8 PASS"
    )


def signed_unique(ds, q):
    return sum(d * (q ** (j + 1)) for j, d in enumerate(ds)) == 0


def check_low_degree_law():
    # Expansion choices c=-1,0,1 have normalized coefficients
    # zbar/2, 1, z/2 up to orientation.  We check that the only zero
    # Q-frequency after multiplying by a low Laurent monomial is c=-n
    # coordinatewise, exactly as Lemma 2.1 requires.
    for m in range(2, 6):
        q = m * m + 1
        for ns in product(range(-2, 3), repeat=m):
            if max(map(abs, ns)) + 1 >= q - 1:
                continue
            survivors = []
            for cs in product((-1, 0, 1), repeat=m):
                ds = tuple(n + c for n, c in zip(ns, cs))
                if signed_unique(ds, q):
                    survivors.append(cs)
            expected = [tuple(-n for n in ns)] if all(abs(n) <= 1 for n in ns) else []
            assert survivors == expected, (m, q, ns, survivors, expected)
        print(f"m={m}, Q={q}: truncated product law PASS")


if __name__ == "__main__":
    check_orbits()
    check_low_degree_law()
    print("ALL BAND-MODE CHECKS PASSED")
