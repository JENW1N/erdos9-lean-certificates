"""Independent spot-verification for FABLE_CENSUS_VERDICT (session b3ba2db7, 2026-07-20).
Exact rationals throughout. Asserts fail-closed."""
from fractions import Fraction as F
from sympy import isprime, n_order

# ---- 1. Rung inventory: all odd p <= 3000 with pure 2-power order ----
S = [p for p in range(3, 3001, 2) if isprime(p)]
assert len(S) == 429, len(S)
ords = {p: n_order(2, p) for p in S}
rung_primes = sorted(p for p in S if (ords[p] & (ords[p] - 1)) == 0)
assert rung_primes == [3, 5, 17, 257, 641], rung_primes
assert ords[641] == 64 and (2**32 + 1) % 641 == 0  # 641 | F5, rung v2 = 5
print("rung inventory {3,5,17,257,641} confirmed; 641|F5, ord=64")

# ---- 2. Fermat-block exact enumeration (independent, 4th implementation) ----
# classes c mod 65535, cells (u,w) mod 16, kill iff p | c - 2^u - 2^w
P4 = [3, 5, 17, 257]
d4 = {3: 2, 5: 4, 17: 8, 257: 16}
boost = F(1)
for p in P4:
    boost *= F(p, p - 1)
pw = [pow(2, u, 65535 * 1) for u in range(16)]  # 2^u mod anything via ints
surv_hist = {}
minJ, minC, tot = None, [], F(0)
for c in range(65535):
    s = 0
    for u in range(16):
        for w in range(16):
            val = c - 2**u - 2**w
            if all(val % p != 0 for p in P4):
                s += 1
    surv_hist[s] = surv_hist.get(s, 0) + 1
    J = F(s, 256) * boost
    tot += J
    if minJ is None or J < minJ:
        minJ, minC = J, [c]
    elif J == minJ:
        minC.append(c)
assert minJ == F(65535, 524288), minJ
assert minC == [0], minC  # unique argmin = fingerprint class 65535 | c
assert tot / 65535 == 1  # E_c[J] = 1 exact
head = sorted(surv_hist.items())[:3]
assert head == [(16, 1), (31, 16), (32, 240)], head
banked = F(1)
for p in P4:
    banked *= (1 - F(1, d4[p])) * F(p, p - 1)
assert banked == F(20643525, 33554432)
assert banked / minJ == F(315, 64)
print("Fermat block: min J = 65535/524288 unique at 65535|c; E=1 exact;")
print("  histogram head (16,1),(31,16),(32,240); banked/true = 315/64 =", float(F(315,64)))

# ---- 3. Pair alignment closed form {3,5} ----
joint_35 = (1 - F(1,2) - F(1,4)) * F(3,2) * F(5,4)
banked_35 = (1 - F(1,2)) * F(3,2) * (1 - F(1,4)) * F(5,4)
assert joint_35 == F(15, 32) and banked_35 == F(45, 64)
assert banked_35 / joint_35 == F(3, 2)
print("pair {3,5}: joint 15/32 vs banked 45/64, ratio 3/2; class mass 1/15 =", float(F(1,15)))

# ---- 4. S_1536 pool, D_S, sum 1/d_p ----
S1536 = [p for p in S if 1536 % ords[p] == 0]
assert S1536 == [3, 5, 7, 13, 17, 97, 193, 241, 257, 641, 673, 769], S1536
from math import lcm
DS = lcm(*[ords[p] for p in S1536])
assert DS == 384
sum_inv_d = sum(F(1, ords[p]) for p in S1536)
assert sum_inv_d == F(563, 384)  # > 1: certificate reweighting dead (CAVEAT 3.4)
prodS = F(1)
for p in S1536:
    prodS *= F(p, p - 1)
crude = prodS / DS**2
bare = F(1, DS**2)
print("S_1536 ok; D_S=384; sum 1/d_p = 563/384 > 1")
print(f"  uniform floor: D_S^-2 = {float(bare):.3e} (R2's printed 6.8e-6 = this, valid understatement);")
print(f"  boosted D_S^-2*prod = {float(crude):.3e} (the sharper value of R2's displayed formula)")
assert 6.7e-6 < float(bare) < 6.9e-6      # R2's printed number = bare D_S^-2, fail-closed valid
assert 1.7e-5 < float(crude) < 1.8e-5     # true value of the displayed formula (note for verdict)

# ---- 5. Ledger arithmetic (R2) ----
assert 176380 + 5760 == 182140 < 184320 == 120 * 1536
assert 184320 - 182140 == 2180 and 184320 - 176380 == 7940 and 184320 - 169848 == 14472
print("ledger margins 2180 / 7940 / 14472 confirmed")

# ---- 6. R1 certified sup + mean-sup fat-class floor ----
G = [p for p in S if p not in {3, 5, 17, 257, 641}]
prodG = 1.0
for p in G:
    prodG *= p / (p - 1)
sup = 2 * 1.25193402 * prodG
floor = (2 - 1) / (sup - 1)
print(f"prod_G p/(p-1) = {prodG:.7f}; sup <= {sup:.5f}; P(s>=1) >= {floor:.4f}")
assert abs(prodG - 3.5676564) < 2e-3, prodG
assert abs(sup - 8.93294) < 6e-3
assert floor > 0.126
assert floor - 0.0157 > 0.110  # >= 11.0% of odd N at M >= 0.8 Abar^2
print(f"fat mass {floor:.4f} = {floor/0.0157:.1f} x Chebyshev leak 0.0157")

# ---- 7. Stratum floor 13/384 (CAVEAT L4) ----
killable = F(1,2)+F(1,4)+F(1,8)+F(1,16)+F(1,64) + F(1,3)*F(1,32) + F(1,3)*F(1,128)
assert 1 - killable == F(13, 384) + F(0)  # strata 0,1,2,3,5 full; 4,6 at 1/3; >=7 free
# stratum k density 2^-(k+1): k=4 -> 1/32, k=6 -> 1/128
print("L4 stratum floor: unkillable mass >= 13/384 =", float(F(13,384)))

# ---- 8. Cor C residual shift ----
r_old = [F(8344,10000), F(9926,10000), F(11716,10000)]
for r in r_old:
    pass
assert abs(float(F(315,64)) * 0.8344 - 4.1067) < 2e-3
assert abs(float(F(315,64)) * 1.1716 - 5.7665) < 2e-3
print("Cor C residual shift x 315/64: 0.8344->4.1067, 1.1716->5.7665 ok")

print("\nALL ASSERTS PASS")
