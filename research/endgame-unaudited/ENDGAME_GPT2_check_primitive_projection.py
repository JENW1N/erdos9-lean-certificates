#!/usr/bin/env python3
"""Exact/numerical checks for ENDGAME_GPT2_POSTNIKOV.md.

Numerics verify only.  The manuscript contains the proofs.
"""

from cmath import exp, pi
from itertools import combinations
from math import comb, sin
import random


def ee(x):
    return exp(2j * pi * x)


def unit_coordinates(q):
    r = q.bit_length() - 1
    ncyc = 1 << (r - 2)
    powers = {}
    v = 1
    for b in range(ncyc):
        powers[v] = (0, b)
        powers[(-v) % q] = (1, b)
        v = (5 * v) % q
    assert len(powers) == q // 2
    return powers


def primitive_characters(q):
    r = q.bit_length() - 1
    ncyc = 1 << (r - 2)
    coords = unit_coordinates(q)
    chars = []
    for sigma in (0, 1):
        for A in range(1, ncyc, 2):
            vals = {}
            for u, (delta, b) in coords.items():
                vals[u] = ((-1) ** (sigma * delta)) * ee(A * b / ncyc)
            chars.append(vals)
    assert len(chars) == q // 4
    return chars


def what(h, X):
    if h == 0:
        return 1.0 / X
    z = pi * h / X
    return (sin(z) / z) ** 2 / X


def check_projection(q, seed):
    rng = random.Random(seed)
    chars = primitive_characters(q)
    lo, hi = q + 1, 4 * q
    coeff = {
        n: complex(rng.uniform(-1, 1), rng.uniform(-1, 1))
        for n in range(lo, hi)
        if n % 2
    }
    beta = 0.137 / q

    S = {}
    for u in range(q):
        S[u] = sum(c * ee(n * beta) for n, c in coeff.items() if n % q == u)
    V = sum(abs(S[u] - S[u + q // 2]) ** 2 for u in range(q // 2))

    Echar = 0.0
    for chi in chars:
        T = sum(c * chi[n % q].conjugate() * ee(n * beta) for n, c in coeff.items())
        Echar += abs(T) ** 2
    assert abs(V - (4 / q) * Echar) < 1e-8 * max(1.0, V)

    Eadd = 0.0
    for a in range(1, q, 2):
        P = sum(c * ee(n * (a / q + beta)) for n, c in coeff.items())
        Eadd += abs(P) ** 2
    assert abs(Eadd - (q / 2) * V) < 1e-8 * max(1.0, Eadd)
    assert abs(Eadd - 2 * Echar) < 1e-8 * max(1.0, Eadd)

    # Triangularly smoothed primitive energy, evaluated two exact finite ways.
    X = 8 * q
    direct = 0j
    for chi in chars:
        for n, cn in coeff.items():
            for m, cm in coeff.items():
                direct += (
                    cn
                    * cm.conjugate()
                    * chi[n % q].conjugate()
                    * chi[m % q]
                    * what(n - m, X)
                )
    comb_sum = 0j
    for n, cn in coeff.items():
        for m, cm in coeff.items():
            h = n - m
            if h % (q // 2) == 0:
                t = h // (q // 2)
                comb_sum += (q / 4) * ((-1) ** t) * what(h, X) * cn * cm.conjugate()
    assert abs(direct - comb_sum) < 1e-8 * max(1.0, abs(direct))


def check_collision_census(m, r):
    pairs = list(combinations(range(1, m + 1), 2))
    q = 1 << r
    counts = {}
    for A in pairs:
        residue = sum(1 << a for a in A) % q
        counts[residue] = counts.get(residue, 0) + 1
    brute = sum(v * v for v in counts.values())
    H = m - r + 1
    formula = comb(H, 2) ** 2 + (r - 1) * H**2 + comb(r - 1, 2)
    assert brute == formula

    if r > 1:
        qm = 1 << (r - 1)
        counts_m = {}
        for A in pairs:
            residue = sum(1 << a for a in A) % qm
            counts_m[residue] = counts_m.get(residue, 0) + 1
        primitive_average_count = 2 * brute - sum(v * v for v in counts_m.values())
        primitive_average_fourier = 0.0
        for a in range(1, q, 2):
            G = sum(ee(a * sum(1 << x for x in A) / q) for A in pairs)
            primitive_average_fourier += abs(G) ** 2
        primitive_average_fourier /= q // 2
        assert abs(primitive_average_fourier - primitive_average_count) < 1e-7


def main():
    for i, q in enumerate((8, 16, 32, 64)):
        check_projection(q, 20260721 + i)
    for m, r in ((8, 3), (10, 4), (12, 6), (13, 7)):
        check_collision_census(m, r)
    print("PASS: primitive projection, additive identity, comb formula, collision census")


if __name__ == "__main__":
    main()
