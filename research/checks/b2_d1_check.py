#!/usr/bin/env python3
"""B2 D1-closure audit: exact computation of D1(d,W) for d=16..22, W=3,15.

Setup (audited P5 kernel / CB-42):
  m = d-2; coordinates a in {1..m}; iota(x) = 2^{d-1} + 1 + sum_{a in supp(x)} 2^a
  (bit j of the integer mask x, j=0..m-1, is exponent a=j+1, so iota = 2^{d-1}+1+2*mask).
  nu(x) = (log iota)/2 * 1_prime;  beta_W(x) = (W/phi(W)) * 1_{gcd(iota,W)=1};  g = nu - beta.
  Central layers K_m = {k : |k - m/2| <= L_m},  L_m = sqrt(eta0 * m * ln m), eta0 = 0.17.
  D1(d,W) = 2^{-m} * sum_{x: popcount(x)=k in K_m} (m-k-1)
            * sum_{ordered (a,c): c in supp(x), a notin supp(x)} g(x) g(x - e_c + e_a).
Checks:
  (i)   D1/m^3 bounded across d (m^3-scale behavior);
  (ii)  |D1| <= majorant M1 = m * sum_(a,c) A(a,c), A(a,c) = 2^{-m} sum |g g(T x)| (no layer cut);
  (iii) per-shift sanity: A(a,c) / (1 + H/phi(H)) bounded (empirical C_W), H = |2^a - 2^c|;
  (iv)  exact identity sum_{a!=c} H/phi(H) = 4 sum_{t=1}^{m-1} (m-t)(2^t-1)/phi(2^t-1);
  (v)   F-NORM sanity: E|g|^2 / m bounded.
"""
import numpy as np
from math import gcd, log, sqrt
from fractions import Fraction

ETA0 = 0.17
DMIN, DMAX = 16, 22
WS = [3, 15]

# ---------- primes up to 2^DMAX ----------
N = 1 << DMAX
sieve = np.ones(N + 1, dtype=bool)
sieve[:2] = False
for p in range(2, int(N**0.5) + 1):
    if sieve[p]:
        sieve[p*p::p] = False

def phi(n):
    out, nn = 1, n
    p = 2
    while p * p <= nn:
        if nn % p == 0:
            e = 0
            while nn % p == 0:
                nn //= p; e += 1
            out *= (p - 1) * p**(e - 1)
        p += 1
    if nn > 1:
        out *= nn - 1
    return out

def popcount(a):
    if hasattr(np, "bitwise_count"):
        return np.bitwise_count(a).astype(np.int64)
    r = np.zeros_like(a)
    for j in range(64):
        m = np.int64(1) << j
        if (1 << j) > a.max(): break
        r += (a >> j) & 1
    return r

def euler_phi_ratio(H):          # H/phi(H) exactly
    return Fraction(H, phi(H))

print(f"{'d':>3} {'m':>3} {'W':>3} {'|K_m|':>5} {'E|g|^2/m':>9} {'D1':>14} {'D1/m^3':>10} "
      f"{'M1/m^3':>9} {'maxA/(1+H/phiH)':>16} {'id(iv)':>7}")

for d in range(DMIN, DMAX + 1):
    m = d - 2
    Ncube = 1 << m
    idx = np.arange(Ncube, dtype=np.int64)
    iota = (1 << (d - 1)) + 1 + 2 * idx          # odd, in [2^{d-1}+1, 2^d-1]
    isp = sieve[iota]
    k = popcount(idx)
    Lm = sqrt(ETA0 * m * log(m))
    central = np.abs(k - m / 2.0) <= Lm
    Km = sorted(set(k[central].tolist()))
    nu = np.where(isp, np.log(iota.astype(np.float64)) / 2.0, 0.0)

    # exact identity (iv), W-independent
    lhs = Fraction(0)
    for a in range(1, m + 1):
        for c in range(1, m + 1):
            if a != c:
                lhs += euler_phi_ratio(abs((1 << a) - (1 << c)))
    rhs = 4 * sum(Fraction((m - t) * ((1 << t) - 1), phi((1 << t) - 1))
                  for t in range(1, m))
    id_ok = (lhs == rhs)

    for W in WS:
        BW = W / phi(W)
        cop = np.array([gcd(r, W) == 1 for r in range(W)])[iota % W]
        beta = np.where(cop, BW, 0.0)
        g = nu - beta
        Eg2 = float(np.sum(g * g)) / Ncube
        wt = np.where(central, (m - k - 1).astype(np.float64), 0.0)

        D1 = 0.0
        M1 = 0.0
        maxratio = 0.0
        for jc in range(m):
            for ja in range(m):
                if ja == jc: continue
                sel = ((idx >> jc) & 1 == 1) & ((idx >> ja) & 1 == 0)
                xs = idx[sel]
                xp = xs - (np.int64(1) << jc) + (np.int64(1) << ja)
                prod = g[xs] * g[xp]
                D1 += float(np.sum(wt[xs] * prod))
                A = float(np.sum(np.abs(prod))) / Ncube
                M1 += A
                H = abs((1 << (ja + 1)) - (1 << (jc + 1)))
                maxratio = max(maxratio, A / (1.0 + H / phi(H)))
        D1 /= Ncube
        M1 *= m
        print(f"{d:>3} {m:>3} {W:>3} {len(Km):>5} {Eg2/m:>9.4f} {D1:>14.4f} {D1/m**3:>10.5f} "
              f"{M1/m**3:>9.4f} {maxratio:>16.4f} {str(id_ok):>7}")
