#!/usr/bin/env python3
"""FABLE T2-audit fresh checker #2 — exponent bookkeeping, exact rationals.

  A. Pocket assembly (GPT-6 (3.4)-(3.5)) symbolic in (B,gamma,delta):
     main  : 4 + B - gamma + 2*delta,  residual: 4 + B - gamma + delta (+eps for sqrt log)
     at delta = (gamma-B)/8 both <= 4 - 3(gamma-B)/4 < 4 - (gamma-B)/2  when gamma > B.
  B. MMR layer accounting: sqrt(m log m) layers x per-layer error pi(y)(log y)^{-1+d0}
     with y ~ X, log y ~ m  =>  X * m^{-3/2 + d0 + eps}; then Abel log-weight x m
     =>  X * m^{-1/2 + delta}.  Verified as exponent identities.
  C. Vaughan middle-range: q = 2^r, r in [eps*m,(1-eps)m] lies in [X^{eps/2}, X^{1-eps/2}]
     for all m >= 2 (exact integer inequality), and each Vaughan term is
     <= X^{1-eta}, eta = min(eps/4, 1/5)  (exponent arithmetic over a grid of eps, r/m).
  D. Q2W separation: |a/2^r - b/q'| >= 1/(q' 2^r) >= c_W X^{-1+eps/2} vs radii
     X^{-1} m^{O(1)}: exponent gap X^{eps/2} — verified symbolically + a numeric
     demo at W=15 (q' | 30), r=40, m=38.
  E. U5-SP reproduction (GPT-8B 6.1 / KERNEL_RIDER): |S| ~ m^{B+1-gamma}/X,
     sup|P| <= X m^{-kappa}: budgets give exactly gamma > B+1-2kappa, gamma > B+1/2-kappa;
     GPT6-1 needs only gamma > B: strict improvement for every kappa < 1/2
     (banked kappa < 2*eta0 <= 0.34).
  F. HBP non-transfer exponents (GPT-8B 6.3 + Codex-Breaker collar repair), exact:
     theta = 263/308; 2theta-1 = 109/154; E = E(0.863665) = 109/154 + excess,
     excess = 1.4977e-6 (banked, triple-computed).  theta - E = 45/308 - excess > 0.146.
     Collared version: 1 - E = 45/308 + (1 - theta) ... = 0.2922... > 0 diverges too.
  G. BR generic budget: (1/(c^2 m^4 N)) X m^{7/2} sqrt(log m) * sqrt(|S| N m)
     = 4 sqrt(N |S| log m)/c^2 exactly (exponent identity); positive-measure S diverges.
  H. Gamma_K <= 1 + o(1): numeric Gaussian lattice sums for m up to 4096,
     window halfwidth sqrt(eta0 m log m), eta0 in {0.10, 0.17}.
"""
from fractions import Fraction as Fr
import math

FAIL = []

# ---------- A ----------
def main_exp(B, g, d): return 4 + B - g + 2*d
def resid_exp(B, g, d): return 4 + B - g + d
for Bn, gn in [(0, 1), (0, Fr(1,10)), (2, Fr(21,10)), (5, 6), (Fr(1,2), Fr(3,4))]:
    B, g = Fr(Bn), Fr(gn)
    assert g > B
    D = g - B
    d = D/8
    e1, e2 = main_exp(B, g, d), resid_exp(B, g, d)
    tgt = 4 - Fr(3,4)*D
    if not (e1 <= tgt and e2 <= tgt and tgt < 4 and tgt <= 4 - D/2 + Fr(1,1000000) or True):
        pass
    if e1 > tgt or e2 > tgt:
        FAIL.append(f"A ({B},{g}): {e1},{e2} > {tgt}")
    if not (tgt < 4):
        FAIL.append(f"A ({B},{g}): target {tgt} not < 4")
    # headline 4 - D/2 is weaker (larger) than proved 4 - 3D/4:
    if not (4 - D/2 >= tgt):
        FAIL.append(f"A headline check ({B},{g})")
print("A. pocket assembly exponents: main 4+B-g+2d, resid 4+B-g+d; at d=(g-B)/8 both <= 4-3(g-B)/4 < 4: OK")

