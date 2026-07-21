# refold_c5_check.py — REFOLD item C5: consumer constants at Abar_eps,
# consuming FABLE_CENSUS_R1 §4.4 verbatim (tau = 0.8, eps = 0.2, c_F = 0.64,
# delta_total <= 0.0273 + certified 11.0% mass form).
# Exact rationals wherever a constant is stated exact. Fail-closed: every
# assert is a hard failure. 2026-07-21, session b3ba2db7.

from fractions import Fraction as F

print("=" * 72)
print("C5 CONSUMER-CONSTANT CHECK (exact rationals)")
print("=" * 72)

# ----------------------------------------------------------------------
# 0. The R1 §4.4 constants of record (consumed verbatim)
# ----------------------------------------------------------------------
tau = F(4, 5)          # 0.8
eps = F(1, 5)          # 0.2  (Chebyshev-split eps, NOT the grid eps_g)
V_out = F(1, 1600)     # 6.25e-4 exact (CONSTANTS §2.3, unchanged by repair)
delta_record = F(273, 10000)   # 0.0273, constant of record (R1 §4.4 / VERDICT / §95)

# ----------------------------------------------------------------------
# 1. c_F and the 9.766 of the consumer display  d <= (4/c_F^2) C_var + delta
# ----------------------------------------------------------------------
c_F = (1 - eps) * tau
assert c_F == F(16, 25) and float(c_F) == 0.64
four_over_cF2 = 4 / c_F**2
assert four_over_cF2 == F(625, 64), four_over_cF2
print(f"c_F = (1-eps)*tau = {c_F} = {float(c_F)}")
print(f"4/c_F^2 = {four_over_cF2} = {float(four_over_cF2)}  (exact 625/64)")
# display value 9.766: round-half-up at 4 s.f. of 9.765625 -> 9.766 (UP: fail-closed)
assert float(four_over_cF2) == 9.765625
assert 9.765625 < 9.766, "display must up-round (fail-closed direction)"
print("display 9.766 = up-rounding of 625/64 = 9.765625  [fail-closed OK]")

# ----------------------------------------------------------------------
# 2. delta(eps) = V_out/eps^2 and the delta_total decomposition rows
# ----------------------------------------------------------------------
delta_eps = V_out / eps**2
assert delta_eps == F(1, 64), delta_eps
print(f"\ndelta(0.2) = V_out/eps^2 = {delta_eps} = {float(delta_eps)} exact")
# displayed 0.0157 up-rounds 0.015625 (leak bound: up = fail-closed)
assert 0.015625 < 0.0157

# R1 §4.2 thin-mass table (NUMERICAL-hybrid displays), and §4.4 delta_total rows
rows = [  # tau, displayed thin-mass bound, recorded delta_total
    (F(3, 10), F(1526, 10**8), F(157, 10**4)),   # 1.526e-5 -> 0.0157
    (F(1, 2),  F(392, 10**5),  F(196, 10**4)),   # 3.92e-3  -> 0.0196
    (F(4, 5),  F(117, 10**4),  F(273, 10**4)),   # 1.17e-2  -> 0.0273
    (F(1, 1),  F(667, 10**4),  F(824, 10**4)),   # 6.67e-2  -> 0.0824
]
print("\ntau   thin(display)+delta(0.2)   record   direction")
for t, thin, rec in rows:
    s = thin + delta_eps
    d = "UP (fail-closed)" if rec >= s else f"DOWN by {float(s - rec):.2e}  ** display note **"
    print(f"{float(t):.1f}   {float(s):.6f}                {float(rec):.4f}   {d}")
# the tau = 0.8 headline row: displayed components sum to 0.027325 > 0.0273
assert F(117, 10**4) + delta_eps == F(4372, 160000) == F(1093, 40000)
assert float(F(1093, 40000)) == 0.027325
# -> record 0.0273 presupposes an unrounded thin-mass <= 1.1675e-2; discrepancy
#    2.5e-5, display-level only. Strict display-derived consumption: 0.0274.
delta_strict = F(274, 10000)
print(f"display note: 0.0117 + 1/64 = 0.027325; record 0.0273 (unrounded thin);")
print(f"strict display-derived fallback delta_total <= {float(delta_strict)}")

