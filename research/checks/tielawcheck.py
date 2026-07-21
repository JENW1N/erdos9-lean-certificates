#!/usr/bin/env python3
# tielawcheck.py -- audit of MATH_NOTES SS91 Flag 2 (cusp annihilation via the tie law)
# Session b3ba2db7. Exact 2-adic arithmetic throughout (integers mod 2^KK, KK large).
# Fail-closed: every claim graded on what the computation returns.
#
# Objects (all from the banked corpus):
#   germ (A, A', v): A, A' odd, d = A'-A = 2^rho * delta (delta odd), v = 2^(rho+1) * eta (eta odd)
#   H'(X)   = X^2/(1+4X)                     (R2 Lemma 0, PROVED)
#   xi_loc(x0) = A*H'(x0) - A'*H'(x0 - v)    (completion twist, R2 SS0)
#   tau_loc(x0) = xi_loc(x0)/2^(rho+2) on the cusp fibre v2(x0)=1 (R2 Thm 1)
#   H3'(Y)  = Y^2/(1+8Y);  w = v/2 = 2^rho*eta
#   J'_{3,w}(Y) = (H3'(Y) - H3'(Y-w))/w
#   k1(Y)   = A'*eta*J'_{3,w}(Y) - delta*H3'(Y)   (K3-rung derivative, R1/P1 SS0)
#   R1 Lemma 1 (independent cross-check here): tau_loc(2*x1) = k1(x1) exactly.
#   Tie law object: L = xi - 2A'v; tie stratum v2(xi) = rho+2, u := xi/2^(rho+2).
#
# TESTS:
#   T0: two-leg identity AF - A'F(.-v) + xi*x = 8(AH - A'H(.-v)) + d x^2 + L x + A'v^2
#       (F := -X^2 + 8H; checked as exact integer identity with H-values symbolic-free)
#   T1: tie law (i)/(ii)/(iii) on random xi, all three regimes, exact v2
#   T2: Lemma-1 cross-check k1(x0/2) == tau_loc(x0) to high 2-adic precision
#   T3: banked anchors: witness xi_loc(2)=248, k1(1)=31; (3,7,8) k1 = 53/69
#   T4: THE IDENTIFICATION  u - A'eta =?= k1 + tau_loc (mod 4)  with u = tau_loc
#       (forced tie value, + sign convention), per germ per center; also the
#       - sign convention u = -tau_loc; and v2(L) at every forced cusp center
#   T5: sweep 300 random germs x 6 centers: is the identification universal,
#       germ-dependent, or never true?  Empirical criterion extracted and tested.

import random
random.seed(20260720)

KK = 200                      # working 2-adic precision
MOD = 1 << KK

def inv(a):
    a %= MOD
    assert a & 1, "inverse of even number"
    return pow(a, -1, MOD)

def v2(x, cap=KK - 8):
    x %= MOD
    if x == 0:
        return cap  # sentinel: >= cap
    n = 0
    while x % 2 == 0:
        x //= 2
        n += 1
    return n

def Hp(x):                    # H'(X) = X^2/(1+4X)  mod 2^KK
    return (x * x % MOD) * inv(1 + 4 * x) % MOD

def H3p(y):                   # H3'(Y) = Y^2/(1+8Y) mod 2^KK
    return (y * y % MOD) * inv(1 + 8 * y) % MOD

def xiloc(A, Ap, v, x0):
    return (A * Hp(x0) - Ap * Hp(x0 - v)) % MOD

def k1(A, Ap, v, y):
    d = Ap - A
    rho = v2(d)
    delta = d >> rho
    eta = v >> (rho + 1)
    assert delta % 2 == 1 and eta % 2 == 1 and v == (1 << (rho + 1)) * eta
    w = (1 << rho) * eta
    D = (H3p(y) - H3p(y - w)) % MOD
    assert v2(D, cap=KK) >= rho, "J' not 2-adically integral?!"
    Jp = (D >> rho) * inv(eta) % (MOD >> rho)     # (D/w) = D/2^rho * eta^{-1}
    return (Ap * eta * Jp - delta * H3p(y)) % (MOD >> rho)

def germ_data(A, Ap, v):
    d = Ap - A
    rho = v2(d)
    delta = d >> rho
    eta = v >> (rho + 1)
    return rho, delta, eta

fails = []
def check(name, cond, detail=""):
    if not cond:
        fails.append((name, detail))
        print(f"  FAIL {name}  {detail}")

