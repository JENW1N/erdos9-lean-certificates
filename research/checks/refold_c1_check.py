#!/usr/bin/env python3
# refold_c1_check.py — exact-fraction verification for FABLE_REFOLD_C1
# (ITEM C1 of the census-repair refold work-list, MATH_NOTES §95 / FABLE_CENSUS_VERDICT §5.1:
#  re-run of the SQUAD_B1 §§1–6 constant chain on E_eps under the corrected §5.2 display,
#  exact joint constant 65535/524288 replacing the refuted 20643525/2^25.)
# Exact integers/Fractions everywhere a constant of record is asserted; floats display-only.
# Fail-closed: any FAIL exits nonzero.

from fractions import Fraction as F
import sys, time

PASS = []
def ok(name, cond):
    tag = "PASS" if cond else "FAIL"
    print(f"{tag}  {name}")
    PASS.append((name, cond))
    if not cond:
        sys.exit(f"ASSERT FAILED: {name}")

t0 = time.time()

# ---------------------------------------------------------------- A. headline exact rationals
d = {3: 2, 5: 4, 17: 8, 257: 16, 641: 64}          # ord_p(2), verified again in H below
FER = [3, 5, 17, 257]
R5  = [3, 5, 17, 257, 641]

boost = lambda ps: F(1)
def prod(fracs):
    out = F(1)
    for f in fracs: out *= f
    return out

J_F = (1 - sum(F(1, d[p]) for p in FER)) * prod(F(p, p - 1) for p in FER)
B_F = prod((1 - F(1, d[p])) * F(p, p - 1) for p in FER)
ok("A1 joint J_F = 65535/524288", J_F == F(65535, 524288))
ok("A2 banked B_F = 20643525/2^25", B_F == F(20643525, 33554432))
ok("A3 ratio B_F/J_F = 315/64 exact", B_F / J_F == F(315, 64))
ok("A4 Fermat rung union = 15/16", sum(F(1, d[p]) for p in FER) == F(15, 16))
ok("A5 float J_F = 0.1249980926...", abs(float(J_F) - 0.1249980926513671875) == 0.0)

# ---------------------------------------------------------------- B. alignment-family closed-form table (R1 §3.1)
def joint(Fset):  return (1 - sum(F(1, d[p]) for p in Fset)) * prod(F(p, p - 1) for p in Fset)
def banked(Fset): return prod((1 - F(1, d[p])) * F(p, p - 1) for p in Fset)

rows = {  # F : (joint, banked, ratio banked/joint)
    (3, 5):            (F(15, 32), F(45, 64), F(3, 2)),
    (3, 17):           (F(153, 256), F(357, 512), F(7, 6)),
    (5, 17):           (F(425, 512), None, F(21, 20)),
    (3, 257):          (F(5397, 8192), None, F(15, 14)),
    (3, 5, 17):        (F(255, 1024), None, F(21, 8)),
    (3, 5, 17, 257):   (F(65535, 524288), F(20643525, 33554432), F(315, 64)),
}
for Fset, (j_exp, b_exp, r_exp) in rows.items():
    j, b = joint(Fset), banked(Fset)
    assert j == j_exp and (b_exp is None or b == b_exp) and b / j == r_exp, Fset
ok("B1 alignment-family closed forms {3,5}...{3,5,17,257} (joint/banked/ratio) exact", True)
j5, b5 = joint(tuple(R5)), banked(tuple(R5))
ok("B2 five-prime row: joint = (3/64)*prod = 0.0938950...", j5 == F(3, 64) * prod(F(p, p - 1) for p in R5)
   and abs(float(j5) - 0.09389505) < 5e-8)
ok("B3 five-prime ratio = 6.45996...", abs(float(b5 / j5) - 6.45996) < 1e-5)
ok("B4 pair display 15/32 vs 45/64 at class mass 1/15", F(45, 64) / F(15, 32) == F(3, 2))

# ---------------------------------------------------------------- C. Fermat block full enumeration (65535 classes x 256 cells)
DF = 16
pw = {p: [pow(2, u, p) for u in range(DF)] for p in FER}
masks = {}
for p in FER:
    mp = [0] * p
    for u in range(DF):
        for w in range(DF):
            h = (pw[p][u] + pw[p][w]) % p
            mp[h] |= 1 << (DF * u + w)
    masks[p] = mp

