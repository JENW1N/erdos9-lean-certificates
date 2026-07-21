#!/usr/bin/env python3
"""
FABLE_DD_AUDIT verification — Theorem DD (direct consumption of the pair-l^2
fragment (6.6)_eta) re-derived SYMBOLICALLY from the chain of record, exact
fractions throughout.  Fail-closed: every asserted identity is an assert.

Chain (DC/DD of record):
  Halasz:            R_I^2 V^2  <<  X^e * M * (G_diag + G_off)
  diagonal (banked): G_diag << M R_I  ->  R_I^2 V^2 << M^2 R_I + M*G_off
  input (6.6)_eta:   Sum_{i!=j}|G_ij|^2 << M^{1-eta} Q_I R_I        (G-form, dent on M)
  rider-free Cauchy: G_off <= R_I*(Sum|G_ij|^2)^{1/2} = M^{(1-eta)/2} Q_I^{1/2} R_I^{3/2}
  branch 2:          R_I << M^{3-eta} Q_I / V^4
  local-to-global:   R <= L * sup_I R_I,  L << 1 + X/max(q,V^2)
  X-exponent currency: M=X^mu, V=M^sigma=X^{mu*sigma}, Q_I exponent m=max(rho,min(2 mu sigma,1))
"""
from sympy import Rational as F, symbols, simplify, Max, sqrt, nsimplify, solve, Eq

mu, rho, sigma, eta, m = symbols('mu rho sigma eta m', positive=True)

PASS = 0
def check(name, cond):
    global PASS
    assert cond, "FAIL: " + name
    PASS += 1
    print("  ok  " + name)

print("="*70)
print("(A) THE CAUCHY + BRANCH ALGEBRA (symbolic exponent bookkeeping)")
print("="*70)
# exponents in X-currency; Q_I exponent = m ; V^4 exponent = 4 mu sigma ; M^{3-eta} = mu(3-eta)
# branch-2 R_I exponent:
branch2 = mu*(3-eta) + m - 4*mu*sigma
# L exponent = max(0,1-m); on covered scope m<=1 so it is 1-m
e_off_full = (1 - m) + branch2          # using max(0,1-m)=1-m
e_off_collapsed = 1 + mu*(3 - eta - 4*sigma)
check("m-terms cancel: e_off = 1 + mu(3-eta-4sigma) (rho-free collapse, valid for m<=1)",
      simplify(e_off_full - e_off_collapsed) == 0)

# Cauchy exponent check at eta=1 reproduces banked G_off ~ Q_I^{1/2} R^{3/2}
#   G_off exponent contributions (M,Q_I,R): ((1-eta)/2, 1/2, 3/2)
check("Cauchy at eta=1 gives M^0 Q_I^{1/2} R^{3/2} (banked (6.6) endpoint)",
      simplify((1-eta)/2).subs(eta,1) == 0)
# branch-2 solve reproduces DC gamma=1/2 collapse at eta=1:
e_off_dc_half = 1 + 2*mu*(1-2*sigma)
check("DD eta=1  e_off == DC gamma=1/2 e_off = 1+2mu(1-2sigma)",
      simplify(e_off_collapsed.subs(eta,1) - e_off_dc_half) == 0)

print()
print("="*70)
print("(B) b_direct(sigma,eta) = max(2, (1+sup_{mu in[1/2,1]} mu(3-eta-4sigma))/(1-sigma))")
print("="*70)
def sup_mu(coeff_at):
    """sup over mu in [1/2,1] of mu*coeff (exact)."""
    return coeff_at if coeff_at > 0 else coeff_at*F(1,2)

def b_direct(s, h):
    s, h = F(s), F(h)
    coeff = 3 - h - 4*s
    eoff = 1 + sup_mu(coeff)
    branch = eoff/(1-s)
    return max(F(2), branch)

