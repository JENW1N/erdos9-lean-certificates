#!/usr/bin/env python3
"""Third-generation exact enumeration of the four-Fermat joint census.
J_{S_F}(c) = (survivors(c)/256) * prod p/(p-1), p in {3,5,17,257}.
Enumerates all 65535 odd-part classes c mod 3*5*17*257 x 256 cells (u,w) mod 16.
Exact integer/Fraction arithmetic; bitmask union of per-prime kill sets.
"""
from fractions import Fraction
from itertools import product

PS = [3, 5, 17, 257]
M = 3 * 5 * 17 * 257
assert M == 65535
D = 16  # lcm of orders 2,4,8,16
CELLS = [(u, w) for u in range(D) for w in range(D)]
assert len(CELLS) == 256

# per-prime kill masks: mask_p[r] = bitmask of cells with 2^u+2^w == r (mod p)
masks = {}
for p in PS:
    mp = [0] * p
    for i, (u, w) in enumerate(CELLS):
        r = (pow(2, u, p) + pow(2, w, p)) % p
        mp[r] |= 1 << i
    masks[p] = mp

wprod = Fraction(1)
for p in PS:
    wprod *= Fraction(p, p - 1)
assert wprod == Fraction(65535, 32768)

hist = {}
argmin = []
min_surv = 257
tot = 0
for r3, r5, r17, r257 in product(range(3), range(5), range(17), range(257)):
    killed = masks[3][r3] | masks[5][r5] | masks[17][r17] | masks[257][r257]
    surv = 256 - bin(killed).count("1")
    hist[surv] = hist.get(surv, 0) + 1
    tot += surv
    if surv < min_surv:
        min_surv = surv
        argmin = [(r3, r5, r17, r257)]
    elif surv == min_surv:
        argmin.append((r3, r5, r17, r257))

print("survivor histogram (head):", sorted(hist.items())[:6])
print("min survivors:", min_surv, "argmin count:", len(argmin), "argmin:", argmin)
Jmin = Fraction(min_surv, 256) * wprod
print("min J =", Jmin, "=", float(Jmin))
EJ = Fraction(tot, 65535 * 256) * wprod
print("E_c[J] =", EJ)
# banked product factor at fingerprint class
banked = Fraction(1)
for p, k in zip(PS, [1, 2, 3, 4]):
    banked *= (1 - Fraction(1, 2**k)) * Fraction(p, p - 1)
print("banked prod sigma_p(0) =", banked, "=", float(banked))
print("ratio banked/true =", banked / Jmin, "=", float(banked / Jmin))
# fail-closed asserts on the R2 claims
assert min_surv == 16
assert len(argmin) == 1 and argmin[0] == (0, 0, 0, 0)  # fingerprint class 65535 | c
assert Jmin == Fraction(65535, 524288)
assert EJ == 1
assert sorted(hist.items())[:3] == [(16, 1), (31, 16), (32, 240)]
assert banked / Jmin == Fraction(315, 64)
print("ALL FERMAT-BLOCK ASSERTS PASS")