from itertools import product as iproduct
hist = {}
tot_surv = 0
mn_surv, mn_at = 256 * 2, []
for r3, r5, r17, r257 in iproduct(range(3), range(5), range(17), range(257)):
    kill = masks[3][r3] | masks[5][r5] | masks[17][r17] | masks[257][r257]
    s = 256 - kill.bit_count()
    tot_surv += s
    hist[s] = hist.get(s, 0) + 1
    if s < mn_surv: mn_surv, mn_at = s, [(r3, r5, r17, r257)]
    elif s == mn_surv: mn_at.append((r3, r5, r17, r257))

ok("C1 E_c[J]=1 exact  (sum surv = 256*32768 = 8388608)", tot_surv == 256 * 32768)
ok("C2 min surv = 16, UNIQUE, at the fingerprint class (0,0,0,0)", mn_surv == 16 and mn_at == [(0, 0, 0, 0)])
ok("C3 min J = (16/256)*prod p/(p-1) = 65535/524288", F(16, 256) * prod(F(p, p - 1) for p in FER) == F(65535, 524288))
ok("C4 histogram head (16,1),(31,16),(32,240)", hist[16] == 1 and hist[31] == 16 and hist[32] == 240)

# ---------------------------------------------------------------- D. five-prime R-block enumeration over all 42,007,935 classes
DR = 64
pwR = {p: [pow(2, u, p) for u in range(DR)] for p in R5}
masksR = {}
for p in R5:
    mp = [0] * p
    for u in range(DR):
        row = DR * u
        for w in range(DR):
            h = (pwR[p][u] + pwR[p][w]) % p
            mp[h] |= 1 << (row + w)
    masksR[p] = mp
M641 = masksR[641]

tot_kill = 0
mx_kill, mn_kill = 0, 4096 * 2      # max kill <-> min surv, etc.
mn_kill_at_zero = None
fp_survs = None
for r3 in range(3):
    m3 = masksR[3][r3]
    for r5 in range(5):
        m35 = m3 | masksR[5][r5]
        for r17 in range(17):
            m357 = m35 | masksR[17][r17]
            for r257 in range(257):
                outer = m357 | masksR[257][r257]
                vals = [(outer | m).bit_count() for m in M641]
                tot_kill += sum(vals)
                hi, lo = max(vals), min(vals)
                if hi > mx_kill: mx_kill = hi
                if lo < mn_kill: mn_kill = lo
                if r3 == r5 == r17 == r257 == 0:
                    fp_survs = [4096 - v for v in vals]

NCL = 3 * 5 * 17 * 257 * 641
tot_surv_R = NCL * 4096 - tot_kill
B = prod(F(p, p - 1) for p in R5)
ok("D1 prod_R p/(p-1) = 8401587/4194304", B == F(8401587, 4194304))
ok("D2 E[rho_R] = 1 exact (sum surv = 4096*20971520)", tot_surv_R == 4096 * 20971520)
min_surv_R, max_surv_R = 4096 - mx_kill, 4096 - mn_kill
ok("D3 min surv = 192 (= 3/64: rungs 4 and >=6), attained at all-aligned", min_surv_R == 192 and fp_survs[0] == 192)
ok("D4 max surv = 2560  =>  max rho_R = 1.25193402", max_surv_R == 2560
   and abs(float(B * F(2560, 4096)) - 1.25193402) < 5e-9)
ok("D5 min rho_R = (3/64)*B = 0.09389505", abs(float(B * F(192, 4096)) - 0.09389505) < 5e-9)
fp_nz = [s for r, s in enumerate(fp_survs) if r != 0]
rng = (float(B * F(min(fp_nz), 4096)), float(B * F(max(fp_nz), 4096)))
ok("D6 fingerprint class, 641-coupling: rho_R in [0.124215, 0.125193] over c mod 641 != 0",
   abs(rng[0] - 0.124215) < 5e-7 and abs(rng[1] - 0.125193) < 5e-7)

