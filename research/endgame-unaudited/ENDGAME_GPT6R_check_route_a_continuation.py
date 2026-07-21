#!/usr/bin/env python3
"""Finite checks for ENDGAME_GPT6R_ROUTE_A_CONTINUATION.md.

The manuscript contains the proof.  This script checks the finite combinatorial
normalizations and the dyadic grid identity on small instances.
"""

from cmath import exp, pi
from collections import Counter
from itertools import combinations
from math import comb


def labels_for_jt(j: int, t: int):
    lower = [u for u in range(1, t) if u != j]
    for u, v in combinations(lower, 2):
        endpoints = (j, t, u, v)
        for aa in combinations(endpoints, 2):
            A = frozenset(aa)
            B = frozenset(set(endpoints) - set(A))
            h = sum(1 << b for b in B) - sum(1 << a for a in A)
            sigma = -1 if len(A.intersection({j, t})) % 2 else 1
            yield h, sigma


def check_t(t: int):
    q = 1 << (t + 1)
    gamma = {}
    total_labels = 0
    max_mod_unsigned = 0

    for j in range(1, t):
        hs = list(labels_for_jt(j, t))
        assert len(hs) == 6 * comb(t - 2, 2)
        total_labels += len(hs)

        unsigned = Counter(h % q for h, _ in hs)
        max_mod_unsigned = max(max_mod_unsigned, max(unsigned.values()))
        assert max(unsigned.values()) <= 6

        signed = Counter()
        for h, sigma in hs:
            signed[h % q] += sigma
        gamma[j] = signed

        lhs = 0.0
        for a in range(q):
            value = sum(c * exp(2j * pi * a * r / q) for r, c in signed.items())
            lhs += abs(value) ** 2
        rhs = q * sum(c * c for c in signed.values())
        assert abs(lhs - rhs) <= 1e-7 * max(1.0, rhs)
        assert sum(c * c for c in signed.values()) <= 6 * len(hs)

    odd_values = []
    for a in range(1, q, 2):
        energy = 0.0
        for signed in gamma.values():
            value = sum(c * exp(2j * pi * a * r / q) for r, c in signed.items())
            energy += abs(value) ** 2
        odd_values.append(energy)

    mean = sum(odd_values) / len(odd_values)
    assert mean < 36 * t**3 + 1e-7
    good = sum(value <= 72 * t**3 + 1e-7 for value in odd_values)
    assert good >= len(odd_values) // 2

    expected_total = 6 * (t - 1) * comb(t - 2, 2)
    assert total_labels == expected_total
    assert expected_total == 18 * comb(t - 1, 3)
    return max_mod_unsigned, mean, good, len(odd_values)


def check_occurrence_counts():
    for m in range(7, 20):
        total = 36 * comb(m, 4)
        restricted = sum(18 * comb(t - 1, 3) for t in range(4, m + 1))
        assert restricted * 2 == total


def main():
    check_occurrence_counts()
    rows = []
    for t in range(4, 11):
        rows.append((t,) + check_t(t))
    print("PASS: max-endpoint modular collisions, grid Parseval, good pools, counts")
    for t, mult, mean, good, total in rows:
        print(f"t={t:2d} max_mod_mult={mult} mean_G={mean:.6g} good={good}/{total}")


if __name__ == "__main__":
    main()
