# FABLE_CENSUS_R1 script 3 — MC layer (seeded):
#  (a) exact-per-class evaluation of the S1536 joint census (384^2 cells) on random classes
#  (b) hybrid full-S observable 2*J_1536 * prod_{p in S\S1536} sigma_p  (N = 50000)
#  (c) two-level MC of the TRUE 429-prime joint on 200 random classes (1000 cells each)
#      -> residual cross-block correlation at random classes (extends R3's member MC)
import numpy as np, math, random
from fractions import Fraction as Fr

rng = np.random.default_rng(20260720)
random.seed(20260720)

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
D = 384

# sigma tables (exact rationals -> float64) for all 429 primes
sigma = {}
for p in primes:
    d = dd[p]
    orb = [pow(2, e, p) for e in range(d)]
    nu = np.zeros(p, dtype=np.int64)
    for x in orb:
        for y in orb:
            nu[(x+y) % p] += 1
    assert nu.sum() == d*d
    sigma[p] = ((1.0 - nu/(d*d)) * (p/(p-1))).astype(np.float64)
print("sigma tables built; check E_r[sigma_p]=1:",
      max(abs(sigma[p].mean()-1.0) for p in primes))

# S1536 cell tables (u,w) mod 384
h1536 = {}
u = np.arange(D); U, Wg = np.meshgrid(u, u, indexing="ij")
for p in S1536:
    pw = np.array([pow(2, e, p) for e in range(D)])
    h1536[p] = ((pw[U % D] + pw[Wg % D]) % p).ravel()
W1536 = math.prod(p/(p-1) for p in S1536)
WB5   = math.prod(p/(p-1) for p in B5)
hB5 = {}
uB = np.arange(64); UB, WB_ = np.meshgrid(uB, uB, indexing="ij")
for p in B5:
    pw = np.array([pow(2, e, p) for e in range(64)])
    hB5[p] = ((pw[UB % 64] + pw[WB_ % 64]) % p).ravel()

N = 50000
C = {p: rng.integers(0, p, size=N) for p in primes}

# (a)+(b): J1536 exact per class; hybrid observables
J1536 = np.empty(N); JB = np.empty(N)
for i in range(N):
    kill = np.zeros(D*D, dtype=bool)
    for p in S1536:
        kill |= (h1536[p] == C[p][i])
    J1536[i] = W1536 * (D*D - kill.sum()) / (D*D)
    killB = np.zeros(64*64, dtype=bool)
    for p in B5:
        killB |= (hB5[p] == C[p][i])
    JB[i] = WB5 * (64*64 - killB.sum()) / (64*64)
    if i % 10000 == 0: print("  mc", i)

prod_rest1536 = np.ones(N)   # product over S \ S1536 (417 primes)
prod_restB5   = np.ones(N)   # product over S \ B5   (424 primes)
prod_all      = np.ones(N)
for p in primes:
    f = sigma[p][C[p]]
    prod_all *= f
    if p not in S1536: prod_rest1536 *= f
    if p not in B5:    prod_restB5   *= f

s_prod       = 2*prod_all                 # banked product observable
s_hyb1536    = 2*J1536*prod_rest1536      # hybrid: exact 12-prime joint x product rest
s_hybB5      = 2*JB*prod_restB5           # hybrid: exact 5-prime block x product rest
prod_1536blk = s_prod/ (2*prod_rest1536)  # = prod over S1536 of sigma
ratio12      = J1536 / prod_1536blk       # joint/product on the 12-prime pool

print("\nmeans: s_prod %.4f  s_hybB5 %.4f  s_hyb1536 %.4f  (all -> 2)" %
      (s_prod.mean(), s_hybB5.mean(), s_hyb1536.mean()))
print("ratio J1536/prodsigma1536 over random classes: mean %.4f  q[.01,.5,.99] %s"
      % (ratio12.mean(), np.quantile(ratio12, [.01,.5,.99]).round(4).tolist()))

print("\nMC lower tails (N=50000):  tau   P(s_prod<t)  P(s_hybB5<t)  P(s_hyb1536<t)")
for t in [0.3,0.4,0.5,0.6,0.7,0.8,0.9,1.0,1.1,1.2,1.5]:
    print("  %.2f   %.5f   %.5f   %.5f" %
          (t, (s_prod<t).mean(), (s_hybB5<t).mean(), (s_hyb1536<t).mean()))
print("\nquantiles of s_hyb1536:", np.quantile(s_hyb1536,[1e-4,1e-3,1e-2,.05,.25,.5]).round(4).tolist())
np.save("mc_s_hyb1536.npy", s_hyb1536); np.save("mc_s_hybB5.npy", s_hybB5)
np.save("mc_s_prod.npy", s_prod)

# (c) two-level MC: true 429-prime joint on 200 random classes, 1000 cells each
DS = math.lcm(*[dd[p] for p in primes])
print("\nD_S bits:", DS.bit_length())
M, K = 200, 1000
true_over_hyb = []
pow_tab = {p: np.array([pow(2, e, p) for e in range(dd[p])]) for p in primes}
for j in range(M):
    cj = {p: int(C[p][j]) for p in primes}
    us = [random.randrange(DS) for _ in range(K)]
    ws = [random.randrange(DS) for _ in range(K)]
    acc = np.ones(K)
    for p in primes:
        d = dd[p]
        iu = np.array([x % d for x in us]); iw = np.array([x % d for x in ws])
        hv = (pow_tab[p][iu] + pow_tab[p][iw]) % p
        acc *= np.where(hv == cj[p], 0.0, p/(p-1))
    s_true = 2*acc.mean()
    true_over_hyb.append(s_true / s_hyb1536[j])
t = np.array(true_over_hyb)
print("TRUE joint / hyb1536 on 200 random classes: mean %.4f  sd %.4f  q[.05,.5,.95] %s"
      % (t.mean(), t.std(), np.quantile(t,[.05,.5,.95]).round(4).tolist()))
print("pooled SE of mean ~ %.4f (MC cell noise ~1/sqrt(K*M) level)" % (t.std()/math.sqrt(M)))
np.save("mc_true_over_hyb.npy", t)
