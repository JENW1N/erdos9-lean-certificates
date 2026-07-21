#!/usr/bin/env python3
"""
FABLE_BMJ_TEST — the B-vs-(MJ) deciding test (§2.3 of FABLE_THREE_FRONT_CORE.md).

QUESTION. Two fronts estimate the SAME Type-II bilinear sum over the prime field,
twisted by different 2-adic-digit kernels:

  NTM (B):      psi = chi, a MULTIPLICATIVE Dirichlet character mod 2^j on 1+4Z_2.
                chi(mn) = chi(m)chi(n).  Linear phase in the 2-adic-LOG coordinate.
  Johnson (MJ): psi = w_k, a WALSH function of the binary DIGIT vector.
                s2(mn) != s2(m)+s2(n) (carries).  Linear phase in the DIGIT coordinate.

Shared finite Postnikov domain:  G = 1 + 4 Z / 2^n Z  =  <5> mod 2^n,
cyclic of order N = 2^{n-2}; every m in G is m = 5^L mod 2^n with L in Z/N the
2-adic discrete log (the "log_2 coordinate change" the task names).

  * Multiplicative characters:  chi_j(5^L) = e(jL/N),  j in Z/N.  (order 2^{n-2}
    = conductor up to 2^n.)  These DIAGONALISE multiplication.
  * Walsh functions of a single binary bit r:  f_r(m) = (-1)^{bit_r(m)}.  These do
    NOT diagonalise multiplication (carry coupling).

EXACT TRANSFER IDENTITY (the whole test).  Expand a Walsh bit in the multiplicative
basis on G:  f_r(m) = sum_j chat_j(r) chi_j(m),  chat(r) = DFT over L of L->f_r(5^L).
Then, because chi_j(mn)=chi_j(m)chi_j(n),

   sum_{m,n} a_m b_n f_r(mn)
       = sum_j chat_j(r) ( sum_m a_m chi_j(m) )( sum_n b_n chi_j(n) ).          (T)

So ONE inner bilinear estimate for the chi-family (|sum a_m chi_j(m)| <= B for all j)
covers the Walsh family with loss EXACTLY  ||chat(r)||_1 = sum_j |chat_j(r)|  (the
ell^1 / Wiener norm of the Walsh bit's multiplicative spectrum).

  ||chat(r)||_1 = O(1)  bounded  ->  carry coord-change is bounded-distortion
                                     -> chi-estimate transfers -> SAME CORE.
  ||chat(r)||_1 -> infinity        ->  unbounded distortion, irreducible carry
                                     nonlinearity -> chi-estimate does NOT cover
                                     the Walsh family -> TWO SHOTS.

Parseval: sum_j |chat_j|^2 = 1 (|f_r|=1), so ||chat||_1 in [1, sqrt(N)] and
||chat(r)||_1^2 = effective number of multiplicative frequencies (conductors) the
Walsh bit spreads across = the DISTORTION.

We compute chat(r) exactly by FFT, verify identity (T) on random a,b, and read the
verdict off the growth of ||chat(r)||_1 for DEEP bits (r small, low frequency) vs
MESOSCOPIC bits (r ~ n/2).
"""
import numpy as np

def bits_of_powers(n):
    """Return array x[L] = 5^L mod 2^n for L=0..N-1, N=2^{n-2}."""
    N = 1 << (n - 2)
    M = 1 << n
    x = np.empty(N, dtype=np.uint64)
    cur = 1
    for L in range(N):
        x[L] = cur
        cur = (cur * 5) & (M - 1)
    return x  # x[L] = 5^L mod 2^n, all == 1 mod 4

def walsh_bit_spectrum(n, r):
    """Multiplicative-character spectrum chat_j(r) of the Walsh bit f_r(m)=(-1)^{bit_r m}
       as a function of the 2-adic log L (m = 5^L). Returns chat (complex, length N)."""
    x = bits_of_powers(n)
    bit = ((x >> np.uint64(r)) & np.uint64(1)).astype(np.float64)
    f = 1.0 - 2.0 * bit          # (-1)^{bit_r}, in {+1,-1}
    chat = np.fft.fft(f) / len(f)  # chat_j = (1/N) sum_L f(L) e(-jL/N)
    return chat

