#!/usr/bin/env python3
"""
FABLE T1-TWIST P2 probe (Fourier route).
Exact phases: H coefficients c_k = (-1)^{k+1} 2^{2k-6-v2(k)} inv(odd(k)) mod 2^64,
Horner in uint64 (= exact ring arithmetic mod 2^64), masked to N bits.
FFT gives ALL twisted sums T(xi) at once; ifft(|F|^2) gives ALL autocorrelations R(h).

Checks per configuration (A odd, d=A'-A=2^rho*delta, v=2^{rho+1}eta):
  C1: T(xi)=0 for v2(xi)<rho            [case (i) exact vanishing]
  C2: T(xi)=0 for xi=2^rho*xi', xi' odd [odd-twist vanishing]
  C3: max |T(xi)|/2^{(N+rho)/2} over ALL xi  [T1-twist truth probe]
  C4: R(h)=0 for h odd
  C5: max_h |R(h)|/2^{(N+rho+tau)/2}, tau=v2(h)>=1   [<= 2^{5/2}=5.657 predicted]
  C6: S1=sum_h|R(h)| vs 2^{(3N+rho)/2} (route ceiling) and vs 2^{N+rho} (target need)
  C7: Parseval flatness: mean over xi in 2^rho Z of |T|^2 == 2^{N+rho}
"""
import numpy as np

BITS = 64
M64 = np.uint64(0xFFFFFFFFFFFFFFFF)

def hcoeffs(K=48):
    Mint = 1 << BITS
    cs = {}
    for k in range(3, K + 1):
        v2k = (k & -k).bit_length() - 1
        e = 2 * k - 6 - v2k
        if e >= BITS:
            continue
        odd = k >> v2k
        c = ((-1) ** (k + 1) * (1 << e) * pow(odd, -1, Mint)) % Mint
        cs[k] = c
    return cs

CS = hcoeffs()
MAXK = max(CS)

def evalH(xs):
    """H(xs) mod 2^64, xs uint64 array."""
    acc = np.zeros_like(xs)
    for k in range(MAXK, 2, -1):
        acc = acc * xs
        c = CS.get(k)
        if c is not None:
            acc = acc + np.uint64(c)
    # now acc = sum_{k>=3} c_k x^{k-3}; multiply by x^3
    return acc * xs * xs * xs

def config(N, rho, A, delta, eta, seed_note=""):
    n = 1 << N
    Ap = A + (delta << rho)
    v = (eta << (rho + 1)) % n
    xs = np.arange(n, dtype=np.uint64)
    Hx = evalH(xs)
    Hxv = evalH((xs - np.uint64(v)))
    Phi = (np.uint64(A) * Hx - np.uint64(Ap % (1 << BITS)) * Hxv) & np.uint64(n - 1)
    f = np.exp(2j * np.pi * Phi.astype(np.float64) / n)
    F = np.fft.fft(f)          # F[m] = T(-m mod n); v2 and parity classes invariant under negation
    absF = np.abs(F)
    R = np.fft.ifft(absF ** 2)  # R[h] = sum_x f(x+h) conj(f(x)), exact identity
    absR = np.abs(R)

    m = np.arange(n)
    v2m = np.zeros(n, dtype=int)
    mm = m.copy(); mm[0] = 1
    v2arr = np.zeros(n, dtype=int)
    tmp = mm.copy()
    while True:
        even = (tmp % 2 == 0) & (tmp > 0)
        if not even.any():
            break
        v2arr[even] += 1
        tmp[even] //= 2
    v2arr[0] = N  # treat xi=0 as v2=N (deepest)

    tgt = 2.0 ** ((N + rho) / 2)

    # C1: v2(xi) < rho
    mask_low = v2arr < rho
    c1 = absF[mask_low].max() / tgt if mask_low.any() else 0.0
    # xi = 2^rho xi': indices with v2 == rho exactly -> xi' odd
    mask_odd = v2arr == rho
    c2 = absF[mask_odd].max() / tgt if mask_odd.any() else 0.0
    # even xi' (v2 > rho, incl 0)
    mask_even = v2arr > rho
    c3e = absF[mask_even].max() / tgt if mask_even.any() else 0.0
    c3 = absF.max() / tgt

    # autocorrelation checks
    h = np.arange(n)
    c4 = absR[1::2].max() / n  # odd h, relative to trivial 2^N
    # tau >= 1 shells
    ratios = []
    S1 = absR.sum()
    for tau in range(1, N):
        idx = (v2arr == tau)
        idx[0] = False
        if not idx.any():
            continue
        bound = 2.0 ** ((N + rho + tau) / 2)
        ratios.append(absR[idx].max() / bound)
    c5 = max(ratios) if ratios else 0.0
    c6a = S1 / 2.0 ** ((3 * N + rho) / 2)
    c6b = S1 / 2.0 ** (N + rho)
    # C7 Parseval flatness on support stratum
    sup = v2arr >= rho
    c7 = (absF[sup] ** 2).mean() / 2.0 ** (N + rho)
    return dict(N=N, rho=rho, A=A, delta=delta, eta=eta,
                c1=c1, c2=c2, c3even=c3e, c3=c3, c4=c4, c5=c5,
                S1ceil=c6a, S1need=c6b, parseval=c7)

def main():
    rng = np.random.default_rng(20260718)
    rows = []
    print(f"{'N':>3} {'rho':>3} {'A':>6} {'del':>4} {'eta':>4} | "
          f"{'C1 lo-xi':>9} {'C2 oddxi':>9} {'C3 evxi':>8} {'C3 all':>7} | "
          f"{'C4 oddh':>8} {'C5 Rsh':>7} {'S1/ceil':>8} {'S1/need':>8} {'Parsvl':>7}")
    for N in (14, 16, 18, 20):
        for rho in (1, 2, 3, 4, 5):
            if N - rho < 4:
                continue
            for trial in range(3):
                A = int(rng.integers(1, 1 << 12)) * 2 + 1
                delta = int(rng.integers(0, 1 << 6)) * 2 + 1
                if trial % 2:
                    delta = -delta
                eta = int(rng.integers(0, 1 << 6)) * 2 + 1
                r = config(N, rho, A, delta, eta)
                rows.append(r)
                print(f"{N:>3} {rho:>3} {A:>6} {delta:>4} {eta:>4} | "
                      f"{r['c1']:>9.2e} {r['c2']:>9.2e} {r['c3even']:>8.4f} {r['c3']:>7.4f} | "
                      f"{r['c4']:>8.1e} {r['c5']:>7.4f} {r['S1ceil']:>8.4f} {r['S1need']:>8.1f} {r['parseval']:>7.4f}")
    c3s = [r['c3'] for r in rows]
    c5s = [r['c5'] for r in rows]
    print("\nGLOBAL: max over all configs of sup_xi |T(xi)|/2^((N+rho)/2) =", f"{max(c3s):.5f}")
    print("GLOBAL: max shell ratio |R(h)|/2^((N+rho+tau)/2) =", f"{max(c5s):.5f}", "(terminal-lemma bound 2^(5/2)=5.657)")
    print("GLOBAL: S1/2^((3N+rho)/2) range:", f"[{min(r['S1ceil'] for r in rows):.4f}, {max(r['S1ceil'] for r in rows):.4f}]")
    print("GLOBAL: S1/2^(N+rho) (must be O(1) for triangle-ineq route) range:",
          f"[{min(r['S1need'] for r in rows):.1f}, {max(r['S1need'] for r in rows):.1f}]")

if __name__ == "__main__":
    main()
