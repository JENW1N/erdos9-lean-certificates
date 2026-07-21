"""FABLE_G1R2 gamma-axis: exact-fraction joint optimization.

Framework (all exponents in X; N=X^nu, V=N^sigma; interval/Q_I: Q_I^{1/2}=X^{1/2}).
Zero-detection splits the value-selected detector at cutoff Y=X^ell.
 * class-II (I4): e_II(ell) = 1 - 2*ell*(2s-1)                         [decreasing]
 * class-I  block, k-th power collapsed to length-exponent p (=k*nu*...,
   free via powers), premise (I5-gamma) on the block gives two terms:
       A = 2*p*(1-s)                          (M^2/W^2)               [inc in p]
       B = ( p*(1-2s) + 1/2 ) / gamma         ((M Q^{1/2}/W^2)^{1/g}) [dec in p]
 * I3 route furnishes the ambient A'=2p(1-s), B'=1+p(1-2s) -> b=2 at p=1.

We minimise, over p>=0, the max(A,B,e_II).  Since A increases and B,e_II
decrease, the optimum is A=(binding decreasing branch).  For gamma<=1/2 the
B-branch is the binding one (B>=e_II at the crossing), giving the closed form
below; at gamma=1/2 it is a triple point A=B=e_II.
"""
from fractions import Fraction as F

BASE = F(30,13)      # incumbent baseline route on the strip
SREF = F(7,10)       # strip worst point (Guth-Maynard reference)
STOP = F(25,32)      # ambient b=2 takes over above here

def D(s, g):
    # denominator of the premise route: b_prem = 1/D
    return 2*s - 1 + 2*g*(1-s)

def b_prem(s, g):
    return 1/D(s, g)

def ell_opt(s, g):
    # A=B crossing:  p = 1 / (2*D)
    return F(1,2)/D(s, g)

def E_prem(s, g):
    # X-exponent at optimum = A = 2*p*(1-s)
    p = ell_opt(s, g)
    return 2*p*(1-s)

def b_blind(s, g):
    return min(BASE, b_prem(s, g))

def eII_at_opt(s, g):
    p = ell_opt(s, g)
    return 1 - 2*p*(2*s-1)

def A_at_opt(s, g):
    p = ell_opt(s, g)
    return 2*p*(1-s)

def sigma_cross(g):
    # sigma where b_prem = 30/13  (extent of improvement over baseline)
    # 2s-1+2g(1-s) = 13/30  ->  s(2-2g) = 13/30 + 1 - 2g
    return (F(13,30) + 1 - 2*g) / (2 - 2*g)

# strip record: worst (largest-b) point of strip is left endpoint s=7/10
def bstar(g):
    return min(BASE, b_prem(SREF, g))

# ---- checks ----------------------------------------------------------
print("== consistency: E_prem == b_prem*(1-s) ==")
for s,g in [(F(7,10),F(1,2)),(F(3,4),F(1,4)),(F(25,32),F(1,3))]:
    assert E_prem(s,g) == b_prem(s,g)*(1-s)
    # verify optimum branches equal A=B, and e_II<=A for g<=1/2
    p = ell_opt(s,g)
    A = 2*p*(1-s)
    B = (p*(1-2*s)+F(1,2))/g
    assert A == B, (s,g,A,B)
    assert eII_at_opt(s,g) <= A
print("  ok: A=B at optimum, e_II<=A for gamma<=1/2, E=b(1-s)")

print("\n== b_prem closed form  b=1/(2s-1+2g(1-s)) ==")
print("  gamma->0 :  b_prem(s) = 1/(2s-1)   -> at 7/10 =", 1/(2*SREF-1))
print("  gamma=1/2:  b_prem(s) = 1/s        -> at 7/10 =", 1/SREF)

print("\n== strip record b*(gamma) = min(30/13, 5/(2+3g)) ==")
# 5/(2+3g): b_prem(7/10,g)=1/(2/5+3g/5)=5/(2+3g)
for g in [F(0),F(1,18),F(1,12),F(1,9),F(1,6),F(1,4),F(1,3),F(1,2)]:
    bp = b_prem(SREF,g)
    assert bp == F(5)/(2+3*g)
    print(f"  g={str(g):>5}  b_prem(7/10)={str(bp):>7} ~{float(bp):.4f}"
          f"  b*={str(bstar(g)):>6} ~{float(bstar(g)):.4f}"
          f"  sigma_cross={str(sigma_cross(g)):>7} ~{float(sigma_cross(g)):.4f}")

print("\n== thresholds ==")
# gamma0': first drops strictly below 30/13  ->  5/(2+3g)=30/13
g0 = (F(5)*F(13)/F(30) - 2)/3   # solve 5/(2+3g)=30/13
print("  gamma0' (b* leaves 30/13):", g0, "=", float(g0))
assert b_prem(SREF,g0)==BASE
# gamma where b*=2 first reached: 5/(2+3g)=2
g2 = (F(5,2)-2)/3
print("  gamma_2  (b*=2 reached)  :", g2, "=", float(g2))
assert b_prem(SREF,g2)==F(2)

print("\n== per-sigma b_blind(sigma,gamma) table ==")
sigmas=[F(11,20),F(3,5),F(13,20),F(7,10),F(3,4),F(25,32)]
for g in [F(1,18),F(1,6),F(1,3),F(1,2)]:
    row=[f"g={str(g)}"]
    for s in sigmas:
        row.append(f"{str(b_blind(s,g)):>7}")
    print("  "+" ".join(row))
print("  sigma order:", [str(s) for s in sigmas])

print("\n== sanity ties ==")
print("  b*(0)      =", bstar(F(0)), "(recovers 30/13)")
print("  b*(1/2)    =", bstar(F(1,2)), "~", float(bstar(F(1,2))))
print("  b_prem(7/10,1/2)=1/s=10/7 :", b_prem(SREF,F(1,2))==F(10,7))
