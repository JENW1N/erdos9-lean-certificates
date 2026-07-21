#!/usr/bin/env python3
# identity_check.py — exact-Fraction audit of the §89 window identities against the corpus
# (session b3ba2db7, wf full-proof-audit / exact-identities task).
#
# Conventions (corpus):
#   l(X)  = log(1+4X)/4                Postnikov log germ (FABLE_R3_LEDGER §0: l^{[j]}(x) =
#                                      (-1)^{j+1} 4^{j-1} / (j (1+4x)^j))
#   H(X)  = H_2(X) = sum_{k>=3} (-1)^{k+1} 4^{k-3} X^k / k     tail germ (T1TWIST_P1 I1)
#   F(X)  = (log(1+4X) - 4X)/8        banked R1/§76 germ; F = F_s at s=2 of the rung family
#           F_s(X) = (log(1+2^s X) - 2^s X)/2^{2s-1}
#   Windows' H2(X) := int_0^X u^2/(1+4u) du  — claimed equal to corpus H (checked below).
#
# All arithmetic is fractions.Fraction (exact). 2-adic valuation of p/q = v2(p)-v2(q).
# Convergent 2-adic tails are truncated at K=80 with rigorous term-valuation floor
# >= 2k-3-v2(k) (integer arguments), so all "congruence" checks demand v2(diff) >= 64.
#
# Grid-interpolation proofs: polynomial identities of degree d_i in each variable are
# verified on grids with > d_i points per variable — that IS a proof, not sampling.

from fractions import Fraction as Fr
from math import comb
import sys

K = 80          # series truncation
THRESH = 64     # required valuation of numeric residuals (tail floor ~150)
INF = 10**9

fails = []
checks = [0]

def v2(x):
    if isinstance(x, Fr):
        if x == 0:
            return INF
        return v2(x.numerator) - v2(x.denominator)
    x = abs(x)
    if x == 0:
        return INF
    n = 0
    while x % 2 == 0:
        x //= 2
        n += 1
    return n

def ok(name, cond, detail=""):
    checks[0] += 1
    if not cond:
        fails.append((name, detail))
        print(f"  FAIL  {name}  {detail}")

# ---- series coefficients (independent code paths) -------------------------------------
def Fk(k):     # from log series: (log(1+4X)-4X)/8
    if k <= 1:
        return Fr(0)
    return Fr((-1)**(k+1) * 4**k, 8*k)

def lk(k):     # Postnikov log l = log(1+4X)/4
    if k < 1:
        return Fr(0)
    return Fr((-1)**(k+1) * 4**(k-1), k)

def Hk(k):     # corpus tail germ H_2 (T1TWIST_P1 I1 series)
    if k < 3:
        return Fr(0)
    return Fr((-1)**(k+1) * 4**(k-3), k)

def H2int_k(k):  # windows' definition: int_0^X u^2/(1+4u) du = sum (-4)^{k-3} X^k / k
    if k < 3:
        return Fr(0)
    return Fr((-4)**(k-3), k)

def Fs_k(s, k):  # rung family F_s
    if k <= 1:
        return Fr(0)
    return Fr((-1)**(k+1) * 2**(s*k), 2**(2*s-1) * k)

def peval(coeff, x, kmax=K):   # exact partial sum
    return sum(coeff(k) * Fr(x)**k for k in range(0, kmax+1))

def recentered(coeff, c, j, kmax=K):
    # u^j Taylor coefficient of series(c+u): sum_{k>=j} coeff(k) C(k,j) c^{k-j}  (2-adic)
    return sum(coeff(k) * comb(k, j) * Fr(c)**(k-j) for k in range(j, kmax+1))

# =======================================================================================
print("CHECK 1 — F = -X^2 + 8*H2  (windows (a)) ; dictionary F=(l-X)/2 ; l-16H = X-2X^2")
# 1a: Taylor coefficients, exact, to order 80 (task asked order 12; we do 80)
for k in range(0, K+1):
    lhs = Fk(k)
    rhs = (Fr(-1) if k == 2 else Fr(0)) + 8*Hk(k)
    ok(f"1a F_k=-[k=2]+8H_k @k={k}", lhs == rhs, f"{lhs} vs {rhs}")
    ok(f"1a' H_k == integral H2_k @k={k}", Hk(k) == H2int_k(k))
    ok(f"1a'' F=(l-X)/2 @k={k}", Fk(k) == Fr(1,2)*(lk(k) - (1 if k == 1 else 0)))
    leg = lk(k) - 16*Hk(k)
    tgt = Fr(1) if k == 1 else (Fr(-2) if k == 2 else Fr(0))
    ok(f"1a''' l-16H=X-2X^2 @k={k}", leg == tgt)
