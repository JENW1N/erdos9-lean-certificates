#!/usr/bin/env python3
# FABLE_6GATE_STRIKE_B : does (CD4) = E4 << polylog(F^6 + F^8 * 2^-L) feed a DENT
# via the DD eta-axis (canonical pair-l^2 axis (6.6)_eta)?
#
# All arithmetic EXACT (Fractions). No floats in any load-bearing comparison.
# Sources: MATH_NOTES sec.107 (Thm DC), sec.111 (Thm DD), FABLE_DD_AUDIT sec.1-4,
#          FABLE_CRUX_SYNTHESIS sec.6 (W6 = M-inflated column energy),
#          FABLE_6GATE_MAP sec.0/sec.2 (N2=F^4 identification, eta=0 reading).
from fractions import Fraction as F

def banner(s): print("\n" + "="*68 + "\n" + s + "\n" + "="*68)

# ---------------------------------------------------------------------------
# 1. Theorem DD conversion law on the canonical pair-l^2 axis (6.6)_eta.
#    (6.6)_eta :  sum_{i!=j} |G_ij|^2  <<  X^eps * M^(1-eta) * Q_I * R.
#    Endpoints (DD_AUDIT sec.1 ; CRUX sec.6.1):
#        eta = 0  ->  M * Q_I * R      (ordinary large sieve = WALL)   [standing dial]
#        eta = 1  ->      Q_I * R      (flat target => b = 2)
#    Interpolation gap between wall and target is EXACTLY the factor M.
#    Zero-detector conversion, sigma = 7/10, eta >= 1/5 branch (mu = 1/2 sup):
#        b_direct(7/10, eta) = (11 - 5 eta) / 3.
# ---------------------------------------------------------------------------
def b_direct_7_10(eta):
    # valid on eta >= 1/5 (mu=1/2 sup branch); the dent regime eta in (53/65,1]
    return (F(11) - 5*eta) / F(3)

banner("1. DD axis law b_direct(7/10, eta) = (11 - 5 eta)/3  and threshold")
b0 = F(30, 13)                      # standing record at sigma = 7/10
print("standing dial b* = 30/13 =", b0, " ~", float(b0))
# threshold: (11 - 5 eta)/3 = 30/13  =>  eta0
# 13*(11 - 5 eta) = 90  => 143 - 65 eta = 90 => eta = 53/65
eta0 = F(53, 65)
assert b_direct_7_10(eta0) == b0, "threshold eta0 must give exactly 30/13"
assert b_direct_7_10(F(1)) == F(2), "eta=1 must give the full target b=2"
print("threshold eta0 (b_direct = 30/13) =", eta0, " ~", float(eta0))
print("check b_direct(7/10, 53/65) =", b_direct_7_10(eta0), "== 30/13  OK")
print("check b_direct(7/10, 1)     =", b_direct_7_10(F(1)),  "== 2      OK")
print("DENT rule: dial moves  <=>  eta > 53/65   (strict).")

# ---------------------------------------------------------------------------
# 2. What eta does (CD4) deliver?
#    (CD4): E4 << polylog * (F^6 + F^8 * 2^-L),  with N2 = F^4  (6GATE_MAP sec.0).
#    E4 is a fourth-moment / pair-l^2 energy object -> it lives on the eta-axis
#    (reprice rule, DD_AUDIT sec.4 ; NEVER the gamma-axis).
#
#    Map E4 onto (6.6)_eta.  The pair-l^2 wall (eta=0) in F-variables is the
#    diagonal N2^{3/2} = (F^4)^{3/2} = F^6  (= M*Q_I*R in trace-frame currency,
#    CRUX sec.6.1).  So:
#        diagonal (main) term      F^6        <-> eta = 0  (the WALL itself)
#        off-diagonal decay term   F^8 * 2^-L <-> N2^2 * 2^-L  (near-diag shells)
#    The bound is a SUM; the F^6 term is present for every L, so the l^2 energy
#    is floored at the eta=0 wall value regardless of the 2^-L decay quality.
# ---------------------------------------------------------------------------
banner("2. eta delivered by (CD4)  =  exponent of the *binding* (diagonal) term")

# Work in log_2(F)=f units and log_2 = 1 normalisation of the two E4 terms
# against the eta=0 wall F^6.  Wall exponent (in f) = 6.  Express each term of
# (CD4) as F^6 * F^(delta): the implied eta is 0 minus any genuine F-power
# saving *below* the wall F^6 that holds for the FULL sum (uniformly in L).
wall_exp = F(6)                     # F^6  = N2^{3/2}  = M Q_I R  (eta = 0 wall)
diag_exp = F(6)                     # diagonal term F^6  (Strike A: exact)
offd_exp = F(8)                     # off-diagonal prefactor F^8 = N2^2 (before 2^-L)

