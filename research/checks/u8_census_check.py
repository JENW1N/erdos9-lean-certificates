#!/usr/bin/env python3
"""U8 AUDIT C numerics: (1) 80/27 equal-layer census, (2) shift multiplicity
classification, (3) Lemma 8.1 grid identity, (4) phase-alignment K2 bound."""
import random
from fractions import Fraction
from itertools import combinations
from collections import Counter
from math import comb

ok = lambda b, msg: print(("PASS " if b else "**FAIL** ") + msg)

# ---------------------------------------------------------------- PART 1: CENSUS
print("== PART 1: 80/27 equal-layer census ==")
x = Fraction(1, 4)
gf = (1 + x) / (1 - x) ** 3                       # sum (s+1)^2 x^s at x=1/4
ok(gf == Fraction(80, 27), f"GF (1+x)/(1-x)^3 at 1/4 = {gf} = 80/27")
# partial-sum confirmation of the GF identity itself
ps = sum(Fraction((s + 1) ** 2, 4 ** s) for s in range(120))
ok(abs(float(ps - gf)) < 1e-60, "partial sums converge to 80/27")
census = gf / 16
ok(census == Fraction(5, 27), f"census = (1/16)(80/27) = {census} = 5/27")
alias = census - Fraction(1, 16)
ok(alias == Fraction(53, 432), f"alias mass = 5/27 - 1/16 = {alias} = 53/432")
u5_series = sum(Fraction((r + 1) ** 2, 2 ** (2 * r + 4)) for r in range(1, 120))
ok(abs(float(u5_series - alias)) < 1e-60,
   "U5 balanced-carry series sum_{r>=1}(r+1)^2 2^{-2r-4} = 53/432 (same series, s>=1 tail)")
ok(census / Fraction(1, 16) == Fraction(80, 27), "ratio (5/27)/(1/16) = 80/27")
ok(alias / census == Fraction(53, 80), "alias fraction of equal-layer mass = 53/80")
ok(alias / Fraction(1, 16) == Fraction(53, 27), "alias/intended = 53/27 (U5 majority-alias)")
# per-s census term = P(sum of two geom(1/2) = s)^2 : [(s+1)2^{-s-2}]^2
for s in range(6):
    conv = sum(Fraction(1, 2 ** (i + 1)) * Fraction(1, 2 ** (s - i + 1)) for i in range(s + 1))
    assert conv == Fraction(s + 1, 2 ** (s + 2))
print("PASS convolution P(k1+k2=s) = (s+1)2^{-s-2} for s=0..5")

# run-length census: adding 2^u to random x, weight change 1-k with prob 2^{-k-1}
def carry_census_add(m, u, trials=None):
    cnt = Counter()
    for xv in range(1 << m):
        y = xv + (1 << u)
        cnt[y.bit_count() - xv.bit_count()] += 1
    return {d: Fraction(c, 1 << m) for d, c in cnt.items()}
cc = carry_census_add(14, 0)
good = all(cc.get(1 - k, 0) == Fraction(1, 2 ** (k + 1)) for k in range(0, 13))
ok(good, "exact enumeration m=14: P(weight change = 1-k) = 2^{-k-1} for add-block")

# exceptional bound: P(a given run >= L) = 2^{-L}, union over 4 blocks <= 4*2^{-L}
ok(sum(Fraction(1, 2 ** (k + 1)) for k in range(100, 200)) < Fraction(1, 2 ** 99),
   "P(run >= L) = 2^{-L} tail (union bound 4*2^{-L} valid)")

# m = 20 exact enumeration of the equal-layer census
def census_enum(m, A, B):
    h = sum(1 << b for b in B) - sum(1 << a for a in A)
    maskA = sum(1 << a for a in A); maskB = sum(1 << b for b in B)
    eq = intended = neg = 0
    for xv in range(1 << m):
        y = xv + h
        if y < 0:
            neg += 1; continue
        if y.bit_count() == xv.bit_count():
            eq += 1
            if (xv & maskA) == maskA and (xv & maskB) == 0:
                intended += 1
                assert y == (xv ^ maskA ^ maskB)   # intended swap is carry-free
    N = 1 << m
    return eq / N, intended / N, neg / N

