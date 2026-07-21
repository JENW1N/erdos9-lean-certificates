#!/usr/bin/env python3
"""
G1R2 fail-closed comparator — THRESHOLD-BY-THRESHOLD, exact Fractions.
Independent instrument (no code shared with g1r2_gamma.py / g1r2_eta.py / any vault script).

Compares the two blind G1R2 legs' RECORD-level objects against the corrected
conversion pair (FABLE_CONVERSION_GATES_VERDICT §3):
  gamma-record: 30/13 (g<=5/18); (5-6g)/(2(1-g)) on (5/18,1/2); 2 at 1/2;
                binding sigma_c(g) = (4-6g)/(5-6g)
  eta-record:   30/13 (e<=3/5); 6/(2+e) on (3/5,1); 2 at 1; binding sigma*(e) = 1 - e/2
"""
from fractions import Fraction as F

PASS = []
FAIL = []
def chk(name, got, want):
    ok = (got == want)
    (PASS if ok else FAIL).append((name, got, want))
    return ok
def diverge(name, blind, corrected):
    # record a certified divergence (we EXPECT these to differ)
    d = (blind != corrected)
    (PASS if d else FAIL).append((name+" [expect-diverge]", blind, corrected))
    return d

# ---------- corrected records ----------
def g_record(g):
    g = F(g)
    if g <= F(5,18): return F(30,13)
    if g <  F(1,2):  return (5-6*g)/(2*(1-g))
    return F(2)
def g_sigma(g):        # corrected binding locus
    g = F(g); return (4-6*g)/(5-6*g)
def e_record(e):
    e = F(e)
    if e <= F(3,5): return F(30,13)
    if e <  F(1):   return 6/(2+e)
    return F(2)
def e_sigma(e):
    e = F(e); return 1 - e/2

# ---------- blind G1R2 records ----------
def g_blind(g):
    g = F(g); return min(F(30,13), 5/(2+3*g))
def e_blind(e):
    e = F(e); return min(F(30,13), 4-2*e)
G_BLIND_SIGMA = F(7,10)     # frozen (file line 77)
# eta blind sigma* -> (1/2)+  (open, approached) -> represent as 1/2 boundary
E_BLIND_SIGMA = F(1,2)

print("="*70)
print("SELF-TEST: corrected records reproduce their own tie-points / milestones")
print("="*70)
# continuity / tie sanity of corrected forms
chk("g cont at 5/18", g_record(F(5,18)), F(30,13))
chk("g cont at 1/2 (limit form)", (5-6*F(1,2))/(2*(1-F(1,2))), F(2))
chk("g milestone 24/11 @ 7/18", g_record(F(7,18)), F(24,11))
chk("g sigma_c(5/18)=7/10", g_sigma(F(5,18)), F(7,10))
chk("g sigma_c(1/2)=1/2", g_sigma(F(1,2)), F(1,2))
chk("g sigma_c(1/3)=2/3", g_sigma(F(1,3)), F(2,3))
chk("e cont at 3/5", e_record(F(3,5)), F(30,13))
chk("e milestone 9/4 @ 2/3", e_record(F(2,3)), F(9,4))
chk("e milestone 15/7 @ 4/5", e_record(F(4,5)), F(15,7))
chk("e milestone 90/43 @ 13/15", e_record(F(13,15)), F(90,43))
chk("e sigma*(2/3)=2/3", e_sigma(F(2,3)), F(2,3))
chk("e sigma*(4/5)=3/5", e_sigma(F(4,5)), F(3,5))
chk("e sigma*(1)=1/2", e_sigma(F(1)), F(1,2))
# identity: Ingham envelope 3/(2-sigma) at the corrected binding loci == record
def ingham(s): return 3/(2-F(s))
chk("Ingham 3/(2-s) @ sigma_c(g)=record  (g=1/3)", ingham(g_sigma(F(1,3))), g_record(F(1,3)))
chk("Ingham 3/(2-s) @ sigma_c(g)=record  (g=7/18)", ingham(g_sigma(F(7,18))), g_record(F(7,18)))
chk("Ingham 3/(2-s) @ sigma*(e)=record  (e=2/3)", ingham(e_sigma(F(2,3))), e_record(F(2,3)))
chk("Ingham 3/(2-s) @ sigma*(e)=record  (e=13/15)", ingham(e_sigma(F(13,15))), e_record(F(13,15)))
chk("Ingham 3/(2-s) @ 7/10 = 30/13 (the frozen slice)", ingham(F(7,10)), F(30,13))

print("="*70)
print("GAMMA LEG  vs corrected gamma-record")
print("="*70)
# (a) first knee gamma0
g_knee_blind = F(1,18)   # file: 5/(2+3g)=30/13
g_knee_corr  = F(5,18)
diverge("gamma first-knee (blind 1/18 vs corrected 5/18)", g_knee_blind, g_knee_corr)
# (b) binding sigma*
diverge("gamma binding-sigma (blind 7/10 frozen vs corrected sigma_c varies@g=1/3)",
        G_BLIND_SIGMA, g_sigma(F(1,3)))
