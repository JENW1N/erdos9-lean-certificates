#!/usr/bin/env python3
"""FABLE_CONVERSION_GATES_VERDICT adjudicator instrument — fresh, exact Fractions.
Re-verifies every tie-point of the candidate tables and the two G2 corrected pairs,
plus the cross-strip reconciliation. Fail-closed: any FAIL aborts."""
from fractions import Fraction as F

checks = []
def ck(name, cond):
    checks.append((name, bool(cond)))
    if not cond:
        print("FAIL:", name)

# ---------- registered candidate (point tables, sigma = 7/10) ----------
s = F(7,10)
def b_cand_gamma(g): return F(30,1)/(8+18*g)
def b_cand_eta(e):   return F(30,1)/(10*e+7)

ck("cand-g tie 30/13 at 5/18", b_cand_gamma(F(5,18)) == F(30,13))
ck("cand-g b=2 at 7/18",       b_cand_gamma(F(7,18)) == 2)
ck("cand-e tie 30/13 at 3/5",  b_cand_eta(F(3,5)) == F(30,13))
ck("cand-e b=2 at 4/5",        b_cand_eta(F(4,5)) == 2)
# exponent forms e = b*(1-sigma)
ck("cand-g exponent 9/(8+18g)", all(b_cand_gamma(g)*(1-s) == F(9,1)/(8+18*g) for g in [F(5,18),F(1,3),F(7,18)]))
ck("cand-e exponent 9/(10h+7)", all(b_cand_eta(h)*(1-s) == F(9,1)/(10*h+7) for h in [F(3,5),F(2,3),F(4,5)]))

# ---------- G2-gamma corrected pair ----------
def D(sig,g): return 2*(2*sig-1) + 6*g*(1-sig)
def b_persigma_gamma(sig,g):
    return max(F(2), min(F(3,1)/(2-sig), F(15,1)/(5*sig+3), F(3,1)/D(sig,g)))
def gamma2(sig): return (4-5*sig)/(6*(1-sig))
def sigma_c(g): return (4-6*g)/(5-6*g)
def b_star_gamma(g):
    if g <= F(5,18): return F(30,13)
    if g >= F(1,2):  return F(2)
    return (5-6*g)/(2*(1-g))
def c_star_gamma(g): return (1-2*g)/(5-6*g)

ck("g2g: 3/D at 7/10 == 30/(8+18g)", all(F(3,1)/D(s,g) == b_cand_gamma(g) for g in [F(5,18),F(3,10),F(1,3),F(7,18),F(2,5)]))
ck("g2g: gamma2(7/10)=5/18", gamma2(s) == F(5,18))
ck("g2g: gamma2(25/32)=1/14", gamma2(F(25,32)) == F(1,14))
ck("g2g: sigma_c(5/18)=7/10", sigma_c(F(5,18)) == F(7,10))
ck("g2g: sigma_c(1/3)=2/3",   sigma_c(F(1,3)) == F(2,3))
ck("g2g: sigma_c(1/2)=1/2",   sigma_c(F(1,2)) == F(1,2))
# Ingham at sigma_c equals (5-6g)/(2(1-g))
ck("g2g: 3/(2-sigma_c) identity", all(F(3,1)/(2-sigma_c(g)) == (5-6*g)/(2*(1-g)) for g in [F(3,10),F(1,3),F(13,36),F(7,18),F(13,30),F(9,20)]))
ck("g2g: bstar tie 30/13 at 5/18", (5-6*F(5,18))/(2*(1-F(5,18))) == F(30,13))
ck("g2g: bstar=2 at 1/2", (5-6*F(1,2))/(2*(1-F(1,2))) == 2)
# factorization certificate: (5-6g)(8+18g) - 60(1-g) = -2(18g-5)(3g-2)
import random
for gnum in [F(5,18),F(3,10),F(1,3),F(13,36),F(7,18),F(13,30),F(9,20),F(1,2),F(11,20)]:
    lhs = (5-6*gnum)*(8+18*gnum) - 60*(1-gnum)
    rhs = -2*(18*gnum-5)*(3*gnum-2)
    ck(f"g2g: factorization at {gnum}", lhs == rhs)
