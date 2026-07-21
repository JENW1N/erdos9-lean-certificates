#!/usr/bin/env python3
"""Finite exact checks for ENDGAME_GPT7_ROUTE_B.md.

These checks verify; they do not replace the proofs in the manuscript.
"""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import ceil, comb, prod


def order_two(q: int) -> int:
    assert q >= 3 and q % 2 == 1
    value = 2 % q
    order = 1
    while value != 1:
        value = (2 * value) % q
        order += 1
        assert order <= q
    return order


def labels(m: int):
    pairs = list(combinations(range(1, m + 1), 2))
    out = []
    for a_set in pairs:
        for b_set in pairs:
            if set(a_set).isdisjoint(b_set):
                shift = sum(1 << b for b in b_set) - sum(1 << a for a in a_set)
                out.append((a_set, b_set, shift))
    return out


def falling(m: int, r: int) -> int:
    return prod(range(m - r + 1, m + 1)) if r else 1


def check_native_t4_identity(m: int) -> None:
    # Deterministic nonconstant integer field; exact real arithmetic suffices.
    cube = list(product((0, 1), repeat=m))
    field = {x: 1 + sum((j + 2) * bit for j, bit in enumerate(x)) for x in cube}

    lhs = 0
    for u in cube:
        support = [j for j, bit in enumerate(u) if bit]
        packet = 0
        for deleted in combinations(support, 2):
            x = list(u)
            for j in deleted:
                x[j] = 0
            packet += field[tuple(x)]
        lhs += packet * packet

    d0 = d1 = d2 = 0
    for x in cube:
        k = sum(x)
        d0 += comb(m - k, 2) * field[x] ** 2
        for a in range(m):
            if x[a] != 1:
                continue
            for b in range(m):
                if x[b] != 0:
                    continue
                y = list(x)
                y[a], y[b] = 0, 1
                d1 += (m - k - 1) * field[x] * field[tuple(y)]
        ones = [j for j, bit in enumerate(x) if bit]
        zeros = [j for j, bit in enumerate(x) if not bit]
        for a_set in combinations(ones, 2):
            for b_set in combinations(zeros, 2):
                y = list(x)
                for a in a_set:
                    y[a] = 0
                for b in b_set:
                    y[b] = 1
                d2 += field[x] * field[tuple(y)]
    assert lhs == d0 + d1 + d2


def main() -> None:
    for m in range(4, 11):
        family = labels(m)
        expected_size = comb(m, 2) * comb(m - 2, 2)
        assert len(family) == expected_size

        multiplicity = Counter(shift for _, _, shift in family)
        assert max(multiplicity.values()) <= 3
        assert sum(value * value for value in multiplicity.values()) == (
            expected_size + 2 * (m - 4) ** 2 * (m + 1)
        )

        for q in range(3, 200, 2):
            order = order_two(q)
            classes = Counter(shift % q for _, _, shift in family)
            bound = Fraction(m**3 * ceil(m / order), 4)
            assert max(classes.values()) <= bound

            # Q2W collision identity: 2q | even difference iff q | difference.
            odd_collisions = sum(value * value for value in classes.values())
            even_classes = Counter(shift % (2 * q) for _, _, shift in family)
            even_collisions = sum(value * value for value in even_classes.values())
            assert odd_collisions == even_collisions

        diameter = 3 * (1 << m) - 12
        top_q = diameter + 1
        if top_q % 2 == 0:
            top_q += 1
        top_classes = Counter(shift % top_q for _, _, shift in family)
        assert max(top_classes.values()) <= 3

        # Exact full-cube Thue--Morse/T4 moment.
        lhs_moment = Fraction(
            sum(comb(m, k) * comb(k, 2) ** 2 for k in range(m + 1)), 2**m
        )
        rhs_moment = Fraction(falling(m, 4), 64) + Fraction(
            falling(m, 3), 8
        ) + Fraction(falling(m, 2), 8)
        assert lhs_moment == rhs_moment

    for m in range(4, 8):
        check_native_t4_identity(m)

    print("ENDGAME_GPT7 Route-B exact checks: PASS")


if __name__ == "__main__":
    main()