for A, B, tag in [((2, 7), (12, 17), "A={2,7} B={12,17} Delta=5"),
                  ((2, 12), (7, 17), "A={2,12} B={7,17} interleaved")]:
    eqf, intf, negf = census_enum(20, A, B)
    print(f"  m=20 {tag}: P(equal layer) = {eqf:.5f} (target 5/27 = {5/27:.5f}), "
          f"intended = {intf:.5f} (target 1/16 = {1/16:.5f}), neg = {negf:.4f}")
    ok(abs(eqf - 5 / 27) < 4 * 2 ** -5, "within 4*2^{-Delta} exceptional budget")

# large-register Monte Carlo (Delta = 16, boundary negligible) -> tight convergence
random.seed(53)
A, B = (8, 40), (24, 56); REG = 72; N = 2_000_000
h = (1 << 24) + (1 << 56) - (1 << 8) - (1 << 40)
eq = intended = 0
maskA = (1 << 8) | (1 << 40); maskB = (1 << 24) | (1 << 56)
for _ in range(N):
    xv = random.getrandbits(REG)
    y = xv + h
    if y < 0: continue
    if y.bit_count() == xv.bit_count():
        eq += 1
        if (xv & maskA) == maskA and (xv & maskB) == 0: intended += 1
se = (5/27 * (1 - 5/27) / N) ** 0.5
print(f"  MC reg=72 Delta=16 N={N}: P(eq) = {eq/N:.6f} vs 5/27 = {5/27:.6f} "
      f"(dev {abs(eq/N-5/27)/se:.2f} sigma); intended = {intended/N:.6f} vs 1/16 = {1/16:.6f}")
ok(abs(eq / N - 5 / 27) < 4 * se, "MC census within 4 sigma of 5/27")
ok(abs(intended / N - 1 / 16) < 4 * se, "MC intended within 4 sigma of 1/16")
print(f"  MC conditional intended fraction = {intended/eq:.5f} vs 27/80 = {27/80:.5f}")
ok(abs(intended / eq - 27 / 80) < 0.005, "conditional intended fraction -> 27/80")

# ------------------------------------------------ PART 2: SHIFT MULTIPLICITY
print("\n== PART 2: shift-multiplicity classification ==")
def mult_enum(m):
    cnt = Counter()
    for Aset in combinations(range(m), 2):
        for Bset in combinations(range(m), 2):
            if set(Aset) & set(Bset): continue
            cnt[(1 << Bset[0]) + (1 << Bset[1]) - (1 << Aset[0]) - (1 << Aset[1])] += 1
    return cnt

for m in range(8, 13):
    cnt = mult_enum(m)
    mult = Counter(cnt.values())
    n1e, n2e, n3e = mult.get(1, 0), mult.get(2, 0), mult.get(3, 0)
    rmax = max(cnt.values())
    Mm = 6 * comb(m, 4)
    n3f = (m - 4) * (m - 5)
    n2f = (m - 4) * (m * m - 6 * m + 11)
    n1f = (m - 1) * (m ** 3 - 13 * m * m + 66 * m - 112) // 4
    sr = sum(cnt.values()); sr2 = sum(v * v for v in cnt.values())
    print(f"  m={m}: rmax={rmax} n1={n1e} n2={n2e} n3={n3e} | "
          f"formulas n1={n1f} n2={n2f} n3={n3f} | Sum r={sr} (M={Mm}) "
          f"Sum r^2={sr2} (M+2(m-4)^2(m+1)={Mm + 2*(m-4)**2*(m+1)})")
    ok(rmax <= 3, f"m={m}: r_m(h) <= 3")
    ok((n1e, n2e, n3e) == (n1f, n2f, n3f), f"m={m}: exact n1/n2/n3 match")
    ok(sr == Mm, f"m={m}: Sum r = M_m = 6C(m,4)")
    ok(sr2 == Mm + 2 * (m - 4) ** 2 * (m + 1), f"m={m}: Sum r^2 identity")
    ok(0 not in cnt, f"m={m}: h = 0 unattained (disjoint labels)")
# inspect the multiplicity-3 shifts at m=10 (template structure)
cnt = mult_enum(10)
tri = sorted(h for h, v in cnt.items() if v == 3)[:6]
print("  sample r=3 shifts (m=10):", tri)