# 1b: exact 2-adic numerics at integer points (independent evaluation paths)
for x in [1, 2, 3, 5, 6, 7, 10, 12, -1, -3]:
    d1 = peval(Fk, x) - (-Fr(x)**2 + 8*peval(H2int_k, x))
    ok(f"1b F(x)=-x^2+8H2(x) 2-adically @x={x}", v2(d1) >= THRESH, f"v2={v2(d1)}")
    d2 = peval(lk, x) - 16*peval(Hk, x) - (Fr(x) - 2*Fr(x)**2)
    ok(f"1b l-16H=x-2x^2 2-adically @x={x}", v2(d2) >= THRESH, f"v2={v2(d2)}")
print("  done")

# =======================================================================================
print("CHECK 2 — translation chart F(c+u) = F(c) + u F'(c) + F(iota_c(u)), iota=u/(1+4c)")
def Fprime(c):
    return Fr(-2*c, 1+4*c)
minv = INF
for c in [1, 2, 3, 4, 5, 6, 7, 8, 12, 16, 17, -3]:
    al = Fr(1, 1+4*c)
    for j in range(1, 13):
        lhs = recentered(Fk, c, j)                      # F^{[j]}(c), direct 2-adic sum
        rhs = Fprime(c) if j == 1 else Fk(j) * al**j    # affine jet + F(iota) coefficients
        d = lhs - rhs
        minv = min(minv, v2(d))
        ok(f"2a chart coeff j={j} c={c}", v2(d) >= THRESH, f"v2={v2(d)}")
print(f"  min residual valuation over all (c,j): {minv} (>= {THRESH} required)")
# 2a': general-s translation chart F_s(c+u) = F_s(c) + u F_s'(c) + F_s(u/(1+2^s c))
for s in [3, 4]:
    for c in [1, 2, 3, 5, 8]:
        als = Fr(1, 1+2**s*c)
        for j in range(1, 13):
            lhs = recentered(lambda k: Fs_k(s, k), c, j)
            rhs = Fr(-2*c, 1+2**s*c) if j == 1 else Fs_k(s, j) * als**j
            d = lhs - rhs
            ok(f"2a' chart s={s} c={c} j={j}", v2(d) >= THRESH, f"v2={v2(d)}")
# 2b: rung-chart factorization: F_s(2Z) = 4 F_{s+1}(Z) (scaling leg), s=2,3,4
for s in [2, 3, 4]:
    for k in range(2, 30):
        ok(f"2b F_s(2Z)=4F_(s+1)(Z) s={s} k={k}", Fs_k(s, k) * 2**k == 4 * Fs_k(s+1, k))
# 2c: full rung chart F_s(1+2 u_s Z) = c_s - 4Z + 4F_{s+1}(Z), coefficient-wise j>=1, s=2,3
for s in [2, 3]:
    us = 1 + 2**s
    for j in range(1, 13):
        lhs = recentered(lambda k: Fs_k(s, k), 1, j) * (2*us)**j
        rhs = (Fr(-4) if j == 1 else Fr(0)) + 4 * Fs_k(s+1, j)
        d = lhs - rhs
        ok(f"2c rung chart s={s} j={j}", v2(d) >= THRESH, f"v2={v2(d)}")
print("  done")

# =======================================================================================
print("CHECK 3 — twisted stationary numerator = [2P(x)+xi*D]/D, P = 4dx^2+d(1-4v)x-A'v")
# 3a: GRID PROOF of the polynomial identity -2Ax(1+4x-4v) + 2A'(x-v)(1+4x) = 2P(x)
#     degrees: x<=2, v<=1, A<=1, A'<=1  -> grids of sizes 5,3,2,2 suffice; we use 5,5,3,3.
for A in [1, 3, 5]:
    for Ap in [1, 3, 7]:
        d = Ap - A
        for v in [-2, -1, 0, 1, 3]:
            for x in [-2, -1, 1, 2, 3]:
                lhs = -2*A*x*(1+4*x-4*v) + 2*Ap*(x-v)*(1+4*x)
                P = 4*d*x**2 + d*(1-4*v)*x - Ap*v
                ok(f"3a P-identity A={A} A'={Ap} v={v} x={x}", lhs == 2*P)
