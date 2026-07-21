"""R2 re-verification, part 2: exact 65535-class x 256-cell Fermat-block joint census.
J_SF(c) = (1/256) * sum_{u,w mod 16} prod_{p in {3,5,17,257}} (p/(p-1)) * [p !| c - 2^u - 2^w]
Exact rationals via Fraction. Independent of the (deleted) r2_fermat_floor_enum.py."""
from fractions import Fraction
from itertools import product

PS = [3, 5, 17, 257]
M = 3 * 5 * 17 * 257
assert M == 65535
D = 16  # lcm of orders 2,4,8,16

# per prime: kill[c mod p] = set/bitmask of cells (u,w) with 2^u+2^w == c (mod p)
tables = {}
for p in PS:
    pw = [pow(2, u, p) for u in range(D)]
    t = [0] * p
    for u in range(D):
        for w in range(D):
            r = (pw[u] + pw[w]) % p
            t[r] |= 1 << (u * D + w)
    tables[p] = t

FULL = (1 << 256) - 1
weight = Fraction(1, 1)
for p in PS:
    weight *= Fraction(p, p - 1)
assert weight == Fraction(65535, 32768)

# enumerate classes via CRT residue tuples
surv_count = {}   # survivors s -> number of classes
min_s, argmin = 999, []
total_s = 0
for c in range(M):  # c ranges over all residues mod 65535 (gcd with 2 irrelevant; all classes)
    alive = FULL
    for p in PS:
        alive &= ~tables[p][c % p]
    s = bin(alive & FULL).count("1")
    total_s += s
    surv_count[s] = surv_count.get(s, 0) + 1
    if s < min_s:
        min_s, argmin = s, [c]
    elif s == min_s:
        argmin.append(c)

Jmin = Fraction(min_s, 256) * weight
print("min survivors =", min_s, " argmin classes =", argmin)
print("J_min =", Jmin, "=", float(Jmin))
print("survivor histogram (lowest 5):", sorted(surv_count.items())[:5])
# exact-marginal identity: E_c[J] = 1  <=>  sum_c s(c) * weight / 256 = 65535
EJ = Fraction(total_s, 256) * weight / M
print("E_c[J] =", EJ)

banked = Fraction(1,2)*Fraction(3,4)*Fraction(7,8)*Fraction(15,16)*weight  # prod sigma_p(0)
print("banked product factor at fingerprint class =", float(banked))
print("ratio =", float(Jmin and banked / Jmin))

assert min_s == 16
assert argmin == [0], "unique argmin = fingerprint class 65535 | c"
assert Jmin == Fraction(65535, 524288)
assert EJ == 1
next_classes = sorted(surv_count.items())[1]
print("next-lowest:", next_classes, "then", sorted(surv_count.items())[2])
assert next_classes == (31, 16), next_classes
assert sorted(surv_count.items())[2] == (32, 240)
print("ALL FERMAT-BLOCK ASSERTIONS PASS")
