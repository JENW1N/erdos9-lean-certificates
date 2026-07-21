#!/usr/bin/env python3
# Appendix to b2_verdict_check.py — certifies the ADJUDICATOR'S REPAIR (finding AD-1) of the
# absorption-lemma display (FABLE_B2_CONSTANT_AUDIT SS-0 companion): replace linearization of
# |S2^{(>W)}(h)-1| by (i) the two-factor split and (ii) the EXACT positive expansion
# Pi1 - 1 = sum_{q | h_{>y}, q != 1} mu^2(q)/phi2(q), then the incidence count + the
# phi2-order-sum tail (m-INDEPENDENT) close it. Checks: split inequality, exact expansion,
# tail_y monotone -> 0, and p>=3 => p-2 >= (p-1)/2 (the phi2-vs-phi comparison used).
import math, random
from fractions import Fraction
from itertools import combinations

results = []
def check(name, cond, note=""):
    print(f"[{'PASS' if cond else 'FAIL'}] {name}  {note}")
    results.append(cond)
    if not cond: raise SystemExit("HARD FAIL: " + name)

def sieve(n):
    s = bytearray([1])*(n+1); s[0] = s[1] = 0
    for i in range(2, int(n**.5)+1):
        if s[i]: s[i*i::i] = b'\x00'*len(s[i*i::i])
    return s
S = sieve(300000)
PR = [i for i in range(2, 300001) if S[i]]

def factor(n):
    n = abs(n); f = {}
    for p in PR:
        if p*p > n: break
        while n % p == 0: f[p] = f.get(p, 0)+1; n //= p
    if n > 1: f[n] = f.get(n, 0)+1
    return f

def ord2(p):
    o = p-1
    for q in factor(p-1):
        while o % q == 0 and pow(2, o//q, p) == 1: o //= q
    return o

# (A) p >= 3 ==> p-2 >= (p-1)/2, exact (phi2 vs phi comparison)
check("A: p-2 >= (p-1)/2 all odd p <= 3*10^5", all(2*(p-2) >= p-1 for p in PR if p > 2))

# (B) two-factor split: Pi2 <= 1 <= Pi1 ==> |Pi1*Pi2 - 1| <= (Pi1 - 1) + (1 - Pi2)
random.seed(11)
ok = True
for _ in range(2000):
    p1 = 1 + random.random()*3      # Pi1 >= 1
    p2 = random.random()            # 0 <= Pi2 <= 1
    ok &= abs(p1*p2 - 1) <= (p1 - 1) + (1 - p2) + 1e-12
check("B: split |Pi1 Pi2 - 1| <= (Pi1-1)+(1-Pi2) (2000 random)", ok)

# (C) exact positive expansion Pi1 - 1 = sum_{q | h_{>y}, q!=1} mu^2(q)/phi2(q) (Fractions)
for h, y in ((3*5*7*2**5, 4), (11*13*2**8, 10), (3*103*211*2**4, 100), (5*7*11*13*17, 6)):
    ps = [p for p in factor(h) if p > max(2, y)]
    lhs = Fraction(1)
    for p in ps: lhs *= 1 + Fraction(1, p-2)
    lhs -= 1
    rhs = Fraction(0)
    for r in range(1, len(ps)+1):
        for c in combinations(ps, r):
            t = Fraction(1)
            for p in c: t *= Fraction(1, p-2)
            rhs += t
    check(f"C: exact expansion at h={h}, y={y}", lhs == rhs)

# (D) tail_y := sum_{q != 1, p_min(q) > y} mu^2(q)/(phi2(q) e(q)) -> 0, m-independent object.
# Truncation q <= 3*10^5 (omega <= 2 realized); plus the analytic tail past the truncation is
# bounded by the phi2-order-sum tail which the main certificate bounded via Chen-Sun shape.
E = {}
def e_of(q):
    if q in E: return E[q]
    r = 1
    for p in factor(q):
        o = ord2(p); r = r*o//math.gcd(r, o)
    E[q] = r; return r

tails = {}
for y in (50, 500, 5000, 50000):
    t = 0.0
    ps_y = [p for p in PR if y < p <= 300000 and p > 2]
    for p in ps_y:
        t += 1.0/((p-2)*ord2(p))
    for i, p in enumerate(ps_y):
        if p*p > 300000: break
        for q in ps_y[i+1:]:
            if p*q > 300000: break
            t += 1.0/((p-2)*(q-2)*e_of(p*q))
    tails[y] = t
    print(f"   tail_y(y={y}) [q<=3e5 truncation] = {t:.7f}")
check("D: tail_y strictly decreasing and small", tails[50] > tails[500] > tails[5000] > tails[50000] and tails[50000] < 1e-3)

# (E) the assembled repaired display, small-scale probe: family average of |S2^{(>W)}(h_Q)-1|
# vs the repaired majorant [ sum_Q (Pi1-1) + |Q| * sum_{p>y} 1/(p-1)^2 ] / |Q| at m=12.
m = 12
Es = list(range(1, m+1))
fam = []
for A in combinations(Es, 2):
    rest = [x for x in Es if x not in A]
    for B in combinations(rest, 2):
        fam.append(2**A[0]+2**A[1]-2**B[0]-2**B[1])
for y in (10, 100, 1000):
    Wps = [p for p in PR if 2 < p <= y]
    lhs_avg = 0.0; maj_avg = 0.0
    tail_sq = sum(1.0/(p-1)**2 for p in PR if p > y)
    for h in fam:
        ps_all = [p for p in factor(h) if p > 2]
        s2gw = 1.0
        for p in [p for p in PR if p > y and p <= 300000]:
            break  # (only h-local factors matter for Pi1; 1-1/(p-1)^2 handled by tail_sq bound)
        pi1 = 1.0
        for p in ps_all:
            if p > y: pi1 *= 1 + 1.0/(p-2)
        # true |S2^{(>W)}-1| with the (1-1/(p-1)^2) part approximated by its product over p<=3e5:
        pi2 = 1.0
        for p in PR:
            if p > y and h % p != 0: pi2 *= 1 - 1.0/(p-1)**2
            if p > 300000: break
        lhs_avg += abs(pi1*pi2 - 1)
        maj_avg += (pi1 - 1) + tail_sq
    lhs_avg /= len(fam); maj_avg /= len(fam)
    print(f"   m=12 y={y}: avg|S2^(>W)-1| = {lhs_avg:.5f}  <=  repaired majorant avg = {maj_avg:.5f}")
    check(f"E: repaired majorant dominates at y={y}", lhs_avg <= maj_avg + 1e-9)

print(f"\nALL {len(results)} APPENDIX CHECKS PASS")
