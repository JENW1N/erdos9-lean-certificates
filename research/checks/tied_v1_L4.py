"""Exact rational computation of L4 = A'eta*J_{4,w}(Z) - 2delta*H_4(Z), w = 2^{rho-1}eta,
to check: a := [Z^2]L4 odd; b := [Z^1]L4/2 has v2 = rho-2 (odd iff rho=2, even rho>=3);
c := [Z^3]L4/2 odd; [Z^k]L4 = 0 mod 4 for k>=4.  (v2 of a rational with odd denom = v2(num).)
"""
from fractions import Fraction

ORD = 14

def v2r(q):
    if q == 0:
        return 999
    n, d = q.numerator, q.denominator
    v = 0
    n = abs(n)
    while n % 2 == 0:
        n //= 2; v += 1
    while d % 2 == 0:
        d //= 2; v -= 1
    return v

def Hs_series(s):
    c = [Fraction(0)] * (ORD + 1)
    for k in range(3, ORD + 1):
        c[k] = Fraction((-1) ** (k + 1) * 2 ** ((k - 3) * s), k)
    return c

def binom(k, j):
    from math import comb
    return comb(k, j)

def J_series(s, w):
    """J_{s,w}(Z) = (H_s(Z) - H_s(Z-w))/w as poly in Z (exact, truncated at ORD)."""
    c = Hs_series(s)
    out = [Fraction(0)] * (ORD + 1)
    for k in range(3, ORD + 1):
        # (Z^k - (Z-w)^k)/w = -sum_{j=1}^{k} C(k,j) Z^{k-j} (-w)^j / w
        for j in range(1, k + 1):
            out[k - j] += -c[k] * binom(k, j) * Fraction((-w) ** j, w)
    return out

ok = True
for rho in range(2, 9):
    for eta in [1, -1, 3, 5, -7]:
        for Ap in [1, 3, 7, -5]:
            for delta in [1, -1, 3, 5]:
                w = 2 ** (rho - 1) * eta
                J = J_series(4, w)
                H4 = Hs_series(4)
                L = [Ap * eta * J[k] - 2 * delta * H4[k] for k in range(ORD + 1)]
                a_v = v2r(L[2]); b_v = v2r(L[1]); c_v = v2r(L[3])
                tail_ok = all(v2r(L[k]) >= 2 for k in range(4, ORD + 1))
                exp_b = rho - 1          # v2 of [Z^1] should be (rho-1)... check
                good = (a_v == 0) and (c_v == 1) and tail_ok and (b_v == rho - 1)
                if not good:
                    ok = False
                    print("MISMATCH", rho, eta, Ap, delta, "a_v", a_v, "b_v", b_v,
                          "(expected", rho - 1, ") c_v", c_v, "tail", tail_ok)
print("L4 structure check (a odd, v2([Z]L4)=rho-1 i.e. b=L[1]/2 has v2=rho-2, c odd, tail=0 mod 4):",
      "PASS" if ok else "FAIL")

# rho=1 case: L4 with odd shift w=eta: check L4' odd everywhere <=> [Z^1]L4 odd AND even-derivative...
# series congruence: L4 mod 2 should be Z^2+Z+const
print("rho=1: L4 mod 2 congruence check")
ok1 = True
for eta in [1, -1, 3, 5]:
    for Ap in [1, 3, 7]:
        for delta in [1, -1, 3]:
            J = J_series(4, eta)
            H4 = Hs_series(4)
            L = [Ap * eta * J[k] - 2 * delta * H4[k] for k in range(ORD + 1)]
            par = [v2r(L[k]) == 0 for k in range(ORD + 1)]  # odd coefficient?
            # want: [Z]=odd, [Z^2]=odd, [Z^k] even for k>=3
            good = par[1] and par[2] and not any(par[k] for k in range(3, ORD + 1))
            if not good:
                ok1 = False; print("  rho=1 MISMATCH", eta, Ap, delta,
                                   [k for k in range(ORD + 1) if par[k]])
print("  L4 = const + Z + Z^2 (mod 2)  =>  L4' odd everywhere:", "PASS" if ok1 else "FAIL")
