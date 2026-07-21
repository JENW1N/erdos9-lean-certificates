#!/usr/bin/env python3
# dent_conversion_check.py — verification for FABLE_DENT_CONVERSION.md
# (session b3ba2db7, 2026-07-21). Fail-closed: every assert is a claim of the
# deliverable; any failure = the deliverable is wrong.
#
# Verifies, in exact arithmetic (Fractions) + symbolic algebra (sympy):
#   (A) the Halasz branch solve: R^2 V^2 <= X^eps M (M R + Q^{1/2} R^{2-gamma})
#       second branch => R <= X^eps (M Q^{1/2} / V^2)^{1/gamma},
#       i.e. local count R_I << X^eps ( M^2/V^2 + Q_I^{1/(2g)} M^{1/g} V^{-2/g} );
#       gamma = 1/2 endpoint reproduces the banked (9.4): Q_I M^2 / V^4.
#   (B) the global sup: b(sigma, gamma, theta) closed form
#       = max( 2, 1 + 1/(2g), 1/(2 sigma g), [theta>=sigma](1-theta+(theta+1-2sigma)/(2g))/(1-sigma) )
#       against brute-force exact maximization over (mu, rho) of the audited
#       local-to-global chain (sharp interval count L << 1 + X/max(q,V^2),
#       Q_I ~ max(q, min(V^2, X)), unsaturated scope rho >= mu(2sigma-1)),
#       at 20 (sigma, kappa, gamma) points.
#   (C) endpoints: gamma=1/2 => b=2 (whole strip, theta=1); gamma->0 vacuous
#       (branch-2 exponent condition; crossover identity with the ordinary
#       large sieve at R ~ M).
#   (D) the threshold: gamma_0 = 13/30 = 1/b0 exactly (b0 = 30/13);
#       c*(gamma) = 1 - 2*gamma; c*(gamma_0) = 2/15 (the lambda_0 identity);
#       capped sigma-window (2-3g, 3g-3/5) degenerates to {7/10} at g=13/30.
#   (E) conductor-scope: gamma_0(theta) = 13(5 theta - 2)/(10(13 theta - 4))
#       on theta in [7/10, 1], = 13/34 on theta in [1/5, 7/10];
#       theta*(gamma) = (26-40g)/(65(1-2g)); endpoint checks.
#   (F) dial table rows for gamma in {1/100, 1/20, 1/10, 1/4, 1/2} (+ strategic rows).

from fractions import Fraction as F
import sympy as sp

ok = 0
def chk(cond, label):
    global ok
    assert cond, f"FAIL: {label}"
    ok += 1
    print(f"  PASS  {label}")

print("== (A) Halasz branch solve, symbolic ==")
mu, sig, gam, q_, r = sp.symbols('mu sigma gamma q_ r', positive=True)
# exponents in X-units: M = X^mu, V = M^sigma = X^{mu*sigma}, Q_I = X^{q_}, R = X^r
# branch 2 of R^2 V^2 = M * Q^{1/2} * R^{2-gamma}:
sol = sp.solve(sp.Eq(2*r + 2*mu*sig, mu + q_/2 + (2 - gam)*r), r)[0]
chk(sp.simplify(sol - (mu + q_/2 - 2*mu*sig)/gam) == 0,
    "branch-2 solve: r = (mu + q_/2 - 2 mu sigma)/gamma   [R << (M Q^{1/2}/V^2)^{1/gamma}]")
chk(sp.simplify(sol.subs(gam, sp.Rational(1, 2)) - (q_ + 2*mu - 4*mu*sig)) == 0,
    "gamma=1/2 endpoint: r = q_ + 2mu - 4 mu sigma  [= Q_I M^2/V^4, banked (9.4)]")
# alpha(gamma), beta(gamma) of the tasked shape R_I << X^eps(M^2/V^2 + Q^alpha M^beta / V^{2/gamma}):
chk(sp.simplify(sp.expand(sol) - (q_*(1/(2*gam)) + mu*(1/gam) - 2*mu*sig/gam)) == 0,
    "alpha(g)=1/(2g), beta(g)=1/g, V-exponent 2/g  (exact split of the solve)")

