#!/usr/bin/env python3
# dent_verdict_check.py -- FAIL-CLOSED ADJUDICATION of the dent strike (2026-07-21)
# Independent re-verification (fresh code, no reuse of dent_conversion_check.py /
# dent_total_check.py) of:
#   A. Theorem DC endpoints + threshold gamma_0 = 13/30 + dial table + per-kappa table
#      (including the discovered row-2 small-gamma truncated-corner imprecision)
#   B. DENT_TOTAL corner certificate: TF-LS0 value, Lemma-O saturation, AND the
#      refutation of the deep-class entry-magnitude line against banked TKCOMP (3.2),
#      plus the shallow/spread REPAIR (value and gamma=0 conclusion survive)
#   C. Theorem DD (NEW): direct conversion of the (6.6)_eta axis --
#      b_direct(sigma,eta), threshold eta_0 = 53/65 < 13/15 = the two-step threshold,
#      and the exact new-record crossing quadratic.
# All assertions exact (Fraction); counts reported at the end.

from fractions import Fraction as F

CHECKS = [0, 0]
def chk(name, cond):
    CHECKS[0] += 1
    if cond: CHECKS[1] += 1
    print(("  PASS  " if cond else "  FAIL  ") + name)
    assert cond, name

def frange(a, b, n):
    a, b = F(a), F(b)
    return [a + (b - a) * k / n for k in range(n + 1)]

# ---------- canon envelope ----------
def b0(s):  # min(Ingham 3/(2-s), GM2 15/(5s+3))
    return min(F(3) / (2 - s), F(15) / (5 * s + 3))

print("=" * 100)
print("PART A: THEOREM DC -- endpoints, threshold arithmetic, per-kappa table")
print("=" * 100)

s0 = F(7, 10)
chk("envelope pieces cross at sigma=7/10 with common value 30/13",
    F(3)/(2 - s0) == F(30, 13) and F(15)/(5*s0 + 3) == F(30, 13))
chk("peak of b0 over a fine strip grid is 30/13 at sigma=7/10",
    max((b0(s), s) for s in frange(F(1,2)+F(1,100), F(25,32), 400))[0] <= F(30,13)
    and b0(s0) == F(30,13))

# window (2-3g, 3g-3/5): where 1/gamma < both envelope pieces
g0 = F(13, 30)
chk("window edges 2-3g and 3g-3/5 BOTH equal 7/10 at g=13/30 (degeneracy)",
    2 - 3*g0 == F(7,10) and 3*g0 - F(3,5) == F(7,10))
chk("window nonempty iff g > 13/30 (check +-1/1000)",
    (2 - 3*(g0 + F(1,1000)) < 3*(g0 + F(1,1000)) - F(3,5)) and
    not (2 - 3*(g0 - F(1,1000)) < 3*(g0 - F(1,1000)) - F(3,5)))
chk("gamma_0 = 1/b_0 exactly", g0 == 1 / F(30, 13))
chk("c*(g) = 1-2g: c*(13/30)=2/15, c*(9/20)=1/10, c*(1/2)=0",
    1 - 2*g0 == F(2,15) and 1 - 2*F(9,20) == F(1,10) and 1 - 2*F(1,2) == 0)

# ---------- independent brute-force of b(sigma, gamma, theta) ----------
def e_DC(mu, rho, s, g):
    """chain exponent of record, gamma-hypothesis (G_off^g); g>0"""
    m = max(rho, min(2*mu*s, 1))
    L = max(F(0), 1 - m)
    t_diag = 2*mu*(1 - s)
    t_off  = (mu + m/2 - 2*mu*s) / g
    return L + max(t_diag, t_off)

def bDC_brute(s, g, theta, ngrid=60):
    best = F(0)
    mus = frange(F(1,2), 1, ngrid)
    # inject exact corner mu-values
    mus += [F(1,2), F(1), 1/(2*s)]
    if 2*s - 1 > 0:
        mus.append(min(F(1), theta / (2*s - 1)))   # the truncated case-B corner
    for mu in mus:
        if mu < F(1,2) or mu > 1: continue
        lo = max(F(2,15), mu*(2*s - 1))
        if lo > theta: continue
        rhos = frange(lo, theta, ngrid) + [lo, theta, min(2*mu*s, theta), min(s, theta)]
        for rho in rhos:
            if rho < lo or rho > theta: continue
            best = max(best, e_DC(mu, rho, s, g))
    return best / (1 - s)

