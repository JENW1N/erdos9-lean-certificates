# FABLE_CENSUS_R1 script 2 — EXACT distribution of the pure-rung block joint census
# B5 = {3,5,17,257,641}, D = 64, cells (u,w) mod 64 (4096), classes mod 3*5*17*257*641
# (42,007,935) — full enumeration via inclusion-exclusion, integer survivor counts.
import numpy as np, itertools, math
from fractions import Fraction as Fr

P = [3, 5, 17, 257, 641]
D = 64
NCLS = math.prod(P)
print("class space:", NCLS)

# cell value tables h_p[cell] for cells (u,w) in (Z/64)^2
pow2 = {p: [pow(2, e, p) for e in range(D)] for p in P}
cells_u, cells_w = np.meshgrid(np.arange(D), np.arange(D), indexing="ij")
h = {}
for p in P:
    pu = np.array(pow2[p])[cells_u % D]      # 2^u mod p (d_p | 64)
    pw = np.array(pow2[p])[cells_w % D]
    h[p] = ((pu + pw) % p).ravel().astype(np.int64)   # length 4096

# inclusion-exclusion: survivors(c) = sum_{T subset} (-1)^{|T|} count_T(c_T)
shape = tuple(P)
surv = np.zeros(shape, dtype=np.int32)
for r in range(6):
    for T in itertools.combinations(range(5), r):
        if r == 0:
            surv += 4096
            continue
        cnt = np.zeros(tuple(P[i] for i in T), dtype=np.int32)
        idx = tuple(h[P[i]] for i in T)
        np.add.at(cnt, idx, 1)
        bshape = tuple(P[i] if i in T else 1 for i in range(5))
        surv += ((-1)**r) * cnt.reshape(bshape)

# --- exact checks ---
tot = int(surv.astype(np.int64).sum())
assert tot == 4096 * math.prod(p-1 for p in P), (tot, 4096*math.prod(p-1 for p in P))
WB = math.prod([Fr(p, p-1) for p in P])          # 8401587/4194304
# E_c[J] = WB * E[surv]/4096 = 1 exactly:
assert Fr(tot, NCLS*4096) * WB == 1
print("sum surv =", tot, "  E_c[J_B] = 1 exact  OK")

mn, mx = int(surv.min()), int(surv.max())
print("min survivors =", mn, "  max =", mx)
argmn = np.argwhere(surv == mn)
print("argmin count:", len(argmn), " first few:", argmn[:5].tolist())
# expected argmin: all-zero class (3,5,17,257,641 | c): survivors = 4096*(3/64) = 192
print("value at all-zero class:", int(surv[0,0,0,0,0]))
print("J at min = WB*min/4096 =", float(WB*Fr(mn,4096)), " 2J =", float(2*WB*Fr(mn,4096)))
# four-Fermat-only fingerprint-type class: 65535 | c, 641 !| c  (worst such)
sub = surv[0,0,0,0,1:]
print("65535|c, 641!|c: min/max surv:", int(sub.min()), int(sub.max()),
      " 2J range: [%.6f, %.6f]" % (float(2*WB*Fr(int(sub.min()),4096)),
                                   float(2*WB*Fr(int(sub.max()),4096))))

# --- full histogram ---
hist = np.bincount(surv.ravel())
nz = np.nonzero(hist)[0]
print("distinct survivor counts:", len(nz), " head:",
      [(int(k), int(hist[k])) for k in nz[:8]])

# thin-mass table for the block observable 2*J_B = 2*WB*surv/4096
# threshold on counts: 2*WB*s/4096 < tau  <=>  s < tau*2048/WB
print("\nEXACT block lower-tail:  P_c( 2*J_B < tau )")
for tau in [0.20, 0.25, 0.30, 0.40, 0.50, 0.60, 0.70, 0.80, 0.90, 0.95,
            1.00, 1.10, 1.20, 1.50, 2.00]:
    thr = Fr(tau).limit_denominator(10**6) * 2048 / WB
    mass = int(hist[:math.ceil(thr)].sum()) if math.ceil(thr) <= len(hist) else int(hist.sum())
    # careful: strict inequality s < thr
    smax = math.ceil(thr) - 1 if thr == int(thr) else math.floor(thr)
    mass = int(hist[:smax+1].sum())
    print("  tau=%.2f  mass = %d /%d = %.8f" % (tau, mass, NCLS, mass/NCLS))

# --- conditional on divisor pattern (which of the five divide c) ---
print("\nper-divisor-pattern: (pattern, #classes, min surv, max surv, min 2J, mass)")
for r in range(6):
    for T in itertools.combinations(range(5), r):
        sl = tuple(slice(0,1) if i in T else slice(1,None) for i in range(5))
        blk = surv[sl]
        pat = [P[i] for i in T]
        print("  %-20s  n=%9d  surv[%4d,%4d]  2J_min=%.6f" %
              (str(pat), blk.size, int(blk.min()), int(blk.max()),
               float(2*WB*Fr(int(blk.min()),4096))))

# --- save histogram + exact moments for the Chernoff assembly (script 4) ---
np.save("block_hist.npy", hist)
# exact negative moments of 2J_B over classes for lambda grid (floats, drift << 1e-12):
vals = 2*float(WB)*nz/4096.0
probs = hist[nz]/NCLS
print("\nE[2J_B] =", float((vals*probs).sum()))
np.save("block_vals.npy", vals); np.save("block_probs.npy", probs)
print("saved block_hist/vals/probs")
