#!/usr/bin/env python3
"""FABLE_TIED_V2: exact 2-adic numerics for the tied-leg (w3=w4) square-root claim.

H_s(X) = (log(1+2^s X) - 2^s X + 2^{2s-1} X^2)/2^{3s}, coeff of X^k (k>=3):
  c_k(s) = (-1)^{k+1} 2^{s(k-3)}/k = (-1)^{k+1} 2^{s(k-3)-v2(k)} * inv(oddpart(k)).
All arithmetic exact mod 2^64 (numpy uint64 wraparound is exact ring arithmetic
mod 2^64; final phase masked to N bits, N <= 26 << 64, so phases are EXACT).
"""
import numpy as np, random, sys, json
from math import log2

random.seed(9)
M64 = (1 << 64) - 1

def v2(k):
    return (k & -k).bit_length() - 1

def dense_coeffs(s, bits=64, kcap=200):
    """np.uint64 dense coeff array for H_s mod 2^bits (bits<=64)."""
    tmp = {}
    kmax = 3
    for k in range(3, kcap):
        e = s * (k - 3) - v2(k)
        if e >= bits:
            continue
        odd = k >> v2(k)
        c = (pow(2, e, 1 << bits) * pow(odd, -1, 1 << bits)) % (1 << bits)
        if k % 2 == 0:
            c = ((1 << bits) - c) % (1 << bits)
        tmp[k] = c
        kmax = max(kmax, k)
    d = np.zeros(kmax + 1, dtype=np.uint64)
    for k, c in tmp.items():
        d[k] = np.uint64(c)
    return d

def int_coeffs(s, bits=96, kcap=400):
    """Python-int coeff dict mod 2^bits (for high-precision identity checks)."""
    out = {}
    for k in range(3, kcap):
        e = s * (k - 3) - v2(k)
        if e >= bits:
            continue
        odd = k >> v2(k)
        c = (pow(2, e, 1 << bits) * pow(odd, -1, 1 << bits)) % (1 << bits)
        if k % 2 == 0:
            c = ((1 << bits) - c) % (1 << bits)
        out[k] = c
    return out

D2 = dense_coeffs(2)
DINT = {s: int_coeffs(s) for s in (2, 3, 4, 5)}

def Heval_np(x, d):
    res = np.zeros_like(x)
    for k in range(len(d) - 1, -1, -1):
        res = res * x + d[k]
    return res

def Heval_int(x, cs, bits=96):
    m = (1 << bits) - 1
    kmax = max(cs)
    res = 0
    for k in range(kmax, 2, -1):
        res = (res * x) & m
        if k in cs:
            res = (res + cs[k]) & m
    res = (res * x * x * x) & m
    return res

def Tsum(N, A, Ap, v, d=D2):
    """Sigma_{x mod 2^N} e_{2^N}(A H(x) - A' H(x-v)), exact phases, float sum."""
    n = 1 << N
    mask = np.uint64(n - 1)
    tw = 2j * np.pi / n
    step = 1 << min(N, 22)
    A64 = np.uint64(A % (1 << 64)); Ap64 = np.uint64(Ap % (1 << 64))
    v64 = np.uint64(v % (1 << 64))
    tot = 0j
    for s0 in range(0, n, step):
        x = np.arange(s0, s0 + step, dtype=np.uint64)
        ph = (A64 * Heval_np(x, d) - Ap64 * Heval_np(x - v64, d)) & mask
        tot += np.exp(tw * ph.astype(np.float64)).sum()
    return tot

def Ssum(N, A, d=D2):
    n = 1 << N
    mask = np.uint64(n - 1)
    tw = 2j * np.pi / n
    step = 1 << min(N, 22)
    A64 = np.uint64(A % (1 << 64))
    tot = 0j
    for s0 in range(0, n, step):
        x = np.arange(s0, s0 + step, dtype=np.uint64)
        ph = (A64 * Heval_np(x, d)) & mask
        tot += np.exp(tw * ph.astype(np.float64)).sum()
    return tot

def draw(rho, N):
    A = 2 * random.randrange(1, 1 << 15) + 1
    delta = (2 * random.randrange(0, 1 << 9) + 1) * random.choice((1, -1))
    Ap = A + (1 << rho) * delta
    eta = (2 * random.randrange(0, 1 << 9) + 1) * random.choice((1, -1))
    v = ((1 << (rho + 1)) * eta) % (1 << N)
    return A, Ap, v, delta, eta