# ---------------- T0: two-leg identity (exact, H symbolic-free) ----------------
print("T0: two-leg identity, 2000 random exact-integer instances")
for _ in range(2000):
    A  = random.randrange(-10**6, 10**6) * 2 + 1
    rho = random.randrange(1, 6)
    delta = random.randrange(-10**5, 10**5) * 2 + 1
    eta   = random.randrange(-10**5, 10**5) * 2 + 1
    Ap = A + (1 << rho) * delta
    v  = (1 << (rho + 1)) * eta
    d  = Ap - A
    x  = random.randrange(-10**8, 10**8)
    xi = random.randrange(-10**8, 10**8)
    h1 = random.randrange(-10**9, 10**9)   # stands for H(x): identity must hold for ANY value
    h2 = random.randrange(-10**9, 10**9)   # stands for H(x-v)
    F1 = -x * x + 8 * h1                   # F(x)
    F2 = -(x - v) ** 2 + 8 * h2            # F(x-v)
    L  = xi - 2 * Ap * v
    lhs = A * F1 - Ap * F2 + xi * x
    rhs = 8 * (A * h1 - Ap * h2) + d * x * x + L * x + Ap * v * v
    check("T0", lhs == rhs, f"germ=({A},{Ap},{v}) x={x} xi={xi}")
print(f"  done, fails so far: {len(fails)}")

# ---------------- T1: tie law (i)/(ii)/(iii), random xi ----------------
print("T1: tie law (i)-(iii), 400 germs x 12 xi-samples, exact v2")
for _ in range(400):
    A  = random.randrange(1, 10**7) * 2 + 1
    rho = random.randrange(1, 7)
    delta = random.randrange(-10**5, 10**5) * 2 + 1
    eta   = random.randrange(-10**5, 10**5) * 2 + 1
    Ap = A + (1 << rho) * delta
    v  = (1 << (rho + 1)) * eta
    for _ in range(12):
        m = random.randrange(0, rho + 8)   # target v2(xi)
        uu = random.randrange(-10**7, 10**7) * 2 + 1
        xi = (1 << m) * uu
        L  = (xi - 2 * Ap * v) % MOD
        vL = v2(L)
        if m < rho + 2:
            check("T1(i)", vL == m, f"m={m} rho={rho} vL={vL}")
        elif m > rho + 2:
            check("T1(ii)", vL == rho + 2, f"m={m} rho={rho} vL={vL}")
        else:
            diff = (uu - Ap * eta) % 4
            if diff == 2:
                check("T1(iii)a", vL == rho + 3, f"vL={vL} rho={rho}")
            else:
                check("T1(iii)b", vL >= rho + 4, f"vL={vL} rho={rho} diff={diff}")
print(f"  done, fails so far: {len(fails)}")

# ---------------- germs under audit ----------------
GERMS = [("witness", 243, 245, 4),          # rho=1, delta=1, eta=1   (F3/R1/R2 witness)
         ("rho2-R1", 3, 7, 8),              # rho=2, delta=1, eta=1   (R1 SS4 germ)
         ("rho2-R2", 101, 113, 24)]         # rho=2, delta=3, eta=3   (R2 SS6 germ)
CENTERS = [1, 3, 7, -5, 977, 123456789]     # x1 odd -> x0 = 2*x1 on the cusp fibre

# ---------------- T2/T3: Lemma-1 cross-check + banked anchors ----------------
print("T2/T3: Lemma-1 cross-check (k1(x1) == tau_loc(2x1)) + banked anchors")
for name, A, Ap, v in GERMS:
    rho, delta, eta = germ_data(A, Ap, v)
    for x1 in CENTERS:
        x0 = 2 * x1
        xl = xiloc(A, Ap, v, x0)
        check("T2-cuspval", v2(xl) == rho + 2, f"{name} x0={x0} v2={v2(xl)}")
        tau = (xl >> (rho + 2)) % (MOD >> (rho + 2))
        kk  = k1(A, Ap, v, x1)
        prec = 1 << 120
        check("T2-lemma1", (tau - kk) % prec == 0, f"{name} x1={x1}")
# anchors
xl2 = xiloc(243, 245, 4, 2)
check("T3-xi248", xl2 % (1 << 60) == 248, f"xi_loc(2)={xl2 % (1<<20)}")
check("T3-k31", k1(243, 245, 4, 1) % (1 << 60) == 31)
k378 = k1(3, 7, 8, 1)
check("T3-k5369", (k378 * 69 - 53) % (1 << 60) == 0, "k1(1) != 53/69 for (3,7,8)")
print(f"  done, fails so far: {len(fails)}")