def spectrum_stats(chat):
    a = np.abs(chat)
    l1 = a.sum()                      # Wiener norm; =1 iff a single character
    l2sq = (a * a).sum()              # = 1 by Parseval
    mx = a.max()                      # dominant single-character mass
    p = (a * a) / l2sq                # power distribution
    supp = int((a > 1e-9).sum())      # number of active characters
    pr = 1.0 / (p * p).sum()          # participation ratio (effective # modes)
    return dict(l1=l1, l2sq=l2sq, maxcoef=mx, support=supp, pr=pr)

def verify_transfer_identity(n, r, trials=3, seed=0):
    """Numerically confirm identity (T): the Walsh bilinear form equals the
       chat-weighted sum of rank-1 multiplicative bilinear forms. Exact machinery check."""
    rng = np.random.default_rng(seed)
    x = bits_of_powers(n); N = len(x); M = 1 << n
    bit = ((x >> np.uint64(r)) & np.uint64(1)).astype(np.float64)
    f = 1.0 - 2.0 * bit
    chat = np.fft.fft(f) / N
    # precompute chi_j(m)=e(jL/N): the DFT matrix acts via FFT of the coeff vectors
    Ls = np.arange(N)
    worst = 0.0
    for _ in range(trials):
        a = rng.standard_normal(N) + 1j * rng.standard_normal(N)
        b = rng.standard_normal(N) + 1j * rng.standard_normal(N)
        # LHS: sum_{L1,L2} a_{L1} b_{L2} f_r(5^{L1+L2})  (mn = 5^{L1+L2}, index mod N)
        # = sum over convolution: for each s, f(s) * (sum_{L1} a_{L1} b_{s-L1})
        conv = np.fft.ifft(np.fft.fft(a) * np.fft.fft(b))   # conv[s]=sum a_L1 b_{s-L1} (cyclic)
        lhs = np.sum(f * conv)
        # RHS via (T): A_j = sum_L a_L chi_j(L)= sum_L a_L e(jL/N) = FFT(a) with +sign
        A = np.fft.fft(a[::1])  # sum_L a_L e(-jL/N) is np.fft; we need e(+): conj trick
        # chi_j(5^L)=e(+jL/N); sum_m a_m chi_j(m) = sum_L a_L e(+jL/N) = N*ifft? use explicit:
        Ap = np.fft.ifft(a) * N   # = sum_L a_L e(+2pi i jL/N)
        Bp = np.fft.ifft(b) * N
        rhs = np.sum(chat * Ap * Bp)
        worst = max(worst, abs(lhs - rhs) / (abs(lhs) + 1e-12))
    return worst

