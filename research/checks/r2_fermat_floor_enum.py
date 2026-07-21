# R2 — exact enumeration of the four-Fermat joint-census floor.
# S_F = {3,5,17,257}, d = (2,4,8,16), D = 16, classes c mod 65535.
# J(c) = (1/D^2) * sum_{u,w mod D} prod_p (p/(p-1)) * 1[p ∤ c - 2^u - 2^w]
# Banked/audit values to cross-check: at 65535 | c the survivor fraction is
# 1/16 and the factor (1/16)*prod p/(p-1) = 0.124998...; banked product
# factor was 0.615225 (ratio 4.92).
from fractions import Fraction

PS = [3, 5, 17, 257]
D = 16
M = 3 * 5 * 17 * 257            # 65535
POW2 = {p: [pow(2, u, p) for u in range(D)] for p in PS}

# per-cell sums mod p
cells = [(u, w) for u in range(D) for w in range(D)]
sump = {p: [[(POW2[p][u] + POW2[p][w]) % p for w in range(D)] for u in range(D)]
        for p in PS}

prod_factor = Fraction(1)
for p in PS:
    prod_factor *= Fraction(p, p - 1)

# survivors[c] = number of cells with no p-kill, c mod 65535
from math import prod
surv = [0] * M
# iterate cells; for each cell, mark killed classes via CRT residue conditions
# faster: for each c compute via residues
res = {p: None for p in PS}
for c in range(M):
    cnt = 0
    cp = {p: c % p for p in PS}
    for u in range(D):
        su = sump[PS[0]][u]; s5 = sump[5][u]; s17 = sump[17][u]; s257 = sump[257][u]
        c3 = cp[3]; c5 = cp[5]; c17 = cp[17]; c257 = cp[257]
        for w in range(D):
            if su[w] != c3 and s5[w] != c5 and s17[w] != c17 and s257[w] != c257:
                cnt += 1
    surv[c] = cnt

mn = min(surv); mx = max(surv)
argmn = [c for c in range(M) if surv[c] == mn][:10]
print(f"min survivors = {mn}/256, max = {mx}/256")
print(f"argmin classes (first 10): {argmn}")
print(f"fingerprint class c=0 survivors: {surv[0]}/256")
Jmin = Fraction(mn, D * D) * prod_factor
J0 = Fraction(surv[0], D * D) * prod_factor
print(f"J(c=0)   = {surv[0]}/256 * prod p/(p-1) = {J0} = {float(J0):.6f}")
print(f"min_c J  = {mn}/256 * prod p/(p-1) = {Jmin} = {float(Jmin):.6f}")
print(f"banked product factor comparison: 0.615225 / true {float(J0):.6f} "
      f"= {0.615225/float(J0):.4f}")
# mean over classes must be exactly 1 (exact-marginal identity)
tot = sum(surv)
mean = Fraction(tot, M * D * D) * prod_factor
print(f"mean over classes = {mean} (must be 1): {'OK' if mean == 1 else 'FAIL'}")
# distribution summary
from collections import Counter
dist = Counter(surv)
print("survivor-count distribution (count: #classes):")
for k in sorted(dist):
    print(f"   {k:4d}/256 : {dist[k]} classes,  J = {float(Fraction(k,256)*prod_factor):.6f}")
# floor positivity: every class has >= 1 surviving cell?
print(f"FLOOR POSITIVITY (enumerated, exact): min survivors = {mn} > 0: "
      f"{'PROVED' if mn > 0 else 'FALSE'}")
