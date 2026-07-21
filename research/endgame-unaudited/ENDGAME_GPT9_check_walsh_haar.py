#!/usr/bin/env python3
"""Exact-count / floating-phase checks for ENDGAME_GPT9_WALSH_HAAR.md.

The proof in the manuscript is algebraic.  These computations only verify the
normalizations on small instances.
"""

from __future__ import annotations

import cmath
import itertools
import math
import random


def e(x: float) -> complex:
    return cmath.exp(2j * math.pi * x)


def bit(n: int, j: int) -> int:
    return (n >> j) & 1


def walsh(n: int, positions: tuple[int, ...]) -> int:
    return -1 if sum(bit(n, j) for j in positions) % 2 else 1


def check_walsh_haar(t: int, beta: float, seed: int) -> None:
    q = 1 << (t + 1)
    M = q // 2
    rng = random.Random(seed)
    # Several representatives in every residue class; no parity restriction is
    # imposed so that the full q/2-dimensional identity is tested.
    coeff = {
        n: complex(rng.randint(-3, 3), rng.randint(-3, 3))
        for n in range(5 * q + 3)
    }

    def P(alpha: float) -> complex:
        return sum(a * e(n * alpha) for n, a in coeff.items())

    S = []
    for v in range(q):
        S.append(
            sum(a * e(n * beta) for n, a in coeff.items() if n % q == v)
        )
    delta = [S[u] - S[u + M] for u in range(M)]

    all_level_energy = 0.0
    for mask in range(1 << t):
        T = tuple(j for j in range(t) if (mask >> j) & 1)
        lhs = sum(
            a * walsh(n, T + (t,)) * e(n * beta)
            for n, a in coeff.items()
        )
        rhs = sum(walsh(u, T) * delta[u] for u in range(M))
        assert abs(lhs - rhs) < 2e-8
        all_level_energy += abs(lhs) ** 2

    residue_energy = M * sum(abs(z) ** 2 for z in delta)
    additive_energy = sum(abs(P(beta + a / q)) ** 2 for a in range(1, q, 2))
    assert abs(all_level_energy - residue_energy) < 2e-6
    assert abs(additive_energy - residue_energy) < 2e-6


def check_odd_support_duplication(t: int, beta: float, seed: int) -> None:
    q = 1 << (t + 1)
    M = q // 2
    rng = random.Random(seed)
    coeff = {
        n: complex(rng.randint(-3, 3), rng.randint(-3, 3))
        for n in range(5 * q + 3)
        if n % 2
    }

    def P(alpha: float) -> complex:
        return sum(a * e(n * alpha) for n, a in coeff.items())

    eligible = 0.0
    for mask in range(1 << (t - 1)):
        T = tuple(j + 1 for j in range(t - 1) if (mask >> j) & 1)
        value = sum(
            a * walsh(n, T + (t,)) * e(n * beta)
            for n, a in coeff.items()
        )
        with_zero = sum(
            a * walsh(n, (0,) + T + (t,)) * e(n * beta)
            for n, a in coeff.items()
        )
        assert abs(with_zero + value) < 2e-8
        eligible += abs(value) ** 2

    additive = sum(abs(P(beta + a / q)) ** 2 for a in range(1, q, 2))
    assert abs(additive - 2 * eligible) < 2e-6


def check_sector_occurrences(m: int, s: int) -> None:
    labels = []
    universe = range(1, m + 1)
    for A in itertools.combinations(universe, 2):
        remaining = [x for x in universe if x not in A]
        for B in itertools.combinations(remaining, 2):
            labels.append((frozenset(A), frozenset(B)))

    by_top = {t: 0 for t in universe}
    total = 0
    for A, B in labels:
        endpoints = sorted(A | B)
        for J in itertools.combinations(endpoints, s):
            by_top[max(J)] += 1
            total += 1

    assert total == len(labels) * math.comb(4, s)
    multiplier = 6 * math.comb(m - s, 4 - s)
    assert total == math.comb(m, s) * multiplier
    for t in universe:
        expected = math.comb(t - 1, s - 1) * multiplier
        assert by_top[t] == expected


def main() -> None:
    for t in range(2, 7):
        check_walsh_haar(t=t, beta=math.sqrt(2) / 100, seed=1000 + t)
        check_odd_support_duplication(
            t=t, beta=math.sqrt(3) / 100, seed=2000 + t
        )
    for m in range(5, 10):
        for s in range(1, 5):
            check_sector_occurrences(m, s)
    print("PASS: Walsh-Haar identities, odd-support duplication, and sector counts")


if __name__ == "__main__":
    main()