# ----------------------------------------------------------------------
# 3. Fermat-block recount reproduced (5th independent implementation,
#    direct grid enumeration at D = 16 for {3,5,17,257})
# ----------------------------------------------------------------------
print("\n" + "=" * 72)
print("Fermat block {3,5,17,257}: direct (Z/16)^2 enumeration")
P4 = [3, 5, 17, 257]
pw = [[pow(2, u, p) for u in range(16)] for p in P4]
boost4 = 1
for p in P4:
    boost4 *= F(p, p - 1)
assert boost4 == F(65535, 32768)

def survivors(c):
    n = 0
    for u in range(16):
        for w in range(16):
            if all((c - pw[i][u % [2,4,8,16][i]] - pw[i][w % [2,4,8,16][i]]) % p
                   for i, p in enumerate(P4)):
                n += 1
    return n

# fingerprint class c ≡ 0 (mod 65535)
s0 = survivors(0)
assert s0 == 16, s0
minJ = F(s0, 256) * boost4
assert minJ == F(65535, 524288)
assert float(minJ) == 0.1249980926513671875
print(f"survivors at 65535|c: {s0}/256  ->  J = {minJ} = {float(minJ):.10f}")

# full histogram over c mod 65535 (verifies head + E_c[J] = 1 exact + argmin unique)
from collections import Counter
hist = Counter()
tot = F(0)
for c in range(65535):
    s = survivors(c)
    hist[s] += 1
    tot += F(s, 256) * boost4
EJ = tot / 65535
assert EJ == 1, EJ
head = sorted(hist.items())[:3]
assert head == [(16, 1), (31, 16), (32, 240)], head
print(f"histogram head {head}  [matches (16,1),(31,16),(32,240)]")
print(f"E_c[J] = {EJ} exact; argmin unique at the fingerprint class: {hist[16] == 1}")

# banked product factor + ratio 315/64
banked = 1
for p, d in zip(P4, [2, 4, 8, 16]):
    banked *= (1 - F(1, d)) * F(p, p - 1)
assert banked == F(20643525, 33554432)
ratio = banked / minJ
assert ratio == F(315, 64) and float(ratio) == 4.921875
print(f"banked = {banked}; ratio banked/true = {ratio} = {float(ratio)} exact")

# disjoint-rung closed form: (1 - sum 1/d_p) * prod p/(p-1)
closed = (1 - (F(1,2) + F(1,4) + F(1,8) + F(1,16))) * boost4
assert closed == minJ
print("closed form (1 - SUM 1/d_p)*prod p/(p-1) == enumeration  [rungs disjoint OK]")

# ----------------------------------------------------------------------
# 4. Mass form: sup bound and the 11.0% floor (R1 §4.3, PROVED-route)
# ----------------------------------------------------------------------
print("\n" + "=" * 72)
print("Certified mass form (coupling-free)")
# sieve odd primes <= 3000
N = 3000
sieve = [True] * (N + 1)
sieve[0] = sieve[1] = False
for i in range(2, int(N**0.5) + 1):
    if sieve[i]:
        for j in range(i * i, N + 1, i):
            sieve[j] = False
odd_primes = [p for p in range(3, N + 1) if sieve[p]]
assert len(odd_primes) == 429, len(odd_primes)

R5 = [3, 5, 17, 257, 641]
# verify rung inventory: pure 2-power multiplicative orders
def ord2(p):
    d, v = 1, 2 % p
    while v != 1:
        v = (v * 2) % p
        d += 1
    return d
rung = [p for p in odd_primes if (lambda d: d & (d - 1) == 0)(ord2(p))]
assert rung == R5, rung
assert ord2(641) == 64
print(f"rung inventory of {{p <= 3000}}: {rung}  (641 | F5; rung 4 vacant)  OK")

prod_R = 1
for p in R5:
    prod_R *= F(p, p - 1)
assert prod_R == F(8401587, 4194304)
prod_S = 1
for p in odd_primes:
    prod_S *= F(p, p - 1)
prod_G = prod_S / prod_R
print(f"prod_R p/(p-1) = {float(prod_R):.9f} (exact 8401587/4194304)")
print(f"prod_G p/(p-1) = {float(prod_G):.7f}  [R1 cites 3.5676564]")
assert abs(float(prod_G) - 3.5676564) < 5e-7

max_rhoR = F(2560, 4096) * prod_R      # R1 §3.2 enumeration: max survivor 2560/4096
assert abs(float(max_rhoR) - 1.25193402) < 5e-9
sup_s = 2 * max_rhoR * prod_G
print(f"sup s^joint <= 2 * {float(max_rhoR):.8f} * {float(prod_G):.7f} = {float(sup_s):.5f}")
assert abs(float(sup_s) - 8.93294) < 5e-5