print("== (C1) gamma->0 vacuity (branch-2 is a condition, not a bound) ==")
# at gamma=0 branch 2 reads 1 << X^eps M Q^{1/2}/V^2: at the binding corner
# (mu, sigma, Q) = (1/2, 7/10, V^2): M Q^{1/2}/V^2 = X^{1/2 + 7/20 - 7/10} = X^{3/20} >= 1
# => no constraint on R => chain output vacuous. Exact:
corner = F(1, 2) + F(7, 20) - F(7, 10)
chk(corner == F(3, 20) and corner > 0, "gamma=0: binding-corner branch-2 condition slack X^{3/20} > 1 => vacuous")
# crossover identity: known G_off << X^eps (M Q)^{1/2} R^{3/2} (Jensen + ordinary large sieve,
# CRUX_SYNTHESIS 6.1/6.2); at the crossover R ~ M: M^{1/2} R^{3/2} = R^2, i.e. the gamma=0
# hypothesis Q^{1/2} R^2 is exactly the already-known level (the R^{1/2} wall):
Rx, Mx, Qx = sp.symbols('Rx Mx Qx', positive=True)
chk(sp.simplify((Mx*Qx)**sp.Rational(1, 2)*Rx**sp.Rational(3, 2)
                - Qx**sp.Rational(1, 2)*Rx**2).subs(Mx, Rx) == 0,
    "crossover R~M: (MQ)^{1/2} R^{3/2} == Q^{1/2} R^2  (gamma=0 = large-sieve level)")

print("== (B) global sup vs closed form, 20 exact points ==")
FLOOR = F(2, 15)  # conductor floor of record (mesh, MASTER_CHAIN 1.3-1.4)

def e_global(mu_, rho, s, g):
    """Exact global exponent of L * R_I at block mu_, conductor rho, sigma s, dent g.
    Chain of record: L << 1 + X/max(q, V^2)  (sharp count, MATH_NOTES 82(5));
    Q_I ~ max(q, min(V^2, X)) (SCOPE_REGIMES 3.2); R_I << X^eps(M^2/V^2 + (M Q^{1/2}/V^2)^{1/g}).
    Returns None if the configuration is outside covered (unsaturated) scope."""
    if not (F(1, 2) <= mu_ <= 1):
        return None
    if rho < FLOOR or rho > 1:
        return None
    if rho < mu_*(2*s - 1):          # saturated: POL-SAT, not covered by the chain
        return None
    mQ = max(rho, min(2*mu_*s, F(1)))   # Q_I exponent
    Lexp = max(F(0), 1 - max(rho, min(2*mu_*s, F(1))))  # sharp interval count
    t1 = 2*mu_*(1 - s)                  # M^2/V^2
    t2 = (mu_ + mQ/2 - 2*mu_*s)/g       # gamma-term
    return Lexp + max(t1, t2)

def b_closed(s, g, th):
    """Closed form b(sigma, gamma, theta) of the deliverable (covered scope)."""
    cands = [F(2)]
    lb = max(FLOOR, F(2*s - 1, 2))
    if lb <= min(s, th):                       # corner (ii): mu=1/2, case 2
        cands.append(1 + 1/(2*g))
    if th >= F(2*s - 1, 1)/(2*s):              # corner (iii): mu=1/(2 sigma), V^2=X
        cands.append(1/(2*s*g))
    if th >= s:                                # corner (iv): mu=1/2, case 3 at rho=theta
        cands.append((1 - th + (th + 1 - 2*s)/(2*g))/(1 - s))
    return max(cands)