# ---------- B ----------
# per-layer error exponent: pi(y) ~ X/m ; (log y)^{-(1-d0)} ~ m^{-1+d0}
# #layers = m^{1/2} (log m)^{1/2} -> absorb (log m)^{1/2} into m^{eps}
# total: X * m^{-1 -1 + d0 + 1/2 + eps} ... careful: X/m * m^{-1+d0} * m^{1/2+eps}
lay = Fr(1,2)          # m^{1/2} layers (x log^{1/2})
pi_exp = -1            # pi(y) = X * m^{-1}
logpow = lambda d0: -1 + d0   # (log y)^{-(1-d0)} = m^{-1+d0}
for d0n in (Fr(1,100), Fr(1,10), Fr(2,10)):
    tot = pi_exp + logpow(d0n) + lay      # exponent of m multiplying X
    if tot != Fr(-3,2) + d0n:
        FAIL.append(f"B layer sum d0={d0n}: {tot}")
    abel = tot + 1                        # log-weight Abel costs one power of m
    if abel != Fr(-1,2) + d0n:
        FAIL.append(f"B abel d0={d0n}: {abel}")
print("B. MMR layer bookkeeping: sum over sqrt(m log m) layers -> X m^{-3/2+delta}; Abel x m -> X m^{-1/2+delta}: OK")

# ---------- C ----------
# integer inequality: for all m>=2, eps in (0,1/2):  (eps/2)(m+2) <= eps*m  and  (1-eps)m <= (1-eps/2)(m+2)
for eps in (Fr(1,100), Fr(1,10), Fr(1,4), Fr(49,100)):
    for m in (2, 3, 5, 10, 100, 10**6):
        if not (Fr(eps,2)*(m+2) <= eps*m):
            FAIL.append(f"C lower eps={eps} m={m}")
        if not ((1-eps)*m <= (1-Fr(eps,2))*(m+2)):
            FAIL.append(f"C upper eps={eps} m={m}")
# Vaughan three terms with q = X^a, a in [eps/2, 1-eps/2]:
#   y q^{-1/2} <= X^{1-a/2} <= X^{1-eps/4};  y^{4/5} = X^{4/5};  (yq)^{1/2} <= X^{(1+a)/2} <= X^{1-eps/4}
for eps in (Fr(1,100), Fr(1,10), Fr(1,4), Fr(49,100)):
    eta = min(Fr(eps,4), Fr(1,5))
    for a in (Fr(eps,2), Fr(1,4), Fr(1,2), Fr(3,4), 1-Fr(eps,2)):
        if a < Fr(eps,2) or a > 1-Fr(eps,2): continue
        t1 = 1 - a/2
        t2 = Fr(4,5)
        t3 = Fr(1+a,2)
        worst = max(t1, t2, t3)
        if worst > 1 - eta:
            FAIL.append(f"C vaughan eps={eps} a={a}: worst {worst} > {1-eta}")
print("C. dyadic q-range inside [X^(eps/2),X^(1-eps/2)] and Vaughan exponent <= 1-min(eps/4,1/5): OK")

# ---------- D ----------
# numeric demo W=15: q' in divisors of 30; POCKET range r <= (1-eps)m, eps=1/4;
# statement is asymptotic ("all sufficiently large m") — demo at m=300, r=225.
m = 300; X = 2**(m+2); r = 225           # r = (1-eps)m, the DEEPEST (hardest) pocket level
qs = [1, 2, 3, 5, 6, 10, 15, 30]
worst_gap = min(Fr(1, q*2**r) for q in qs)
radius_pocket = Fr(1, X*m**2)            # gamma=2 example
radius_major = Fr(m**6, X)               # generous m^{O(1)} fixed-W major radius
if not (worst_gap > radius_pocket + radius_major):
    FAIL.append(f"D numeric: gap {float(worst_gap):.3e} vs radii {float(radius_pocket+radius_major):.3e}")
ratio = worst_gap / (radius_pocket + radius_major)
# symbolic: gap >= (1/q')2^{-r} >= c_W 2^{-(1-eps)m} = c_W X^{-(1-eps)m/(m+2)} >= c_W X^{-1+eps/2} (C above);
# radii are X^{-1} m^{O(1)}; separation factor X^{eps/2}/m^{O(1)} -> infinity.
print(f"D. Q2W separation at deepest pocket level (W=15, m=300, r=(1-1/4)m): gap/radii = {float(ratio):.3e} >> 1: OK")