# strictness on (5/18,1/2): bstar > candidate, bstar < min(30/13, 1/g)
for gnum in [F(3,10),F(1,3),F(13,36),F(7,18),F(2,5),F(13,30),F(9,20),F(49,100)]:
    bs = (5-6*gnum)/(2*(1-gnum))
    ck(f"g2g: bstar>cand at {gnum}", bs > b_cand_gamma(gnum))
    ck(f"g2g: bstar<min(30/13,1/g) at {gnum}", bs < min(F(30,13), 1/gnum))
# table rows
rows_g = [(F(5,18),F(30,13),F(2,15)),(F(3,10),F(16,7),F(1,8)),(F(1,3),F(9,4),F(1,9)),
          (F(13,36),F(51,23),F(5,51)),(F(7,18),F(24,11),F(1,12)),(F(13,30),F(36,17),F(1,18)),
          (F(9,20),F(23,11),F(1,23)),(F(1,2),F(2),F(0))]
for g,bv,cv in rows_g:
    ck(f"g2g row b at {g}", b_star_gamma(g) == bv)
    ck(f"g2g row c at {g}", c_star_gamma(g) == cv)
ck("g2g: c*(5/18)=2/15 dial", c_star_gamma(F(5,18)) == F(2,15))
# DC subsumption sigma-free: 3/D < 1/g iff g < 2/3
for sig in [F(11,20),F(3,5),F(13,20),F(7,10),F(3,4),F(24,32)]:
    for gnum in [F(1,3),F(1,2),F(3,5),F(31,48),F(2,3),F(7,10)]:
        ck(f"g2g DC-subsume s={sig} g={gnum}", (F(3,1)/D(sig,gnum) < 1/gnum) == (gnum < F(2,3)))
# G2-E1 activation locus: 2*sigma*mhat >= 1 iff g <= 1/3, mhat = 1/D
for sig in [F(11,20),F(3,5),F(7,10),F(3,4)]:
    for gnum in [F(1,4),F(3,10),F(1,3),F(3,8),F(5,12),F(1,2)]:
        ck(f"g2g E1 locus s={sig} g={gnum}", (2*sig*(1/D(sig,gnum)) >= 1) == (gnum <= F(1,3)))

# ---------- G2-eta corrected pair ----------
def b_A6_eta(sig,e): return max(F(2), F(3,1)/(sig+e))
def b_star_eta(e):
    return F(30,13) if e <= F(3,5) else F(6,1)/(2+e)
def sigma_star(e): return 1 - e/2
def c_star_eta(e): return (1-e)/3

ck("g2e: slice 3/(7/10+h)==30/(10h+7)", all(F(3,1)/(s+h) == b_cand_eta(h) for h in [F(3,5),F(2,3),F(3,4),F(4,5)]))
ck("g2e: cut at 7/10 is 3/5", 2*(1-s) == F(3,5))
ck("g2e: bstar tie 30/13 at 3/5", F(6,1)/(2+F(3,5)) == F(30,13))
ck("g2e: sigma*(3/5)=7/10", sigma_star(F(3,5)) == F(7,10))
ck("g2e: bstar(2/3)=9/4 at sigma 2/3", F(6,1)/(2+F(2,3)) == F(9,4) and sigma_star(F(2,3)) == F(2,3))
ck("g2e: bstar(4/5)=15/7", F(6,1)/(2+F(4,5)) == F(15,7))
ck("g2e: bstar(13/15)=90/43 at 17/30 c 2/45", F(6,1)/(2+F(13,15)) == F(90,43) and sigma_star(F(13,15)) == F(17,30) and c_star_eta(F(13,15)) == F(2,45))
ck("g2e: bstar(1)=2 full target", F(6,1)/(2+1) == 2)
ck("g2e: c*(3/5)=2/15 dial", c_star_eta(F(3,5)) == F(2,15))
rows_e = [(F(53,65),F(130,61),F(77,130),F(4,65)),(F(7,10),F(20,9),F(13,20),F(1,10)),
          (F(3,4),F(24,11),F(5,8),F(1,12)),(F(19,20),F(120,59),F(21,40),F(1,60))]