# ---------------------------------------------------------------- E. consumer constants (R1 §4.4 of record vs banked)
cF_new, cF_old = F(16, 25), F(4, 5)                       # 0.64 vs 0.8
ok("E1 c_F = (1-0.2)*0.8 = 16/25 = 0.64 exact", (1 - F(1, 5)) * F(4, 5) == cF_new)
ok("E2 Chebyshev prefactor 4/c_F^2: new 625/64 = 9.765625", 4 / cF_new**2 == F(625, 64))
ok("E3 Chebyshev prefactor old 4/0.8^2 = 25/4 = 6.25", 4 / cF_old**2 == F(25, 4))
ok("E4 UNFAVORABLE ratio of prefactors = 25/16 = 1.5625", (4 / cF_new**2) / (4 / cF_old**2) == F(25, 16))
V_out = F(1, 1600)                                        # 6.25e-4, unchanged
d02 = V_out / F(1, 25)                                    # delta(0.2) = V_out/0.2^2
ok("E5 delta(0.2) = V_out/0.04 = 1/64 = 0.015625 exact", d02 == F(1, 64))
thin_new, thin_old = F(117, 10000), F(274, 100000000)     # 1.17e-2 vs 2.74e-6 (R1 §4.2 / banked)
dt_new, dt_old = thin_new + d02, thin_old + d02
ok("E6 delta_total new = 1.17e-2 + 1/64 = 0.027325 (of record: <= 0.0273)", abs(float(dt_new) - 0.027325) < 1e-12)
ok("E7 delta_total old(banked) = 2.74e-6 + 1/64 = 0.0156277... (~printed 0.0157)", abs(float(dt_old) - 0.01562774) < 1e-7)
ok("E8 UNFAVORABLE ratio delta_total new/old ~ 1.7485", abs(float(dt_new / dt_old) - 1.74848) < 1e-4)

# ---------------------------------------------------------------- F. Omega-constant of §1.3/§5.4 via the p=3 marginal + Jensen
lam3 = [F(3, 4), F(9, 8), F(9, 8)]
E_lam3  = sum(lam3) / 3
E_lam3sq = sum(x * x for x in lam3) / 3
ok("F1 E[lambda_3] = 1 exact (marginal identity survives the joint census)", E_lam3 == 1)
ok("F2 E[lambda_3^2] = 33/32 exact", E_lam3sq == F(33, 32))
ok("F3 Omega-constant (E[.]-1)/2 = 1/64 UNCHANGED (Jensen route)", (E_lam3sq - 1) / 2 == F(1, 64))

# ---------------------------------------------------------------- G. grid constants for E_eps (theta = 5/12, eps_g in (2/15, theta))
import math
theta, eps_lo = F(5, 12), F(2, 15)
ok("G1 1 - eps_g/theta at eps_g = 2/15+ : sup value 17/25 = 0.68", 1 - eps_lo / theta == F(17, 25))
ok("G2 relative Term-1 cost (theta/(theta-eps_g))^2 <= 625/289 = 2.16263...",
   (theta / (theta - eps_lo))**2 == F(625, 289) and abs(625 / 289 - 2.162629) < 1e-6)
k_th = float(theta) / math.log(2)
k_ep = float(theta - eps_lo) / math.log(2)
ok("G3 kappa_theta = 0.60112..., kappa_eps <= 17/(60 log 2) = 0.40877...",
   abs(k_th - 0.601117) < 1e-5 and abs(k_ep - 0.408760) < 1e-5)
ok("G4 B1's generic kappa bound 0.7214 at theta<1/2 (context)", abs(0.5 / math.log(2) - 0.721348) < 1e-5)

# ---------------------------------------------------------------- H. order scan p <= 3000; rung inventory; mean-sup floor
def sieve(n):
    s = bytearray([1]) * 0 or bytearray([1]) * (n + 1)
    s[0:2] = b"\x00\x00"
    for i in range(2, int(n**0.5) + 1):
        if s[i]: s[i * i::i] = b"\x00" * len(s[i * i::i])
    return [i for i in range(2, n + 1) if s[i]]

primes = [p for p in sieve(3000) if p % 2 == 1]
def order2(p):
    o, v = 1, 2
    while v != 1:
        v = (v * 2) % p; o += 1
    return o
ords = {p: order2(p) for p in primes}
rung = [p for p in primes if ords[p] & (ords[p] - 1) == 0]
ok("H1 429 odd primes <= 3000; rung inventory {3,5,17,257,641}; ord_641(2)=64; 641|2^32+1",
   len(primes) == 429 and rung == [3, 5, 17, 257, 641] and ords[641] == 64 and (2**32 + 1) % 641 == 0)
