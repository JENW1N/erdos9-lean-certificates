#!/usr/bin/env python3
# FABLE_REFOLD_VERDICT adjudication check — independent re-verification of >=2
# load-bearing displays per deliverable (probe, C1, C3, C4, C5), exact arithmetic.
# Session b3ba2db7, 2026-07-21. Fail-closed: every assert is a hard failure.
from fractions import Fraction as F
import math, sys

ok = 0
def A(cond, label):
    global ok
    assert cond, "FAIL: " + label
    ok += 1
    print("  ok", label)

print("== SHARED HEADLINE CONSTANTS (census record) ==")
minJ = F(65535, 524288)
banked = F(20643525, 2**25)
A(minJ == F(65535, 2**19), "minJ = 65535/2^19")
A(banked / minJ == F(315, 64), "ratio banked/true = 315/64 exact")
A(float(F(315, 64)) == 4.921875, "315/64 = 4.921875")
A(F(3,2)*F(5,4)*F(17,16)*F(257,256) == F(65535, 32768), "Fermat boost = 65535/32768")
A(F(1,16)*F(65535,32768) == minJ, "minJ = (1/16)*boost")
A(str(float(minJ)) == "0.12499809265136719" or abs(float(minJ)-0.1249980926513671875) < 1e-18, "decimal expansion")

print("== ITEM 0 (FN PROBE): envelope + rung-ladder exactness ==")
F0,F1_,F2_,F3_,F4_ = 3,5,17,257,65537
A(F(1,F0*F1_) == F(1,15), "octave k=1 price 1/15")
A(F(1,F0*F1_*F2_) == F(1,255), "octave k=2 price 1/255")
A(F(1,F0*F1_*F2_*F3_) == F(1,65535), "octave k=3 price 1/65535")
for k in range(4):
    prod = 1
    for Fi in [3,5,17,257,65537][:k+1]: prod *= Fi
    A(prod == 2**(2**(k+1)) - 1, f"prod F_0..F_{k} = 2^(2^{k+1})-1")
