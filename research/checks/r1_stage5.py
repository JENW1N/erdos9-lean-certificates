#!/usr/bin/env python3
"""R1 stage 5: honesty probes.
(a) exact pairwise coupling scan: E[X_p X_q] / (sigma_p sigma_q) over all class
    pairs, for every prime pair in S with gcd(d_p,d_q)>1 and lcm(d_p,d_q)<=768.
    Quantifies the residual G-G / G-R coupling left outside the R-joint.
(b) interval-vs-orbit verification of the corrected display on both grids."""
import numpy as np

st1 = np.load("r1_stage1.npz")
S = st1["S"].tolist(); dd = dict(zip(S, st1["d"].tolist()))
sig = np.load("r1_sigma_tables.npz")
R = [3, 5, 17, 257, 641]
from math import gcd

def pair_scan(p, q):
    L = dd[p]*dd[q]//gcd(dd[p], dd[q])
    pw_p = np.array([pow(2, u, p) for u in range(L)])
    pw_q = np.array([pow(2, u, q) for u in range(L)])
    hp = (pw_p[:, None] + pw_p[None, :]) % p
    hq = (pw_q[:, None] + pw_q[None, :]) % q
    J = np.zeros((p, q), dtype=np.int64)
    np.add.at(J, (hp.ravel(), hq.ravel()), 1)
    fp = np.bincount(hp.ravel(), minlength=p)/(L*L)
    fq = np.bincount(hq.ravel(), minlength=q)/(L*L)
    Pno = 1 - fp[:, None] - fq[None, :] + J/(L*L)
    w = (p/(p-1))*(q/(q-1))
    joint = w*Pno
    prod = np.outer(sig[str(p)], sig[str(q)])
    ratio = joint/prod
    return ratio.min(), ratio.max()

pairs = []
for i, p in enumerate(S):
    for q in S[i+1:]:
        if gcd(dd[p], dd[q]) > 1 and dd[p]*dd[q]//gcd(dd[p], dd[q]) <= 768 and p*q < 3*10**5:
            pairs.append((p, q))
print("pairs scanned:", len(pairs))
out = []
for p, q in pairs:
    mn, mx = pair_scan(p, q)
    out.append((max(mx-1, 1-mn), p, q, mn, mx))
out.sort(reverse=True)
print("top pairwise coupling deviations |ratio-1| (dev, p, q, min_ratio, max_ratio):")
for dev, p, q, mn, mx in out[:15]:
    tag = "R-R" if (p in R and q in R) else ("G-R" if (p in R or q in R) else "G-G")
    print("  %.4f  (%d,%d) [%s] d=(%d,%d)  ratio in [%.4f, %.4f]" % (dev, p, q, tag, dd[p], dd[q], mn, mx))
nonRR = [o for o in out if not (o[1] in R and o[2] in R)]
print("max deviation EXCLUDING R-R pairs (captured by rho_R):", "%.4f" % nonRR[0][0],
      "at", nonRR[0][1:3])
print("sum of max|log ratio| over non-R-R scanned pairs: %.4f"
      % sum(max(abs(np.log(o[3])), abs(np.log(o[4]))) for o in nonRR))

# (b) interval-vs-orbit: corrected display on both grids, fingerprint class
D = 64
def masks_for(p):
    pw = [pow(2, u, p) for u in range(D)]
    M = np.zeros((p, D, D), dtype=bool)
    for u in range(D):
        for w_ in range(D):
            M[(pw[u] + pw[w_]) % p, u, w_] = True
    return M
raw = {p: masks_for(p) for p in R}
prodR = 1.0
for p in R: prodR *= p/(p-1)
def rho_interval(c_res, lo, hi):
    idx = np.arange(lo, hi+1) % 64
    cover = np.zeros((D, D), dtype=bool)
    for p in R: cover |= raw[p][c_res[p]]
    sub = cover[np.ix_(idx, idx)]
    return prodR * (1 - sub.mean())
c_fp = {3:0, 5:0, 17:0, 257:0, 641:1}
cover = np.zeros((D, D), dtype=bool)
for p in R: cover |= raw[p][c_fp[p]]
exact = prodR * (1 - cover.mean())
full = rho_interval(c_fp, 2, 168)
eps  = rho_interval(c_fp, 54, 168)
print("fingerprint (641 not| c): exact orbit rho_R = %.6f ; I_full = %.6f (err %.1e) ; I_eps = %.6f (err %.1e)"
      % (exact, full, abs(full-exact), eps, abs(eps-exact)))
c_al = {3:0, 5:0, 17:1, 257:5, 641:7}
cover = np.zeros((D, D), dtype=bool)
for p in R: cover |= raw[p][c_al[p]]
exact2 = prodR * (1 - cover.mean())
print("(3,5)-aligned generic class: exact = %.6f ; I_full = %.6f ; I_eps = %.6f"
      % (exact2, rho_interval(c_al, 2, 168), rho_interval(c_al, 54, 168)))