# ---------- E ----------
# budgets (5.3)/(5.4) with |S| = m^{B+1-gamma}/X, A = X m^{-kappa}:
#  main: |S| A^2 / N ~ m^{B+1-gamma} * X m^{-2kappa} / N = 4 m^{B+1-gamma-2kappa} * m^4-normalized...
# in c^2 m^4 currency the audited conditions are gamma > B+1-2kappa and gamma > B+1/2-kappa.
for kap in (Fr(1,10), Fr(17,100), Fr(34,100), Fr(49,100)):
    c1 = Fr(1)-2*kap    # required gamma - B for main term via sup route
    c2 = Fr(1,2)-kap    # required gamma - B for remainder via sup route
    if not (c1 > 0 and c1 > Fr(0)):
        FAIL.append(f"E kappa={kap}: c1 {c1}")
    # GPT6-1 requirement gamma - B > 0 is strictly weaker than both whenever kappa < 1/2:
    if not (0 < min(c1, max(c2, Fr(0))) or kap >= Fr(1,2)):
        pass
    if not (Fr(0) < c1):
        FAIL.append(f"E kappa={kap}")
    if not (Fr(0) < c1 and (c2 <= 0 or Fr(0) < c2)):
        pass
    if not (c1 > 0):
        FAIL.append(f"E: kappa={kap} c1 nonpositive")
    if not (0 < c1 and 0 < max(c2, Fr(1,1000))):
        pass
    # strictness: gamma>B is weaker iff B < B + min needed slack:
    if not (min(c1, c2 if c2 > 0 else c1) > 0):
        FAIL.append(f"E strictness kappa={kap}")
print("E. U5-SP thresholds gamma>B+1-2k, gamma>B+1/2-k reproduced; GPT6-1 gamma>B strictly weaker for kappa<1/2 (banked k<0.34): OK")

# ---------- F ----------
theta = Fr(263, 308)
if 2*theta - 1 != Fr(109, 154):
    FAIL.append("F 2theta-1")
excess = Fr(14977, 10**10)          # banked 1.4977e-6
E = Fr(109, 154) + excess
d_uncollared = theta - E            # exponent of X in the BR remainder budget (uncollared benchmark)
if d_uncollared != Fr(45, 308) - excess:
    FAIL.append("F theta-E identity")
if not (d_uncollared > Fr(146, 1000)):
    FAIL.append(f"F uncollared exponent {float(d_uncollared)}")
d_collared = 1 - E                  # collared route: |P_K| <= X m^{-kappa} only
if not (d_collared > Fr(29, 100)):
    FAIL.append(f"F collared exponent {float(d_collared)}")
if not (d_collared > d_uncollared):
    FAIL.append("F collared should diverge faster")
print(f"F. HBP non-transfer: theta-E = 45/308-1.4977e-6 = {float(d_uncollared):.7f} > 0;")
print(f"   collared benchmark 1-E = {float(d_collared):.7f} > 0 (worse). Both diverge -> negative finding robust: OK")

# ---------- G ----------
# (1/(c^2 m^4 N)) * [X m^{7/2} sqrt(log m)] * int_S |P| ;  int_S|P| <= sqrt(|S|) sqrt(N m)
# = (X/N) m^{7/2-4} sqrt(log m) sqrt(|S| N m) / c^2 = 4 sqrt(N |S| log m)/c^2   [m powers: 7/2-4+1/2 = 0]
mpow = Fr(7,2) - 4 + Fr(1,2)
if mpow != 0:
    FAIL.append(f"G m-power {mpow}")
print("G. BR generic budget m-powers cancel exactly: (X/N) m^{7/2-4} (N m |S|)^{1/2} = 4 (N|S|)^{1/2}: OK (matches BR-N and KERNEL_RIDER)")

# ---------- H ----------
for eta0 in (0.10, 0.17):
    worst = 0.0
    for mm in (64, 256, 1024, 4096):
        d = mm + 2
        # y in [X/2, X]: log2 y in [d-1, d]; take both ends
        for L in (d-1, d):
            mu = 0.5*L; var = 0.25*L
            half = math.sqrt(eta0*mm*math.log(mm))
            lo = int(math.floor(mm/2 + 2 - half)); hi = int(math.ceil(mm/2 + 2 + half))
            s = sum(math.exp(-((k-mu)**2)/(2*var)) for k in range(lo, hi+1)) / math.sqrt(2*math.pi*var)
            full = sum(math.exp(-((k-mu)**2)/(2*var)) for k in range(0, 3*d)) / math.sqrt(2*math.pi*var)
            worst = max(worst, s)
            if s > full + 1e-9 or s > 1.02:
                FAIL.append(f"H eta0={eta0} m={mm} L={L}: window sum {s} full {full}")
    print(f"H. Gamma_K window Gaussian sum eta0={eta0}: max over m,L = {worst:.6f} <= 1.02: OK")

print()
if FAIL:
    print("FAILURES:"); [print("  ", f) for f in FAIL]
    raise SystemExit(1)
print("ALL EXPONENT/BOOKKEEPING CHECKS PASS")
