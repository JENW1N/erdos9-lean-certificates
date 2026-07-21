from fractions import Fraction as F

BASE = F(30, 13)  # incumbent family record b

# ---- premise I5-eta on a block at effective length exponent p = k*nu (>=1) ----
# M = X^p, V = M^sigma = X^{p*sigma}, Q_I = X^1
# term A  = M^2/V^2          -> X-exp  a(p,s)   = 2*p*(1-s)
# term B  = M^{3-eta}*Q_I/V^4 -> X-exp b_(p,s) = 1 + p*(3-eta-4s)
def expA(p, s):        return 2*p*(1-s)
def expB(p, s, eta):   return 1 + p*(3-eta-4*s)
def expC(y, s):        return 1 - 2*y*(2*s-1)   # class-II (I4)

# Detection constraint: effective length >= X  => p >= 1.
# Coefficient of p in B is (3-eta-4s).
#   * if 3-eta-4s < 0  (s > (3-eta)/4): B decreasing, A increasing -> balance
#       p* = 1/(eta+2s-1); valid when p*>=1 i.e. s <= 1-eta/2.
#       E = A(p*) = 2(1-s)/(eta+2s-1);  b = E/(1-s) = 2/(2s-1+eta)
#   * if 3-eta-4s >= 0 (s <= (3-eta)/4): both increase -> p=1
#       E = max(2(1-s), 1+(3-eta-4s)) = 4-eta-4s ; b = (4-eta-4s)/(1-s)

def b_eta(s, eta):
    thresh = F(3-eta*0,1)  # placeholder
    cut = (3 - eta) / F(4)
    if s <= cut:
        E = 4 - eta - 4*s          # term B at p=1 dominates
        return E/(1-s)
    else:
        return 2/(2*s - 1 + eta)   # balanced route, sigma-independent numerator

def b_blind(s, eta):
    return min(BASE, b_eta(s, eta))

# ---- strip record : sup over sigma in (1/2, 25/32) ----
# b_eta is largest as sigma->1/2+ : branch1 -> (4-eta-2)/(1/2)=4-2eta.
# => b*(eta) = min(30/13, 4-2eta), binding sigma*->1/2+.
def bstar(eta):
    return min(BASE, 4 - 2*eta)

def sanity_sup(eta):
    # numeric check that sup_sigma b_eta -> 4-2eta near 1/2
    best = F(0)
    n = 2000
    lo, hi = F(1,2), F(25,32)
    for i in range(1, n):
        s = lo + (hi-lo)*F(i, n)
        best = max(best, b_eta(s, eta))
    return best

# ---- thresholds ----
# eta0' : first eta with 4-2eta < 30/13  => 4-2eta=30/13 -> eta=11/13
eta0 = (4 - BASE)/2                      # = 11/13
# b*=2 : 4-2eta=2 -> eta=1
eta_b2 = (4 - F(2))/2                     # = 1

print("eta0' (drop below 30/13) =", eta0, float(eta0))
print("b*=2 reached at eta      =", eta_b2)

print("\n-- milestones --")
for e in [F(2,3), F(4,5), F(13,15)]:
    print(f"b*({e}) =", bstar(e), float(bstar(e)))

print("\n-- ties --")
print("eta->0  b* =", bstar(F(0)), " (expect 30/13)")
print("eta=1   b* =", bstar(F(1)), " (expect 2)")

print("\n-- strip record table (>=7 rational eta) --")
for e in [F(0), F(1,3), F(1,2), F(2,3), F(11,13), F(4,5), F(13,15), F(9,10), F(12,13), F(1)]:
    bs = bstar(e)
    chk = sanity_sup(e)
    print(f"eta={str(e):7s} b*={str(bs):8s} ({float(bs):.5f})  supcheck~{float(chk):.4f}")

print("\n-- per-sigma b_blind spot checks at a few sigma, eta=13/15 --")
e = F(13,15)
for s in [F(11,20), F(3,5), F(7,10), F(3,4), F(25,32)]:
    print(f"sigma={s}  b_eta={b_eta(s,e)} ({float(b_eta(s,e)):.4f})  b_blind={b_blind(s,e)} ({float(b_blind(s,e)):.4f})")
