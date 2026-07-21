# FABLE_CENSUS_R1 script 4 — V_out re-pricing per pool + certified hybrid Chernoff +
# consumer frontier assembly ((tau, eps, delta), c_F, margins).
import numpy as np, math
from fractions import Fraction as Fr

def is_prime(n):
    return n > 1 and all(n % q for q in range(2, int(n**0.5)+1))
def ord2(p):
    d, x = 1, 2 % p
    while x != 1: x = 2*x % p; d += 1
    return d

primes = [p for p in range(3, 3001) if is_prime(p)]
dd = {p: ord2(p) for p in primes}
S1536 = [p for p in primes if 1536 % dd[p] == 0]
B5 = [3, 5, 17, 257, 641]

# exact per-prime: nu, sigma, additive-energy collision prob P_q = sum nu^2 / d^4
nu = {}; Pq = {}; sig = {}
for p in primes:
    d = dd[p]
    orb = [pow(2, e, p) for e in range(d)]
    v = np.zeros(p, dtype=np.int64)
    for x in orb:
        for y in orb: v[(x+y) % p] += 1
    nu[p] = v
    Pq[p] = float((v.astype(float)**2).sum() / d**4)
    # trivial + Gauss-sum caps (banked): use min with them (fail-closed all are valid)
    Pq[p] = min(Pq[p], 1.0/d, 1.0/p + (p-d)/d**3)
    sig[p] = (1.0 - v/(d*d)) * (p/(p-1))

TAIL_GT3000 = 6.244e-4    # banked (CONSTANTS App. A: V1 for q>3000, incl. its own tails)

def vout(pool):
    S1 = sum(Pq[q]/(q-2) for q in primes if q not in pool)
    S1 += TAIL_GT3000
    return S1, math.exp(S1) - 1.0    # first order, and prod(1+x)-1 <= e^S - 1

for name, pool in [("B5", B5), ("S1536", S1536), ("fullS(429)", primes)]:
    s1, vo = vout(set(pool))
    print("V_out[%s]:  first-order %.6f   with 2nd-order cap  %.6f" % (name, s1, vo))
    if name == "B5":
        top = sorted(((Pq[q]/(q-2), q) for q in primes if q not in pool), reverse=True)[:8]
        print("   top out-prime terms:", [(q, round(x,5)) for x, q in top])

# ---- certified Chernoff for the HYBRID observable s_hybB5 = 2*J_B5 * prod_{out} sigma ----
vals  = np.load("block_vals.npy"); probs = np.load("block_probs.npy")  # exact block dist
def chernoff_hyb(tau, pool_rest):
    best = 1.0
    for lam in np.arange(0.5, 120.1, 0.5):
        m = (probs * vals**(-lam)).sum()          # E[(2J_B)^-lam] exact dist
        for p in pool_rest:
            m *= (sig[p]**(-lam)).mean()          # independent product part
        val = tau**lam * m
        if val < best: best = val
    return best

rest_all = [p for p in primes if p not in B5]
print("\nCERTIFIED Chernoff, hybrid full-S observable  P(s_hybB5 < tau)  [flag: hybrid != true joint]")
for tau in [0.20, 0.25, 0.30, 0.40, 0.50, 0.60, 0.70, 0.80, 0.90, 1.00]:
    print("   tau=%.2f   <= %.3e" % (tau, chernoff_hyb(tau, rest_all)))

# banked product Chernoff reproduction (validation): P(s_prod < 1) <= 2.74e-6
def chernoff_prod(tau):
    best = 1.0
    for lam in np.arange(1, 120.1, 1.0):
        m = 1.0
        for p in primes: m *= (sig[p]**(-lam)).mean()
        val = (tau/2.0)**lam * m * 2.0**0  # s = 2*prod; P(2 prod < tau) = P(prod < tau/2)
        if val < best: best = val
    return best
print("\nvalidation banked product Chernoff P(s_prod<1.0) <=", "%.3e" % chernoff_prod(1.0),
      " (banked 2.74e-6)")

# ---- exact block thin masses (from script 2) for consumer C-a ----
hist = np.load("block_hist.npy")
NCLS = 42007935
WB = float(math.prod([Fr(p, p-1) for p in B5]))
def block_thin(tau):
    smax = math.floor(tau*2048/WB - 1e-12)
    return hist[:smax+1].sum()/NCLS

print("\n---- consumer frontiers ----")
V_B5   = vout(set(B5))[1]
V_1536 = vout(set(S1536))[1]
V_full = 6.25e-4
print("pools: V_B5 %.4f  V_1536 %.4f  V_full %.6f" % (V_B5, V_1536, V_full))

print("\nC-a (in-census = B5 exact joint; CERTIFIED end-to-end):")
for tau in [0.1878, 0.24, 0.45, 0.9, 1.0]:
    th = block_thin(tau)
    for eps in [0.2, 0.3, 0.5, 0.7]:
        print("   tau %.4f  thin %.2e  eps %.1f  cF %.4f  delta_tot %.4f" %
              (tau, th, eps, (1-eps)*tau, th + V_B5/eps**2))
print("   conditional-arrow ceiling inf(thin + V/eps^2), eps->1: %.4f" % (V_B5 + block_thin(0.19)))

print("\nC-b (in-census = S1536; positivity certified via NC2sp; tau below crude floor):")
tau_cert = 2*math.prod(p/(p-1) for p in S1536)/384**2
print("   certified tau* = 2*W1536/384^2 = %.4e ; thin = 0 CERTIFIED below it" % tau_cert)
for eps in [0.3, 0.5, 0.7, 0.9]:
    print("   eps %.1f  cF %.3e  delta_tot %.4f" % (eps, (1-eps)*tau_cert, V_1536/eps**2))
print("   conditional-arrow ceiling: %.4f" % V_1536)

print("\nC-c (in-census = full S joint; MC + hybrid-Chernoff grade): delta(eps)=V_full/eps^2:")
for eps in [0.1, 0.2, 0.3]:
    print("   eps %.2f  delta %.4f" % (eps, V_full/eps**2))

# unconditional d-bar reruns (E9-CONC section 5 style): 4 C_var / cF^2 + delta_tot
print("\nunconditional consumer reruns (C_var branches x new cF):")
for cvar, tag in [(188.3, "PROVED"), (15.71, "measured-nu"), (2.15, "parity-dream")]:
    for cF, dt, tag2 in [(0.48, 0.021, "C-c tau=.6 eps=.2 (MC grade)"),
                         (0.72, 0.058, "C-c tau=.9 eps=.2 (MC grade)"),
                         (0.135, 0.058+ .47, "C-a tau=.45 eps=.7 cert")]:
        print("   %s %s: 4Cvar/cF^2+d = %.1f" % (tag, tag2, 4*cvar/cF**2 + dt))
# break-even vs D1 at generic cF, delta:
for cF, dt in [(0.8, 0.0157), (0.48, 0.021), (0.72, 0.058)]:
    print("break-even K <= (0.730496-%.4f)*%.2f^2/(4*0.059733) = %.4f" %
          (dt, cF, (0.730496-dt)*cF**2/(4*0.059733)))