def main():
    print("="*94)
    print("FABLE_BMJ_TEST  —  does ONE inner bilinear (chi) estimate cover the Walsh (MJ) family?")
    print("Domain G = <5> mod 2^n = 1+4Z/2^nZ, order N=2^{n-2}; m=5^L (2-adic log L).")
    print("Loss factor of transferring the chi-estimate to Walsh bit r  =  ||chat(r)||_1.")
    print("="*94)

    # ---- 0. sanity: identity (T) holds exactly (machinery is correct) ----
    print("\n[0] EXACT TRANSFER IDENTITY (T) verification (rel. error of LHS vs chat-weighted RHS):")
    for (n, r) in [(14, 3), (14, 7), (16, 8), (18, 9)]:
        err = verify_transfer_identity(n, r)
        print(f"    n={n:2d}  bit r={r:2d}   max rel error = {err:.2e}   {'OK' if err<1e-9 else 'FAIL'}")

    # ---- 1. deep vs mesoscopic bits at a fixed n: the separating display ----
    n = 22
    N = 1 << (n - 2)
    print(f"\n[1] SPECTRAL SPREAD OF EACH WALSH BIT, n={n} (N=2^{n-2}={N}), sqrt(N)={np.sqrt(N):.1f}")
    print("    r  = binary bit position (deep=low r ; mesoscopic ~ n/2 ; high near n)")
    print(f"    {'r':>3} {'||chat||_1':>12} {'max coef':>10} {'support':>9} {'eff.modes(PR)':>13}  regime")
    rows = {}
    for r in range(2, n):
        st = spectrum_stats(walsh_bit_spectrum(n, r))
        rows[r] = st
        if r <= 6:
            reg = "DEEP (low-freq)"
        elif abs(r - n//2) <= 2:
            reg = "MESOSCOPIC"
        elif r >= n-3:
            reg = "high"
        else:
            reg = ""
        print(f"    {r:>3} {st['l1']:>12.3f} {st['maxcoef']:>10.4f} {st['support']:>9d} {st['pr']:>13.1f}  {reg}")

    # ---- 2. GROWTH with n at the mesoscopic scale r = n/2 (the decisive trend) ----
    print("\n[2] GROWTH of ||chat(r)||_1 with n, at fixed relative scale r = n//2 (mesoscopic):")
    print(f"    {'n':>3} {'N=2^{n-2}':>11} {'r=n//2':>7} {'||chat||_1':>12} {'sqrt(N)':>9} {'l1/sqrtN':>9} {'eff.modes':>10}")
    for n2 in range(10, 25, 2):
        r = n2 // 2
        st = spectrum_stats(walsh_bit_spectrum(n2, r))
        Nn = 1 << (n2 - 2)
        print(f"    {n2:>3} {Nn:>11} {r:>7} {st['l1']:>12.3f} {np.sqrt(Nn):>9.1f} {st['l1']/np.sqrt(Nn):>9.3f} {st['pr']:>10.1f}")

    # ---- 3. contrast: DEEP bits stay O(1) as n grows (shared deep-drop) ----
    print("\n[3] CONTRAST — deep bits r in {2,3,4} as n grows (the linearizable / shared deep-drop):")
    print(f"    {'n':>3} {'r=2':>16} {'r=3':>16} {'r=4':>16}   (||chat||_1 ; support)")
    for n2 in range(10, 25, 2):
        cells = []
        for r in (2, 3, 4):
            st = spectrum_stats(walsh_bit_spectrum(n2, r))
            cells.append(f"{st['l1']:.3f};{st['support']}")
        print(f"    {n2:>3} {cells[0]:>16} {cells[1]:>16} {cells[2]:>16}")

    # ---- 4. EXACT single discriminating instance at small n (exhibitable by hand) ----
    n = 8; N = 1 << (n-2)   # G = <5> mod 256, order 64
    print(f"\n[4] EXACT DISCRIMINATING INSTANCE, n={n} (G=<5> mod {1<<n}, N={N}):")
    x = bits_of_powers(n)
    for r in (2, 3, 4):   # deep bits -> should be genuine single characters
        st = spectrum_stats(walsh_bit_spectrum(n, r))
        # identify which single character, if support==1
        chat = walsh_bit_spectrum(n, r); j = int(np.argmax(np.abs(chat)))
        print(f"    DEEP  bit r={r}:  ||chat||_1={st['l1']:.4f}  support={st['support']}  "
              f"=> {'IS multiplicative char chi_'+str(j)+' (order '+str(N//np.gcd(j,N) if j else 1)+')' if st['support']==1 else 'not a single char'}")
    for r in (n//2, n-2):  # mesoscopic / high bits
        st = spectrum_stats(walsh_bit_spectrum(n, r))
        print(f"    MESO  bit r={r}:  ||chat||_1={st['l1']:.4f}  support={st['support']}  "
              f"maxcoef={st['maxcoef']:.4f}  eff.modes={st['pr']:.1f}  => spread over multiple conductors")

    print("\n" + "="*94)
    print("VERDICT read-off:")
    print("  * DEEP bits (low frequency): ||chat||_1 = O(1), often EXACTLY a single chi")
    print("    -> the two kernels LINEARIZE and coincide  = the shared Postnikov-Vinogradov deep-drop.")
    print("  * MESOSCOPIC bits (r ~ n/2): ||chat||_1 GROWS with n (toward sqrt(N)); the Walsh bit")
    print("    spreads over ~ ||chat||_1^2 distinct multiplicative conductors with no dominant one.")
    print("    The single chi-estimate transfers only with an UNBOUNDED loss factor.")
    print("  => carry coordinate-change is UNBOUNDED-distortion at mesoscopic frequency  =>  TWO SHOTS.")
    print("="*94)

if __name__ == "__main__":
    main()