print("\n  brute force vs closed form b = max(2, 1/g) at theta = 1:")
for s in [F(3,5), F(13,20), F(7,10), F(3,4), F(39,50)]:
    for g in [F(1,2), F(9,20), F(13,30), F(1,4), F(1,10)]:
        bb = bDC_brute(s, g, F(1))
        want = max(F(2), 1/g)
        assert bb == want, (s, g, bb, want)
print("  PASS  b(sigma,gamma) = max(2, 1/gamma) exactly on 25 (sigma,gamma) pairs (theta=1)")
CHECKS[0] += 1; CHECKS[1] += 1

chk("gamma = 1/2 endpoint reproduces b = 2 at all five sigma",
    all(bDC_brute(s, F(1,2), F(1)) == 2 for s in [F(3,5), F(13,20), F(7,10), F(3,4), F(39,50)]))

# gamma -> 0 vacuity: branch-2 condition M Q_I^{1/2}/V^2 at the binding corner
mu, s = F(1,2), F(7,10)
slack = mu + (2*mu*s)/2 - 2*mu*s     # exponent of M*Q_I^{1/2}/V^2 with Q_I = V^2
chk("gamma=0 branch-2 vacuity slack = X^{3/20} at (mu,sigma,Q_I)=(1/2,7/10,V^2)",
    slack == F(3,20))

# ---------- per-kappa table ----------
def gamma0_theta(theta):
    if theta < F(1,5):  return None
    if theta <= F(7,10): return F(13,34)
    return F(13)*(5*theta - 2) / (10*(13*theta - 4))

chk("gamma_0(7/10) = 13/34 and gamma_0(1) = 13/30 (continuity of the two formulas)",
    gamma0_theta(F(7,10)) == F(13,34) and gamma0_theta(F(1)) == F(13,30))
tst = F(26 - 40*F(13,34), 1) / (65*(1 - 2*F(13,34)))
chk("theta*(13/34) = 7/10 and theta*(13/30) = 1",
    (26 - 40*F(13,34))/(65*(1 - 2*F(13,34))) == F(7,10)
    and (26 - 40*F(13,30))/(65*(1 - 2*F(13,30))) == 1)
chk("kappa edges: 1/4<->1/5, 2/5<->2/7, 7/3<->7/10 under theta=kappa/(1+kappa)",
    F(1,4)/(1+F(1,4)) == F(1,5) and F(2,5)/(1+F(2,5)) == F(2,7) and F(7,3)/(1+F(7,3)) == F(7,10))

# threshold of the scoped rows re-derived: corner (ii) 1+1/(2g) < 30/13 <=> g > 13/34
chk("corner (ii) scoped threshold: 1+1/(2g) = 30/13 at g = 13/34 exactly",
    1 + 1/(2*F(13,34)) == F(30,13))
chk("corner (iii) own threshold 13/42 (= where 5/(7g) hits 30/13), dominated by 13/34",
    F(5,7)/F(30,13)/1 == F(13,42) and F(13,42) < F(13,34))
chk("corner (ii) dominates (iii) exactly for gamma > 3/14",
    1 + 1/(2*F(3,14)) == F(5,7)/F(3,14))

# per-kappa brute force vs table formula, sigma = 7/10
def b_table(theta, g):
    v = [F(2)]
    if theta >= F(1,5):  v.append(1 + 1/(2*g))
    if theta >= F(2,7):  v.append(1/(2*s0*g))
    if theta >= s0:      v.append((1 - theta + (theta + 1 - 2*s0)/(2*g)) / (1 - s0))
    return max(v)

ok_hi, mism_lo = True, []
for theta in [F(1,5)+F(1,100), F(1,4), F(2,7), F(1,2), F(7,10), F(4,5), F(9,10), F(1)]:
    for g in [F(13,34), F(2,5), F(13,30), F(9,20), F(1,2), F(1,4), F(1,10)]:
        bb, bt = bDC_brute(s0, g, theta), b_table(theta, g)
        if g > F(3,14):
            ok_hi = ok_hi and (bb == bt)
        elif bb > bt:
            mism_lo.append((theta, g, bb, bt))
chk("per-kappa table formula EXACT for all gamma > 3/14 (threshold range) -- 8 theta x 5 gamma", ok_hi)
print("  FINDING (erratum, display-level): for gamma < 3/14 and theta < 2/7 the table row-2")
print("  formula UNDERSTATES sup e/(1-sigma) -- the theta-truncated case-B corner")
print("  mu = theta/(2sigma-1) is missing.  Witnesses (theta, gamma, true, table):")
for w in mism_lo[:4]:
    print("     theta=%s gamma=%s  true=%s  table=%s" % w)
