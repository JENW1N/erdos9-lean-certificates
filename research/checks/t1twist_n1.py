#!/usr/bin/env python3
"""FABLE_T1TWIST_N1: exact 2-adic numerics for the twisted tied-leg sum

  T_N(xi) = Sigma_{x mod 2^N} e_{2^N}( A H(x) - A' H(x-v) + xi x ),

H = H_2 the cubically-normalized dyadic Postnikov germ, A,A' odd,
d = A'-A = 2^rho delta (delta odd), v = 2^{rho+1} eta (eta odd) -- resonant
stratum v2(v) = rho+1.  Target bound: |T_N(xi)| <= C 2^{(N+rho)/2} uniformly
in xi.

Method: phases are EXACT integers mod 2^N (Horner in numpy uint64 = exact
ring arithmetic mod 2^64, N <= 22 << 64; coefficient truncation exact since
v2(c_k) = 2k-6-v2(k) >= 64 for dropped k).  Then
  T_N(xi) = n * ifft(a)[xi],  a_x = e^{2 pi i f(x)/n},  n = 2^N,
so ONE FFT per draw yields every twist class xi in Z/2^N exactly
(float64 FFT error ~1e-8 absolute at n=2^22, vs claimed scale 2^{(N+rho)/2}
>= 2^5.5 -- separation > 6 orders; zero threshold 1e-3).
FFT values are spot-verified against direct summation.
"""
import numpy as np, random, sys
from math import log2

random.seed(20260718)
ZTHR = 1e-3          # below this = identically zero (validated by spot checks)

# ---------------------------------------------------------------- H coefficients
def v2(k):
    return (k & -k).bit_length() - 1

def dense_coeffs(s=2, bits=64, kcap=200):
    tmp = {}; kmax = 3
    for k in range(3, kcap):
        e = s * (k - 3) - v2(k)
        if e >= bits:
            continue
        odd = k >> v2(k)
        c = (pow(2, e, 1 << bits) * pow(odd, -1, 1 << bits)) % (1 << bits)
        if k % 2 == 0:
            c = ((1 << bits) - c) % (1 << bits)
        tmp[k] = c; kmax = max(kmax, k)
    d = np.zeros(kmax + 1, dtype=np.uint64)
    for k, c in tmp.items():
        d[k] = np.uint64(c)
    return d

D2 = dense_coeffs()

def Heval_np(x, d=D2):
    res = np.zeros_like(x)
    for k in range(len(d) - 1, -1, -1):
        res = res * x + d[k]
    return res

# ---------------------------------------------------------------- core sums
def phase_ints(N, A, Ap, v):
    """exact integer phases f(x) = A H(x) - A' H(x-v) mod 2^N, x = 0..2^N-1"""
    n = 1 << N
    mask = np.uint64(n - 1)
    x = np.arange(n, dtype=np.uint64)
    A64 = np.uint64(A % (1 << 64)); Ap64 = np.uint64(Ap % (1 << 64))
    v64 = np.uint64(v % (1 << 64))
    return (A64 * Heval_np(x) - Ap64 * Heval_np(x - v64)) & mask

def all_twists(N, A, Ap, v):
    """|T_N(xi)| for ALL xi in Z/2^N via one FFT."""
    n = 1 << N
    ph = phase_ints(N, A, Ap, v)
    a = np.exp((2j * np.pi / n) * ph.astype(np.float64))
    T = np.fft.ifft(a) * n          # T[xi] = sum_x a_x e^{+2 pi i xi x / n}
    return np.abs(T)

def direct_twist(N, A, Ap, v, xi):
    """direct summation cross-check (exact phases, float accumulation)."""
    n = 1 << N
    ph = phase_ints(N, A, Ap, v).astype(np.float64)
    x = np.arange(n, dtype=np.float64)
    return abs(np.exp((2j * np.pi / n) * ((ph + xi * x) % n)).sum())

def v2_index_array(N):
    """v2 of each index 0..2^N-1, with v2(0) := N (deepest class)."""
    n = 1 << N
    out = np.zeros(n, dtype=np.int8)
    for b in range(1, N + 1):
        out[::1 << b] += 1
    return out

def draw(rho, N):
    A = 2 * random.randrange(1, 1 << 15) + 1
    delta = (2 * random.randrange(0, 1 << 9) + 1) * random.choice((1, -1))
    Ap = A + (1 << rho) * delta
    eta = (2 * random.randrange(0, 1 << 9) + 1) * random.choice((1, -1))
    v = ((1 << (rho + 1)) * eta) % (1 << N)
    return A, Ap, v, delta, eta

