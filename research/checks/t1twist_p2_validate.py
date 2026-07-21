#!/usr/bin/env python3
"""Validation + refutation drill-down for the T1-twist probe."""
import numpy as np
from t1twist_p2 import evalH, CS, MAXK

def phases(N, A, Ap, v):
    n = 1 << N
    xs = np.arange(n, dtype=np.uint64)
    Hx = evalH(xs)
    Hxv = evalH(xs - np.uint64(v % (1 << 64)))
    Phi = (np.uint64(A) * Hx - np.uint64(Ap % (1 << 64)) * Hxv) & np.uint64(n - 1)
    return Phi

def T_direct(N, Phi, xi):
    n = 1 << N
    xs = np.arange(n, dtype=np.uint64)
    ph = (Phi + np.uint64(xi % n) * xs) & np.uint64(n - 1)
    return np.exp(2j * np.pi * ph.astype(np.float64) / n).sum()

def v2(x):
    return (x & -x).bit_length() - 1 if x else 10**9

# --- Validation 1: reproduce V2 published value ---
# V2: N=20, rho=3, A=27731, A'=35835, v=1038448 -> |T(0)| = 11569.94
N = 20
A, Ap, v = 27731, 35835, 1038448
Phi = phases(N, A, Ap, v)
F = np.fft.fft(np.exp(2j * np.pi * Phi.astype(np.float64) / (1 << N)))
print("V2 check: |T(0)| =", abs(F[0]), " (V2 published 11569.94)")

# V2: rho=4 worst draw N=20 A=21691 A'=37323 v=1027232 |T|=16383.83
Phi2 = phases(20, 21691, 37323, 1027232)
F2 = np.fft.fft(np.exp(2j * np.pi * Phi2.astype(np.float64) / (1 << 20)))
print("V2 check2: |T(0)| =", abs(F2[0]), " (V2 published 16383.83)")

# --- Validation 2: untwisted rho=1,2 vanish ---
for rho, A0, delta, eta in ((1, 101, 3, 5), (2, 55, -7, 3)):
    Ap0 = A0 + (delta << rho)
    v0 = eta << (rho + 1)
    P = phases(18, A0, Ap0, v0)
    FF = np.fft.fft(np.exp(2j * np.pi * P.astype(np.float64) / (1 << 18)))
    print(f"rho={rho} untwisted |T(0)| = {abs(FF[0]):.2e} (should be ~0)")

# --- Drill-down: argmax twist structure and direct verification ---
print("\n--- argmax structure: N, rho, xi*, v2(xi*), ratio, direct-sum check ---")
rng = np.random.default_rng(7)
for (N, rho) in ((16, 1), (18, 1), (20, 1), (20, 3), (22, 1), (24, 1)):
    n = 1 << N
    A = int(rng.integers(1, 1 << 12)) * 2 + 1
    delta = int(rng.integers(0, 1 << 6)) * 2 + 1
    eta = int(rng.integers(0, 1 << 6)) * 2 + 1
    Ap = A + (delta << rho)
    v = eta << (rho + 1)
    Phi = phases(N, A, Ap, v)
    F = np.fft.fft(np.exp(2j * np.pi * Phi.astype(np.float64) / n))
    m_star = int(np.argmax(np.abs(F)))
    xi_star = (-m_star) % n
    tgt = 2.0 ** ((N + rho) / 2)
    ratio = abs(F[m_star]) / tgt
    Tdir = T_direct(N, Phi, xi_star)
    # top-5 magnitudes and their v2 classes
    idx = np.argsort(np.abs(F))[::-1][:5]
    tops = [(int((-int(i)) % n), v2(int((-int(i)) % n)) if (-int(i)) % n else 'inf',
             f"{abs(F[i])/tgt:.3f}") for i in idx]
    print(f"N={N} rho={rho} A={A} d={delta} eta={eta}: xi*={xi_star} v2(xi*)={v2(xi_star)}"
          f" ratio={ratio:.4f} |T_fft|={abs(F[m_star]):.2f} |T_direct|={abs(Tdir):.2f}")
    print(f"    top5 (xi, v2, ratio): {tops}")
    print(f"    log2 sup|T| = {np.log2(abs(F[m_star])):.3f}  vs (2N+rho+1)/3 = {(2*N+rho+1)/3:.3f}")
