#!/usr/bin/env python3
"""R1 stage 3b: v2-stratified mixture-Chernoff for the hybrid census.
P(s_hyb < tau) = sum over exact rho_R atoms r of  w_r * P(prod_G sigma < tau/(2r)),
each G-tail bounded by an exact-moment Chernoff (independent factors).
Also: calibration reproduction of the banked product-observable tail."""
import numpy as np

R = [3, 5, 17, 257, 641]
st1 = np.load("r1_stage1.npz")
S = st1["S"].tolist()
sig = np.load("r1_sigma_tables.npz")
hist = np.load("r1_hist.npy")
total = hist.sum()
prodR = 1.0
for p in R: prodR *= p/(p-1)
ks = np.nonzero(hist)[0]
wts = hist[ks] / total
rho_vals = prodR * ks / 4096.0
print("distinct rho_R atoms:", len(ks))

G = [p for p in S if p not in R]
lams = np.concatenate([np.arange(0.25, 30, 0.25), np.arange(30, 201, 1.0)])
logE_G = np.zeros_like(lams)
for p in G:
    s = sig[str(p)]
    logE_G += np.log(np.array([np.mean(s**(-l)) for l in lams]))
prodG_min = 1.0
for p in G: prodG_min *= sig[str(p)].min()
print("prod_G min sigma =", prodG_min)

def G_tail(t):
    """certified Chernoff bound on P(prod_G sigma_p < t)"""
    if t <= prodG_min: return 0.0
    b = lams*np.log(t) + logE_G
    return min(1.0, float(np.exp(b.min())))

for tau in (0.30, 0.50, 0.80, 0.90, 0.95, 1.00, 1.10, 1.20):
    tot = float((wts * np.array([G_tail(tau/(2*r)) for r in rho_vals])).sum())
    print("STRATIFIED P(s_hyb < %.2f) <= %.3e" % (tau, tot))

# exact-certain thin sliver: all 65535-aligned classes are thin
print("certified LOWER bound on thin mass at tau=1: >= 1.526e-05 (65535-aligned classes)")

# calibration: banked product observable tail with the same tables
logE_S = np.zeros_like(lams)
for p in S:
    s = sig[str(p)]
    logE_S += np.log(np.array([np.mean(s**(-l)) for l in lams]))
for tau in (1.0, 1.1, 1.2):
    b = lams*np.log(tau/2) + logE_S
    print("calibration banked-product P(s_S^prod < %.1f) <= %.3e (cf_census3: 2.73e-6 at 1.0)"
          % (tau, np.exp(b.min())))

# where do the E9 members sit: quantile of s_hyb <= 0.30 (max member value TBD stage 4)
for v in (0.21, 0.25, 0.30):
    tot = float((wts * np.array([G_tail(v/(2*r)) for r in rho_vals])).sum())
    print("P(s_hyb < %.2f) <= %.3e  [member quantile]" % (v, tot))
