#!/usr/bin/env python3
"""Class-wise profile of |T(xi)| over v2(xi), testing the P2 classification:
   v2<rho: 0 | =rho: <=2^{5/2}*tgt, half zero | =rho+1: 0 | =rho+2: CUSP ~2^{(M-3)/6}, half zero
   | =rho+3: 0 | >=rho+4: <=8*tgt."""
import numpy as np
from t1twist_p2 import evalH

def profile(N, rho, A, delta, eta):
    n = 1 << N
    Ap = A + (delta << rho)
    v = eta << (rho + 1)
    xs = np.arange(n, dtype=np.uint64)
    Phi = (np.uint64(A) * evalH(xs) - np.uint64(Ap) * evalH(xs - np.uint64(v))) & np.uint64(n - 1)
    F = np.fft.fft(np.exp(2j * np.pi * Phi.astype(np.float64) / n))
    absT = np.abs(F)  # index m corresponds to xi = -m mod n; v2-classes invariant
    tgt = 2.0 ** ((N + rho) / 2)
    m = np.arange(n)
    v2arr = np.full(n, N, dtype=int)
    tmp = m.copy(); tmp[0] = 0
    for b in range(N):
        nz = tmp > 0
        odd = nz & (tmp % 2 == 1)
        v2arr[odd] = b
        tmp[odd] = 0
        tmp[nz & ~odd] //= 2
    print(f"\nN={N} rho={rho} A={A} A'={Ap} v={v}  (target 2^((N+rho)/2)={tgt:.1f})")
    print(f"{'v2(xi)':>7} {'#xi':>9} {'max|T|/tgt':>11} {'zero-frac':>10}")
    for t in sorted(set(v2arr.tolist())):
        idx = v2arr == t
        cnt = int(idx.sum())
        mx = absT[idx].max() / tgt
        zf = float((absT[idx] < 1e-5 * tgt).mean())
        tag = ""
        if t < rho: tag = "  <- case(i): expect 0"
        elif t == rho: tag = "  <- xi' odd: expect <=5.66, half zero"
        elif t == rho + 1: tag = "  <- expect 0"
        elif t == rho + 2: tag = "  <- CUSP class"
        elif t == rho + 3: tag = "  <- expect 0"
        elif t < N: tag = "  <- expect <=8"
        print(f"{t:>7} {cnt:>9} {mx:>11.4f} {zf:>10.3f}{tag}")

for (N, rho, A, delta, eta) in ((18, 1, 4033, 5, 9), (18, 2, 1207, -3, 21),
                                (20, 3, 2461, 37, 111), (20, 1, 6829, 29, 7),
                                (16, 4, 355, 9, 5)):
    profile(N, rho, A, delta, eta)
