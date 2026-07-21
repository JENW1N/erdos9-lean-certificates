#!/usr/bin/env python3
# INDEPENDENT re-derivation by the 6-gate ADJUDICATOR (not the strike authors).
# Every load-bearing exponent in the dial-move question, from scratch, exact rationals.
from fractions import Fraction as Fr

ok = True
def check(name, got, want):
    global ok
    good = (got == want)
    ok = ok and good
    print(f"  [{'OK ' if good else 'FAIL'}] {name}: {got} {'==' if good else '!='} {want}")

print("="*70)
print("A. STANDING DIAL from the frontier-count exponent E (DIAL_ADJUDICATOR §2)")
print("="*70)
# E(eta) = 9/13 - (12/13) eta' + eps'''.  At eta'=0, eps'''=0:
E0 = Fr(9,13)
# wedge constant 12/13 = (10/13)*(6/5):  z-exponent * window-scale
check("wedge 12/13 = (10/13)*(6/5)", Fr(10,13)*Fr(6,5), Fr(12,13))
# b* = (10/3) E
bstar = Fr(10,3)*E0
check("b* = (10/3)*(9/13)", bstar, Fr(30,13))
# c* = 1 - 2/b*
cstar = 1 - 2/bstar
check("c* = 1 - 2/(30/13)", cstar, Fr(2,15))
print(f"   standing dial: E={E0}, b*={bstar} (~{float(bstar):.5f}), c*={cstar} (~{float(cstar):.5f})")

print("="*70)
print("B. M0 (any dial decrement) needs a GENUINE FIXED eta'>0  (C2)")
print("="*70)
# b*(eta') = 30/13 - (40/13) eta' + (10/3) eps'''.  Coeff of eta':
def bstar_eta(etap, eps=Fr(0)):
    E = Fr(9,13) - Fr(12,13)*etap + eps
    return Fr(10,3)*E
check("b* coeff of eta' = -40/13", bstar_eta(Fr(1))-bstar_eta(Fr(0)), Fr(-40,13))
# so ANY etap>0 (with eps''' choosable < (12/13)etap) strictly lowers b*.
# The POINT: at etap=0 -> no move.  eta(CD4)=0 -> no move.
check("b*(eta'=0) = 30/13 (no move at eta'=0)", bstar_eta(Fr(0)), Fr(30,13))
print("   => M0 requires eta'>0; there is NO positive floor, but ZERO is not >0.")

print("="*70)
print("C. (CD4) IS the C1 level-2 count shape, at eta=0  (arithmetic identity)")
print("="*70)
# C1 count: D2(t) <= Q^{O(eta)} * N2 * (N2^{1/2} + N2 * 2^{-t}),  N2 = F^4.
# Represent F-exponents. N2 = F^4 -> exponent 4.
n2_exp = 4
diag_exp   = n2_exp + Fr(n2_exp,2)     # N2 * N2^{1/2} : 4 + 2 = 6
offdiag_exp= n2_exp + n2_exp           # N2 * N2        : 4 + 4 = 8
check("N2*N2^{1/2} = F^6", diag_exp, 6)
check("N2*N2       = F^8", offdiag_exp, 8)
print("   (CD4) = polylog*(F^6 + F^8 2^{-L}) matches with Q^{O(eta)}=polylog <=> eta=0.")
# eta read as saving BELOW the F^6 diagonal wall: eta_term = 6 - (F-exponent), uniform over L
eta_diag    = 6 - diag_exp     # 0  : ON the wall
eta_offdiag = 6 - offdiag_exp  # -2 : ABOVE the wall; 2^{-L} only drags down TO F^6
check("eta(diagonal F^6) = 0", eta_diag, 0)
check("eta(off-diag F^8) = -2 (above wall)", eta_offdiag, -2)
print("   sum is floored by F^6 for every L  =>  eta(CD4) = 0 exactly.")