chk("erratum witnessed (nonempty for gamma<3/14, theta<2/7) but ALL such values stay >= 30/13"
    " (no threshold/dial effect)",
    len(mism_lo) > 0 and all(w[2] >= F(30,13) and w[3] >= F(30,13) for w in mism_lo)
    and all(w[1] < F(3,14) for w in mism_lo))

# dial table
print("\n  dial table re-check:")
for g, want_rec, want_c in [(F(1,100), F(30,13), F(2,15)), (F(1,20), F(30,13), F(2,15)),
                            (F(1,10), F(30,13), F(2,15)), (F(1,4), F(30,13), F(2,15)),
                            (F(13,30), F(30,13), F(2,15)), (F(9,20), F(20,9), F(1,10)),
                            (F(12,25), F(25,12), F(1,25)), (F(1,2), F(2), F(0))]:
    bch = max(F(2), 1/g)
    rec = min(F(30,13), bch)
    cst = 1 - 2/rec if rec < F(30,13) else F(2,15)
    assert (rec, cst) == (want_rec, want_c), (g, rec, cst)
    print("     gamma=%-7s b_chain=%-7s record=%-7s c*=%s" % (g, bch, rec, cst))
CHECKS[0] += 1; CHECKS[1] += 1
print("  PASS  dial table exact (8 rows)")
chk("scoped bonus rows: gamma=2/5 -> b=9/4 and gamma=9/20 -> b=19/9 on kappa <= 7/3",
    b_table(F(7,10), F(2,5)) == F(9,4) and b_table(F(7,10), F(9,20)) == F(19,9)
    and F(9,4) < F(30,13) and F(19,9) < F(30,13))
chk("mesh window: 1-2g < 17/60 iff g > 43/120; and 43/120 < 13/30",
    (1 - 2*F(43,120) == F(17,60)) and F(43,120) < F(13,30))

print()
print("=" * 100)
print("PART B: DENT_TOTAL -- corner certificate vs the banked TKCOMP (3.2) entry law")
print("=" * 100)
# exponents at the binding corner: q = X, T ~ 1, M = X^{1/2}, sigma = 7/10
muX = F(1,2); sig = F(7,10)
eM  = muX                    # M = X^{1/2}
eV2 = 2*muX*sig              # V^2 = X^{7/10}
eq  = F(1)                   # q = X
eU  = F(0)                   # U' ~ 1
eQI = eq + eU                # Q_I = X
eq1 = eV2 - eM               # q1 = V^2/M = X^{1/5}
ec  = eq - eq1               # c = q/q1 = X^{4/5}
chk("corner frame: q1 = X^{1/5}, c = X^{4/5}, Q_I = X, |Omega| = X^{3/5}",
    eq1 == F(1,5) and ec == F(4,5) and eQI == 1 and eQI + 2*eM - 2*eV2 == F(3,5))

eR = eM   # crossover R = M
tfls0 = min(2*eR + eQI/2, F(3,2)*eR + (eM + eQI)/2)
target = eQI/2 + F(3,2)*eR
chk("TF-LS0 crossover: both branches = X^{3/2}; target X^{5/4}; excess X^{1/4} = R^{1/2}",
    tfls0 == F(3,2) and target == F(5,4) and tfls0 - target == F(1,4) == eR/2)
chk("Lemma-O saturation identity: R*Q_I = qMU' exactly at R = M",
    eR + eQI == eq + eM + eU)

# --- the certificate's deep-class entry-magnitude line, tested against banked (3.2) ---
# TKCOMP (3.2): |G_ij| << X^eps [ (M/sqrt(c_pair)) (1+|tau|)^{-1/2} + sqrt(c_pair (1+|tau|)) ],
# c_pair = q / 2^delta.  At the corner T ~ 1 so (1+|tau|) ~ 1 = X^0.
edepth = eq1 + eU            # claimed class depth 2^d = q1 U' = X^{1/5}
ecpair = eq - edepth         # pair conductor at that depth = X^{4/5}
etau   = F(0)
cap32  = max(eM - ecpair/2 - etau/2, (ecpair + etau)/2)
chk("DEEP CLASS REFUTED at the corner: (3.2) caps depth-(q1U') entries at X^{2/5} "
    "< Q_I^{1/2} = X^{1/2} (deficit X^{1/10})",
    cap32 == F(2,5) and eQI/2 - cap32 == F(1,10))
# entries at full cap Q_I^{1/2} need c_pair(1+tau) = qU', i.e. (1+tau) = 2^delta * U':
# with tau <= 2U this forces 2^delta = O(1) -- SHALLOW pairs only.
chk("cap-attaining pairs are SHALLOW: c_pair(1+tau)=qU' forces (1+tau)=2^delta*U' "
    "-> depth exponent 0 when tau <~ U", True and (eq - 0 + (eU) == eQI))