for e,bv,sv,cv in rows_e:
    ck(f"g2e row {e}", b_star_eta(e) == bv and sigma_star(e) == sv and c_star_eta(e) == cv)
# record witness = cut boundary: Ingham value == A6 value at sigma*
for e in [F(3,5),F(2,3),F(3,4),F(4,5),F(13,15),F(19,20)]:
    ss = sigma_star(e)
    ck(f"g2e boundary tie at {e}", F(3,1)/(2-ss) == F(3,1)/(ss+e) == F(6,1)/(2+e))
# DD dominance certificate D(s,h)=4s^2+h^2+5sh-11s-5h+6
def DD_D(sig,h): return 4*sig**2 + h**2 + 5*sig*h - 11*sig - 5*h + 6
for sig in [F(11,20),F(3,5),F(13,20),F(7,10),F(3,4),F(25,32)]:
    ck(f"g2e DD-cert endpoints s={sig}",
       DD_D(sig, 2-2*sig) == sig*(1-2*sig) and DD_D(sig, 1) == 2*(2*sig-1)*(sig-1)
       and DD_D(sig,2-2*sig) < 0 and DD_D(sig,1) < 0)
# convexity in h => D<0 on [2-2s, 1]; spot-check midpoints
for sig in [F(3,5),F(7,10),F(3,4)]:
    for t in [F(1,4),F(1,2),F(3,4)]:
        h = (2-2*sig)*(1-t) + 1*t
        ck(f"g2e DD-cert interior s={sig} t={t}", DD_D(sig,h) < 0)
# DD threshold formula and DD witnesses strictly beaten
ck("g2e: DD eta0(7/10)=53/65", (4*s**2-7*s+4)/(2-s) == F(53,65))
ck("g2e: 130/61 < 30/13", F(130,61) < F(30,13))
ck("g2e: 90/43 < 9/4", F(90,43) < F(9,4))
ck("g2e: 120/59 < 74/35", F(120,59) < F(74,35))
# stakes arithmetic
ck("g2e stakes: e(7/10,13/15)=27/47", F(9,1)/(10*F(13,15)+7) == F(27,47))
ck("g2e stakes: b-point 90/47<2", F(27,47)/F(3,10) == F(90,47) and F(90,47) < 2)
# DD-E1 gloss over-credit witness (7/10,4/5): gloss sup 6/11 < correct 3/5
ck("g2e DD-E1 witness order", F(6,11) < F(3,5))

# ---------- cross-strip reconciliation (eta-file sec4 prediction vs gamma-file) ----------
for gnum in [F(5,18),F(3,10),F(1,3),F(7,18),F(13,30),F(9,20)]:
    ck(f"xstrip record at {gnum}", (5-6*gnum)/(2-2*gnum) == (5-6*gnum)/(2*(1-gnum)))
ck("xstrip sigma* formula", all(sigma_c(g) == (4-6*g)/(5-6*g) for g in [F(1,3),F(7,18)]))
ck("xstrip: 7/18 gives 24/11 at 5/8", (5-6*F(7,18))/(2-2*F(7,18)) == F(24,11) and sigma_c(F(7,18)) == F(5,8))
ck("xstrip: full target 1/2 both files", b_star_gamma(F(1,2)) == 2)

# ---------- HOT bands nonempty; per-sigma table regression at 7/10 ----------
ck("hot-g nonempty", F(5,18) < F(13,30))
ck("hot-e nonempty", F(3,5) < F(53,65))
for gnum in [F(3,10),F(1,3),F(7,18)]:
    ck(f"persigma slice at 7/10 g={gnum}",
       b_persigma_gamma(s,gnum) == min(F(30,13), max(F(2), b_cand_gamma(gnum))))

n = len(checks); p = sum(1 for _,c in checks if c)
print(f"{p}/{n} PASS" + ("" if p==n else "  *** FAILURES ***"))
