#!/usr/bin/env python3
"""Focused growth study of the bad stratum v2(xi) = rho+2, plus direct
verification of the extreme tuples (exact integer phases, direct summation)."""
import numpy as np, random
from math import log2
from t1twist_n1 import (dense_coeffs, Heval_np, phase_ints, all_twists,
                        direct_twist, v2_index_array, draw, v2)

random.seed(77)

def max_on_stratum(N, rho, A, Ap, v, t):
    absT = all_twists(N, A, Ap, v)
    n = 1 << N
    xi = np.arange(n)
    if t < N:
        mask = ((xi % (1 << t)) == 0) & ((xi % (1 << (t + 1))) != 0)
    else:
        mask = xi == 0
    vals = np.where(mask, absT, -1.0)
    j = int(np.argmax(vals))
    return j, float(absT[j]), absT

print("== growth of max_{v2(xi)=rho+2} |T_N(xi)|, fixed draws, N=10..24 ==")
for rho in (1, 2, 3):
    # fix (A, A', delta, eta) once, reduce v mod 2^N at each N
    random.seed(1000 + rho)
    A, Ap, v0, delta, eta = draw(rho, 24)
    print(f"rho={rho}: A={A} A'={Ap} delta={delta} eta={eta} v0={v0}")
    prev = None
    for N in range(10, 25, 2):
        v = v0 % (1 << N)
        j, mT, _ = max_on_stratum(N, rho, A, Ap, v, rho + 2)
        lg = log2(mT) if mT > 1e-3 else float("-inf")
        ratio = mT / 2 ** ((N + rho) / 2)
        slope = (lg - prev) / 2 if prev is not None and lg > 0 else float("nan")
        print(f"  N={N}: max|T|=2^{lg:.3f}  ratio={ratio:9.4f}  "
              f"xi*={j} (v2={v2(j) if j else 'inf'})  dlog2/dN={slope:.3f}")
        prev = lg

print("\n== direct verification of extreme tuples (no FFT) ==")
# the sweep's global worst: N=22 rho=1
for (N, rho, A, Ap, v, xi) in [
        (22, 1, 52501, 51115, 4192780, 59800),
        (18, 1, None, None, None, None)]:
    if A is None:
        continue
    dv = direct_twist(N, A, Ap, v, xi)
    scale = 2 ** ((N + rho) / 2)
    print(f"  N={N} rho={rho} A={A} A'={Ap} v={v} xi={xi} (v2(xi)={v2(xi)}): "
          f"|T|={dv:.4f} = 2^{log2(dv):.4f}, ratio={dv/scale:.5f}, "
          f"2^(2N/3)={2**(2*N/3):.1f}")

print("\n== fresh independent counterexample hunt at N=20,22 (new seeds) ==")
for seedn, N, rho in [(5001, 20, 1), (5002, 22, 1), (5003, 20, 2), (5004, 22, 3)]:
    random.seed(seedn)
    A, Ap, v, delta, eta = draw(rho, N)
    j, mT, absT = max_on_stratum(N, rho, A, Ap, v, rho + 2)
    dv = direct_twist(N, A, Ap, v, j)
    scale = 2 ** ((N + rho) / 2)
    print(f"  N={N} rho={rho} A={A} A'={Ap} v={v}: xi*={j} "
          f"|T|_fft={mT:.3f} |T|_direct={dv:.3f} ratio={dv/scale:.4f} "
          f"log2|T|={log2(dv):.3f} vs 2N/3={2*N/3:.2f}")
    # structure of the maximizing xi-set: all xi with ratio > 8
    big = np.where(absT / scale > 8)[0]
    if big.size:
        exs = big[:8]
        print(f"    #xi with ratio>8: {big.size}; sample xi: {list(map(int, exs))}")
        print(f"    their v2: {[v2(int(x)) for x in exs]}; "
              f"xi'=xi/2^rho mod 16: {[ (int(x)>>rho)%16 for x in exs]}")

print("\n== N=24 single shot, rho=1 (256MB FFT) ==")
random.seed(9001)
A, Ap, v, delta, eta = draw(1, 24)
j, mT, absT = max_on_stratum(24, 1, A, Ap, v, 3)
scale = 2 ** ((24 + 1) / 2)
print(f"  N=24 rho=1 A={A} A'={Ap} v={v}: xi*={j} max|T|={mT:.2f}=2^{log2(mT):.3f} "
      f"ratio={mT/scale:.4f}  (2N/3={16.0})")
print("DONE")
