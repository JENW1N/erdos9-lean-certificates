#!/usr/bin/env python3
"""Exact finite certificate for ENDGAME_GPT8_ROLE_SPLIT.md."""

from itertools import combinations, product


def eps(x, j):
    return 1 - 2 * ((x >> j) & 1)


def add(z, w):
    return (z[0] + w[0], z[1] + w[1])


def neg(z):
    return (-z[0], -z[1])


def mul(z, w):
    return (z[0] * w[0] - z[1] * w[1],
            z[0] * w[1] + z[1] * w[0])


def conj(z):
    return (z[0], -z[1])


def scale(c, z):
    return (c * z[0], c * z[1])


ZERO = (0, 0)


def zsum(items):
    out = ZERO
    for z in items:
        out = add(out, z)
    return out


def sector_forms(g, m=4):
    """Return (S0, SA1, SA2, SB1, SB2, Ssame, Scross)."""
    nmax = 1 << m
    pairs = list(combinations(range(m), 2))
    labels = [(a, b) for a in pairs for b in pairs
              if set(a).isdisjoint(b)]
    out = [0] * 7
    for a, b in labels:
        h = sum(1 << j for j in b) - sum(1 << j for j in a)
        for x in range(nmax):
            y = x + h
            if not 0 <= y < nmax:
                continue
            v = g.get(x, 0) * g.get(y, 0)
            aa = [eps(x, j) for j in a]
            bb = [eps(x, j) for j in b]
            coeffs = (
                1,
                -aa[0], -aa[1], bb[0], bb[1],
                aa[0] * aa[1] + bb[0] * bb[1],
                -(aa[0] + aa[1]) * (bb[0] + bb[1]),
            )
            for i, c in enumerate(coeffs):
                out[i] += v * c
    return tuple(out)


# Native four-role identity (1.2).
for aa1, aa2, bb1, bb2 in product((-1, 1), repeat=4):
    u = (-aa1, -aa2, bb1, bb2)
    e2 = sum(u[i] * u[j] for i in range(4) for j in range(i + 1, 4))
    same = aa1 * aa2 + bb1 * bb2
    cross = -(aa1 + aa2) * (bb1 + bb2)
    assert e2 == same + cross


# Exact Gaussian-integer checks of (2.1)--(2.3), for many sign patterns and
# deterministic nontrivial z-values.
for m in range(2, 7):
    zs = [(j * j - 3 * j + 1, 2 * j - 5) for j in range(m)]
    for signs in product((-1, 1), repeat=m):
        f = zsum(zs)
        f2 = zsum(mul(z, z) for z in zs)
        r = zsum(scale(signs[j], zs[j]) for j in range(m))
        r2 = zsum(scale(signs[j], mul(zs[j], zs[j])) for j in range(m))
        pairs = list(combinations(range(m), 2))
        g0 = zsum(mul(zs[i], zs[j]) for i, j in pairs)
        q = zsum(scale(signs[i] * signs[j], mul(zs[i], zs[j]))
                 for i, j in pairs)
        d = zsum(scale(signs[i] + signs[j], mul(zs[i], zs[j]))
                 for i, j in pairs)
        assert scale(2, q) == add(mul(r, r), neg(f2))
        assert d == add(mul(f, r), neg(r2))

        k_same_direct = ZERO
        k_cross_direct = ZERO
        for a in pairs:
            za = mul(zs[a[0]], zs[a[1]])
            ea = signs[a[0]] * signs[a[1]]
            sa = signs[a[0]] + signs[a[1]]
            for b in pairs:
                zb = mul(zs[b[0]], zs[b[1]])
                eb = signs[b[0]] * signs[b[1]]
                sb = signs[b[0]] + signs[b[1]]
                phase = mul(zb, conj(za))
                k_same_direct = add(k_same_direct, scale(ea + eb, phase))
                k_cross_direct = add(k_cross_direct, scale(-sa * sb, phase))
        k_same_factored = add(mul(g0, conj(q)), mul(q, conj(g0)))
        k_cross_factored = neg(mul(d, conj(d)))
        assert k_same_direct == k_same_factored
        assert k_cross_direct == k_cross_factored
        assert k_cross_factored[1] == 0 and k_cross_factored[0] <= 0


# At m=4, h=9 has exactly one oriented label and -9 its reverse.
pairs4 = list(combinations(range(4), 2))
labels4 = [(a, b) for a in pairs4 for b in pairs4 if set(a).isdisjoint(b)]
by_h = {}
for a, b in labels4:
    h = sum(1 << j for j in b) - sum(1 << j for j in a)
    by_h.setdefault(h, []).append((a, b))
assert by_h[9] == [((0, 1), (2, 3))]
assert by_h[-9] == [((2, 3), (0, 1))]


# Nonnegative sign witnesses from Section 3.
for g, expected_pair in (
    ({0: 1, 9: 1}, (0, -4)),
    ({1: 1, 10: 1}, (-2, 0)),
    ({3: 1, 12: 1}, (4, 8)),
):
    values = sector_forms(g)
    assert values[5:] == expected_pair, (g, values)


# Low-sector-null separation witnesses from (4.1).
witnesses = (
    ({0: 1, 4: -1, 10: 1, 11: 1, 14: -1, 15: 1},
     (0, 0, 0, 0, 0, 4, 0)),
    ({0: 1, 4: 1, 10: -1, 11: 1, 14: 1, 15: 1},
     (0, 0, 0, 0, 0, -4, 0)),
    ({2: -1, 3: -1, 6: -1, 7: 1, 14: -1},
     (0, 0, 0, 0, 0, 0, 4)),
    ({1: 1, 2: -1, 3: -1, 5: 1, 6: 1, 7: -1},
     (0, 0, 0, 0, 0, 0, -4)),
)
for g, expected in witnesses:
    assert sector_forms(g) == expected, (g, sector_forms(g))

print("PASS: exact K2 role split, native signs, and four low-null witnesses")
