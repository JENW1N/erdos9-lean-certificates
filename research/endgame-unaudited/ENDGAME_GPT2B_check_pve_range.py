#!/usr/bin/env python3
"""Numerical checks for ENDGAME_GPT2B_PVE_RANGE.md.

The manuscript contains the proofs.  This script checks constants in the
signed projector, its Cauchy bound, the exponent ledger, and the aligned
Type-II sign.
"""

from collections import defaultdict
import random

from ENDGAME_GPT2_check_primitive_projection import (
    ee,
    primitive_characters,
    what,
)


def check_signed_cauchy(q, X, seed):
    rng = random.Random(seed)
    chars = primitive_characters(q)
    coeff = {
        n: complex(rng.uniform(-1, 1), rng.uniform(-1, 1))
        for n in range(X // 2 + 1, X)
        if n % 2
    }
    beta = 0.217 / X

    char_mass = 0.0
    for chi in chars:
        value = sum(
            c * chi[n % q].conjugate() * ee(n * beta)
            for n, c in coeff.items()
        )
        char_mass += abs(value) ** 2

    classes = {}
    for a in range(q):
        classes[a] = sum(
            c * ee(n * beta) for n, c in coeff.items() if n % q == a
        )
    signed_mass = (q / 4) * sum(
        abs(classes[a] - classes[a + q // 2]) ** 2
        for a in range(q // 2)
    )
    assert abs(char_mass - signed_mass) < 1e-8 * max(1.0, char_mass)

    fixed_bound = ((X + q) / 4) * sum(abs(c) ** 2 for c in coeff.values())
    assert char_mass <= fixed_bound * (1 + 1e-12)

    energy = 0j
    for chi in chars:
        for n, cn in coeff.items():
            for m, cm in coeff.items():
                energy += (
                    cn
                    * cm.conjugate()
                    * chi[n % q].conjugate()
                    * chi[m % q]
                    * what(n - m, X)
                )
    integrated_bound = (
        (1 + q / X) / 4 * sum(abs(c) ** 2 for c in coeff.values())
    )
    assert energy.real <= integrated_bound * (1 + 1e-10)
    assert abs(energy.imag) < 1e-9 * max(1.0, abs(energy.real))


def check_ledger():
    for c in (0.1, 0.35, 0.7, 0.9, 0.99):
        u = v = (1 - c) / 4
        worst_type_i = 2 * (u + v) + 2 * c - 1
        assert abs(worst_type_i - c) < 1e-12
        assert worst_type_i < 1
        assert u + v < 1
        assert u < 1 - v

    # Standard U=V=X^(1/3): test points on both sides of each boundary.
    assert 2 * 0.65 - 1 / 3 < 1
    assert 2 * 0.68 - 1 / 3 > 1
    assert 2 * 0.32 + 1 / 3 < 1
    assert 2 * 0.34 + 1 / 3 > 1


def check_aligned_witness():
    q = 32
    X = 1 << 20
    eta = 0.04
    root = X ** 0.5
    mset = [
        m
        for m in range(int(root), int((1 + eta) * root) + 1)
        if m % 2
    ]
    nset = [
        n
        for n in range(int(0.6 * root), int(0.6 * (1 + eta) * root) + 1)
        if n % 2
    ]
    assert mset and nset
    assert min(mset) * min(nset) > X / 2
    assert max(mset) * max(nset) < 2 * X / 3

    chi0 = primitive_characters(q)[0]
    beta = 1 / (100 * X)
    direct = sum(
        chi0[m % q]
        * chi0[n % q]
        * chi0[(m * n) % q].conjugate()
        * ee(m * n * beta)
        for m in mset
        for n in nset
    )
    pair_count = len(mset) * len(nset)
    assert abs(direct) > 0.99 * pair_count

    multiplicity = defaultdict(int)
    for m in mset:
        for n in nset:
            multiplicity[m * n] += 1
    coeff = {k: chi0[k % q] * count for k, count in multiplicity.items()}

    for a in range(1, q // 2, 2):
        first = sum(
            c * ee(k * beta) for k, c in coeff.items() if k % q == a
        )
        second = sum(
            c * ee(k * beta)
            for k, c in coeff.items()
            if k % q == a + q // 2
        )
        reinforced = chi0[a] * (
            sum(
                count * ee(k * beta)
                for k, count in multiplicity.items()
                if k % q == a
            )
            + sum(
                count * ee(k * beta)
                for k, count in multiplicity.items()
                if k % q == a + q // 2
            )
        )
        assert abs((first - second) - reinforced) < 1e-9

    rigorous_arc_lower_bound = (
        2
        / (100 * X)
        * 0.99
        * (0.99 * pair_count) ** 2
    )
    assert rigorous_arc_lower_bound / X > 1e-10


def main():
    for i, q in enumerate((8, 16, 32)):
        check_signed_cauchy(q, 128, 20260721 + i)
    check_ledger()
    check_aligned_witness()
    print("PASS: signed Cauchy, Type-I ledger, aligned Type-II reinforcement")


if __name__ == "__main__":
    main()

