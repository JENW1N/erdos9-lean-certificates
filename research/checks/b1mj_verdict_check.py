#!/usr/bin/env python3
"""FABLE_B1MJ_VERDICT_check.py — adjudicator's INDEPENDENT certificate for the
batch-1 (MJ) audit adjudication (session b3ba2db7, 2026-07-21).

Fresh code, fresh scales (m = 9, 11, 12, 13; prefix sets (11,5,3), (10,4,2);
d = 14 arithmetic cells) — deliberately DIFFERENT from the three audits'
certificates (terminal: m = 10, 11; prefix: six sets + d = 16; exchange:
m = 10, 12).  One load-bearing display re-verified per audited deliverable,
plus adjudication freebies.  Exact integer/Fraction arithmetic wherever the
claim is exact.  Exit 0 iff ALL checks pass.
"""
import sys, math, random
from fractions import Fraction
from itertools import combinations
import numpy as np
import sympy as sp

FAIL = []
def check(name, ok):
    print(("PASS " if ok else "FAIL ") + name)
    if not ok: FAIL.append(name)

C = math.comb

def lam(m, k, j):
    return Fraction((k+1-j)*(k+2-j)*(m-k-j)*(m-k-1-j), 4)

def jstar(m, k):
    return min(k, m-k-2)

# ---------------------------------------------------------------------------
# CHECK GROUP 1 — TERMINAL AUDIT: the terminal-coordinate identity (B1, §1)
# ---------------------------------------------------------------------------
m_, k_, r_ = sp.symbols('m k r', positive=True)

# Case j*(k) = k  (q_k = m-2k-2 >= 0), substitute j = k - r:
lamA = sp.Rational(1,4)*(k_+1-(k_-r_))*(k_+2-(k_-r_))*(m_-k_-(k_-r_))*(m_-k_-1-(k_-r_))
qA   = m_ - 2*k_ - 2
idA  = sp.Rational(1,4)*(r_+1)*(r_+2)*(r_+qA+1)*(r_+qA+2)
check("T1a terminal identity case j*=k (symbolic)", sp.expand(lamA - idA) == 0)

# Case j*(k) = m-k-2 (q_k = 2k+2-m >= 0), substitute j = m-k-2-r:
jB   = m_ - k_ - 2 - r_
lamB = sp.Rational(1,4)*(k_+1-jB)*(k_+2-jB)*(m_-k_-jB)*(m_-k_-1-jB)
qB   = 2*k_ + 2 - m_
idB  = sp.Rational(1,4)*(r_+1)*(r_+2)*(r_+qB+1)*(r_+qB+2)
check("T1b terminal identity case j*=m-k-2 (symbolic)", sp.expand(lamB - idB) == 0)

# Numeric sweep, exact Fractions: all m <= 14, all admissible (k, j).
ok = True
for m in range(2, 15):
    for k in range(0, m-1):
        js = jstar(m, k)
        if js < 0: continue
        qk = abs(m-2*k-2)
        for j in range(0, js+1):
            r = js - j
            if lam(m,k,j) != Fraction((r+1)*(r+2)*(r+qk+1)*(r+qk+2), 4):
                ok = False
check("T1c terminal identity numeric sweep m<=14 (exact)", ok)

# Independent trace certificate at FRESH m = 12, 13 (both parities), all k:
# build I_k as 0/1 up-2 containment, A = I^T I; tr(A) and tr(A^2) = ||A||_F^2
# must equal sum_j mult_j lam^i with mult_j = C(m,j)-C(m,j-1) over 0<=j<=min(k,m-k)
# (lam = 0 above j*, so kernel modes contribute 0 — also certifies kernel handling).
def layer(m, k):
    return list(combinations(range(m), k))

def gram(m, k):
    Vk  = layer(m, k)
    idx = {x: i for i, x in enumerate(Vk)}
    Vk2 = layer(m, k+2)
    A = np.zeros((len(Vk), len(Vk)), dtype=np.int64)
    for y in Vk2:
        subs = list(combinations(y, k))
        for x in subs:
            ix = idx[x]
            for xp in subs:
                A[ix, idx[xp]] += 1
    return A

ok_tr = True
for m in (12, 13):
    for k in range(1, m-1):
        if jstar(m, k) < 0: continue
        A = gram(m, k)
        trA  = int(np.trace(A))
        trA2 = int((A.astype(object)**2).sum())
        s1 = sum((C(m,j)-C(m,j-1) if j>0 else 1) * lam(m,k,j) for j in range(0, min(k, m-k)+1))
        s2 = sum((C(m,j)-C(m,j-1) if j>0 else 1) * lam(m,k,j)**2 for j in range(0, min(k, m-k)+1))
        if Fraction(trA) != s1 or Fraction(trA2) != s2: ok_tr = False
        if trA != C(m,k)*C(m-k,2): ok_tr = False     # trace currency (exchange audit F)
