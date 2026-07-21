#!/usr/bin/env python3
"""R1 stage 3: consumer constants on the repaired census.
Hybrid observable s_hyb(c) = 2 * rho_R(c) * prod_{p in S\R} sigma_p(c_p):
independent factors across CRT coordinates -> exact Chernoff moments.
Certified pieces: mean=2 exact; sup bound for the TRUE joint; fat-mass floor."""
import numpy as np
from fractions import Fraction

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

G = [p for p in S if p not in R]
prodG_max = 1.0; prodG_min = 1.0; prodG_pw = 1.0
for p in G:
    s = sig[str(p)]
    prodG_max *= s.max(); prodG_min *= s.min(); prodG_pw *= p/(p-1)

rho_min, rho_max = rho_vals.min(), rho_vals.max()
print("rho_R: min %.9f max %.9f" % (rho_min, rho_max))
print("hybrid inf = %.6f  hybrid sup = %.6f" % (2*rho_min*prodG_min, 2*rho_max*prodG_max))
sup_joint_cert = 2 * rho_max * prodG_pw
print("CERTIFIED sup of true joint: 2*rho_max*prod_G p/(p-1) = %.6f" % sup_joint_cert)
for tau in (1.0, 1.2):
    print("CERTIFIED fat mass P(s_joint >= %.1f) >= (2-tau)/(sup-tau) = %.4f"
          % (tau, (2-tau)/(sup_joint_cert-tau)))

# Chernoff lower tail of hybrid: P(s<tau) <= inf_l tau^l E[s^-l]
lams = np.arange(0.5, 120.5, 0.5)
logE_rho = np.array([np.log((wts * rho_vals**(-l)).sum()) for l in lams])
logE_G = np.zeros_like(lams)
for p in G:
    s = sig[str(p)]
    logE_G += np.array([np.log(np.mean(s**(-l))) for l in lams])
for tau in (0.30, 0.50, 0.80, 0.95, 1.00, 1.10, 1.20):
    b = lams*np.log(tau) - lams*np.log(2) + logE_rho + logE_G
    i = np.argmin(b)
    print("CHERNOFF P(s_hyb < %.2f) <= %.3e  (lam=%.1f)" % (tau, np.exp(b[i]), lams[i]))

# direct exact contribution of Fermat-aligned classes to thin mass
p65535 = 1.0/65535
print("mass of {65535 | c} classes = %.4e  (all have s_hyb <= %.3f < 1)"
      % (p65535, 2*0.1252*prodG_max))

# upper tail (for B'-style walls)
lamsu = np.arange(0.5, 80.5, 0.5)
logE_rho_u = np.array([np.log((wts * rho_vals**l).sum()) for l in lamsu])
logE_G_u = np.zeros_like(lamsu)
for p in G:
    s = sig[str(p)]
    logE_G_u += np.array([np.log(np.mean(s**l)) for l in lamsu])
for tau in (2.933, 3.666, 3.878):
    b = -lamsu*np.log(tau) + lamsu*np.log(2) + logE_rho_u + logE_G_u
    i = np.argmin(b)
    print("CHERNOFF P(s_hyb >= %.3f) <= 10^%.2f" % (tau, b[i]/np.log(10)))

# E[s^2] certified bound (corroboration of fat mass):
# E[s^2] <= 4*A_S*(1 + sum_d c_d P_d), singles exact, multi-d crude
Pc = dict(zip(S, st1["Pcoll"]))
A_S = 1.0; singles = 0.0; Ctot = 1.0
for p in S:
    A_S *= p*(p-2)/((p-1)**2); singles += Pc[p]/(p-2); Ctot *= 1 + 1/(p-2)
multi = singles * (Ctot - 1)
Es2 = 4*A_S*(1 + singles + multi)
pz = (2-1.0)**2 / Es2
print("E[s^2] cert <= %.3f (A_S=%.4f singles=%.4f multi<=%.3f) -> PZ mass(s>=1) >= %.3f"
      % (Es2, A_S, singles, multi, pz))

# delta table (V_out unchanged) and the div-1536 alternative
V_out = 6.25e-4
for eps in (0.1, 0.2, 0.3):
    print("delta(%.1f) = %.4f (V_out unchanged)" % (eps, V_out/eps**2))
Vp = V_out + 0.026083
for eps in (0.2, 0.3, 0.5):
    print("div-1536-restricted pool: delta'(%.1f) = %.3f  [DEGRADED]" % (eps, Vp/eps**2))
