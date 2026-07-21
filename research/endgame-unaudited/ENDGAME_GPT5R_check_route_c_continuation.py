#!/usr/bin/env python3
"""Exact finite checks for ENDGAME_GPT5R_ROUTE_C_CONTINUATION.md.

The analytic concentration and algebraic-norm arguments are proved in the
manuscript.  This checker verifies the rational margins, signed-base uniqueness,
and the rational group-ring orbit identity without floating-point arithmetic.
"""

from fractions import Fraction
from itertools import product


ALPHA = Fraction(18167, 100000)


def ord2(r: int) -> int:
    x = 1
    for h in range(1, r):
        x = (2 * x) % r
        if x == 1:
            return h
    raise AssertionError("order missing")


def add(u, v):
    return tuple(a + b for a, b in zip(u, v))


def scale(c, u):
    return tuple(c * a for a in u)


def basis(r: int, a: int):
    out = [Fraction(0) for _ in range(r)]
    out[a % r] = Fraction(1)
    return tuple(out)


def cyclic_mul(u, v):
    r = len(u)
    out = [Fraction(0) for _ in range(r)]
    for i, a in enumerate(u):
        for j, b in enumerate(v):
            out[(i + j) % r] += a * b
    return tuple(out)


def orbit_formula_check():
    # Equality is checked in Q[C_r], hence it implies the complex identity
    # after substituting the r-th root of unity.
    for r in (3, 5, 7, 11, 13, 17, 19, 23):
        h = ord2(r)
        for a in range(1, r):
            for m in range(1, 3 * h + 3):
                zs = [basis(r, a * pow(2, j, r)) for j in range(1, m + 2)]
                f = tuple(sum(zs[j][u] for j in range(m)) for u in range(r))
                direct = [Fraction(0) for _ in range(r)]
                for i in range(m):
                    for j in range(i + 1, m):
                        direct[(a * pow(2, i + 1, r) + a * pow(2, j + 1, r)) % r] += 1
                rhs = scale(Fraction(1, 2), add(add(cyclic_mul(f, f), scale(-1, f)), add(zs[0], scale(-1, zs[m]))))
                assert tuple(direct) == rhs, (r, a, m)
        print(f"r={r:2d}, h={h:2d}: group-ring orbit identity PASS")


def signed_base_unique(ds, q):
    return sum(d * q ** (j + 1) for j, d in enumerate(ds)) == 0


def truncated_product_law_check():
    for m in range(2, 6):
        q = m * m + 1
        for ns in product(range(-2, 3), repeat=m):
            if max(map(abs, ns)) > q - 3:
                continue
            survivors = []
            for cs in product((-1, 0, 1), repeat=m):
                ds = tuple(n + c for n, c in zip(ns, cs))
                if signed_base_unique(ds, q):
                    survivors.append(cs)
            expected = [tuple(-n for n in ns)] if all(abs(n) <= 1 for n in ns) else []
            assert survivors == expected, (m, q, ns, survivors, expected)
        print(f"m={m}, Q={q}: exact truncated-product law PASS")


def rational_margin_check():
    gap = ALPHA - Fraction(1, 8)
    assert gap == Fraction(5667, 100000)
    assert gap > 0
    for r in (3, 5, 7, 11, 13, 17, 19, 23, 31):
        h = ord2(r)
        lam = Fraction(1, 8 * h ** (2 * (r - 1)))
        d = min(lam / 4, gap / 4)
        eps = d / 4
        assert 0 < lam <= Fraction(1, 8) < ALPHA
        assert Fraction(1, 8) + d < ALPHA
        # At this explicit integer m the floor k is positive and the Markov
        # ratio 4k/(eps^2 m) is at most 1/4, exactly.
        m = (32 / (eps * eps)).numerator // (32 / (eps * eps)).denominator + 1
        k = (eps * eps * m / 16).numerator // (eps * eps * m / 16).denominator
        assert k >= 1
        assert Fraction(4 * k, 1) / (eps * eps * m) <= Fraction(1, 4)
        print(f"r={r:2d}, h={h:2d}: rational margins/concentration ratio PASS")


if __name__ == "__main__":
    rational_margin_check()
    orbit_formula_check()
    truncated_product_law_check()
    print("ALL GPT5R ROUTE-C CONTINUATION CHECKS PASSED")