G = [p for p in primes if p not in (3, 5, 17, 257, 641)]
prodG = prod(F(p, p - 1) for p in G)
ok("H2 prod_G p/(p-1) = 3.56766 (424 primes)", len(G) == 424 and abs(float(prodG) - 3.5676564) < 1e-5)
sup = 2 * (B * F(2560, 4096)) * prodG
ok("H3 certified sup s^joint <= 8.93294", abs(float(sup) - 8.93294) < 2e-5)
Pfat = (2 - 1) / (sup - 1)                                # mean-sup: P(s>=1) >= (2-tau)/(sup-tau) at tau=1
ok("H4 P(s^joint >= 1) >= 0.1261 (mean-sup, coupling-free)", abs(float(Pfat) - 0.126056) < 1e-4)
mass = float(Pfat - d02)
ok("H5 certified fat mass >= 0.1261 - 1/64 = 0.1104 => 11.0% of odd N at M >= 0.8 Abar_eps^2",
   abs(mass - 0.110431) < 2e-4)
ok("H6 fat/leak margin = 0.1261/0.015625 = 8.07 (>= 8.0 of record)", abs(float(Pfat / d02) - 8.068) < 5e-3)

# ---------------------------------------------------------------- I. E_eps sub-grid combinatorics (toy grid [6,14], eps-floor a0=6)
E_eps = list(range(6, 15))
Abar = len(E_eps)                                          # 9
cnt4 = sum(1 for a in E_eps for b in E_eps for c in E_eps for e in E_eps
           if 2**a + 2**b == 2**c + 2**e)
ok("I1 G4-count on E_eps=[6,14]: 2*81-9 = 153 (binary-uniqueness verbatim on sub-grid)", cnt4 == 2 * Abar**2 - Abar)

Nset = sorted({2**a * (2**g - 1) for a in E_eps for g in range(1, 15 - a + 1) if a + g <= 14})
diffs = {}
for h1 in Nset:
    for h2 in Nset:
        k = h1 - h2
        if k: diffs[k] = diffs.get(k, 0) + 1
def v2(k): return (k & -k).bit_length() - 1
ok("I2 v2-floor: min v2(k) over nonzero k in N_eps - N_eps equals 6 = eps-floor (S2 §1.2(a))",
   min(v2(abs(k)) for k in diffs) == 6)
def in_D(k):
    k = abs(k); v = v2(k); od = k >> v
    return v >= 2 and od >= 1 and ((od + 1) & od) == 0     # odd part = 2^g - 1
off = [c for k, c in diffs.items() if not in_D(k)]
ok("I3 nutilde off-D max on sub-grid <= 48 (measured: %d)" % max(off), max(off) <= 48)

# toy census on the sub-grid: {3,5}-joint at c=0 (15|c) vs the position-free 15/32
surv = sum(1 for a in E_eps for b in E_eps if (2**a + 2**b) % 3 and (2**a + 2**b) % 5)
grid_joint = F(15, 8) * F(surv, Abar**2)
ok("I4 sub-grid {3,5}-joint at 15|c = 35/72 = 0.4861 vs orbit value 15/32 = 0.46875 "
   "(diff = O(d_p/Abar_eps) edge error, 0.0174)",
   grid_joint == F(35, 72) and abs(float(grid_joint - F(15, 32)) - 0.017361) < 1e-5)
means = []
for c in range(15):
    m = F(15, 8) * F(sum(1 for a in E_eps for b in E_eps
                         if (c - 2**a - 2**b) % 3 and (c - 2**a - 2**b) % 5), Abar**2)
    means.append(m)
ok("I5 E_c[joint] = 1 EXACT even on the sub-grid (first moments blind to the defect)",
   sum(means) / 15 == 1)

# ---------------------------------------------------------------- J. §6 constant assembly bookkeeping
C2 = 0.6601618158                                          # twin constant
ok("J1 Term-2 assembly: 4*4096/2 = 8192 and 4*(3/4)*2*C2 = 6*C2 = 3.9610 "
   "(B1's printed '+3' under-rounds; total 1.3e4 absorbs it)",
   abs(6 * C2 - 3.960971) < 1e-5 and 8192 + 6 * C2 < 8196 and 8196 + 4100 <= 13000)
ok("J2 D-part weight (2A+8)/(4A) -> 1/2: 8196/2 + slack <= 4100", 8196 / 2 + 2 <= 4100)

print(f"\nALL {len(PASS)} ASSERTS PASS   ({time.time()-t0:.1f}s)")