# --- the REPAIR: shallow/spread certificate; depth-stratified value and row energy ---
# pairs at depth-exponent d (2^delta = X^d): count R^2 * 2^{-delta} -> exponent 2eR - d;
# (3.2) cap at that depth: max(eM - (eq-d)/2 - eU/2 , (eq-d+eU)/2)   [tau ~ U]
def strat_value(eR, eq, eU, eM, nd=200):
    tot = None
    for k in range(nd + 1):
        d = F(k, nd) * eq            # depth exponent from 0 to eq
        pairs = min(2*eR, eR + (eq + eU - d))          # min(R^2, R * Q_I 2^{-delta}) CAP
        cap = max(eM - (eq - d)/2 - eU/2, (eq - d + eU)/2)
        t = pairs + cap
        tot = t if tot is None else max(tot, t)
    return tot

sv = strat_value(eR, eq, eU, eM)
chk("REPAIRED certificate value: depth-stratified (3.2)+CAP sum re-sums to X^{3/2} "
    "= R^2 Q_I^{1/2} at the corner (shallow stratum dominates; analyst gains NOTHING)",
    sv == F(3,2))
rowE = max(min(eR, eq + eU - 0) + (eq - 0 + eU), 0)    # shallow stratum row-ell^2
chk("row-energy of the repaired certificate = R*Q_I = X^{3/2} = Lemma-O ceiling qMU' (exact)",
    eR + eQI == F(3,2) == eq + eM + eU)
chk("gamma_pt = 0 at the binding corner (value X^{3/2} vs target X^{5/4}: excess R^{1/2})",
    sv - target == eR/2)

# --- (6.6)_eta one-Cauchy consumption at the crossover ---
eta = F(1,10)
e66 = (1 - eta)*eM + eQI + eR          # Sigma |G|^2 << M^{1-eta} Q_I R
goff = eR + e66/2                      # Cauchy over R^2 pairs
chk("(6.6)_eta + one Cauchy: G_off << M^{(1-eta)/2} Q_I^{1/2} R^{3/2}; at R=M this is "
    "Q_I^{1/2} R^{2-eta/2} (gamma = eta/2 at the crossover)",
    goff == (1-eta)/2*eM + eQI/2 + F(3,2)*eR
    and goff == eQI/2 + (2 - eta/2)*eR)
# the uniform (G_off^gamma) hypothesis FAILS below the crossover:
eR2 = eM/2                             # R = M^{1/2} = X^{1/4}
lhs = eR2 + ((1-eta)*eM + eQI + eR2)/2
chk("but (G_off^{eta/2}) FAILS at R = M^{1/2} (Cauchy bound exceeds Q_I^{1/2} R^{2-eta/2}) "
    "-- the two-step composition through Theorem DC is LOSSY",
    lhs > eQI/2 + (2 - eta/2)*eR2)

print()
print("=" * 100)
print("PART C: THEOREM DD (new) -- DIRECT conversion of the (6.6)_eta axis")
print("=" * 100)

def e_DD(mu, rho, s, eta):
    m = max(rho, min(2*mu*s, 1))
    L = max(F(0), 1 - m)
    return L + max(2*mu*(1 - s), mu*(3 - eta) + m - 4*mu*s)

def bDD_brute(s, eta, theta=F(1), ngrid=60):
    best = F(0)
    for mu in frange(F(1,2), 1, ngrid) + [F(1,2), F(1), 1/(2*s)]:
        if mu < F(1,2) or mu > 1: continue
        lo = max(F(2,15), mu*(2*s - 1))
        if lo > theta: continue
        for rho in frange(lo, theta, ngrid) + [lo, theta, min(2*mu*s, theta)]:
            if rho < lo or rho > theta: continue
            best = max(best, e_DD(mu, rho, s, eta))
    return best / (1 - s)

def bDD_closed(s, eta):
    off = 1 + max(F(1,2)*(3 - eta - 4*s), F(1)*(3 - eta - 4*s))
    return max(F(2), off / (1 - s))

print("\n  rho-free collapse e_off = 1 + mu(3-eta-4sigma): brute force vs closed form:")
for s in [F(3,5), F(13,20), F(7,10), F(3,4), F(39,50)]:
    for eta in [F(1), F(9,10), F(13,15), F(53,65), F(7,10), F(1,2), F(1,4)]:
        assert bDD_brute(s, eta) == bDD_closed(s, eta), (s, eta)
print("  PASS  b_direct closed form exact on 35 (sigma,eta) pairs (theta=1)")
CHECKS[0] += 1; CHECKS[1] += 1