# algebraic identity check of the two count identities as polynomials in m
import sympy as sp
mm = sp.symbols('m')
n1s = (mm - 1) * (mm ** 3 - 13 * mm ** 2 + 66 * mm - 112) / 4
n2s = (mm - 4) * (mm ** 2 - 6 * mm + 11)
n3s = (mm - 4) * (mm - 5)
Ms = 6 * sp.binomial(mm, 4)
ok(sp.simplify(n1s + 2 * n2s + 3 * n3s - Ms) == 0, "polynomial: n1+2n2+3n3 = 6C(m,4)")
ok(sp.simplify(n1s + 4 * n2s + 9 * n3s - Ms - 2 * (mm - 4) ** 2 * (mm + 1)) == 0,
   "polynomial: n1+4n2+9n3 = M_m + 2(m-4)^2(m+1)")

# ------------------------------------------------ PART 3: LEMMA 8.1 GRID IDENTITY
print("\n== PART 3: Lemma 8.1 grid identity ==")
import cmath
random.seed(1)
H, q, beta = 60, 7, 0.2345678
c = [complex(random.gauss(0, 1), random.gauss(0, 1)) for _ in range(H)]
lhs = sum(abs(sum(cn * cmath.exp(2j * cmath.pi * n * (a / q + beta))
                  for n, cn in enumerate(c))) ** 2 for a in range(q))
rhs = q * sum(abs(sum(cn * cmath.exp(2j * cmath.pi * n * beta)
                      for n, cn in enumerate(c) if n % q == r)) ** 2 for r in range(q))
ok(abs(lhs - rhs) < 1e-8 * abs(lhs), f"Sum_a |Q(a/q+b)|^2 = q Sum_r |class sum|^2 (rel err {abs(lhs-rhs)/abs(lhs):.1e})")
bound = q * (H / q + 1) * sum(abs(z) ** 2 for z in c)
ok(lhs <= bound + 1e-9, "per-class Cauchy bound q(H/q+1) Sum|c|^2 holds")

# ------------------------------------------------ PART 4: PHASE-ALIGNMENT K2 BOUND
print("\n== PART 4: phase-alignment localization ==")
t = sp.symbols('t')
ok(sp.expand((3 * t - 5) * (t + 1) - (3 * t ** 2 - 2 * t - 5)) == 0,
   "3t^2-2t-5 = (3t-5)(t+1); >= 0 for t >= 5/3, and T >= 4m^2 gives t >= 2")
# K2 = |sum_{a<b} e(th_a+th_b)|^2 <= ((|S|^2+m)^2)/4 (+m^2 slack): random test
mtest = 40
worst = 0.0
for _ in range(3000):
    th = [random.random() for _ in range(mtest)]
    z = [cmath.exp(2j * cmath.pi * u) for u in th]
    S = sum(z); D = sum(w * w for w in z)
    K2 = abs((S * S - D) / 2) ** 2
    bnd = ((abs(S) ** 2 + mtest) ** 2) / 4 + mtest ** 2
    worst = max(worst, K2 / bnd)
ok(worst <= 1.0, f"K2 <= (|S|^2+m)^2/4 + m^2 on 3000 random points (max ratio {worst:.4f})")
# I0(la) <= exp(la^2/4) termwise: (la/2)^{2k}/(k!)^2 <= (la/2)^{2k}/k!  -- trivial; numeric spot
for la in [sp.Rational(1, 10), 1, 3, 7, 15]:
    I0 = sum(sp.Rational(la, 2) ** (2 * k) / (sp.factorial(k)) ** 2 for k in range(200))
    ok(bool(I0 <= sp.exp(sp.Rational(la ** 2, 4)).evalf(50) + 1), f"I0({la}) <= e^{{la^2/4}}")

# template display: label triples realizing a multiplicity-3 shift at m=10
trips = {}
for Aset in combinations(range(10), 2):
    for Bset in combinations(range(10), 2):
        if set(Aset) & set(Bset): continue
        hh = (1 << Bset[0]) + (1 << Bset[1]) - (1 << Aset[0]) - (1 << Aset[1])
        trips.setdefault(hh, []).append((Aset, Bset))
for hh in [-129, -72]:
    print(f"  h={hh}: labels {trips[hh]}")
print("\nALL CHECKS COMPLETE")