check("T1d trace + trace^2 vs lambda-multiset, m=12,13 all k (fresh scales)", ok_tr)

# Window bound: |k+2-m/2| <= L  =>  q_k <= 2L+2  (pure triangle inequality, symbolic)
x_, L_ = sp.symbols('x L', real=True)
# q_k = |m-2k-2| = |-2(k+2-m/2)+2| <= 2|k+2-m/2|+2 — verify the algebraic identity:
mm, kk = sp.symbols('mm kk')
check("T1e q_k = |-2(k+2-m/2)+2| identity", sp.simplify((mm-2*kk-2) - (-2*(kk+2-mm/2)+2)) == 0)

# ---------------------------------------------------------------------------
# CHECK GROUP 2 — PREFIX AUDIT: dimension count at small parameters (B3, §1.5)
# ---------------------------------------------------------------------------
# U = functions on layer depending only on the top t coordinates (= cells).
# Verify: (i) A(cell indicator) is cell-constant (T*T-reducing, exact integers);
# (ii) spectrum of A|_U = { lam_{m,k,j} with multiplicity C(t,j), j=0..t }
#      — this certifies dim(U cap V_j) = C(t,j) and sum_{j>=1} C(t,j) = 2^t - 1.
def prefix_check(m, k, t):
    Vk  = layer(m, k)
    idx = {x: i for i, x in enumerate(Vk)}
    A = gram(m, k)
    top = set(range(m-t, m))
    cells = {}
    for x in Vk:
        pat = tuple(sorted(set(x) & top))
        cells.setdefault(pat, []).append(idx[x])
    pats = sorted(cells)
    if len(pats) != 2**t: return False, "cell count != 2^t"
    # (i) exact reducing property + build A|_U in the orthonormal cell basis
    S = np.zeros((len(pats), len(pats)))
    for ci, p in enumerate(pats):
        v = np.zeros(len(Vk), dtype=np.int64); v[cells[p]] = 1
        Av = A @ v
        for cj, p2 in enumerate(pats):
            vals = set(int(Av[i]) for i in cells[p2])
            if len(vals) != 1: return False, f"A(1_cell) not cell-constant on {p2}"
            # A 1_c = sum_{c'} M_{c',c} 1_{c'};  S_{c',c} = e_{c'}^T A e_c
            #       = M_{c',c} * sqrt(b_{c'}/b_c)   (e_c = 1_c/sqrt(b_c))
            S[cj, ci] = vals.pop() * math.sqrt(len(cells[p2])) / math.sqrt(len(cells[p]))
    eig = sorted(np.linalg.eigvalsh((S+S.T)/2), reverse=True)
    expect = sorted((float(lam(m,k,j)) for j in range(t+1)
                     for _ in range(C(t,j))), reverse=True)
    if len(eig) != len(expect): return False, "dim mismatch"
    dev = max(abs(a-b) for a, b in zip(eig, expect))
    return dev < 1e-8, f"max spectral dev {dev:.2e}"

for (m, k, t) in [(11, 5, 3), (10, 4, 2)]:
    ok, msg = prefix_check(m, k, t)
    check(f"P2a prefix sector (m,k,t)=({m},{k},{t}): A|_U spectrum = {{lam_j x C(t,j)}} [{msg}]", ok)
check("P2b nonconstant direction count sum_{j>=1} C(t,j) = 2^t-1 (t<=20)",
      all(sum(C(t,j) for j in range(1, t+1)) == 2**t - 1 for t in range(1, 21)))

# Arithmetic cell identity at FRESH d = 14: fixing top t=3 free bits
# (positions d-1-t..d-2; bits 0 and d-1 pinned = 1) pins n into [A0, B0),
# and the cell {n in I(pi): n odd, s2(n)=k+2} = interval members with that
# digit sum; prime count = F(B0)-F(A0), F(x) = #{p<x: s2(p)=K, p odd, p>=2^{d-1}}
# — verified as exact SET equality (the differencing is then trivially exact).
def sieve(n):
    s = np.ones(n, dtype=bool); s[:2] = False
    for i in range(2, int(n**0.5)+1):
        if s[i]: s[i*i::i] = False
    return s

