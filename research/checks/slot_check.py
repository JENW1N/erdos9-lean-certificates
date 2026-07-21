#!/usr/bin/env python3
"""Check per-slot conditional minima for the legacy branch A (base 3,5,7).

If min_v K_{B,q}(v) >= 1/83 for every slot row q, then an unused slot can
absorb an arbitrary tail row pointwise in v, repairing the legacy branch's
sub-mask application at row budgets <= 28.  Also compute the analogous
minima for the other twelve legacy bases' conditioned slots.
"""
from fractions import Fraction
from math import lcm, prod
import numpy as np
import sympy as sp

def my_table(base, q):
    moduli = tuple(base) + (q,)
    period = lcm(*(int(sp.n_order(2, p)) for p in moduli))
    modulus = prod(moduli)
    A = np.array([pow(2, e, modulus) for e in range(period)], dtype=np.int64)
    dist2 = np.bincount(((A[:, None] + A[None, :]) % modulus).ravel(),
                        minlength=modulus).astype(np.int64)
    dist3 = np.zeros(modulus, dtype=np.int64)
    for a in A.tolist():
        dist3 += np.roll(dist2, a)
    x = np.arange(modulus)
    p0, p1, p2 = base
    cells = np.zeros((p0, p1, p2, q), dtype=np.int64)
    np.add.at(cells, (x % p0, x % p1, x % p2, x % q), dist3)
    mins, maxs = [], []
    cube = period ** 3
    for t0 in range(p0):
        m0 = np.arange(p0) != t0
        for t1 in range(p1):
            m1 = np.arange(p1) != t1
            for t2 in range(p2):
                m2 = np.arange(p2) != t2
                tail = cells[m0][:, m1][:, :, m2].sum(axis=(0, 1, 2))
                maxs.append(Fraction(int(tail.max()), cube))
    return maxs

GEN = [29, 43, 37, 41, 73, 47, 53, 89, 127, 59, 61, 67]
CASES = {
    "A/B/C/D (357)": ((3, 5, 7), [11, 13, 17, 19, 23, 31] + GEN),
    "E_3711": ((3, 7, 11), [13, 17, 19, 23, 31] + GEN[:6]),
    "F_3713": ((3, 7, 13), [17, 19, 23, 31] + GEN[:3]),
    "G_3717": ((3, 7, 17), [19, 23, 31] + GEN[:2]),
    "H_3719": ((3, 7, 19), [23, 31]),
    "I_3511": ((3, 5, 11), [13, 17, 19, 23, 31] + GEN[:7]),
    "J_3513": ((3, 5, 13), [17, 19, 23, 31] + GEN[:5]),
    "K_3517": ((3, 5, 17), [19, 23, 31] + GEN[:3]),
    "L_3519": ((3, 5, 19), [23, 31] + GEN[:1]),
    "M_no3": ((5, 7, 11), [13, 17, 19, 23, 31] + GEN[:0]),
}
th = Fraction(1, 83)
for name, (base, slots) in CASES.items():
    bad = []
    for q in slots:
        maxs = my_table(base, q)
        m = min(maxs)   # min over v of K_{B,q}(v)
        if m < th:
            bad.append((q, float(m)))
    print(name, "slots:", len(slots),
          "all K_min >= 1/83" if not bad else f"VIOLATIONS: {bad}")