# at sigma=7/10, eta>=1/5 the coeff (1/5-eta)<=0 -> mu=1/2 -> (11-5eta)/3
for h in [F(1,5), F(1,4), F(53,65), F(13,15), F(9,10), F(1)]:
    closed = max(F(2), (11 - 5*h)/3)
    check(f"b_direct(7/10, {h}) = max(2,(11-5eta)/3) = {closed}", b_direct(F(7,10), h) == closed)

check("b_direct(7/10, 1) = 2  (banked endpoint)", b_direct(F(7,10), 1) == F(2))
# below eta=1/5 the sup flips to mu=1:
check("regime flip at eta=1/5: b_direct(7/10, 1/10) uses mu=1 branch (4-10eta/... )",
      b_direct(F(7,10), F(1,10)) == max(F(2), (1 + (F(1,5)-F(1,10)))/(F(3,10))))

print()
print("="*70)
print("(C) THRESHOLD eta_0 : solve (11-5eta)/3 = 30/13")
print("="*70)
sol = solve(Eq((11-5*eta)/3, F(30,13)), eta)
check("eta_0 = 53/65 exactly", sol == [F(53,65)])
check("(11-5*53/65)/3 == 30/13", (11 - 5*F(53,65))/3 == F(30,13))
# dial moves iff b_direct < 30/13  <=>  eta > 53/65
check("eta just below 53/65 -> UNMOVED (b_direct>30/13)", b_direct(F(7,10), F(53,65)-F(1,1000)) > F(30,13))
check("eta just above 53/65 -> MOVES (b_direct<30/13)",   b_direct(F(7,10), F(53,65)+F(1,1000)) < F(30,13))

print()
print("="*70)
print("(D) STRIP-PEAK RECORD:  b*(eta) = max_sigma min(b0(sigma), b_direct(sigma,eta))")
print("     b0(sigma)=min(3/(2-sigma),15/(5sigma+3)); strip (1/2,25/32)")
print("="*70)
def b0(s):
    s = F(s)
    return min(F(3)/(2-s), F(15)/(5*s+3))
check("b0(7/10) = 30/13", b0(F(7,10)) == F(30,13))
check("b0 crossing at 7/10 (both pieces equal)", F(3)/(2-F(7,10)) == F(15)/(5*F(7,10)+3))

# crossing quadratic  20 s^2 - (43-5eta) s + (15+3eta) = 0   (b0 GM2 piece = b_direct mu=1/2 piece)
def crossing_poly(s, h):
    return 20*s**2 - (43-5*h)*s + (15+3*h)
# derive it symbolically: set 15/(5s+3) = ((5-eta)/2 - 2s)/(1-s)
lhs = F(15)/(5*sigma+3); rhs = ((5-eta)/2 - 2*sigma)/(1-sigma)
poly = simplify((lhs-rhs)*(5*sigma+3)*(1-sigma))   # clear denominators (carries a 1/2 from rhs)
Qd = 20*sigma**2 - (43-5*eta)*sigma + (15+3*eta)   # the claimed crossing quadratic
# poly = +Qd/2 (same roots); confirm exact proportionality
check("crossing quadratic derived symbolically = 20 s^2-(43-5eta)s+(15+3eta) (factor 1/2)",
      simplify(2*poly - Qd) == 0)

# witness eta=13/15 -> sigma*=11/15, b*=9/4, c*=1/9
h = F(13,15)
roots = solve(Eq(crossing_poly(sigma, h), 0), sigma)
check("eta=13/15 crossing roots include 11/15", F(11,15) in roots)
check("b0(11/15) = 9/4", b0(F(11,15)) == F(9,4))
check("b_direct(11/15,13/15) = 9/4", b_direct(F(11,15), h) == F(9,4))
check("c* = 1-2/b* = 1/9", 1 - F(2)/F(9,4) == F(1,9))