# ---------------------------------------------------------------- (4) identities
def check_identities():
    print("== (4) Identity checks (mod 2^30, computed with 96-bit precision) ==")
    ok1 = ok2 = True
    mod30 = (1 << 30) - 1
    for s in (2, 3, 4):
        cs = DINT[s]; cs1 = DINT[s + 1]
        # I1: k*c_k(s) == (-1)^{k+1} 2^{s(k-3)}  (coeff of X^{k-1} in X^2/(1+2^s X))
        for k in range(3, 40):
            lhs = (k * cs.get(k, 0)) & mod30
            rhs = pow(2, s * (k - 3), 1 << 30)
            if k % 2 == 0:
                rhs = (-rhs) & mod30
            if lhs != rhs:
                ok1 = False; print(f"  I1 FAIL s={s} k={k}: {lhs} != {rhs}")
        # I2: 2^k c_k(s) == 8 c_k(s+1) mod 2^30
        for k in range(3, 40):
            lhs = (pow(2, k, 1 << 40) * cs.get(k, 0)) & mod30
            rhs = (8 * cs1.get(k, 0)) & mod30
            if lhs != rhs:
                ok2 = False; print(f"  I2 FAIL s={s} k={k}")
    print(f"  I1 (H_s' = X^2/(1+2^s X)):        {'PASS' if ok1 else 'FAIL'}")
    print(f"  I2 (H_s(2X) = 8 H_{{s+1}}(X)):      {'PASS' if ok2 else 'FAIL'}")
    # I3 at 4000 random points: H_s(2x)-H_s(2x-2w) == 8(H_{s+1}(x)-H_{s+1}(x-w)) mod 2^30
    ok3 = True
    for _ in range(4000):
        s = random.choice((2, 3, 4))
        x = random.randrange(1 << 28); w = random.randrange(1, 1 << 20)
        lhs = (Heval_int(2 * x, DINT[s]) - Heval_int(2 * x - 2 * w, DINT[s])) & mod30
        rhs = (8 * (Heval_int(x, DINT[s + 1]) - Heval_int(x - w, DINT[s + 1]))) & mod30
        if lhs != rhs:
            ok3 = False; print(f"  I3 FAIL s={s} x={x} w={w}"); break
    print(f"  I3 (J_{{s,2w}}(2X) = 4 J_{{s+1,w}}(X)) at 4000 random pts: {'PASS' if ok3 else 'FAIL'}")
    # low-order structure: c3=1/3, c4=-1, v2(c_k)>=4 k>=5
    c3 = DINT[2][3]; c4 = DINT[2][4]
    print(f"  c3*3 mod 2^30 = {(c3*3)&mod30} (want 1); c4 mod 2^30 = {c4&mod30} (want {(-1)&mod30})")
    vals = {k: v2(DINT[2][k]) if DINT[2][k] else 99 for k in range(5, 12)}
    print(f"  v2(c_k) k=5..11: {vals}  (want all >= 4)")
    return ok1 and ok2 and ok3

# ---------------------------------------------------------------- (1) resonant
def resonant_sweep():
    print("\n== (1) Resonant stratum v2(v)=rho+1: ratio |T_N| / 2^((N+rho)/2) ==")
    results = {}
    plans = [(20, 30), (22, 8), (24, 4)]
    for rho in range(1, 7):
        rows = []
        for N, ndraws in plans:
            for _ in range(ndraws):
                A, Ap, v, delta, eta = draw(rho, N)
                t = abs(Tsum(N, A, Ap, v))
                ratio = t / 2 ** ((N + rho) / 2)
                rows.append((N, A, Ap, v, t, ratio))
        mx = max(r[5] for r in rows)
        worst = max(rows, key=lambda r: r[5])
        results[rho] = (rows, mx, worst)
        print(f"  rho={rho}: {len(rows)} draws, max ratio={mx:.6f}  "
              f"worst draw N={worst[0]} A={worst[1]} A'={worst[2]} v={worst[3]} |T|={worst[4]:.3f} "
              f"log2|T|={log2(worst[4]) if worst[4]>0 else float('-inf'):.3f}")
    # a few N=26 spot checks
    print("  N=26 spot checks:")
    for rho in (1, 2, 3):
        A, Ap, v, _, _ = draw(rho, 26)
        t = abs(Tsum(26, A, Ap, v))
        print(f"    rho={rho} A={A} A'={Ap} v={v}: |T|={t:.4f} ratio={t/2**((26+rho)/2):.6f}")
    return results