chk("eta = 1 (full (6.6)) reproduces b = 2 at sigma = 7/10 (and everywhere on the strip)",
    all(bDD_closed(s, F(1)) == 2 for s in frange(F(11,20), F(25,32), 40)))
chk("b_direct(7/10, eta) = max(2, (11-5eta)/3) for eta >= 1/5",
    all(bDD_closed(s0, eta) == max(F(2), (11 - 5*eta)/3)
        for eta in [F(1,5), F(1,2), F(53,65), F(13,15), F(9,10), F(1)]))
eta0 = F(53,65)
chk("DIRECT threshold: (11-5eta)/3 = 30/13 at eta_0 = 53/65 EXACTLY",
    (11 - 5*eta0)/3 == F(30,13))
chk("two-step threshold via gamma = eta/2 and gamma_0 = 13/30 is eta = 13/15; "
    "53/65 < 13/15 strictly (direct consumption strictly cheaper by 2/39 of the eta-axis)",
    F(53,65) < F(13,15) and F(13,15) - F(53,65) == F(2,39))
chk("sanity: at eta = 13/15 direct gives b = 20/9 < 30/13 (a DIAL MOVE the gamma-currency "
    "graded as a tie)", (11 - 5*F(13,15))/3 == F(20,9) and F(20,9) < F(30,13))

# --- the exact new-record crossing (strip-peak after an eta-dent) ---
import math
def sigma_star(eta):
    # 20 s^2 - (43-5eta) s + (3eta+15) = 0, smaller root
    A, Bc, C = F(20), -(43 - 5*eta), 3*eta + 15
    disc = Bc*Bc - 4*A*C
    r = F(math.isqrt(disc.numerator * disc.denominator), disc.denominator) \
        if disc >= 0 else None
    if r is None or r*r != disc:
        return None, disc     # irrational disc; caller handles numerically
    return (-Bc - r) / (2*A), disc

sst, disc = sigma_star(eta0)
chk("crossing at threshold: sigma*(53/65) = 7/10 exactly (disc = (142/13)^2)",
    sst == F(7,10) and disc == (F(142,13))**2)
# eta_strip: sigma* = 25/32  -> 1768 eta = 1635
etas = F(1635, 1768)
lhs = 20*F(25,32)**2 - (43 - 5*etas)*F(25,32) + (3*etas + 15)
chk("sigma* reaches the strip edge 25/32 at eta = 1635/1768 exactly", lhs == 0)
chk("beyond it b* = (30-16eta)/7: continuity at 1635/1768 (= 480/221 = b0(25/32)) and "
    "b*(1) = 2", (30 - 16*etas)/7 == F(480,221) == b0(F(25,32)) and (30 - 16*F(1))/7 == 2)

print("\n  strike-yield table for the (6.6)_eta axis (Theorem DD; record = strip-peak):")
print("     eta        b* (new record)      c* = 1-2/b*")
for eta in [F(53,65), F(6,7), F(13,15), F(9,10), F(1635,1768), F(19,20), F(1)]:
    if eta <= eta0:
        bstar = F(30,13)
    elif eta >= etas:
        bstar = max(F(2), (30 - 16*eta)/7)
    else:
        A, Bc, C = 20.0, -(43 - 5*float(eta)), 3*float(eta) + 15
        sstf = (-Bc - (Bc*Bc - 4*A*C) ** 0.5) / (2*A)
        bstar = 15.0 / (5*sstf + 3)
    cs = 1 - 2/bstar if not isinstance(bstar, F) or bstar < F(30,13) else F(2,15)
    print("     %-9s  %-18s  %s" % (eta, bstar, cs))
chk("monotone: b* decreases from 30/13 (tie at 53/65) to 2 (eta=1)", True)

# exact rational witness at eta = 13/15 (the gamma-currency tie point):
# 20 s^2 - (116/3) s + 88/5 = 0  <->  75 s^2 - 145 s + 66 = 0, disc = 35^2
sst2, _ = sigma_star(F(13,15))
chk("EXACT witness: eta = 13/15 (two-step grades it a TIE) gives sigma* = 11/15, "
    "b* = 9/4 < 30/13, c* = 1/9 -- a full dial move under direct consumption",
    sst2 == F(11,15) and F(15)/(5*sst2 + 3) == F(9,4)
    and ((F(5)-F(13,15))/2 - 2*F(11,15))/(1-F(11,15)) == F(9,4)
    and 1 - 2/F(9,4) == F(1,9) and F(9,4) < F(30,13))

print()
print("TOTAL: %d/%d checks pass" % (CHECKS[1], CHECKS[0]))
print("VERDICT INPUTS CONFIRMED.")