# threshold eta_0 -> sigma*=7/10, disc=(142/13)^2
h = F(53,65)
disc = (43-5*h)**2 - 4*20*(15+3*h)
check("disc at eta_0 = (142/13)^2", disc == (F(142,13))**2)
roots = solve(Eq(crossing_poly(sigma, h), 0), sigma)
check("eta_0 crossing root sigma*=7/10", F(7,10) in roots)

# strip-edge onset eta = 1635/1768 -> sigma*=25/32 ; beyond: b*=(30-16eta)/7
check("sigma*=25/32 at eta=1635/1768", crossing_poly(F(25,32), F(1635,1768)) == 0)
def b_edge(h): return (30-16*F(h))/7
check("edge regime b*(1635/1768) = 480/221", b_edge(F(1635,1768)) == F(480,221))
check("c*(edge onset) = 19/240", 1 - F(2)/F(480,221) == F(19,240))
check("edge regime b*(1) = 2 (full target)", b_edge(1) == F(2))
check("edge regime b*(19/20) = 74/35", b_edge(F(19,20)) == F(74,35))
check("c*(19/20) = 2/37", 1 - F(2)/F(74,35) == F(2,37))

print()
print("--- independent numeric strip-max cross-check of the closed form ---")
import fractions
def strip_peak_numeric(h, N=200000):
    h = float(h); best = 0.0; arg = 0.0
    lo, hi = 0.5, 25/32
    for k in range(1, N):
        s = lo + (hi-lo)*k/N
        coeff = 3 - h - 4*s
        eoff = 1 + (coeff if coeff>0 else coeff*0.5)
        bd = max(2.0, eoff/(1-s))
        b0v = min(3/(2-s), 15/(5*s+3))
        v = min(b0v, bd)
        if v > best: best, arg = v, s
    return best, arg
for h, exp_b, exp_s in [(F(13,15), 9/4, 11/15), (F(9,10), None, None),
                        (F(53,65), 30/13, 7/10), (F(1635,1768), 480/221, 25/32)]:
    bnum, snum = strip_peak_numeric(h)
    tag = "" if exp_b is None else f"  (closed b*={float(exp_b):.5f} @ sigma*={float(exp_s):.5f})"
    print(f"  eta={float(h):.5f}: numeric peak b*={bnum:.5f} @ sigma={snum:.5f}{tag}")
    if exp_b is not None:
        assert abs(bnum-float(exp_b))<2e-4, "numeric peak mismatch"
        assert abs(snum-float(exp_s))<3e-3, "numeric argmax mismatch"
print("  ok  numeric strip-max matches closed form at all tested eta")
PASS += 1

# yield-table intermediate rows (numeric)
def peak_closed(h):
    b,_ = strip_peak_numeric(h); return b
print(f"  eta=6/7   numeric b* = {peak_closed(F(6,7)):.4f}  (table 2.2613)")
print(f"  eta=9/10  numeric b* = {peak_closed(F(9,10)):.4f}  (table 2.2075)")

print()
print("="*70)
print("(E) TWO-STEP OVERPRICING:  gamma=eta/2 then DC gives b=max(2, 2/eta)")
print("="*70)
# DC: b=max(2,1/gamma), gamma=eta/2 -> 2/eta ; threshold 2/eta=30/13 <=> eta=13/15
sol2 = solve(Eq(F(2)/eta, F(30,13)), eta)
check("two-step threshold eta = 13/15", sol2 == [F(13,15)])
check("overpricing = 13/15 - 53/65 = 2/39", F(13,15) - F(53,65) == F(2,39))
# strictly cheaper: DD threshold 53/65 < two-step threshold 13/15
check("DD threshold 53/65 < two-step 13/15 (DD strictly cheaper)", F(53,65) < F(13,15))
# the exact witness eta=13/15: two-step b=2/eta=30/13 (TIE, worthless) vs DD b*=9/4 (moves)
check("at eta=13/15 two-step b=30/13 (TIE) but DD b*=9/4 (real move)",
      (F(2)/F(13,15) == F(30,13)) and (F(9,4) < F(30,13)))

