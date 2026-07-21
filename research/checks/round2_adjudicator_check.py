#!/usr/bin/env python3
"""ROUND2 ADJUDICATOR fresh instrument (no code shared with tielawcheck.py /
pf2_fiber_check.py / any r1/r2 script).

Part A (tie-law audit spot-check, exact rationals via fractions.Fraction):
  xi_loc = A*H'(x) - A'*H'(x-v),  H'(X) = X^2/(1+4X)
  k1(Y)  = A'eta*J'_{3,w}(Y) - delta*H3'(Y), H3'(Y)=Y^2/(1+8Y),
           J'_{3,w}(Y) = (H3'(Y)-H3'(Y-w))/w, w = 2^rho*eta
  checks: v2(xi_loc)=rho+2 on cusp centers x0=2*x1 (x1 odd); Lemma 1
  tau_loc(x0) == k1(x0/2) as EXACT rationals; R1 theorem k1+tau==2 mod 4;
  identification LHS=u-A'eta vs RHS=k1+tau mod 4; v2(L), L = xi_loc - 2A'v.

Part B (w0 audit spot-check, direct numeric): complete two-character sum
  S(A,B;h) = sum_{u mod c_h} chiA*conj(chiB)(1+h*q1*u) over (Z/2^n)^*,
  chi_A(5^k * (-1)^s) := e(A*k/2^(n-2))   [odd-branch A-aspect only]
  check (W0-VAN): S = 0 exactly unless 2^(n-2-v2(A-B)) <= q1*2^(v2(h))-genre;
  principal case S = c_h.
"""
from fractions import Fraction
import cmath, math

def v2_int(n):
    n = abs(int(n))
    if n == 0: return 10**9
    c = 0
    while n % 2 == 0: n //= 2; c += 1
    return c

def v2_frac(fr):
    if fr == 0: return 10**9
    return v2_int(fr.numerator) - v2_int(fr.denominator)

def mod4_frac(fr):
    num, den = fr.numerator, fr.denominator
    assert den % 2 == 1 and num % 2 == 0 or den % 2 == 1  # den odd required
    inv = den % 4  # for odd b, b^{-1} == b (mod 4) is FALSE in general; use pow
    inv = pow(den % 4, -1, 4) if den % 4 in (1, 3) else None
    return (num * inv) % 4

def Hp(x):   # H'(X) = X^2/(1+4X)
    return Fraction(x * x, 1 + 4 * x)

def H3p(y):  # H3'(Y) = Y^2/(1+8Y)
    return Fraction(y * y, 1 + 8 * y)

def run_germ(A, Ap, v, centers_x1, verbose=True):
    d = Ap - A
    rho, delta = v2_int(d), d >> v2_int(d)
    if delta < 0: delta = d // (2 ** rho)
    assert v % (2 ** (rho + 1)) == 0
    eta = v // (2 ** (rho + 1))
    assert eta % 2 == 1 and delta % 2 == 1
    Apeta = Ap * eta
    w = (2 ** rho) * eta
    fails = []
    for x1 in centers_x1:
        x0 = 2 * x1
        xi = A * Hp(x0) - Ap * Hp(x0 - v)
        assert v2_frac(xi) == rho + 2, (A, Ap, v, x0, v2_frac(xi), rho + 2)
        tau = xi / 2 ** (rho + 2)
        # k1 at half-center, independent formula
        y = x1
        J = (H3p(y) - H3p(y - w)) / w
        k1 = Apeta * J - delta * H3p(y)
        assert tau == k1, ("Lemma1 exact-rational FAIL", A, Ap, v, x0)
        t4, k4 = mod4_frac(tau), mod4_frac(k1)
        assert (t4 + k4) % 4 == 2, ("R1 theorem FAIL", A, Ap, v, x0)
        LHS = (t4 - (Apeta % 4)) % 4
        RHS = (k4 + t4) % 4
        L = xi - 2 * Ap * v
        v2L = v2_frac(L)
        # tie law (iii): v2(L) = rho+2+v2(u - A'eta) with u=tau (2-adic unit)
        ident = (LHS == RHS)
        if verbose:
            print(f"  germ({A},{Ap},{v}) rho={rho} d={delta} A'eta%4={Apeta%4} "
                  f"x0={x0}: tau%4={t4} k1%4={k4} LHS={LHS} RHS={RHS} "
                  f"v2(L)={v2L} rho+3={rho+3} ident={'HOLDS' if ident else 'FAILS'}")
        crit = (delta % 4 == Apeta % 4) if rho == 1 else ((delta + Apeta) % 4 == 0)
        assert ident == crit, ("criterion mismatch", A, Ap, v, x0)
    return True