def b_brute(s, g, th, mu_den=840, rho_den=420):
    """Exact brute-force sup of e/(1-sigma) over the (mu, rho) grid + exact corner candidates."""
    best = F(0)
    mus = set(F(k, mu_den) for k in range(mu_den//2, mu_den + 1))
    mus |= {F(1, 2), F(1), F(s.denominator, 2*s.numerator)}  # includes mu = 1/(2 sigma) exactly
    rhos = set(F(k, rho_den) for k in range(0, rho_den + 1))
    rhos |= {th, s, FLOOR, F(2*s-1, 2), F(2*s-1,1)/(2*s), F(1)}
    for m_ in mus:
        extra = {m_*(2*s - 1), min(2*m_*s, F(1))}
        for rh in rhos | extra:
            if rh > th:
                continue
            e = e_global(m_, rh, s, g)
            if e is not None:
                best = max(best, e/(1 - s))
    return best

points = [
    # (sigma, theta (1 = unrestricted), gamma, expected b)
    (F(7,10), F(1),    F(1,2),   F(2)),
    (F(7,10), F(1),    F(9,20),  F(20,9)),
    (F(7,10), F(1),    F(13,30), F(30,13)),
    (F(7,10), F(1),    F(1,4),   F(4)),
    (F(7,10), F(1),    F(1,10),  F(10)),
    (F(7,10), F(4,5),  F(9,20),  F(58,27)),
    (F(7,10), F(7,10), F(9,20),  F(19,9)),
    (F(7,10), F(7,10), F(2,5),   F(9,4)),
    (F(7,10), F(2,7),  F(2,5),   F(9,4)),
    (F(7,10), F(1,5),  F(2,5),   F(9,4)),
    (F(7,10), F(1,2),  F(9,20),  F(19,9)),
    (F(3,5),  F(1),    F(1,2),   F(2)),
    (F(3,5),  F(1),    F(9,20),  F(20,9)),
    (F(3,4),  F(1),    F(9,20),  F(20,9)),
    (F(3,4),  F(1),    F(12,25), F(25,12)),
    (F(7,10), F(1),    F(1,20),  F(20)),
    (F(7,10), F(1),    F(1,100), F(100)),
    (F(39,50),F(1),    F(1,2),   F(2)),
    (F(7,10), F(4,5),  F(1,2),   F(2)),
    (F(7,10), F(2,7),  F(1,2),   F(2)),
]
for (s, th, g, expect) in points:
    cf = b_closed(s, g, th)
    bf = b_brute(s, g, th)
    chk(cf == expect, f"closed form b(sigma={s}, theta={th}, gamma={g}) == {expect}")
    chk(bf <= cf, f"  grid sup <= closed form at (sigma={s}, theta={th}, gamma={g})")
    chk(bf == cf, f"  grid sup ATTAINS closed form at (sigma={s}, theta={th}, gamma={g})")

print("== (C2) gamma=1/2 reproduces the audited chain on the whole strip ==")
for s in [F(51,100), F(3,5), F(7,10), F(3,4), F(39,50)]:
    chk(b_closed(s, F(1,2), F(1)) == 2, f"gamma=1/2, theta=1: b=2 at sigma={s}")

print("== (D) the threshold gamma_0 and the dial identities ==")
b0 = F(30, 13)
g0 = F(13, 30)
chk(1/g0 == b0, "1/gamma_0 == b0 = 30/13  (gamma_0 = 13/30 = 1/b0 exactly)")
chk(b_closed(F(7,10), g0, F(1)) == b0, "b(gamma_0) == 30/13: TIE, no strict move at gamma_0")
chk(b_closed(F(7,10), g0 + F(1,1000), F(1)) < b0, "b(gamma_0 + 1/1000) < 30/13: any gamma > 13/30 moves the dial")
chk(b_closed(F(7,10), g0 - F(1,1000), F(1)) > b0, "b(gamma_0 - 1/1000) > 30/13: any gamma < 13/30 is worthless")
# c*(gamma) = 1 - 2/b(gamma) = 1 - 2*gamma for gamma in [13/30, 1/2]:
for g in [g0, F(9,20), F(12,25), F(1,2)]:
    chk(1 - 2/b_closed(F(7,10), g, F(1)) == 1 - 2*g, f"c*(gamma) = 1 - 2 gamma at gamma={g}")
chk(1 - 2*g0 == F(2,15), "c*(gamma_0) == 2/15  (the lambda_0 = 1 - 2/b0 identity, third appearance)")
# capped sigma-window (2-3g, 3g-3/5): envelope pieces 3/(2-s) [Ingham] and 15/(5s+3) [GM2]
sg = sp.symbols('sg', positive=True)
gg = sp.symbols('gg', positive=True)
chk(sp.solve(sp.Eq(3/(2 - sg), 1/gg), sg)[0] == 2 - 3*gg, "left window edge: 3/(2-s) = 1/g at s = 2-3g")
chk(sp.solve(sp.Eq(15/(5*sg + 3), 1/gg), sg)[0] == 3*gg - sp.Rational(3, 5), "right window edge: 15/(5s+3) = 1/g at s = 3g-3/5")
chk(2 - 3*g0 == F(7,10) and 3*g0 - F(3,5) == F(7,10), "window degenerates to {7/10} at gamma_0 = 13/30")
chk(F(3,1)/(2 - F(7,10)) == b0 and F(15,1)/(5*F(7,10) + 3) == b0, "envelope pieces cross at (7/10, 30/13)")

print("== (E) conductor scope ==")
th_ = sp.symbols('th_', positive=True)
g0th = 13*(5*th_ - 2)/(10*(13*th_ - 4))
chk(sp.simplify(g0th.subs(th_, 1) - sp.Rational(13, 30)) == 0, "gamma_0(theta=1) = 13/30")
chk(sp.simplify(g0th.subs(th_, sp.Rational(7, 10)) - sp.Rational(13, 34)) == 0, "gamma_0(theta=7/10) = 13/34 (continuous join)")
# derivation: (1 - th + (th+1-2s)/(2g))/(1-s) = 30/13 at s=7/10 solves to g = 13(5th-2)/(10(13th-4)):
gsol = sp.solve(sp.Eq((1 - th_ + (th_ + 1 - sp.Rational(7,5))/(2*gg))/sp.Rational(3, 10), sp.Rational(30, 13)), gg)[0]
chk(sp.simplify(gsol - g0th) == 0, "corner-(iv) threshold derivation: gamma_0(theta) = 13(5 theta-2)/(10(13 theta-4))")
# monotonicity on [7/10, 1]:
chk(all(g0th.subs(th_, sp.Rational(a, 20)) < g0th.subs(th_, sp.Rational(a + 1, 20)) for a in range(14, 20)),
    "gamma_0(theta) strictly increasing on [7/10, 1]")
# theta*(gamma) inversion:
tsol = sp.solve(sp.Eq(g0th, gg), th_)[0]
chk(sp.simplify(tsol - (26 - 40*gg)/(65*(1 - 2*gg))) == 0, "theta*(gamma) = (26 - 40 gamma)/(65 (1 - 2 gamma))")
chk(sp.simplify(tsol.subs(gg, sp.Rational(13, 30)) - 1) == 0, "theta*(13/30) = 1")
chk(sp.simplify(tsol.subs(gg, sp.Rational(13, 34)) - sp.Rational(7, 10)) == 0, "theta*(13/34) = 7/10")
# sub-threshold corners in kappa-currency: theta = kappa/(1+kappa)
kap = sp.symbols('kap', positive=True)
chk(sp.simplify(sp.Rational(1,5) - (sp.Rational(1,4)/(1 + sp.Rational(1,4)))) == 0, "theta=1/5 <-> kappa=1/4 (corner-(ii) feasibility edge)")
chk(sp.simplify(sp.Rational(2,7) - (sp.Rational(2,5)/(1 + sp.Rational(2,5)))) == 0, "theta=2/7 <-> kappa=2/5 (corner-(iii) unsaturation edge)")
chk(sp.simplify(sp.Rational(7,10) - (sp.Rational(7,3)/(1 + sp.Rational(7,3)))) == 0, "theta=7/10 <-> kappa=7/3 (corner-(iv) activation edge)")
chk(1 + 1/(2*F(13,34)) == b0, "restricted-scope threshold: 1 + 1/(2g) = 30/13 at g = 13/34")
chk(F(1,1)/(2*F(7,10)*F(13,42)) == b0, "corner-(iii) threshold: 1/(2 sigma g) = 30/13 at g = 13/42 (dominated: 13/42 < 13/34)")

print("== (F) dial table ==")
rows = []
for g in [F(1,100), F(1,20), F(1,10), F(1,4), F(13,30), F(9,20), F(12,25), F(1,2)]:
    bch = b_closed(F(7,10), g, F(1))
    rec = min(b0, bch)
    cst = 1 - 2/rec
    rows.append((g, bch, rec, cst))
    print(f"   gamma={str(g):>7}  b_chain={str(bch):>7}  record={str(rec):>7}  c*={str(cst):>6}")
chk(rows[0][2] == b0 and rows[1][2] == b0 and rows[2][2] == b0 and rows[3][2] == b0,
    "gamma in {1/100, 1/20, 1/10, 1/4}: record UNMOVED at 30/13 (dents below 13/30 worthless)")
chk(rows[4][2] == b0, "gamma = 13/30: tie (no strict move)")
chk(rows[5][2] == F(20,9) and rows[5][3] == F(1,10), "gamma = 9/20: record 20/9, c* = 1/10")
chk(rows[6][2] == F(25,12) and rows[6][3] == F(1,25), "gamma = 12/25: record 25/12, c* = 1/25")
chk(rows[7][2] == 2 and rows[7][3] == 0, "gamma = 1/2: record 2, c* = 0 (full target)")
# wall fraction: gamma_0/(1/2) = 13/15 of the R^{1/2} wall must be crossed before any dial motion
chk(g0/F(1,2) == F(13,15), "13/15 (~86.7%) of the R^{1/2} wall must be crossed before the dial moves")

print(f"\nALL {ok} CHECKS PASS")
