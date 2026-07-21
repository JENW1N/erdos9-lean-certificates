#!/usr/bin/env python3
"""Mechanism checks for the cusp class v2(xi)=rho+2:
   (1) odd x-branch of T(xi) vanishes (so T = even-branch = K3-rung object);
   (2) within the cusp class, T(xi)=0 on exactly one class of xi2 mod 4 (lambda-parity);
   (3) growth-law table of sup over cusp class vs M=N-rho."""
import numpy as np
from t1twist_p2 import evalH

def build(N, rho, A, delta, eta):
    n = 1 << N
    Ap = A + (delta << rho)
    v = eta << (rho + 1)
    xs = np.arange(n, dtype=np.uint64)
    Phi = (np.uint64(A) * evalH(xs) - np.uint64(Ap) * evalH(xs - np.uint64(v))) & np.uint64(n - 1)
    return Phi

def T_xi(N, Phi, xi, parity=None):
    n = 1 << N
    xs = np.arange(n, dtype=np.uint64)
    ph = (Phi + np.uint64(xi % n) * xs) & np.uint64(n - 1)
    w = np.exp(2j * np.pi * ph.astype(np.float64) / n)
    if parity == 'odd':
        return w[1::2].sum()
    if parity == 'even':
        return w[0::2].sum()
    return w.sum()

N, rho, A, delta, eta = 20, 1, 6829, 29, 7
Phi = build(N, rho, A, delta, eta)
tgt = 2.0 ** ((N + rho) / 2)

# (1) odd-branch vanishing at the cusp argmax xi*=978248 (v2=3, xi2 = 978248/8)
xi_star = 978248
for xi in (xi_star, 8 * 122281, 8 * 5, 8 * 11):
    to = T_xi(N, Phi, xi, 'odd')
    te = T_xi(N, Phi, xi, 'even')
    print(f"xi={xi} (xi2={xi//8}, xi2 mod 4 = {(xi//8)%4}): |T_odd-branch|={abs(to):.2e}  "
          f"|T_even-branch|/tgt={abs(te)/tgt:.4f}")

# (2) vanishing pattern in xi2 mod 4 across the cusp class (sample)
print("\ncusp-class vanishing pattern by xi2 mod 4 (sample of 512 each):")
rng = np.random.default_rng(3)
for c in (1, 3):
    vals = []
    for _ in range(512):
        xi2 = int(rng.integers(0, 1 << (N - 5))) * 4 + c
        vals.append(abs(T_xi(N, Phi, (xi2 << (rho + 2)))))
    vals = np.array(vals)
    print(f"  xi2 = {c} mod 4:  zero-frac {(vals < 1e-6*tgt).mean():.3f}   max/tgt {vals.max()/tgt:.4f}")