# ---------------------------------------------------------------- sweep
def classify_and_scan():
    """Main sweep.  Returns per-(N,rho) and per-(rho, v2(xi)) statistics."""
    plans = [(10, 8), (12, 8), (14, 6), (16, 4), (18, 3), (20, 2), (22, 2)]
    global_max = {"i": 0.0, "odd": 0.0, "even": 0.0}
    global_arg = {"i": None, "odd": None, "even": None}
    nonzero_i = []       # any nonzero in case (i)  v2(xi) < rho
    nonzero_odd = []     # any nonzero in case (ii)-odd  v2(xi) = rho
    depth_table = {}     # (rho, v2xi) -> max ratio over all draws/N
    perN_rows = []
    spot_fail = 0
    for N, ndraws in plans:
        v2s = v2_index_array(N)
        for rho in range(1, 6):
            case_i = v2s < rho
            case_o = v2s == rho
            case_e = v2s > rho          # includes xi = 0 (untwisted)
            scale = 2.0 ** ((N + rho) / 2)
            mx = {"i": 0.0, "odd": 0.0, "even": 0.0}
            for _ in range(ndraws):
                A, Ap, v, delta, eta = draw(rho, N)
                absT = all_twists(N, A, Ap, v)
                r = absT / scale
                for key, m in (("i", case_i), ("odd", case_o), ("even", case_e)):
                    if not m.any():
                        continue
                    j = np.argmax(np.where(m, r, -1.0))
                    if r[j] > mx[key]:
                        mx[key] = r[j]
                    if r[j] > global_max[key]:
                        global_max[key] = r[j]
                        global_arg[key] = (N, rho, A, Ap, v, int(j), absT[j])
                # nonzero detection in the predicted-vanishing cases
                for key, m, store in (("i", case_i, nonzero_i),
                                      ("odd", case_o, nonzero_odd)):
                    bad = np.where(m & (absT > ZTHR))[0]
                    if bad.size:
                        j = bad[np.argmax(absT[bad])]
                        store.append((N, rho, A, Ap, v, int(j), float(absT[j])))
                # depth profile in even case
                for t in range(rho + 1, N + 1):
                    m = v2s == t
                    if not m.any():
                        continue
                    val = float(np.max(np.where(m, r, -1.0)))
                    kk = (rho, t)
                    if val > depth_table.get(kk, -1):
                        depth_table[kk] = val
                # spot-verify 4 random xi against direct summation (N<=16)
                if N <= 16:
                    for _ in range(4):
                        xi = random.randrange(1 << N)
                        dv = direct_twist(N, A, Ap, v, xi)
                        if abs(dv - absT[xi]) > 1e-4 * max(1.0, absT[xi]):
                            spot_fail += 1
                            print(f"  SPOT FAIL N={N} rho={rho} xi={xi}: "
                                  f"fft={absT[xi]:.6f} direct={dv:.6f}")
            perN_rows.append((N, rho, ndraws, mx["i"], mx["odd"], mx["even"]))
            print(f"  N={N} rho={rho}: draws={ndraws}  max ratio  "
                  f"case(i)={mx['i']:.3e}  (ii)-odd={mx['odd']:.3e}  "
                  f"(ii)-even={mx['even']:.5f}")
    return dict(global_max=global_max, global_arg=global_arg,
                nonzero_i=nonzero_i, nonzero_odd=nonzero_odd,
                depth_table=depth_table, perN_rows=perN_rows,
                spot_fail=spot_fail)

def adversarial_scan():
    """structured small parameters, all xi via FFT, N = 14 and 16."""
    print("\n== adversarial structured scan (all xi, small structured A,delta,eta) ==")
    worst = (0.0, None)
    nz_odd = 0; nz_i = 0
    for N in (14, 16):
        v2s = v2_index_array(N)
        for rho in (1, 2, 3, 4):
            scale = 2.0 ** ((N + rho) / 2)
            for A in (1, 3, 5, 7):
                for delta in (1, -1, 3, -3):
                    for eta in (1, -1, 3, -3):
                        Ap = A + (1 << rho) * delta
                        v = ((1 << (rho + 1)) * eta) % (1 << N)
                        absT = all_twists(N, A, Ap, v)
                        r = absT / scale
                        j = int(np.argmax(r))
                        if r[j] > worst[0]:
                            worst = (float(r[j]), (N, rho, A, Ap, v, j))
                        nz_odd += int(((v2s == rho) & (absT > ZTHR)).any())
                        nz_i += int(((v2s < rho) & (absT > ZTHR)).any())
    print(f"  1024 structured sums: max ratio {worst[0]:.5f} at {worst[1]}")
    print(f"  configs with nonzero in case(i): {nz_i}, in case(ii)-odd: {nz_odd}")
    return worst, nz_i, nz_odd

if __name__ == "__main__":
    print("== main sweep: all 2^N twist classes per draw ==")
    res = classify_and_scan()
    gm, ga = res["global_max"], res["global_arg"]
    print("\n== GLOBAL MAX RATIOS |T_N(xi)| / 2^((N+rho)/2) ==")
    for k in ("i", "odd", "even"):
        print(f"  case {k}: {gm[k]:.6f}   arg={ga[k]}")
    print(f"\n  case (i) nonzero count:  {len(res['nonzero_i'])}")
    for t in res["nonzero_i"][:10]:
        print(f"    {t}")
    print(f"  case (ii)-odd nonzero count: {len(res['nonzero_odd'])}")
    for t in res["nonzero_odd"][:10]:
        print(f"    {t}")
    print(f"  FFT-vs-direct spot check failures: {res['spot_fail']}")
    print("\n== depth table: max ratio by (rho, v2(xi)) over all N, draws ==")
    dt = res["depth_table"]
    rhos = sorted({k[0] for k in dt}); ts = sorted({k[1] for k in dt})
    hdr = "  rho\\t " + " ".join(f"{t:>7d}" for t in ts)
    print(hdr)
    for rho in rhos:
        row = " ".join(f"{dt.get((rho,t), float('nan')):7.3f}" if (rho, t) in dt
                       else "      -" for t in ts)
        print(f"  {rho:>5d} {row}")
    adversarial_scan()
    print("\nDONE")