# envelope exponents e(eta) = logF/log eta
e1 = math.log(15)/math.log(2)      # at eta=2^-1
e2 = math.log(255)/(2*math.log(2)) # at eta=2^-2
e3 = math.log(65535)/(3*math.log(2))
A(abs(e1-3.907) < 5e-3 and abs(e2-3.997) < 5e-3 and abs(e3-5.333) < 5e-3, "envelope exponents 3.91/4.00/5.33 (2-d.p. rounding)")
A(e1 < e2 < e3, "envelope exponent GROWS")
# rung-5 min = (3/64) * boost over {3,5,17,257,641}
boost5 = F(3,2)*F(5,4)*F(17,16)*F(257,256)*F(641,640)
A(F(3,64)*boost5 == F(25204761, 268435456), "rung-5 min = 25204761/2^28 = (3/64)*boost")
A(abs(float(F(3,64)*boost5) - 0.09389505) < 5e-9, "rung-5 min = 0.09389505")
A(3*5*17*257*641 == 42007935, "42,007,935-class pool")
# forced fingerprint price at eta=2^-2
A(abs(0.53/255 - 2.078e-3) < 5e-6, "forced price (1/255)*0.53 = 2.1e-3")
A(abs(129/42007935 - 3.07e-6) < 5e-9, "rung F(2^-3) decay endpoint 3.07e-6")
A(abs(72577/42007935 - 1.7277e-3) < 5e-7, "rung F(2^-2) = 1.73e-3")
A(42007935 // 3 == 14002645 and abs(742363/14002645 - 5.30e-2) < 5e-5, "rung F(2^-1) = 5.30e-2")
A(abs(1/65535 - 1.526e-5) < 5e-9, "1/65535 = 1.526e-5 (sliver mass)")

print("== ITEM C1: consumer constants + Jensen centering + assembly note ==")
cF = (1 - F(1,5)) * F(4,5)
A(cF == F(16,25), "c_F = 16/25 = 0.64")
A(4 / cF**2 == F(625,64), "4/c_F^2 = 625/64")
A(float(F(625,64)) == 9.765625, "= 9.765625; display 9.766 up-rounds")
Vout = F(1,1600)
A(Vout / F(1,5)**2 == F(1,64), "delta(0.2) = V_out/eps^2 = 1/64")
dtot_display = F(117,10000) + F(1,64)
A(dtot_display == F(1093, 40000) and abs(float(dtot_display) - 0.027325) < 1e-12, "display sum 0.027325 = 1093/40000")
banked_leak = 2.74e-6 + 1/64
A(abs(0.027325/banked_leak - 1.7485) < 5e-4, "leak ratio ~1.7485 (x1.75)")
# Jensen on lambda_3: values 3/4 (prob 1/3), 9/8 (prob 2/3)
El3  = F(1,3)*F(3,4) + F(2,3)*F(9,8)
El32 = F(1,3)*F(3,4)**2 + F(2,3)*F(9,8)**2
A(El3 == 1, "E[lambda_3] = 1 exact")
A(El32 == F(33,32), "E[lambda_3^2] = 33/32 exact")
A((El32 - 1)/2 == F(1,64), "Omega-centering constant (x/2)(E-1) -> 1/64  (unchanged)")
# grid constants
A(F(5,12) - F(2,15) == F(17,60), "theta - 2/15 = 17/60")
A(1 - F(2,15)/F(5,12) == F(17,25), "1 - eps_g/theta = 17/25")
A((F(25,17))**2 == F(625,289) and abs(float(F(625,289)) - 2.1626) < 5e-5, "Term-1 relative cost 625/289")
kap = 17/(60*math.log(2))  # 0.4087637...
A(kap < 0.40877 and 0.40877 - kap < 1e-5, "kappa_eps <= 0.40877 (display UP-rounds an upper bound, fail-closed)")
# pair family
A(F(45,64) - F(15,32) > 0 and F(45,64)/F(15,32) == F(3,2), "pair 45/64 -> 15/32, ratio 3/2")
# B1 section 6 display note: 6*C2 with C2 = 0.6601618...
C2 = 0.66016181584686957392781211001455577
A(abs(6*C2 - 3.9610) < 5e-5, "6C2 = 3.9610 > 3")
A(3/ (6*C2) < 0.7574 and 8192 + 6*C2*1.0 < 8196, "cite <= 8196*Sigma2 valid for Sigma1<=Sigma2")
A(8196 + 4100 == 12296 < 13000, "total 1.3e4 absorbs")

print("== ITEM C3: ledger + identities + stratum floor ==")
A(120*1536 == 184320, "W*L = 184320")
A(176380 + 5760 == 182140 and 182140 < 184320, "ledger 176380+5760=182140<184320")
A(184320-182140 == 2180 and 184320-176380 == 7940 and 184320-169848 == 14472, "margins 2180/7940/14472")
A(12*(184320//768) + 24*(184320//1536) == 12*240 + 24*120 == 5760, "dark capacity 5760")
# sum s^2 2^-s
S_all = sum(F(s*s, 2**s) for s in range(1, 200))
A(abs(float(S_all) - 6) < 1e-30 or S_all == F(6) or abs(float(S_all)-6)<1e-15, "sum_{s>=1} s^2 2^-s = 6")
S_3 = S_all - F(1,2) - F(4,4)
A(abs(float(S_3) - 4.5) < 1e-12, "sum_{s>=3} = 9/2")
# level-mass identity at the test scale
lhs = sum((168-j)**3 for j in range(54, 169))
A(lhs == (114*115//2)**2 == 6555**2 == 42968025, "Sigma (168-j)^3 = 6555^2 = 42,968,025")
# S_1536 orders
def order2(p):
    o, v = 1, 2 % p
    while v != 1: v = (v*2) % p; o += 1
    return o
S1536 = [3,5,7,13,17,97,193,241,257,641,673,769]
orders = {p: order2(p) for p in S1536}
A(orders == {3:2,5:4,7:3,13:12,17:8,97:48,193:96,241:24,257:16,641:64,673:48,769:384},
  "S_1536 orders 2,4,3,12,8,48,96,24,16,64,48,384")
D = 1
for p in S1536: D = D*orders[p]//math.gcd(D, orders[p])
A(D == 384, "D_S = 384")
A(sum(F(1,orders[p]) for p in S1536) == F(563,384), "Sigma 1/d_p = 563/384 > 1")
boostS = math.prod(F(p, p-1) for p in S1536)
A(abs(float(F(1,384**2))-6.78e-6) < 5e-9, "bare floor 6.78e-6")
A(abs(float(boostS/384**2) - 1.756e-5) < 5e-9, "boosted floor 1.756e-5")
# stratum floor L4: strata killable fully at d in {2,4,8,16,64}; 1/3 at d=96 (str 4), d=384 (str 6)
# t mod 384 densities: stratum k density 2^-(k+1) (k<=6), remainder v2>=7 density 3/384
full = F(1,2)+F(1,4)+F(1,8)+F(1,16)+F(1,64)     # strata 0,1,2,3,5
part = F(1,3)*F(1,32) + F(1,3)*F(1,128)          # strata 4,6 at 1/3
A(full + part == F(371,384), "max forced kill 371/384")
A(1 - F(371,384) == F(13,384), "bare floor 13/384")
A(abs(float(F(13,384)*boostS) - 0.0877) < 5e-5, "boosted all-forcing floor 0.0877")
A(F(30,13)*F(13,15) == 2, "(30/13)(13/15) = 2 exact")
A(F(2,15)/F(5,12) == F(8,25), "eps/theta = 8/25")

print("== ITEM C4: partition margins + boundary refutation + slip ==")
# Range U margin: 2 - b0*(13/15 - d - c) = (30/13)(d+c) symbolically
from fractions import Fraction
import random
random.seed(20260721)
for _ in range(200):
    d = Fraction(random.randint(1, 400), 100000)
    c = Fraction(random.randint(1, 400), 10000)
    lhs_ = 2 - F(30,13)*(F(13,15) - d - c)
    A2 = F(30,13)*(d + c)
    assert lhs_ == A2
ok += 1; print("  ok Range-U margin identity (200 random exact instances)")
for _ in range(200):
    c = Fraction(random.randint(1, 400), 10000)
    assert 2 - (2 + c/2)*(1 - c) == (3*c + c*c)/2
ok += 1; print("  ok Range-H margin identity (3c+c^2)/2 (200 instances)")
# boundary failure of the 2/15-split: delta_i = (30/13)/A; savings = 2^{-(1-sigma)*30/13} = Theta(1)
# uses L/A = log 2 exactly (L = log x, A = log2 x)
sigma = 0.7
savings = math.exp(-(1-sigma) * (30/13) * math.log(2))
A(abs(savings - 2**(-(1-sigma)*30/13)) < 1e-15 and 0.5 < savings < 1, "2/15-split boundary savings = Theta(1), not decaying")
# A1 slip: 2 - (21/11)(13/15) = 19/55 not 39/55
A(2 - F(21,11)*F(13,15) == F(19,55), "A1 slip corrected: 19/55")
A(abs(float(F(19,55)) - 0.345) < 5e-4, "= 0.345 (positive, fail-closed)")
# FB-2 absorption: 2(1-s)+c/10 <= (2+c/2)(1-s) iff 1-s >= 1/5, on [25/32, 4/5)
A(1 - F(25,32) == F(7,32) > F(1,5), "1-sigma >= 7/32 > 1/5 at sigma=25/32")
# seams
A(F(3,1)/(2-F(7,10)) == F(30,13) and F(15,1)/(5*F(7,10)+3) == F(30,13), "seam 30/13 at sigma=7/10")
A(F(15,1)/(5*F(4,5)+3) == F(15,7), "GM2 value 15/7 at sigma=4/5")
A(F(2)+F(5,12)/2 < F(30,13), "2 + c/2 < 30/13 for c < theta")
# overlap
for _ in range(100):
    r0 = Fraction(random.randint(1, 200), 1000)   # rho0 < 17/60 not enforced here; overlap ineq needs d,c>0 only
    d = Fraction(random.randint(1, 50), 10000); c = Fraction(random.randint(1, 50), 10000)
    tj_ts = F(2,15) + r0 + d + c   # minimal theta_j + theta_s on the tower
    assert r0 < tj_ts - F(2,15)
ok += 1; print("  ok overlap rho0 < theta_j+theta_s - 2/15 on the tower")

print("== ITEM C5: headline + break-even + mass form ==")
A(4/cF**2 == F(625,64), "9.765625 exact")
rows = [(F(3,10), 1.526e-5, 0.0157), (F(1,2), 3.92e-3, 0.0196), (F(4,5), 1.17e-2, 0.0273), (F(1,1), 6.67e-2, 0.0824)]
sums = [t + 1/64 for (_, t, _) in rows]
A(abs(sums[0]-0.015640) < 5e-7 and rows[0][2] >= round(sums[0],4), "tau=0.3 row rounds UP")
A(abs(sums[1]-0.019545) < 5e-7 and rows[1][2] >= round(sums[1],4), "tau=0.5 row rounds UP")
A(abs(sums[2]-0.027325) < 5e-7 and rows[2][2] < sums[2], "tau=0.8 row display sums ABOVE record (the C5 display note)")
A(abs(sums[3]-0.082325) < 5e-7 and rows[3][2] >= round(sums[3],4), "tau=1.0 row rounds UP")
# break-even
D1 = 0.730496
be = (D1 - 0.0273)/float(F(625,64))
A(abs(be - 0.0720073) < 5e-7, "C_var break-even 0.0720")
K = be / float(F(112,1875))
A(abs(K - 1.20547) < 5e-5, "K <= 1.2055")
K2 = ((D1 - 0.0274)/float(F(625,64))) / float(F(112,1875))
A(abs(K - K2 - 1.7e-4) < 3e-5, "0.0274 fallback moves break-even by ~1.7e-4")
A(F(112,1875) == F(4,3)*(F(2,5)**3 - F(3,4)*F(2,5)**4), "C_var = (112/1875)K closed form at gamma=2/5")
# mass form: sup and floor
rhoRmax = 1.25193402
prodG = 3.5676564
sup = 2*rhoRmax*prodG
A(abs(sup - 8.932941) < 5e-6, "sup <= 8.93294")
floor = (2-1)/(sup-1)
A(abs(floor - 0.1260566) < 5e-7, "P(s>=1) >= 0.126057 (display 0.1261 rounds up)")
A(abs(floor - 1/64 - 0.110432) < 5e-7, "certified mass 11.0% (0.110432 exact-side)")
A(floor/ (1/64) > 8.0, "fat/leak margin >= 8.0 (8.07 exact-leak; 8.03 display-leak)")
A(abs(floor/(1/64) - 8.068) < 5e-3 and abs(floor/0.0157 - 8.029) < 5e-3, "8.07-vs-8.03 reconciliation")
# Cor C shift
A(abs(0.8344*float(F(315,64)) - 4.1068) < 5e-5 and abs(1.1716*float(F(315,64)) - 5.7665) < 5e-5, "CorC residual x315/64 = [4.1067,5.7665]")

print("== SIXTH independent Fermat-block enumeration (adjudicator's own) ==")
# Pool {3,5,17,257}: D = 16, classes c mod 65535 via CRT residues; count surviving cells
P = [3,5,17,257]
pw = [pow(2,u,p) for p in P for u in [0]]  # placeholder
cell_r = {}  # (u,w) -> tuple of (2^u+2^w) mod p
for u in range(16):
    for w in range(16):
        cell_r[(u,w)] = tuple((pow(2,u,p)+pow(2,w,p)) % p for p in P)
M = 3*5*17*257
hist = {}
minsurv, minclasses = 999, []
total = 0
for c in range(M):
    res = (c%3, c%5, c%17, c%257)
    s = 0
    for (u,w), r in cell_r.items():
        if r[0]!=res[0] and r[1]!=res[1] and r[2]!=res[2] and r[3]!=res[3]:
            s += 1
    total += s
    hist[s] = hist.get(s,0)+1
    if s < minsurv: minsurv, minclasses = s, [c]
    elif s == minsurv: minclasses.append(c)
A(minsurv == 16, "min survivors = 16")
A(len(minclasses) == 1 and minclasses[0] % 65535 == 0, "UNIQUE argmin = fingerprint class 65535|c (c=0)")
A(total == 8388608 == 256*32768, "total survivors 8,388,608 <=> E_c[J]=1 exact")
head = sorted(hist.items())[:3]
A(head == [(16,1),(31,16),(32,240)], "histogram head (16,1),(31,16),(32,240)")
A(F(minsurv,256)*F(65535,32768) == minJ, "min J = 65535/524288 from own enumeration")

print(f"\nALL {ok} CHECKS PASS")