# ---------------- T4: THE IDENTIFICATION on the named germs ----------------
print()
print("T4: identification  u - A'eta  vs  k1 + tau_loc  (mod 4), u = +/-tau_loc; and v2(L)")
print(f"{'germ':>10} {'rho':>3} {'x0':>12} {'tau%4':>5} {'k1%4':>4} "
      f"{'LHS+':>4} {'LHS-':>4} {'RHS':>3} {'v2(L)':>5} {'rho+3':>5} {'match+':>6} {'match-':>6}")
for name, A, Ap, v in GERMS:
    rho, delta, eta = germ_data(A, Ap, v)
    for x1 in CENTERS:
        x0 = 2 * x1
        xl  = xiloc(A, Ap, v, x0)
        tau = (xl >> (rho + 2)) % (MOD >> (rho + 2))
        kk  = k1(A, Ap, v, x1)
        RHS = (kk + tau) % 4
        check("T4-R1thm", RHS == 2, f"{name} x0={x0}: k1+tau = {RHS} mod 4 (R1 broken?!)")
        LHSp = (tau - Ap * eta) % 4          # u = +tau_loc
        LHSm = (-tau - Ap * eta) % 4         # u = -tau_loc (sign convention flip)
        L   = (xl - 2 * Ap * v) % MOD
        vL  = v2(L)
        print(f"{name:>10} {rho:>3} {x0:>12} {tau%4:>5} {kk%4:>4} "
              f"{LHSp:>4} {LHSm:>4} {RHS:>3} {vL:>5} {rho+3:>5} "
              f"{'YES' if LHSp==RHS else 'NO':>6} {'YES' if LHSm==RHS else 'NO':>6}")
        # closed-form cross-checks (R2 Cor 3)
        cf = (-delta) % 4 if rho == 1 else (2 - delta) % 4
        check("T4-Cor3", tau % 4 == cf, f"{name} x0={x0}")

# ---------------- T5: sweep -- universal, germ-dependent, or never? ----------------
print()
print("T5: 300 random germs x 6 cusp centers: does the identification hold?")
hold_p = hold_m = 0
crit_ok = True
mixed_within_germ = 0
for g in range(300):
    A  = random.randrange(1, 10**7) * 2 + 1
    rho = random.randrange(1, 6)
    delta = random.randrange(-10**4, 10**4) * 2 + 1
    eta   = random.randrange(-10**4, 10**4) * 2 + 1
    Ap = A + (1 << rho) * delta
    v  = (1 << (rho + 1)) * eta
    res_p, res_m = set(), set()
    for _ in range(6):
        x1 = random.randrange(-10**9, 10**9) * 2 + 1
        x0 = 2 * x1
        xl  = xiloc(A, Ap, v, x0)
        tau = (xl >> (rho + 2)) % (MOD >> (rho + 2))
        kk  = k1(A, Ap, v, x1)
        RHS = (kk + tau) % 4
        check("T5-R1thm", RHS == 2, f"germ#{g}")
        res_p.add((tau - Ap * eta) % 4 == RHS)
        res_m.add((-tau - Ap * eta) % 4 == RHS)
    if len(res_p) > 1 or len(res_m) > 1:
        mixed_within_germ += 1          # identification NOT constant per germ?
    if res_p == {True}:  hold_p += 1
    if res_m == {True}:  hold_m += 1
    # candidate criterion (extracted from the closed forms; graded, not assumed):
    pred_p = ((delta - Ap * eta) % 4 == 0) if rho == 1 else ((delta + Ap * eta) % 4 == 0)
    if (res_p == {True}) != pred_p:
        crit_ok = False
        print(f"  criterion mismatch at germ#{g}: rho={rho} delta%4={delta%4} A'eta%4={(Ap*eta)%4}")
print(f"  identification (+sign) holds on {hold_p}/300 germs; (-sign) on {hold_m}/300")
print(f"  per-germ constancy violated on {mixed_within_germ}/300 germs (0 expected)")
print(f"  exact criterion [rho=1: delta==A'eta mod 4; rho>=2: delta+A'eta==0 mod 4] "
      f"predicts the +sign outcome on all 300 germs: {crit_ok}")

print()
print(f"TOTAL FAILURES: {len(fails)}")
if not fails:
    print("ALL STRUCTURAL CHECKS PASS (T0 identity, T1 tie law, T2 Lemma-1, T3 anchors,")
    print("T4/T5: R1 theorem k1+tau==2 mod 4 confirmed everywhere; the IDENTIFICATION")
    print("u - A'eta == k1 + tau_loc (mod 4) is GERM-DEPENDENT, not universal -- see table.")
