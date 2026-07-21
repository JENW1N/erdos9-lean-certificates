#!/usr/bin/env python3
"""R1 stage 4: (a) alignment-family correction table (closed form, exact rationals);
(b) Corollary C residuals re-run on the 111-member census with the joint R-cluster."""
import numpy as np
from fractions import Fraction
import re, itertools

LOG = "/Users/john/Documents/Erdos Problems Attempt/hunt_e9_second.log"
R = [3, 5, 17, 257, 641]
DR = {3:2, 5:4, 17:8, 257:16, 641:64}
D = 64

# (a) closed-form alignment table: F subset of R dividing c
print("=== alignment-family table: joint vs product factor (exact) ===")
print("F | mass | joint (1-sum 1/d)*prod p/(p-1) | product prod sigma_p(0) | ratio")
rows = []
for rr in range(1, 6):
    for F in itertools.combinations(R, rr):
        mass = Fraction(1)
        for p in F: mass /= p
        joint = (1 - sum(Fraction(1, DR[p]) for p in F))
        prodw = Fraction(1)
        for p in F: prodw *= Fraction(p, p-1)
        jf = joint * prodw
        pf = Fraction(1)
        for p in F: pf *= (1 - Fraction(1, DR[p])) * Fraction(p, p-1)
        rows.append((float(mass), F, jf, pf))
        if rr <= 2 or F in [(3,5,17),(3,5,17,257),(3,5,17,257,641)]:
            print(F, "mass %.3e" % float(mass), "joint %.6f" % float(jf),
                  "prod %.6f" % float(pf), "ratio %.4f" % float(pf/jf))
tot_repriced = sum(m for m, F, jf, pf in rows)
print("total class mass carrying a Theta(1) repricing (some F aligned): %.4f" % tot_repriced)
big = sorted(rows, key=lambda r: -r[0]*abs(float(r[3]-r[2])))[:5]
print("largest mass*|delta| families:", [(F, "%.3e" % m) for m, F, jf, pf in big])

# (b) members
members = []
for line in open(LOG):
    mm = re.match(r"\*\*\* E9 MEMBER: m = (\d+)", line)
    if mm: members.append(int(mm.group(1)))
members = sorted(set(members))
print("members:", len(members), "min", members[0], "max", members[-1])
assert len(members) == 111

st1 = np.load("r1_stage1.npz")
S = st1["S"].tolist()
sig = np.load("r1_sigma_tables.npz")
G = [p for p in S if p not in R]

# masks for rho_R per member
def masks_for(p):
    pow2 = [pow(2, u, p) for u in range(D)]
    M = np.zeros((p, D, D), dtype=bool)
    for u in range(D):
        for w in range(D):
            M[(pow2[u] + pow2[w]) % p, u, w] = True
    return M
raw = {p: masks_for(p) for p in R}
prodR = 1.0
for p in R: prodR *= p/(p-1)

old_s, new_s, rhoR_m, resid = [], [], [], []
c641s = []
for m in members:
    cover = np.zeros((D, D), dtype=bool)
    for p in R:
        cover |= raw[p][m % p]
    rho = prodR * (4096 - int(cover.sum())) / 4096.0
    gs = 1.0
    for p in G: gs *= sig[str(p)][m % p]
    rs = 1.0
    for p in R: rs *= sig[str(p)][m % p]
    old_s.append(2*rs*gs); new_s.append(2*rho*gs); rhoR_m.append(rho); resid.append(gs)
    c641s.append(m % 641)
old_s = np.array(old_s); new_s = np.array(new_s); rhoR_m = np.array(rhoR_m); resid = np.array(resid)
print("OLD product census over members: min %.4f med %.4f mean %.4f max %.4f"
      % (old_s.min(), np.median(old_s), old_s.mean(), old_s.max()))
print("NEW joint-hybrid census:         min %.4f med %.4f mean %.4f max %.4f"
      % (new_s.min(), np.median(new_s), new_s.mean(), new_s.max()))
print("ratio new/old: min %.4f med %.4f max %.4f"
      % ((new_s/old_s).min(), np.median(new_s/old_s), (new_s/old_s).max()))
print("rho_R over members: min %.6f max %.6f  (four-Fermat exact 0.12499809)"
      % (rhoR_m.min(), rhoR_m.max()))
print("non-R residual prod_G sigma: min %.4f med %.4f max %.4f"
      % (resid.min(), np.median(resid), resid.max()))
print("members with 641 | m:", int((np.array(c641s) == 0).sum()), "of 111")
print("members below class mean 2: all?", bool((new_s < 2).all()),
      "; below tau=1:", int((new_s < 1).sum()), "/111",
      "; below 0.30:", int((new_s < 0.30).sum()), "/111")
np.save("r1_members_new.npy", new_s)
np.save("r1_members_old.npy", old_s)