print("== PART A: tie-law audit, exact-rational fresh instrument ==")
run_germ(243, 245, 4,  [1, 3, 7, -5, 977])
run_germ(3,   7,   8,  [1, 3, 7, -5, 977])
run_germ(101, 113, 24, [1, 3, 7, -5, 977])
# anchors
assert 243 * Hp(2) - 245 * Hp(-2) == 248, "xi_loc(2)=248 anchor FAIL"
kk = Fraction(245, 1) * (H3p(1) - H3p(-1)) / 2 - H3p(1)
assert kk == 31, ("k1(1)=31 anchor FAIL", kk)
kk2 = Fraction(7, 1) * (H3p(1) - H3p(-3)) / 4 - H3p(1)
assert kk2 == Fraction(53, 69), ("k1(1)=53/69 anchor FAIL", kk2)
print("  anchors xi_loc(2)=248, k1(1)=31, k1(1)=53/69 [rho=2]: OK")
print("  PART A: ALL PASS (Lemma1 exact, R1 thm, criterion 100%)")

print("\n== PART B: (W0-VAN) complete two-character sum, n=12 ==")
n = 12; q = 2 ** n
# index table: 5^k * (-1)^s enumerates (Z/q)^*; store k for the +branch
idx = {}
x = 1
for k in range(2 ** (n - 2)):
    idx[x] = k
    idx[q - x] = k  # same 5-index, sign branch -- A-aspect only
    x = (x * 5) % q
ord5 = 2 ** (n - 2)

def two_char_sum(A, B, h, k1pow):
    """S = sum_{u mod c_h} chiA chibar_B(1 + h*2^k1pow*u), c_h = q/(2^k1pow*2^v2(h))."""
    q1 = 2 ** k1pow
    ch = q // (q1 * 2 ** v2_int(h))
    S = 0
    for u in range(ch):
        m = (1 + h * q1 * u) % q
        S += cmath.exp(2j * math.pi * ((A - B) * idx[m]) / ord5)
    return S, ch

k1pow = 4  # q1 = 16
for (A, B, h) in [(7, 3, 1), (100, 4, 1), (2**7 + 1, 1, 1), (5, 5, 3),
                  (2**6, 0, 1), (2**6, 0, 3), (37, 21, 2), (2**8 + 3, 3, 1),
                  (2**9 + 7, 7, 4), (2**8 + 11, 11, 2)]:
    S, ch = two_char_sum(A, B, h, k1pow)
    dAB = A - B
    vd = v2_int(dAB)
    # (W0-VAN) criterion, exact in this normalization: c_AB := 2^(n - v2(A-B))
    cond = 2 ** (n - vd) if dAB != 0 else 1
    close = cond <= 2 ** (k1pow + v2_int(h))     # c_AB <= q1 * 2^v2(h)
    tag = "PRINCIPAL/CLOSE" if close else "should VANISH"
    ok = (abs(S) < 1e-6) if not close else (abs(S - ch) < 1e-6)
    print(f"  A={A} B={B} h={h}: |S|={abs(S):10.4f} c_h={ch} "
          f"c_AB={cond} q1*2^v2h={2**(k1pow+v2_int(h))} [{tag}] -> {'OK' if ok else 'FAIL'}")
    assert ok, "W0-VAN spot-check FAIL"
print("  PART B: ALL PASS -- vanishing exactly off the q1-close class; "
      "principal mass = c_h on the close class")
print("\nADJUDICATOR FRESH INSTRUMENT: TOTAL FAILURES: 0")