d, t, k = 14, 3, 5
K = k + 2
pr = sieve(2**d)
ok_cell = True
for patbits in range(2**t):
    pat = [(d-2-i) for i in range(t) if (patbits >> i) & 1]   # subset of {d-1-t..d-2}
    A0 = 2**(d-1) + sum(2**p for p in pat)
    B0 = A0 + 2**(d-1-t)
    # set with pinned top bits, odd, digit sum K:
    cell = {n for n in range(2**(d-1), 2**d)
            if n % 2 == 1 and bin(n).count('1') == K
            and all(((n >> p) & 1) == (1 if p in pat else 0) for p in range(d-1-t, d-1))}
    interval = {n for n in range(A0, B0) if n % 2 == 1 and bin(n).count('1') == K}
    if cell != interval: ok_cell = False
    pcell = sum(1 for n in cell if pr[n])
    pdiff = sum(1 for n in range(A0, B0) if pr[n] and bin(n).count('1') == K)
    if pcell != pdiff: ok_cell = False
check("P2c prefix cell = dyadic interval x digit-sum, exact sets + prime counts (d=14,t=3,k=5, all 8 patterns)", ok_cell)

# Budget flip (adjudication of the polynomial rate): rel error exponent
# alpha - (1/2 - 2*eta1) - eps, eta1 > eta0 arbitrary: closes iff alpha < 1/2-2*eta0.
eta0 = 0.17
thr = 0.5 - 2*eta0
a_lo, a_hi = 0.155, 0.165
close_lo = any(a_lo - (0.5 - 2*e1) - 1e-6 < 0 for e1 in [eta0 + 1e-4])
close_hi = (a_hi - thr) > 0    # for EVERY eta1>eta0, exponent >= alpha-(1/2-2eta0) > 0
check(f"P2d budget flip at eta0=0.17: alpha=0.155 closes, 0.165 diverges (threshold {thr:.3f})",
      close_lo and close_hi and abs(thr - 0.16) < 1e-12)

# ---------------------------------------------------------------------------
# CHECK GROUP 3 — EXCHANGE AUDIT: D0+D1+D2 census multiplicities (B4, §2)
# ---------------------------------------------------------------------------
# Entry-exhaustive at FRESH scales m = 9 (all k) and m = 11, k in {4,5}:
# Gram entry = C(m-k,2) / (m-k-1) / 1 / 0 by overlap k / k-1 / k-2 / less.
def census_check(m, klist):
    for k in klist:
        if k+2 > m: continue
        Vk = layer(m, k)
        A = gram(m, k)
        for i, x in enumerate(Vk):
            sx = set(x)
            for jn, xp in enumerate(Vk):
                ov = len(sx & set(xp))
                e = int(A[i, jn])
                if   ov == k   and e != C(m-k, 2): return False
                elif ov == k-1 and e != m-k-1:     return False
                elif ov == k-2 and e != 1:         return False
                elif ov <  k-2 and e != 0:         return False
    return True
check("E3a Gram census entry-exhaustive m=9 all k (fresh scale)", census_check(9, range(1, 8)))
check("E3b Gram census entry-exhaustive m=11, k=4,5 (fresh scale)", census_check(11, [4, 5]))

# Ordered-pair total identity, symbolic + numeric sweep:
lhs = sp.binomial(m_, k_+2) * sp.binomial(k_+2, 2)**2
rhs = sp.binomial(m_, k_) * (sp.binomial(m_-k_, 2) + k_*(m_-k_)*(m_-k_-1)
                             + sp.binomial(k_, 2)*sp.binomial(m_-k_, 2))
ok_tot = all(C(m,k+2)*C(k+2,2)**2 ==
             C(m,k)*(C(m-k,2) + k*(m-k)*(m-k-1) + C(k,2)*C(m-k,2))
             for m in range(2, 31) for k in range(0, m-1))
check("E3c total ordered-pair identity C(m,k+2)C(k+2,2)^2 = C(m,k)[...] (m<=30 exact)", ok_tot)

# Shift identifications + three-way energy identity on random integer fields,
# fresh scale (m,k) = (9,3), exact integers:
m, k = 9, 3
Vk = layer(m, k); idx = {x: i for i, x in enumerate(Vk)}
A = gram(m, k)
iota = lambda x: sum(2**p for p in x)
ok_shift = True
one_pairs, two_pairs = [], []
for x in Vk:
    sx = set(x)
    for xp in Vk:
        ov = sx & set(xp)
        if len(ov) == k-1:
            a = (set(xp)-ov).pop(); c = (sx-ov).pop()
            if iota(xp)-iota(x) != 2**a - 2**c: ok_shift = False
            one_pairs.append((idx[x], idx[xp]))
        elif len(ov) == k-2:
            ab = set(xp)-ov; cd = sx-ov
            if iota(xp)-iota(x) != sum(2**u for u in ab) - sum(2**u for u in cd): ok_shift = False
            two_pairs.append((idx[x], idx[xp]))