# 3b: rational identity A F'(x) - A' F'(x-v) + xi = (2P + xi*D)/D  (exact Fractions)
for (A, Ap, v, x, xi) in [(243,245,4,1,-248), (243,245,4,3,8), (1,5,8,7,12), (3,11,2,5,-4),
                          (5,9,16,9,32), (7,3,-4,2,1)]:
    d = Ap - A
    U, W = 1+4*x, 1+4*(x-v)
    lhs = Fprime(x)*A - Ap*Fr(-2*(x-v), W) + xi
    P = 4*d*x**2 + d*(1-4*v)*x - Ap*v
    rhs = Fr(2*P + xi*U*W, U*W)
    ok(f"3b twisted numerator ({A},{Ap},{v},{x},{xi})", lhs == rhs)

# 3c: term valuations + R2 xi_loc law on TWO explicit resonant germs
def Hprime(x):   # H'(X) = X^2/(1+4X)   (R2 Lemma 0)
    return Fr(x*x, 1+4*x)
GERMS = [(243, 245, 4), (1, 5, 8)]     # rho=1 (P1 witness germ) and rho=2
for (A, Ap, v) in GERMS:
    d = Ap - A
    rho = v2(d)
    ok(f"3c resonant v2(v)=rho+1 germ({A},{Ap},{v})", v2(v) == rho+1)
    # P coefficient valuations (banked §76/R1_V1: (r+2, r, s) with s=v2(v)=rho+1 here)
    ok(f"3c v2(4d)=rho+2 germ({A},{Ap},{v})", v2(4*d) == rho+2)
    ok(f"3c v2(d(1-4v))=rho germ({A},{Ap},{v})", v2(d*(1-4*v)) == rho)
    ok(f"3c v2(A'v)=rho+1 germ({A},{Ap},{v})", v2(Ap*v) == rho+1)
    # xi-term valuation: v2(xi*D) = v2(xi), D a unit == 1 mod 4
    for xi in [1, 2, 4, 6, 8, 12, 16, 48]:
        for x in [1, 2, 3, 5]:
            D = Fr((1+4*x)*(1+4*(x-v)))
            ok(f"3c v2(xiD)=v2(xi) xi={xi} x={x}", v2(xi*D) == v2(xi))
            ok(f"3c D=1 mod 4", (1+4*x) % 4 == 1 and (1+4*(x-v)) % 4 == 1)
    # R2 law scan: e=0 -> exactly rho; e=1 -> exactly rho+2 (cusp); e>=2 -> >= rho+3
    centers = list(range(1, 257)) + [2**e * m for e in range(2, 11) for m in (1, 3, 5, 7)]
    for x0 in centers:
        e = v2(x0)
        xl = A*Hprime(x0) - Ap*Hprime(x0-v)
        t = v2(xl)
        if e == 0:
            ok(f"3c law e=0 x0={x0} germ({A},{Ap},{v})", t == rho, f"v2={t}")
        elif e == 1:
            ok(f"3c law e=1 x0={x0} germ({A},{Ap},{v})", t == rho+2, f"v2={t}")
        else:
            ok(f"3c law e>=2 x0={x0} germ({A},{Ap},{v})", t >= rho+3, f"v2={t}")
        # F<->H stationary dictionary: 2P = (2dx-2A'v) D + 8 xi_loc D   (exact, every x0)
        U, W = 1+4*x0, 1+4*(x0-v)
        P = Fr(4*d*x0**2 + d*(1-4*v)*x0 - Ap*v)
        ok(f"3c dictionary x0={x0} germ({A},{Ap},{v})",
           2*P == (2*d*x0 - 2*Ap*v)*U*W + 8*xl*U*W)
print("  done")

# =======================================================================================
print("CHECK 4 — two-leg ballwise form (6.6) + a2 strata vs R3.2/R3.4")
# 4a: GRID PROOF of the leg identity  A'b^2 - A a^2 = d + 8 q_loc(c),
#     a=1/(1+4c), b=1/(1+4(c-v)), q_loc = A H2C(c) - A' H2C(c-v), H2C(c)=c(1+2c)/(1+4c)^2.
#     Cleared of unit denominators this is polynomial of degree <=4 in c, <=2 in v,
#     1 in A, A'; grid 6 x 5 x 3 x 3 > degrees -> proof.
def H2C(c):
    return Fr(c*(1+2*c), (1+4*c)**2)