# mean-vs-sup floor at tau = 1: P(s >= 1) >= (2-1)/(sup-1)
floor = (2 - 1) / (sup_s - 1)
print(f"P(s^joint >= 1) >= (2-1)/(sup-1) = {float(floor):.6f}  [display 0.1261]")
assert abs(float(floor) - 0.126057) < 5e-6
# mass form: floor - delta(0.2)
mass = floor - delta_eps
print(f"mass form: {float(floor):.6f} - {float(delta_eps)} = {float(mass):.6f} -> 11.0% of odd N")
assert float(mass) >= 0.110, float(mass)
leak_ratio = floor / F(157, 10**4)
print(f"fat mass / Chebyshev leak = {float(leak_ratio):.2f}  [record: x8.0]")
assert float(leak_ratio) >= 8.0

# ----------------------------------------------------------------------
# 5. The consumer display and break-even bookkeeping
# ----------------------------------------------------------------------
print("\n" + "=" * 72)
print("Consumer display: d(E9|odd) <= (4/c_F^2) C_var + delta_total")
D1 = F(730496, 10**6)                   # 0.730496 unconditional (E9-CONC §5, I8)
c_var_coeff = F(112, 1875)              # C_var = (112/1875) K exact (gamma = 2/5)
g = F(2, 5)
assert F(4,3) * (g**3 - F(3,4) * g**4) == c_var_coeff
assert abs(float(c_var_coeff) - 0.059733) < 5e-7

be_Cvar = (D1 - delta_record) / four_over_cF2
be_K = be_Cvar / c_var_coeff
print(f"break-even: C_var <= {float(be_Cvar):.6f}  [record 0.0720]  "
      f"<-> K <= {float(be_K):.4f}  [record 1.205]")
assert abs(float(be_Cvar) - 0.0720) < 1e-5
assert abs(float(be_K) - 1.205) < 1e-3
# sanity: at C_var = 0.0720 the bound is below D1
assert four_over_cF2 * F(720, 10**4) + delta_record < D1

# strict display-derived variant (delta = 0.0274): negligible movement
be_K_strict = ((D1 - delta_strict) / four_over_cF2) / c_var_coeff
print(f"strict-display variant (delta 0.0274): K <= {float(be_K_strict):.4f} "
      f"(moves by {float(be_K - be_K_strict):.2e})")

# banked (REFUTED) pair for contrast: 6.25 C_var + 0.0157 -> K <= 1.9146
be_old = ((D1 - F(157, 10**4)) / F(625, 100)) / c_var_coeff
assert abs(float(be_old) - 1.9146) < 1e-3
print(f"banked (REFUTED) break-even was K <= {float(be_old):.4f}; "
      f"repair tightens x{float(be_old/be_K):.3f}")

# ----------------------------------------------------------------------
# 6. Fixed-pool floor on the BOUND itself (why d = 0 is out of reach)
# ----------------------------------------------------------------------
print("\n" + "=" * 72)
print("Fixed-pool scope: the bound is bounded AWAY from zero")
sliver = F(1, 65535)
print(f"fingerprint-class mass = 1/65535 = {float(sliver):.4e}  [1.526e-5 certified thin]")
assert abs(float(sliver) - 1.526e-5) < 1e-8
# every 65535-aligned class has s^hyb <= 0.417 < tau = 0.8 (R1 §4.4) -> real thin mass
assert F(417, 1000) < tau
# so delta_total >= 1.526e-5 at ANY C_var; and delta(eps) >= V_out lower bound > 0
print(f"=> d-bound >= P[s^hyb < 0.8] >= {float(sliver):.3e} > 0 at every C_var;")
print("   plus V_out(S) > 0 for every fixed S (SOL2 (3.4)): no fixed-pool route to 0.")

# Cor C residual shift reproduced (VERDICT §3 row)
lo, hi = F(8344, 10**4) * ratio, F(11716, 10**4) * ratio
print(f"\nCor C shift check: [0.8344, 1.1716] x 315/64 = "
      f"[{float(lo):.4f}, {float(hi):.4f}]  [record 4.1067 / 5.7665]")
assert abs(float(lo) - 4.1067) < 2e-4 and abs(float(hi) - 5.7665) < 2e-4

print("\nALL ASSERTS PASS")
