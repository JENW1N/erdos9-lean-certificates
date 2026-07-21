#!/usr/bin/env python3
"""R1 stage 1: order scan over S = {odd p <= 3000}, rung classification,
exact per-prime census tables (nu_p, sigma_p), collision probs P_p, products.
Exact integer/rational arithmetic for the headline constants."""
import numpy as np
from fractions import Fraction
import json, sys

def primes_upto(n):
    sieve = np.ones(n+1, dtype=bool); sieve[:2] = False
    for i in range(2, int(n**0.5)+1):
        if sieve[i]: sieve[i*i::i] = False
    return np.nonzero(sieve)[0].tolist()

def ord2(p):
    d, x = 1, 2 % p
    while x != 1:
        x = (x*2) % p; d += 1
    return d

S = [p for p in primes_upto(3000) if p % 2 == 1]
assert len(S) == 429, len(S)

info = {}
for p in S:
    d = ord2(p)
    e = (d & -d).bit_length() - 1  # v2(d)
    m = d >> e
    info[p] = dict(d=d, e=e, m=m)

# rung primes: pure 2-power order (m==1, d>=2)
rung = sorted([p for p in S if info[p]['m'] == 1 and info[p]['d'] >= 2])
print("RUNG PRIMES in S (pure 2-power order):", [(p, info[p]['d']) for p in rung])
print("max v2(d_p) over S:", max(info[p]['e'] for p in S),
      " attained at:", [p for p in S if info[p]['e'] == max(info[q]['e'] for q in S)])
# check 65537
d65537 = ord2(65537)
print("65537: ord =", d65537, "(rung", (d65537.bit_length()-1)-1, "— out-prime, >3000)")
# -1 in <2> iff d even; verify rung-kill characterization for every p in S
for p in S:
    d = info[p]['d']
    if d % 2 == 0:
        assert pow(2, d//2, p) == p-1, p  # unique element of order 2 is -1
# top partial-rung occupants (even order, not pure 2-power), sorted by kill prob 1/d
partial = sorted([p for p in S if info[p]['d'] % 2 == 0 and info[p]['m'] > 1],
                 key=lambda p: info[p]['d'])[:12]
print("top partial-rung primes (p, d, rung=e-1, occupancy 1/m):",
      [(p, info[p]['d'], info[p]['e']-1, f"1/{info[p]['m']}") for p in partial])
odd_ord = sum(1 for p in S if info[p]['d'] % 2 == 1)
print("primes with odd order (never divide 2^u+2^w):", odd_ord, "of", len(S))

# exact per-prime census: nu_p(r) = #{(i,j) in orbit^2 : 2^i+2^j == r}
nu_max = {}
sigma_min = {}
sigma_max = {}
P_coll = {}          # sum_r f_p(r)^2  (cell-collision prob)
sig_tables = {}
for p in S:
    d = info[p]['d']
    orb = np.empty(d, dtype=np.int64); x = 1
    for i in range(d): orb[i] = x; x = (x*2) % p
    sums = (orb[:, None] + orb[None, :]) % p
    nu = np.bincount(sums.ravel(), minlength=p).astype(np.int64)
    assert nu.sum() == d*d
    f = nu / (d*d)
    sig = (1.0 - f) * p/(p-1)
    # exact mean check: E_r[sigma_p] = 1
    assert abs(sig.mean() - 1.0) < 1e-12, p
    sig_tables[p] = sig
    nu_max[p] = int(nu.max())
    sigma_min[p] = sig.min(); sigma_max[p] = sig.max()
    P_coll[p] = float((f*f).sum())

worst = sorted(S, key=lambda p: sigma_min[p])[:10]
print("worst per-prime minima (p,d,min sigma):",
      [(p, info[p]['d'], round(sigma_min[p], 4)) for p in worst])

# exact rational headline constants
R = [3, 5, 17, 257, 641]
prodR = Fraction(1)
for p in R: prodR *= Fraction(p, p-1)
prod4 = Fraction(1)
for p in [3,5,17,257]: prod4 *= Fraction(p, p-1)
true4 = Fraction(1,16) * prod4
banked4 = Fraction(1)
for p,d in [(3,2),(5,4),(17,8),(257,16)]:
    banked4 *= (1 - Fraction(1,d)) * Fraction(p, p-1)
print("four-Fermat: true joint factor =", true4, "=", float(true4))
print("four-Fermat: banked product    =", banked4, "=", float(banked4))
print("ratio banked/true =", banked4/true4, "=", float(banked4/true4))
# five-prime (adding 641 at class 0): P(no kill)=1-(1/2+1/4+1/8+1/16+1/64)=3/64
true5 = Fraction(3,64) * prodR
banked5 = banked4 * (1 - Fraction(1,64)) * Fraction(641,640)
print("five-prime (65535*641 | c): true =", float(true5), " banked =", float(banked5),
      " ratio =", float(banked5/true5))
print("prod_R p/(p-1) =", prodR, "=", float(prodR))

prodS = 1.0
for p in S: prodS *= p/(p-1)
prodG = prodS / float(prodR)
print("prod_S p/(p-1) =", prodS, "  prod_G (S\\R) =", prodG)

# A_S and singles sum for the E[s^2] bound
A_S = 1.0; singles = 0.0
for p in S:
    A_S *= p*(p-2)/((p-1)**2)
    singles += P_coll[p] / (p-2)
print("A_S =", A_S, " singles sum c_p P_p =", singles)
print("largest c_p*P_p:", sorted([(round(P_coll[p]/(p-2),4), p) for p in S], reverse=True)[:8])

# div-1536 sub-pool and the V_out cost of pushing the rest out
S1536 = [p for p in S if 1536 % info[p]['d'] == 0]
print("S_1536 pool (d | 1536):", [(p, info[p]['d']) for p in S1536])
# V_out increment: primes q in S \ S1536: c_q * P_q with P_q = collision prob of s_ab mod q
# CONSTANTS uses P_q = E(<2>)/d^4 (energy) = our P_coll
Vinc = sum(P_coll[q]/(q-2) for q in S if q not in S1536)
print("V_out increment if S -> S_1536 (sum c_q P_q over expelled q):", Vinc,
      " vs banked V_out 6.25e-4")

np.savez("r1_stage1.npz",
         S=np.array(S),
         d=np.array([info[p]['d'] for p in S]),
         sig_min=np.array([sigma_min[p] for p in S]),
         sig_max=np.array([sigma_max[p] for p in S]),
         Pcoll=np.array([P_coll[p] for p in S]))
# save sigma tables for stages 3-4
np.savez("r1_sigma_tables.npz", **{str(p): sig_tables[p] for p in S})
print("saved.")