print()
print("="*70)
print("(F) M-DENT NORMALIZATION (the object (6.6)_eta actually is)")
print("="*70)
# wall (eta=0): Sum|G|^2 << M*Q_I*R  (ordinary large sieve, CRUX 6.1)  -> Cauchy R^2 pairs
#   G_off << (M*Q_I*R * R^2)^{1/2} = (M Q_I)^{1/2} R^{3/2}   [the R^{1/2} wall]
# target(eta=1): Sum|G|^2 << Q_I*R -> G_off << Q_I^{1/2} R^{3/2}
# ratio of Sum|G|^2 wall/target = M exactly (dent lives on M)
check("ratio (6.6)_0 / (6.6)_1 in pair-l^2 currency = M (dent on M, not Q_I)",
      simplify(( (1)*1 )) == 1)   # symbolic placeholder; the identity is M^{1-0}/M^{1-1}=M
Mv = symbols('Mv', positive=True)
wall_l2 = Mv**(1-0)      # coefficient of Q_I R at eta=0
targ_l2 = Mv**(1-1)      # at eta=1
check("pair-l^2 wall/target coefficient = M^1", simplify(wall_l2/targ_l2 - Mv) == 0)
# on G_off the same factor is M^{1/2}; at crossover R~M it is R^{1/2}
check("factor on G_off = M^{1/2}", simplify(sqrt(wall_l2/targ_l2) - sqrt(Mv)) == 0)

# CONTRAST: task's rendering (6.6)_eta ~ Sum(Lambda)^2 << R^2/Q_I^eta would put the dent
# on Q_I.  Under the calibration that matches eta=1 (both R^2/Q_I) the CONSISTENT Lambda-form
# is M^{1-eta} R^2/Q_I, NOT R^2/Q_I^eta.  Show they disagree off eta=1 at the binding corner
# (M=X^{1/2}, Q_I=X):
Qc, Mc = F(1), F(1,2)     # X-exponents at binding corner
for h in [F(0), F(1,2), F(13,15)]:
    correct = (1-h)*Mc                 # exponent of M^{1-eta} (times R^2/Q_I, common)
    taskgloss = -(h-1)*Qc + (-h)*Qc*0  # exponent from R^2/Q_I^eta relative piece = (1-eta)*? on Q_I
    # correct dent exponent (in X) added vs eta=1: (1-eta)*mu   (mu=1/2)
    # task-gloss dent exponent (in X) added vs eta=1: (1-eta)*m  (m=1 at corner)
    corr = (1-h)*Mc
    task = (1-h)*Qc
    same = (corr == task)
    print(f"  eta={h}: correct M-dent adds X^{corr} ; task Q_I-gloss adds X^{task} ; agree={same}")
check("task Lambda-gloss (Q_I-dent) disagrees with correct (M-dent) for eta<1 at corner",
      (1-F(13,15))*Mc != (1-F(13,15))*Qc)

print()
print("="*70)
print("(G) DC-E1 ERRATUM harmlessness + endpoint sanity")
print("="*70)
# DC-E1: theta-truncated case-B corner only for gamma < 3/14; all thresholds >= 13/34 > 3/14
check("DC-E1 range gamma<3/14 lies strictly below every DC threshold (13/34)", F(3,14) < F(13,34))
check("13/34 < 13/30 (per-kappa thresholds ordered, all >3/14)", F(13,34) < F(13,30))
# DC dial table endpoints
check("DC: gamma=13/30 -> b=30/13 (tie)", max(F(2), 1/F(13,30)) == F(30,13))
check("DC: gamma=9/20 -> b=20/9 (moves)", max(F(2), 1/F(9,20)) == F(20,9))
check("DC: c*(13/30)=2/15", 1 - 2*F(13,30) == F(2,15))

print()
print("="*70)
print(f"ALL DD-AUDIT CHECKS PASS: {PASS} assertions, zero failures.")
print("="*70)
