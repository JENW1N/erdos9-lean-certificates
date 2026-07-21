#!/usr/bin/env python3
"""Addendum: lower-tail CDF, worst-class structure, all-primes variance sum,
tail budget for (QF)-ratio < 1."""
import math
from fractions import Fraction
from math import gcd

import numpy as np
from sympy import factorint, primerange

from legqf_probe import joint_census, mu_of_F, ord2, single_prime_stats

out = []


def emit(s=""):
    print(s)
    out.append(s)


# ---- CDF of mu_W at thresholds, along the exact-enumeration prefix ----
emit("ADDENDUM PART F -- lower-tail CDF  P_c(mu_W < x)  (exact)")
xs = [Fraction(1, 10), Fraction(1, 5), Fraction(3, 10), Fraction(2, 5),
      Fraction(1, 2), Fraction(3, 5), Fraction(3, 4)]
seq = [3, 5, 7, 73, 13, 19]
for k in range(1, len(seq) + 1):
    r = joint_census(seq[:k])
    if not r["exact"]:
        continue
    row = f"  W={r['W']:<9d}"
    for x in xs:
        mass = sum(cnt for f, cnt in r["hist"].items() if mu_of_F(r, f) < x)
        row += f"  P(<{float(x):.2f})={mass / r['mass']:.4f}"
    emit(row)

# ---- worst classes at W = 7665: CRT signatures ----
emit()
emit("ADDENDUM PART G -- worst-class structure at W = 7665 = 3*5*7*73 (exact)")
r = joint_census([3, 5, 7, 73])
W = r["W"]
t = r["t"]
pows = [pow(2, a, W) for a in range(t)]
sv = {}
for pa in pows:
    for pb in pows:
        s = (pa + pb) % W
        sv[s] = sv.get(s, 0) + 1
svk = np.array(sorted(sv), dtype=np.int64)
mult = np.array([sv[int(s)] for s in svk], dtype=np.int64)
cs = np.arange(W, dtype=np.int64)
killed = np.zeros((W, len(svk)), dtype=bool)
for p in [3, 5, 7, 73]:
    killed |= (cs % p)[:, None] == (svk % p)[None, :]
F = t * t - (killed * mult[None, :]).sum(axis=1)
order = np.argsort(F)
emit("  10 worst classes (c ; c mod 3,5,7,73 ; mu):")
for i in order[:10]:
    c = int(cs[i])
    mu = float(Fraction(W * int(F[i]), r["phi"] * t * t))
    emit(f"    c={c:5d}  (mod3={c % 3}, mod5={c % 5}, mod7={c % 7},"
         f" mod73={c % 73})  mu={mu:.5f}")
frac0 = np.mean((cs[order[: W // 20]] % 3 == 0))
emit(f"  fraction of the worst-5% classes with c=0 mod 3: {frac0:.3f}")

# ---- sum of single-prime variances over all primes (tensorized limit) ----
emit()
emit("ADDENDUM PART H -- Sigma Var(mu_ell) over odd primes (tensorized-limit estimate)")
tot = Fraction(0)
prod = Fraction(1)
for p in primerange(3, 1000):
    st = single_prime_stats(p)
    tot += st["var_direct"]
    prod *= 1 + st["var_direct"]
# remainder bound via 1/(l*ord) partial sums
rem = 0.0
for p in primerange(1000, 200_000):
    rem += 1.0 / (p * ord2(p))
emit(f"  Sigma_(l<1000) Var(mu_l) = {float(tot):.6f}   Prod(1+Var)-1 = {float(prod - 1):.6f}")
emit(f"  remainder bound Sigma_(1000<l<2e5) 1/(l*ord) = {rem:.6f}  (Var <= bound termwise)")
emit(f"  => tensorized-limit variance V_prod in [{float(prod - 1):.4f}, {float(prod - 1) + rem:.4f}]")
emit(f"  observed joint excess (joint - product) at 8 primes: ~ +0.0089 and stable")

# ---- tail budget: how many primes must be consumed for ratio < 1 ----
emit()
emit("ADDENDUM PART I -- tail budget for tail(W)/c_W(delta)^2 < 1")
contrib = {}
for p in primerange(3, 200_000):
    contrib[p] = (1.0 / (p * ord2(p)), ord2(p))
R = sum(v[0] for v in contrib.values())
for units, cval in [("Gamma-units (c=0.74/8=0.0923 at delta=0.1)", 0.7378 / 8),
                    ("mu-units    (c=0.7378 at delta=0.1)", 0.7378)]:
    budget = cval ** 2
    # consume primes in decreasing contribution order until tail < budget
    items = sorted(contrib.items(), key=lambda kv: -kv[1][0])
    run = R
    used = []
    for p, (c, o) in items:
        if run < budget:
            break
        run -= c
        used.append((p, o))
    if run < budget and not used:
        emit(f"  {units}: need tail < {budget:.5f} -> already met at W = 1"
             f" (full Romanoff sum R = {R:.4f} < budget)")
    elif run < budget:
        T = 1
        for p, o in used:
            T = T * o // gcd(T, o)
        emit(f"  {units}: need tail < {budget:.5f} -> consume {len(used)} primes"
             f" (smallest contributor: {used[-1][0]}), max ell = {max(p for p, _ in used)},"
             f" t = lcm(ords) ~ 10^{len(str(T)) - 1}")
    else:
        emit(f"  {units}: need tail < {budget:.5f} -> NOT reachable with primes < 2e5"
             f" (floor {run:.5f})")

with open("/private/tmp/claude-501/-Users-john-arc/b3ba2db7-c59e-4af1-861e-81f8e4888f7c/scratchpad/legqf_addendum_output.txt", "w") as fh:
    fh.write("\n".join(out) + "\n")
