#!/usr/bin/env python3
"""Size the product-vs-joint census defect at the Fermat fingerprint class and
verify the identities that DO survive:
  (a) E_c[s^joint] = 2 over odd classes (mean preserved);
  (b) per-prime marginals: E[s^joint | c mod p] = 2*sigma_p (tower property);
  (c) joint value at c == 0 mod {3,5,17,257} (the 65535 | m fingerprint class)
      vs the banked product display, exact rationals;
  (d) both exponent grids reproduce the joint value (restriction-neutrality).
"""
from fractions import Fraction
from math import lcm
from sympy import n_order

S = [3, 5, 17, 257]
D = 1
for p in S: D = lcm(D, n_order(2, p))
print(f"S = {S}, orders = {[n_order(2,p) for p in S]}, joint period D = {D}")

pw = {p: [pow(2, u, p) for u in range(D)] for p in S}

def joint_factor(c_res):
    tot = Fraction(0)
    for u in range(D):
        for w in range(D):
            v = Fraction(1)
            for p in S:
                if (c_res[p] - pw[p][u] - pw[p][w]) % p == 0:
                    v = Fraction(0); break
                v *= Fraction(p, p-1)
            tot += v
    return tot / (D*D)

def sigma(p, r):
    d = n_order(2, p)
    nu = sum(1 for u in range(d) for w in range(d)
             if (pow(2,u,p)+pow(2,w,p)-r) % p == 0)
    return Fraction(p, p-1) * (1 - Fraction(nu, d*d))

# (c) fingerprint class c == 0 mod all p in S
c0 = {p: 0 for p in S}
j0 = joint_factor(c0)
pr0 = Fraction(1)
for p in S: pr0 *= sigma(p, 0)
print(f"\nFingerprint class (65535 | N): joint = {float(j0):.6f}  product(banked) = {float(pr0):.6f}"
      f"  ratio = {float(j0/pr0):.4f}")

# closed form check: p in S kills cell iff v2(a-b) = k_p (k = 0,1,2,3); disjoint events
# P(no kill) = 1 - (1/2 + 1/4 + 1/8 + 1/16) = 1/16; factor = prod p/(p-1) * 1/16
cf = Fraction(1, 16)
for p in S: cf *= Fraction(p, p-1)
print(f"closed form (disjoint v2-rungs): {float(cf):.6f}  matches joint: {cf == j0}")

# (a) mean over classes: E_c[joint] should be 1 (before the 2-adic factor 2)
# use CRT: average over all residue combos
tot = Fraction(0); cnt = 0
import itertools
for combo in itertools.product(*[range(p) for p in S]):
    c = dict(zip(S, combo))
    tot += joint_factor(c); cnt += 1
print(f"\n(a) E_c[joint] = {float(tot/cnt):.9f} (should be 1.0 exactly: {tot/cnt == 1})")

# (b) marginal at p=3: E[joint | c3] vs sigma_3(c3)
for c3 in range(3):
    tot = Fraction(0); cnt = 0
    for combo in itertools.product(*[range(p) for p in S if p != 3]):
        c = dict(zip([p for p in S if p != 3], combo)); c[3] = c3
        tot += joint_factor(c); cnt += 1
    m = tot/cnt
    print(f"(b) E[joint | c mod 3 = {c3}] = {float(m):.6f}  sigma_3 = {float(sigma(3,c3)):.6f}  match: {m == sigma(3,c3)}")

# (d) both grids at the fingerprint class
def interval_factor(I):
    lo, hi = I; n = hi-lo+1
    tot = Fraction(0)
    for a in range(lo, hi+1):
        for b in range(lo, hi+1):
            v = Fraction(1)
            for p in S:
                if (0 - pow(2,a,p) - pow(2,b,p)) % p == 0:
                    v = Fraction(0); break
                v *= Fraction(p, p-1)
            tot += v
    return tot/(n*n)
for I in [(2,168),(54,168)]:
    f = interval_factor(I)
    print(f"(d) interval {I}: {float(f):.6f}  (joint truth {float(j0):.6f}, |diff| = {float(abs(f-j0)):.2e})")
