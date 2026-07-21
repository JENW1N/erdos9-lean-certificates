#!/usr/bin/env python3
"""
Does the conditional-mean product formula E_{(a,b)}[prod_p (p/(p-1)) 1[p !| c - h_ab]]
= prod_p sigma_p(c) hold EXACTLY on the joint orbit, even when the d_p are not
coprime (e.g. d_3 = 2, d_5 = 4)?  This is CONSTANTS 2.1's display
E_N[M|c] = Abar^2 * s_S(c) * (1+o(1)), s_S = 2 * prod sigma_p.
We compute the exact joint-orbit average and compare, for S = {3,5}, {3,5,7},
{3,5,17}, {5,17,257}; then the same from BOTH exponent intervals (full/shifted)
to see whether any discrepancy is a grid artifact or a banked-formula issue.
"""
from math import lcm
from itertools import product as iproduct
from sympy import n_order
from fractions import Fraction

def ord2(p): return n_order(2,p)

def exact_joint(S, c_res):
    """E_{(u,w) mod D}[prod 1[p !| c - (2^u+2^w)] * p/(p-1)], exact fraction."""
    D = 1
    for p in S: D = lcm(D, ord2(p))
    tot = Fraction(0)
    for u in range(D):
        for w in range(D):
            val = Fraction(1)
            for p in S:
                h = (pow(2,u,p) + pow(2,w,p)) % p
                if (c_res[p] - h) % p == 0:
                    val = Fraction(0); break
                val *= Fraction(p, p-1)
            tot += val
    return tot / (D*D)

def sigma_p(p, r):
    d = ord2(p)
    nu = 0
    for u in range(d):
        for w in range(d):
            if (pow(2,u,p)+pow(2,w,p)) % p == r % p: nu += 1
    return Fraction(p,p-1) * (1 - Fraction(nu, d*d))

def interval_avg(S, c_res, I):
    lo, hi = I
    n = hi - lo + 1
    tot = Fraction(0)
    for a in range(lo, hi+1):
        for b in range(lo, hi+1):
            val = Fraction(1)
            for p in S:
                h = (pow(2,a,p)+pow(2,b,p)) % p
                if (c_res[p]-h) % p == 0:
                    val = Fraction(0); break
                val *= Fraction(p,p-1)
            tot += val
    return tot / (n*n)

tests = [([3,5], "d=2,4 NOT coprime"),
         ([3,7], "d=2,3 coprime"),
         ([3,5,7], "mixed"),
         ([5,17], "d=4,8 not coprime"),
         ([3,5,17], "Fermat trio")]

print("=== exact joint-orbit average vs product formula ===")
for S, note in tests:
    worst = Fraction(0); worst_c = None
    # scan all joint classes
    from sympy import prod as sprod
    mods = 1
    for p in S: mods *= p
    for c in range(mods):
        c_res = {p: c % p for p in S}
        ej = exact_joint(S, c_res)
        pf = Fraction(1)
        for p in S: pf *= sigma_p(p, c_res[p])
        if abs(ej - pf) > worst: worst, worst_c = abs(ej-pf), (c, ej, pf)
    print(f"S={S} ({note}): max |joint - product| = {float(worst):.6f}"
          + (f"  at c={worst_c[0]}: joint={float(worst_c[1]):.6f} product={float(worst_c[2]):.6f}" if worst>0 else "  EXACT MATCH"))

print()
print("=== interval averages (both grids) vs joint-orbit exact, S={3,5} worst class ===")
S = [3,5]
for c in range(15):
    c_res = {p: c % p for p in S}
    ej = exact_joint(S, c_res)
    pf = sigma_p(3,c_res[3])*sigma_p(5,c_res[5])
    if abs(ej-pf) > Fraction(1,100):
        fa = interval_avg(S, c_res, (2,168))
        ea = interval_avg(S, c_res, (54,168))
        print(f"  c={c:2d}: joint-orbit={float(ej):.6f} product={float(pf):.6f} "
              f"I_full={float(fa):.6f} I_eps={float(ea):.6f}")