def growth_fit():
    print("\n== (1b) Growth exponent: fixed draw, N=12..25 ==")
    for rho in (1, 2, 3, 4):
        A, Ap, v0, delta, eta = draw(rho, 25)
        xs, ys = [], []
        line = []
        for N in range(12, 26):
            v = v0 % (1 << N)
            t = abs(Tsum(N, A, Ap, v))
            line.append(f"{log2(t) if t > 1e-6 else float('-inf'):.2f}")
            if t > 1e-6:
                xs.append(N); ys.append(log2(t))
        if len(xs) >= 3:
            n = len(xs)
            sx, sy = sum(xs), sum(ys)
            sxx = sum(a * a for a in xs); sxy = sum(a * b for a, b in zip(xs, ys))
            slope = (n * sxy - sx * sy) / (n * sxx - sx * sx)
        else:
            slope = float('nan')
        print(f"  rho={rho} A={A} A'={Ap} v={v0}: log2|T_N| = [{', '.join(line)}], slope={slope:.4f}")

def rho1_vanishing():
    print("\n== (1c) rho=1 vanishing claim: |T_N| for 60 random rho=1 resonant draws, N=18 ==")
    mx = 0.0; nonzero = []
    for _ in range(60):
        A, Ap, v, _, _ = draw(1, 18)
        t = abs(Tsum(18, A, Ap, v))
        mx = max(mx, t)
        if t > 1e-5:
            nonzero.append((A, Ap, v, t))
    print(f"  max |T_18| over 60 draws = {mx:.3e}  ({'ALL ZERO (numerically)' if not nonzero else f'{len(nonzero)} NONZERO'})")
    if nonzero:
        for r in nonzero[:5]:
            print(f"    nonzero: A={r[0]} A'={r[1]} v={r[2]} |T|={r[3]:.4f} log2={log2(r[3]):.3f}")
    return mx, nonzero

# ---------------------------------------------------------------- (2) sharpness
def sharpness():
    print("\n== (2) Single-character germ |S_N(A)| vs claim 2^(2N/3) at N=0 mod 3 ==")
    for A in (1, 3, 5, 11, 101):
        line = []
        for N in range(2, 25):
            t = abs(Ssum(N, A))
            lg = log2(t) if t > 1e-6 else None
            line.append(f"N={N}:{'0' if lg is None else f'{lg:.3f}'}")
        print(f"  A={A}: log2|S_N| = " + " ".join(line))
    # exactness check at N=6,...,24 multiples of 3 for A=1..some odds
    print("  exactness |S_N| == 2^(2N/3) for N=6,9,...,24:")
    for A in (1, 3, 5, 11, 101):
        errs = []
        for N in range(6, 25, 3):
            t = abs(Ssum(N, A))
            errs.append(abs(t - 2 ** (2 * N / 3)))
        print(f"    A={A}: max abs deviation = {max(errs):.3e}")
    # recursion C_M = 4 C_{M-3}
    print("  recursion C_M/C_{M-3} (complex), A=1:")
    Cs = {N: Ssum(N, 1) for N in range(0, 16)}
    for N in range(3, 16):
        den = Cs[N - 3]
        if abs(den) > 1e-9:
            print(f"    C_{N}/C_{N-3} = {Cs[N]/den:.6f}")
        else:
            print(f"    C_{N-3} = 0 (|C_{N}| = {abs(Cs[N]):.3e})")

# ---------------------------------------------------------------- (3) non-resonant
def nonresonant_map():
    print("\n== (3) Non-resonant map: t = v2(v), ratio |T_N|/2^((N+rho)/2), N=16 & N=22 ==")
    print("  (resonant is t = rho+1; 8 draws per cell, report max ratio and max log2|T|-N/2 growth)")
    for rho in (1, 2, 3):
        for t in range(0, rho + 4):
            cells = []
            for N in (16, 22):
                mx = 0.0
                for _ in range(8):
                    A = 2 * random.randrange(1, 1 << 15) + 1
                    delta = (2 * random.randrange(0, 1 << 9) + 1) * random.choice((1, -1))
                    Ap = A + (1 << rho) * delta
                    eta = (2 * random.randrange(0, 1 << 9) + 1) * random.choice((1, -1))
                    v = ((1 << t) * eta) % (1 << N)
                    tt = abs(Tsum(N, A, Ap, v))
                    mx = max(mx, tt)
                cells.append((N, mx, mx / 2 ** ((N + rho) / 2)))
            tag = " <== RESONANT" if t == rho + 1 else ""
            gr = (log2(cells[1][1]) - log2(cells[0][1])) / 6 if cells[0][1] > 1e-6 and cells[1][1] > 1e-6 else float('nan')
            print(f"  rho={rho} t={t}: N=16 maxratio={cells[0][2]:9.4f}  N=22 maxratio={cells[1][2]:9.4f}  "
              f"d(log2 maxT)/dN~{gr:.3f}{tag}")

if __name__ == "__main__":
    ok = check_identities()
    sharpness()
    rho1_vanishing()
    resonant_sweep()
    growth_fit()
    nonresonant_map()
    print("\nDONE")