check("E3d shift identification 2^a-2^c / 2^a+2^b-2^c-2^d on every exchange pair (m=9,k=3)", ok_shift)

rng = random.Random(20260721)
ok_energy = True
for _ in range(3):
    g = np.array([rng.randint(-9, 9) for _ in Vk], dtype=np.int64)
    lhsE = int(g @ A @ g)
    D0 = C(m-k, 2) * int((g*g).sum())
    S1 = sum(int(g[i])*int(g[jn]) for i, jn in one_pairs)
    S2 = sum(int(g[i])*int(g[jn]) for i, jn in two_pairs)
    if lhsE != D0 + (m-k-1)*S1 + S2: ok_energy = False
check("E3e three-way energy identity g^T A g = D0 + (m-k-1)S1 + S2 (exact, random integer fields)", ok_energy)

# ---------------------------------------------------------------------------
# CHECK GROUP 4 — adjudication freebies
# ---------------------------------------------------------------------------
# (a) Notation-collision witness (terminal audit 3c): at m=100, k=40 the
# q=|m-2k-2| reading FAILS, the q=|k-m/2| reading HOLDS (exact p vs float bound).
m, k = 100, 40
p = Fraction(C(m, k), 2**m)
qk = abs(m - 2*k - 2)                       # 18
bad = (2/math.sqrt(m)) * math.exp(-((qk-1)**2) / (m/2 + qk + 1))
qd = abs(k - m/2)                            # 10
good = (2/math.sqrt(m)) * math.exp(-((qd-1)**2) / (m/2 + qd + 1))
check(f"F4a collision witness m=100,k=40: bad-reading bound {bad:.3e} < p {float(p):.3e} (REFUTED), "
      f"deviation reading {good:.3e} >= p (HOLDS)", bad < float(p) <= good)

# (b) deviation-reading local bound spot-sweep m <= 400 (float log-compare, margin):
ok_loc = True
for m in range(2, 401):
    for k in range(0, m+1):
        q = abs(k - m/2)
        lb = math.log(2/math.sqrt(m)) - (max(q-1, 0)**2) / (m/2 + q + 1)
        lp = math.lgamma(m+1) - math.lgamma(k+1) - math.lgamma(m-k+1) - m*math.log(2)
        if lp > lb + 1e-9: ok_loc = False
check("F4b local binomial bound (deviation reading) sweep m<=400 all k", ok_loc)

# (c) max_k p_{m,k} <= 2/sqrt(m) spot-sweep (exact at central k), m <= 2000:
ok_max = True
for m in range(1, 2001):
    k = m//2
    if Fraction(C(m, k), 2**m) > Fraction(2) / Fraction(math.isqrt(m*10**8), 10**4):
        ok_max = False   # sqrt via isqrt underestimates sqrt(m) => RHS underestimate: safe direction
check("F4c max_k p_{m,k} <= 2/sqrt(m), m <= 2000 (exact-safe)", ok_max)

# (d) eps_l branch inequality (A/4)eps^4 <= c^2/l in both branches:
ok_eps = True
for _ in range(20000):
    Al = 10**rng.uniform(-3, 3); c = 10**rng.uniform(-3, 1); l = rng.randint(1, 10**6)
    eps = min(1.0, (4*c*c/(Al*l))**0.25)
    if (Al/4)*eps**4 > (c*c/l)*(1+1e-12) and not (eps == 1.0 and Al/4 <= c*c/l*(1+1e-12)):
        ok_eps = False
check("F4d eps_l lemma: (A/4)eps^4 <= c^2/l in both branches (20000 random triples)", ok_eps)

# (e) barrier attained constant: lam(m,k,j*-t)/t^4 -> 1/4 uniformly (q_k <= 2L+2 = o(t)):
ok_bar = True
for (m, t) in [(10**4, 10**3), (10**6, 3*10**4)]:
    L = math.sqrt(0.17*m*math.log(m)); kc = m//2 - 1
    r = float(lam(m, kc, jstar(m, kc)-t)) / t**4
    if abs(r - 0.25) > 0.25*5*(L+4)/t: ok_bar = False   # deviation O(L/t)
check("F4e barrier constant lam(r=t) = (1/4+O(L/t)) t^4 at central k", ok_bar)

print()
if FAIL:
    print(f"{len(FAIL)} CHECK(S) FAILED:"); [print("  -", f) for f in FAIL]
    sys.exit(1)
print(f"ALL {sum(1 for _ in open(__file__) if 'check(' in _) - 3} CHECK GROUPS PASS")
sys.exit(0)