# (c) record closed form on improving range — sample points
for g in [F(1,3), F(7,18), F(2,5), F(11,24)]:
    diverge(f"gamma record @ g={g}", g_blind(g), g_record(g))
# (d) b=2 point
g_b2_blind = F(1,6); g_b2_corr = F(1,2)
diverge("gamma b=2 point (blind 1/6 vs corrected 1/2)", g_b2_blind, g_b2_corr)
# (e) milestone 24/11 @ 7/18
diverge("gamma milestone @7/18 (blind 30/19 vs corrected 24/11)", g_blind(F(7,18)), F(24,11))
chk("  (blind value @7/18 is 30/19)", g_blind(F(7,18)), F(30,19))
# (f) AGREEMENTS that DO hold: gamma->0 baseline, and the 7/10 slice value at knee
chk("gamma->0 both give 30/13", g_blind(F(0)), g_record(F(0)))
chk("gamma both = 30/13 for g<=5/18? sample g=1/9 corrected", g_record(F(1,9)), F(30,13))
# note blind already dropped below 30/13 at g=1/9 (divergence in the (1/18,5/18) band)
diverge("gamma band (1/18,5/18): blind<30/13 while corrected=30/13 (g=1/9)",
        g_blind(F(1,9)), g_record(F(1,9)))

print("="*70)
print("ETA LEG  vs corrected eta-record  6/(2+e) at sigma*=1-e/2")
print("="*70)
# (a) first knee eta0
e_knee_blind = F(11,13); e_knee_corr = F(3,5)
diverge("eta first-knee (blind 11/13 vs corrected 3/5)", e_knee_blind, e_knee_corr)
# (b) binding sigma*
diverge("eta binding-sigma (blind 1/2+ vs corrected 1-e/2@e=2/3=2/3)",
        E_BLIND_SIGMA, e_sigma(F(2,3)))
# (c) record closed form — milestones
for e in [F(2,3), F(4,5), F(13,15)]:
    diverge(f"eta record @ e={e} (blind vs corrected)", e_blind(e), e_record(e))
chk("  eta blind @2/3 = 30/13", e_blind(F(2,3)), F(30,13))
chk("  eta blind @4/5 = 30/13", e_blind(F(4,5)), F(30,13))
chk("  eta blind @13/15 = 34/15", e_blind(F(13,15)), F(34,15))
# (d) closed form on improving range: 4-2e vs 6/(2+e)
diverge("eta record law (blind 4-2e vs corrected 6/(2+e)) @ e=9/10",
        4-2*F(9,10), 6/(2+F(9,10)))
# (e) b=2 endpoint agrees (e=1)
chk("eta b=2 endpoint e=1 agrees", e_blind(F(1)), F(2))
chk("eta e=1 corrected also 2", e_record(F(1)), F(2))
# (f) baseline agreement e<=3/5
chk("eta e->0 both 30/13", e_blind(F(0)), e_record(F(0)))
chk("eta both 30/13 at e=1/2", e_blind(F(1,2)), e_record(F(1,2)))
# blind extends the 30/13 plateau far past 3/5 (up to 11/13): divergence on (3/5,11/13)
diverge("eta band (3/5,11/13): blind=30/13 while corrected=6/(2+e)<30/13 (e=2/3)",
        e_blind(F(2,3)), e_record(F(2,3)))

print("="*70)
print("DIRECTION of divergence (blind - corrected), sign per sample")
print("="*70)
print("  gamma:")
for g in [F(1,9),F(5,18),F(3,10),F(1,3),F(7,18),F(2,5)]:
    d = g_blind(g)-g_record(g); s='+' if d>0 else ('0' if d==0 else '-')
    print(f"    g={str(g):>6}: blind={str(g_blind(g)):>7} corr={str(g_record(g)):>7} sign {s}")
print("  eta (first-retry eta UNDER-claimed; check G1R2 eta):")
for e in [F(2,3),F(4,5),F(13,15),F(9,10)]:
    d = e_blind(e)-e_record(e); s='+' if d>0 else ('0' if d==0 else '-')
    print(f"    e={str(e):>6}: blind={str(e_blind(e)):>7} corr={str(e_record(e)):>7} sign {s}")

print("="*70)
print(f"PASS {len(PASS)}   FAIL {len(FAIL)}")
print("="*70)
if FAIL:
    for n,g,w in FAIL:
        print(f"  FAIL {n}: got {g} want {w}")
else:
    print("ALL CHECKS + CERTIFIED DIVERGENCES CONSISTENT")
