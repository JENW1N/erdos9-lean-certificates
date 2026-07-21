#!/usr/bin/env python3
"""R1 stage 2: exact joint census of the rung cluster R = {3,5,17,257,641}
over ALL 3*5*17*257*641 = 42,007,935 residue classes.
rho_R(c) = (prod_R p/(p-1)) * (#surviving (u,w) cells mod 64) / 4096.
Output: exact integer histogram of surviving-cell counts (0..4096),
min/max, marginal checks, fingerprint values. All counts exact integers."""
import numpy as np
from fractions import Fraction
import time

R = [3, 5, 17, 257, 641]
D = 64
# kill mask for prime p, class r: 4096-bit packed as 64 uint64 rows (row u, bits w)
def masks_for(p):
    d = 1; x = 2 % p
    while x != 1: x = 2*x % p; d += 1
    pow2 = [pow(2, u, p) for u in range(D)]
    # mask[r] as (64,64) bool -> packed
    M = np.zeros((p, D, D), dtype=bool)
    for u in range(D):
        for w in range(D):
            M[(pow2[u] + pow2[w]) % p, u, w] = True
    packed = np.packbits(M.reshape(p, D*D), axis=1, bitorder='little')
    return packed.view(np.uint64).reshape(p, 64), M, d

pk = {}; raw = {}; dd = {}
for p in R:
    pk[p], raw[p], dd[p] = masks_for(p)
print("orders:", dd)

# sanity: class 0 mask of p equals {v2(u-w) = k_p} exactly
uu, ww = np.meshgrid(np.arange(D), np.arange(D), indexing='ij')
diff = (uu - ww) % D
v2 = np.full((D, D), 6)
for k in range(6):
    v2[(diff % (2**(k+1))) == 2**k] = k
for p, k in [(3,0),(5,1),(17,2),(257,3),(641,5)]:
    assert (raw[p][0] == (v2 == k)).all(), p
print("class-0 masks == exact v2-rungs: verified for all five rung primes")

t0 = time.time()
# four-Fermat unions: 65535 combos (c3,c5,c17,c257) -> packed 64 words
u35 = (pk[3][:, None, :] | pk[5][None, :, :]).reshape(15, 64)
u3517 = (u35[:, None, :] | pk[17][None, :, :]).reshape(255, 64)
u4 = (u3517[:, None, :] | pk[257][None, :, :]).reshape(65535, 64)
# survivors for four-Fermat alone (641 free): needed for partial-alignment stats
cov4 = np.bitwise_count(u4).sum(axis=1).astype(np.int64)
surv4 = 4096 - cov4
print("four-Fermat-only enumeration done", time.time()-t0)

# full five-prime scan: histogram over surviving counts, exact
hist = np.zeros(4097, dtype=np.int64)
minv, maxv = 4097, -1
argmin = argmax = None
t0 = time.time()
for c641 in range(641):
    u5 = u4 | pk[641][c641][None, :]
    surv = 4096 - np.bitwise_count(u5).sum(axis=1).astype(np.int64)
    hist += np.bincount(surv, minlength=4097)
    mn = surv.min(); mx = surv.max()
    if mn < minv: minv = mn; argmin = (int(np.argmin(surv)), c641)
    if mx > maxv: maxv = mx; argmax = (int(np.argmax(surv)), c641)
    if c641 % 160 == 0: print(c641, round(time.time()-t0,1), "s")
total = hist.sum()
assert total == 3*5*17*257*641, total
print("classes:", total, " min surv cells:", minv, " max:", maxv)
print("argmin (fermat4_combo_idx, c641):", argmin, " argmax:", argmax)
# E[rho_R] must equal 1 exactly: sum surv*count / (total*4096) * prodR
prodR = Fraction(1)
for p in R: prodR *= Fraction(p, p-1)
mean_surv = Fraction(int((hist * np.arange(4097, dtype=object)).sum()), int(total))
mean_rho = prodR * mean_surv / 4096
print("E[rho_R] exact =", mean_rho, "(must be 1)")
rho_min = float(prodR) * minv/4096
rho_max = float(prodR) * maxv/4096
print("rho_R min =", rho_min, " rho_R max =", rho_max)
print("floor positivity of the 5-prime pool:", "POSITIVE (no pair cover)" if minv > 0 else "ZERO -> COVER EXISTS")

np.save("r1_hist.npy", hist)
np.save("r1_surv4.npy", surv4)

# fingerprint values (65535 | c): four zeros; c641 varies
i0 = 0  # combo index of (0,0,0,0): c3=0,c5=0,c17=0,c257=0 -> index 0 by construction
# verify indexing: combo index = ((c3*5+c5)*17+c17)*257+c257
surv_fp = np.empty(641, dtype=np.int64)
for c641 in range(641):
    u5 = u4[i0] | pk[641][c641]
    surv_fp[c641] = 4096 - int(np.bitwise_count(u5).sum())
rho_fp = float(prodR)/4096 * surv_fp
print("fingerprint class (65535|c): rho_R over c641: 641|c ->", rho_fp[0],
      " 641 not | c: min/mean/max =", rho_fp[1:].min(), rho_fp[1:].mean(), rho_fp[1:].max())
# exact four-prime joint factor for comparison (641 removed):
s4 = int(surv4[i0])
prod4 = Fraction(1)
for p in [3,5,17,257]: prod4 *= Fraction(p, p-1)
print("four-Fermat joint at fingerprint: surv =", s4, "/4096 ->",
      prod4 * Fraction(s4, 4096), "=", float(prod4*Fraction(s4,4096)))
np.save("r1_rho_fp.npy", rho_fp)

# marginal check: E[rho_R | c3] = sigma_3(c3) (exact, spot)
for c3 in range(3):
    idx = np.arange(65535)
    sel = (idx // (5*17*257)) == c3
    # E over c5,c17,c257,c641 of rho: use hist-free direct: mean surv over sel x all c641
    tot = 0
    for c641 in range(641):
        u5 = u4[sel] | pk[641][c641][None, :]
        tot += int((4096 - np.bitwise_count(u5).sum(axis=1).astype(np.int64)).sum())
    m = Fraction(tot, int(sel.sum())*641*4096) * prodR
    print("E[rho_R | c3=%d] =" % c3, float(m))
print("done", time.time()-t0)