print("="*70)
print("D. DD axis: b_direct(7/10,eta) and threshold eta0 (Theorem DD, §111)")
print("="*70)
# collapse exponent e_off = 1 + mu(3 - eta - 4 sigma);  b_direct = (1+sup_mu mu(3-eta-4sigma))/(1-sigma)
def b_direct(sigma, eta):
    base = 3 - eta - 4*sigma
    # sup over mu in [1/2,1]:  if base>0 sup at mu=1 else at mu=1/2
    sup = base if base > 0 else base*Fr(1,2)
    val = (1 + sup)/(1 - sigma)
    return max(Fr(2), val)
sig = Fr(7,10)
# The sup_mu flips at eta=1/5 (where base 3-eta-4sig = 1/5-eta changes sign).
# For eta>=1/5 (base<=0): sup at mu=1/2  -> b_direct = (11-5eta)/3   [the DD closed form]
# For eta< 1/5 (base>0):  sup at mu=1    -> b_direct = 4 - (10/3)eta  [OUTSIDE closed form]
for e in [Fr(1,5), Fr(1,2), Fr(53,65), Fr(13,15), Fr(1)]:
    cf = (11 - 5*e)/3                       # closed form, valid only eta>=1/5
    check(f"b_direct(7/10,{e}) matches DD closed form (11-5eta)/3", b_direct(sig,e), cf)
# threshold: (11-5eta)/3 = 30/13 -> 143-65eta=90 -> eta = 53/65  (in [1/5,1], so closed form applies)
eta0 = Fr(53,65)
check("(11-5*53/65)/3 = 30/13", (11-5*eta0)/3, Fr(30,13))
check("b_direct(7/10,53/65) = 30/13 (tie)", b_direct(sig,eta0), Fr(30,13))
check("b_direct(7/10,1) = 2", b_direct(sig,Fr(1)), Fr(2))
check("eta0 solves 143-65eta=90", 143 - 65*eta0, 90)
print(f"   eta0 = {eta0} (~{float(eta0):.5f});  dial moves iff eta>53/65 strict.")

print("="*70)
print("E. deficit and the two named milestones")
print("="*70)
eta_cd4 = Fr(0)
check("deficit eta0 - eta(CD4) = 53/65", eta0 - eta_cd4, Fr(53,65))
# ERRATUM catch: strike-B script prints b_direct(7/10,0)=11/3 by extrapolating the
# (11-5eta)/3 form below its eta>=1/5 range. TRUE value uses sup at mu=1: = 4.
# IMMATERIAL: both 4 and 11/3 are >> 30/13, so record=min(30/13,.)=30/13 either way.
check("b_direct(7/10,0) = 4 (NOT 11/3 - script extrapolated)", b_direct(sig,Fr(0)), Fr(4))
check("both 4 and 11/3 exceed 30/13 -> no dent at eta=0", (Fr(4) > Fr(30,13)) and (Fr(11,3) > Fr(30,13)), True)
# first genuine dent: eta=13/15 -> b*=9/4, c*=1/9 ; check via record min(30/13,b_direct)
e1 = Fr(13,15)
rec1 = min(Fr(30,13), b_direct(sig,e1))
# note b_direct here is at sigma=7/10; the witness peak is at sigma*=11/15. Just check b_direct value 20/9.
check("b_direct(7/10,13/15) = 20/9", b_direct(sig,e1), Fr(20,9))
# c* = 1 - 2/b* at the strip-peak b*=9/4:
check("c*(b*=9/4) = 1/9", 1 - 2/Fr(9,4), Fr(1,9))

print("="*70)
print("F. M1 (family-Lindelof, b*=2) needs E<=3/5 <=> eta'=1/10  (DH-W, whole window)")
print("="*70)
# E = 3/5  <=>  9/13 - (12/13) eta' = 3/5
# (12/13) eta' = 9/13 - 3/5 = (45-39)/65 = 6/65  -> eta' = (13/12)(6/65)=1/10
delta = Fr(9,13) - Fr(3,5)
check("9/13 - 3/5 = 6/65", delta, Fr(6,65))
check("eta' for E=3/5 is 1/10", (Fr(13,12))*delta, Fr(1,10))

print()
print("="*70)
print("ALL EXACT CHECKS PASS" if ok else "SOME CHECK FAILED")
print("="*70)
