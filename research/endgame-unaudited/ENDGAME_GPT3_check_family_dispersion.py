#!/usr/bin/env python3
"""Exact finite checks for ENDGAME_GPT3_FAMILY_DISPERSION.md.

These checks verify bookkeeping only; they are not used as proofs.
"""

from collections import Counter
from itertools import combinations
from math import ceil, comb


def family(m):
    pairs = list(combinations(range(1, m + 1), 2))
    out = []
    for b in pairs:
        sb = (1 << b[0]) + (1 << b[1])
        for c in pairs:
            if set(b).isdisjoint(c):
                sc = (1 << c[0]) + (1 << c[1])
                out.append((b, c, sb - sc))
    return out


def order_two(q):
    x = 2 % q
    e = 1
    while x != 1:
        x = (2 * x) % q
        e += 1
        assert e <= q
    return e


def check_census_and_incidence():
    for m in range(8, 13):
        fam = family(m)
        counts = Counter(h for _, _, h in fam)
        hist = Counter(counts.values())
        n3 = (m - 4) * (m - 5)
        n2 = (m - 4) * (m * m - 6 * m + 11)
        n1 = (m - 1) * (m**3 - 13 * m * m + 66 * m - 112) // 4
        M = 6 * comb(m, 4)
        E = (m**4 + 2 * m**3 - 45 * m * m + 58 * m + 128) // 4
        assert len(fam) == M
        assert max(counts.values()) <= 3
        assert (hist[1], hist[2], hist[3]) == (n1, n2, n3)
        assert sum(v * v for v in counts.values()) == E
        assert M - n1 == 2 * m**3 - 17 * m * m + 43 * m - 28

        for q in range(3, 80, 2):
            e = order_two(q)
            occ = Counter(h % q for _, _, h in fam)
            assert 4 * max(occ.values()) <= m**3 * ceil(m / e)
            pair_energy = sum(v * v for v in occ.values())
            assert pair_energy <= M * m**3 * ceil(m / e) // 4


def bits(x, m):
    return tuple((x >> j) & 1 for j in range(m))


def weight_value(x, m):
    b = bits(x, m)
    return (1 + sum((j + 1) * bit for j, bit in enumerate(b))) * (
        -1 if sum(b) % 2 else 1
    )


def check_native_vertex_identity(m=6):
    pairs = list(combinations(range(m), 2))
    vals = [weight_value(x, m) for x in range(1 << m)]

    vertex = 0
    for u in range(1 << m):
        supp = [j for j in range(m) if (u >> j) & 1]
        total = 0
        for b in combinations(supp, 2):
            total += vals[u ^ (1 << b[0]) ^ (1 << b[1])]
        vertex += total * total

    d0 = 0
    d1 = 0
    d2 = 0
    for x in range(1 << m):
        bx = bits(x, m)
        k = sum(bx)
        d0 += comb(m - k, 2) * vals[x] * vals[x]
        for a in range(m):
            if bx[a]:
                continue
            for c in range(m):
                if not bx[c]:
                    continue
                y = x ^ (1 << a) ^ (1 << c)
                d1 += (m - k - 1) * vals[x] * vals[y]
        zeros = [j for j in range(m) if not bx[j]]
        ones = [j for j in range(m) if bx[j]]
        for b in combinations(zeros, 2):
            for c in combinations(ones, 2):
                y = x
                for j in b + c:
                    y ^= 1 << j
                d2 += vals[x] * vals[y]
    assert vertex == d0 + d1 + d2


def check_mersenne_alias():
    t = 5
    m = 1 << t
    q = (1 << t) - 1
    fam = family(m)
    M = len(fam)
    occ = Counter(h % q for _, _, h in fam)
    assert order_two(q) == t
    assert len(occ) <= t**4
    assert sum(v * v for v in occ.values()) * t**4 >= M * M
    assert q % 3 and q % 5


if __name__ == "__main__":
    check_census_and_incidence()
    check_native_vertex_identity()
    check_mersenne_alias()
    print("ALL EXACT CHECKS PASS")