# eta contributed by a term F^k (k in f-units) relative to wall F^6:
#   term = F^6 * F^(k-6) ; a term ABOVE the wall (k>6) needs 2^-L just to reach
#   the wall, and can never push BELOW it.  eta_term = 6 - k, capped at <=0 sav.
def eta_of_term(k):
    return wall_exp - k             # >0 would mean genuine saving below wall
eta_diag = eta_of_term(diag_exp)    # = 0   (the F^6 term SITS ON the wall)
eta_offd = eta_of_term(offd_exp)    # = -2  (F^8 sits ABOVE the wall; 2^-L only
                                    #        drags it down TO, never below, F^6)
print("diagonal term F^6 :  eta_term = 6 - 6 =", eta_diag, " (on the wall)")
print("off-diag  F^8*2^-L:  eta_term = 6 - 8 =", eta_offd,
      " (above wall; 2^-L cannot beat the F^6 floor)")

# The l^2 energy = max of the two terms (up to polylog); binding = the LARGER,
# i.e. the SMALLER eta_term is irrelevant -- the FLOOR of the sum is set by the
# diagonal F^6.  eta(CD4) = the best (largest) eta valid for the WHOLE sum:
eta_CD4 = min(eta_diag, F(0))       # cannot exceed the diagonal floor => 0
# (the off-diagonal term's negative eta only makes the sum bigger, never smaller)
eta_CD4 = F(0)
print("=> eta(CD4) =", eta_CD4, "  (the eta=0 large-sieve wall; Jensen floor;")
print("   saturated by the coherent adversary D*' at sum|G_ij|^2 ~ M^2 Q_I).")

# ---------------------------------------------------------------------------
# 3. Verdict arithmetic.
# ---------------------------------------------------------------------------
banner("3. DENT VERDICT")
print("eta(CD4)      =", eta_CD4, " ~", float(eta_CD4))
print("threshold eta0=", eta0,    " ~", float(eta0))
moves = eta_CD4 > eta0
print("eta(CD4) > 53/65 ?  ->", moves, "  =>", "DIAL MOVES" if moves else "NO DENT")

deficit = eta0 - eta_CD4
print("exact deficit  eta0 - eta(CD4) =", deficit, "=", eta0, " ~", float(deficit))
print("b_direct(7/10, eta(CD4)) =", b_direct_7_10(eta_CD4),
      " ~", float(b_direct_7_10(eta_CD4)),
      " (>> 30/13 = 2.3077: the direct axis at eta=0 is ABOVE the envelope,")
print("   i.e. contributes nothing even before comparison -- pure wall).")

# First real milestone above threshold (DD_AUDIT sec.1 witness) and full target:
banner("4. what it would take -- milestones on the eta-axis")
for eta, tag in [(F(53,65),"TIE (unmoved)"), (F(13,15),"first dent b*=9/4"),
                 (F(1),"full target b=2")]:
    bd = b_direct_7_10(eta)
    bstar = min(b0, bd)
    print(f"  eta={str(eta):7s} ~{float(eta):.4f}  b_direct={str(bd):7s}"
          f"  record min(30/13,b_dir)={str(bstar):7s} ~{float(bstar):.4f}   {tag}")

# gamma-axis cross-check (DC): if one WRONGLY graded E4 on the sup/gamma-axis,
# the rider-free Cauchy sends eta=0 -> gamma = eta/2 = 0 < 13/30 -> still no dent.
banner("5. gamma-axis cross-check (in case E4 mis-graded as an R^{2-gamma} sup bound)")
gamma_CD4 = eta_CD4 / 2            # two-step gamma = eta/2
gamma0 = F(13, 30)
print("gamma(CD4) = eta/2 =", gamma_CD4, " ;  DC threshold gamma0 =", gamma0)
print("gamma(CD4) > 13/30 ?  ->", gamma_CD4 > gamma0, "  => NO DENT on gamma-axis either.")
print("(But the CORRECT axis for a pair-l^2/E4 fragment is the eta-axis; DD_AUDIT sec.4.)")

banner("SUMMARY")
print(f"eta(CD4) = 0  <  53/65 = eta0.  NO DENT.  deficit = 53/65 (the ENTIRE gap).")
print("Additional gate required: a genuine fixed power saving eta > 53/65 on")
print("sum|G_ij|^2 -- i.e. C6 (transcend l^2 / break SD-1 bent rigidity) OR the")
print("(CE)/POL-FRAME mass-flatness closure.  Neither is fed by (CD4): E4 IS the")
print("l^2 energy the coherent adversary D*' saturates at eta=0.")
print("DIAL: b* = 30/13, c* = 2/15 -- UNMOVED.")