for A in [1, 3, 5]:
    for Ap in [1, 5, 9]:
        d = Ap - A
        for v in [-2, -1, 1, 2, 4]:
            for c in [-3, -1, 1, 2, 3, 5]:
                al = Fr(1, 1+4*c)
                be = Fr(1, 1+4*(c-v))
                q = A*H2C(c) - Ap*H2C(c-v)
                ok(f"4a leg identity A={A} A'={Ap} v={v} c={c}",
                   Ap*be**2 - A*al**2 == d + 8*q)
# 4b: (6.6) coefficient-wise in u to order 12, both germs, centers of every stratum
for (A, Ap, v) in GERMS:
    d = Ap - A
    rho = v2(d)
    for c in [1, 2, 3, 4, 5, 6, 7, 8, 12, 16]:
        al = Fr(1, 1+4*c)
        be = Fr(1, 1+4*(c-v))
        for j in range(1, 13):
            lhs = A*recentered(Fk, c, j) - Ap*recentered(Fk, c-v, j)
            if j == 1:
                rhs = A*Fprime(c) - Ap*Fprime(c-v)
            elif j == 2:
                rhs = Ap*be**2 - A*al**2
            else:
                rhs = 8*(A*Hk(j)*al**j - Ap*Hk(j)*be**j)
            dd = lhs - rhs
            ok(f"4b (6.6) germ({A},{Ap},{v}) c={c} j={j}", v2(dd) >= THRESH, f"v2={v2(dd)}")
# 4c: strata: v2(A'b^2 - A a^2) = rho UNIFORM; q_loc strata (e=0: rho; e=1: >=rho+2;
#     e>=2: rho+1); full-chart doubling a2_full = 2(A'b^2-Aa^2) = 2d+16q (R3.4).
for (A, Ap, v) in GERMS:
    d = Ap - A
    rho = v2(d)
    centers = list(range(1, 129)) + [2**e * m for e in range(2, 11) for m in (1, 3, 5)]
    for c in centers:
        e = v2(c)
        al = Fr(1, 1+4*c)
        be = Fr(1, 1+4*(c-v))
        a2F = Ap*be**2 - A*al**2
        q = A*H2C(c) - Ap*H2C(c-v)
        ok(f"4c a2F=d+8q c={c} germ({A},{Ap},{v})", a2F == d + 8*q)
        ok(f"4c v2(a2F)=rho c={c} germ({A},{Ap},{v})", v2(a2F) == rho, f"v2={v2(a2F)}")
        tq = v2(q)
        if e == 0:
            ok(f"4c q-stratum e=0 c={c}", tq == rho, f"v2={tq}")
        elif e == 1:
            ok(f"4c q-stratum e=1 c={c}", tq >= rho+2, f"v2={tq}")
        else:
            ok(f"4c q-stratum e>=2 c={c}", tq == rho+1, f"v2={tq}")
        ok(f"4c R3.4 doubling c={c}", 2*a2F == 2*d + 16*q)
print("  done")

# =======================================================================================
print("CHECK 5 — windows' corollary: AF(X)-A'F(X-v)+xiX = 8(AH-A'H(.-v)) + dX^2 + (xi-2A'v)X + A'v^2")
for (A, Ap, v) in GERMS:
    d = Ap - A
    for x in [1, 2, 3, 5, 8]:
        for xi in [0, 1, 4, 8]:
            lhs = A*peval(Fk, x) - Ap*peval(Fk, x-v) + Fr(xi*x)
            rhs = 8*(A*peval(Hk, x) - Ap*peval(Hk, x-v)) + d*Fr(x)**2 + (xi-2*Ap*v)*Fr(x) + Ap*Fr(v)**2
            ok(f"5 two-leg-affine germ({A},{Ap},{v}) x={x} xi={xi}", v2(lhs-rhs) >= THRESH,
               f"v2={v2(lhs-rhs)}")
print("  done")

# =======================================================================================
print()
print(f"TOTAL checks: {checks[0]}, failures: {len(fails)}")
if fails:
    for name, det in fails[:40]:
        print(f"  FAILED: {name} {det}")
    sys.exit(1)
print("ALL PASS")
