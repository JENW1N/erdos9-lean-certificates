#!/usr/bin/env python3
"""Finite exact checks for ENDGAME_GPTCB_HEC_MIDDLEBOX.md."""

from itertools import combinations, product
from math import comb


m = 6
middle = (2, 3, 4, 5)
L = len(middle)
pairs = list(combinations(middle, 2))

# Enumerate every full-circle binary relation for all x,y and middle-box
# 2-sets.  Record the three c=0 census sectors and every nonzero alias vector.
census = {"disjoint": 0, "one_overlap": 0, "diagonal": 0}
aliases = set()

for x_bits in product((0, 1), repeat=m):
    x = (None,) + x_bits
    for y_bits in product((0, 1), repeat=m):
        y = (None,) + y_bits
        for A in pairs:
            for B in pairs:
                c = tuple(
                    x[a] - y[a] - (a in A) + (a in B)
                    for a in range(1, m + 1)
                )
                binary_frequency = sum(c[a - 1] * (1 << a) for a in range(1, m + 1))
                if binary_frequency:
                    continue
                if all(value == 0 for value in c):
                    overlap = len(set(A) & set(B))
                    sector = {0: "disjoint", 1: "one_overlap", 2: "diagonal"}[overlap]
                    census[sector] += 1
                else:
                    # The new restricted-hash point: an alias cannot avoid I.
                    assert any(c[a - 1] for a in middle)
                    aliases.add(c)

expected_census = {
    "disjoint": comb(L, 2) * comb(L - 2, 2) * 2 ** (m - 4),
    "one_overlap": L * (L - 1) * (L - 2) * 2 ** (m - 2),
    "diagonal": comb(L, 2) * 2**m,
}
assert census == expected_census

# With r=1, exhaust all 3^L hashes.  Every nonzero alias must survive exactly
# 3^(L-1) hashes, i.e. with probability 1/3.  The r-coordinate proof tensors.
hashes = list(product(range(3), repeat=L))
for c in aliases:
    survivors = sum(
        1
        for rho in hashes
        if sum(c[a - 1] * rho[j] for j, a in enumerate(middle)) % 3 == 0
    )
    assert survivors == 3 ** (L - 1)

print("PASS: exact restricted c=0 census", census)
print("PASS:", len(aliases), "nonzero aliases all touch the middle box")
print("PASS: every alias survives exactly 3^(L-1) of the 3^L hashes")
