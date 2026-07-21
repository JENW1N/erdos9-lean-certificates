# FABLE_CENSUS_R1 script 5 — marginal identities on the exact block + exact rationals
import numpy as np, math, itertools
from fractions import Fraction as Fr

P = [3, 5, 17, 257, 641]
D = 64
pow2 = {p: [pow(2, e, p) for e in range(D)] for p in P}
U, W = np.meshgrid(np.arange(D), np.arange(D), indexing="ij")
h = {}
for p in P:
    pu = np.array(pow2[p])[U % D]; pw = np.array(pow2[p])[W % D]
    h[p] = ((pu + pw) % p).ravel()

# rebuild surv (same IE as script 2)
surv = np.zeros(tuple(P), dtype=np.int32)
for r in range(6):
    for T in itertools.combinations(range(5), r):
        if r == 0:
            surv += 4096; continue
        cnt = np.zeros(tuple(P[i] for i in T), dtype=np.int32)
        np.add.at(cnt, tuple(h[P[i]] for i in T), 1)
        surv += ((-1)**r) * cnt.reshape(tuple(P[i] if i in T else 1 for i in range(5)))

WB = math.prod([Fr(p,p-1) for p in P])
# per-prime marginal: E over the other four coordinates of J must equal lambda_p exactly
print("marginal checks E[J_B | c mod p] == lambda_p(c)  (exact rationals):")
for ax, p in enumerate(P):
    axes = tuple(i for i in range(5) if i != ax)
    s = surv.sum(axis=axes, dtype=np.int64)           # length p
    rest = math.prod(q for q in P) // p
    d = {3:2, 5:4, 17:8, 257:16, 641:64}[p]
    ok = True
    for r in range(p):
        marg = WB * Fr(int(s[r]), rest*4096)
        # lambda_p(r) = (p/(p-1)) * (1 - nu_p(r)/d^2)
        nu_r = sum(1 for uu in range(d) for ww in range(d)
                   if (pow(2,uu,p)+pow(2,ww,p)) % p == r % p)
        lam = Fr(p, p-1) * (1 - Fr(nu_r, d*d))
        if marg != lam: ok = False; print("  MISMATCH p,r", p, r, marg, lam)
    print("  p=%4d : exact match for all %d residues: %s" % (p, p, ok))

# exact rational endpoints of note
print("\nexact values:")
print("2J at all-five class      :", 2*WB*Fr(192,4096), "=", float(2*WB*Fr(192,4096)))
print("2J at fingerprint (s=256) :", 2*WB*Fr(256,4096), "=", float(2*WB*Fr(256,4096)))
print("2J at fingerprint (s=254) :", 2*WB*Fr(254,4096), "=", float(2*WB*Fr(254,4096)))
print("2J at [3,5] floor (s=924) :", 2*WB*Fr(924,4096), "=", float(2*WB*Fr(924,4096)))
print("2J at [3,5,17] floor (494):", 2*WB*Fr(494,4096), "=", float(2*WB*Fr(494,4096)))
hist = np.bincount(surv.ravel())
NC = surv.size
for tau_num, tau_den in [(45,100),(1,2),(9,10),(1,1)]:
    tau = Fr(tau_num, tau_den)
    thr = tau*2048/WB
    smax = int(thr) if thr != int(thr) else int(thr)-1
    mass = int(hist[:smax+1].sum())
    print("P(2J_B < %s) = %d/%d = %.8f" % (tau, mass, NC, mass/NC))
print("P(2J_B < 0.30) = 641/42007935 = 1/65535 EXACT:", int(hist[:307].sum()))
W1536_primes = [3,5,7,13,17,97,193,241,257,641,673,769]
W1536 = math.prod([Fr(p,p-1) for p in W1536_primes])
print("W_1536 =", W1536, "=", float(W1536))
print("certified S1536 floor 2*W/384^2 =", 2*W1536/Fr(384**2), "=", float(2*W1536/384**2))
