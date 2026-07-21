"""T1-twist probe: full twisted sums S_N(xi) = sum_x e_{2^N}(A*H(x) - A'*H(x-v) + xi*x)
via one FFT per parameter set. H = H_2 dyadic Postnikov germ, H_s(x) = sum_{k>=3} (-1)^{k+1} 2^{s(k-3)} x^k / k.
"""
import numpy as np, sys

def H_mod(x, N, s=2):
    """H_s(x) mod 2^N, x: uint64 array of residues mod 2^N."""
    mod = 1 << N
    res = np.zeros_like(x)
    xk = (x * x) % mod
    xk = (xk * x) % mod  # x^3
    kmax = N + 14
    for k in range(3, kmax):
        v2k = (k & -k).bit_length() - 1
        odd = k >> v2k
        e = s * (k - 3) - v2k
        if e < N:
            c = (pow(2, e, mod) * pow(odd, -1, mod)) % mod
            if k % 2 == 0:
                c = (-c) % mod
            res = (res + np.uint64(c) * xk) % np.uint64(mod)
        xk = (xk * x) % np.uint64(mod)
    return res

def twisted_spectrum(N, A, Ap, v):
    mod = 1 << N
    x = np.arange(mod, dtype=np.uint64)
    Hx = H_mod(x, N)
    Hxv = H_mod((x - np.uint64(v % mod)) % np.uint64(mod), N)
    Phi0 = (np.uint64(A % mod) * Hx + np.uint64((-Ap) % mod) * Hxv) % np.uint64(mod)
    f = np.exp(2j * np.pi * Phi0.astype(np.float64) / mod)
    F = np.fft.fft(f)  # F[j] = sum_x f(x) e^{-2 pi i j x / mod}  => S(xi) = F[(-xi) % mod]
    return F

def S_of_xi(F, xi):
    mod = len(F)
    return F[(-xi) % mod]

def v2(n):
    n = int(n)
    if n == 0:
        return 10**9
    return (n & -n).bit_length() - 1

def report(N, A, Ap, v, rho, label="", top=6):
    F = twisted_spectrum(N, A, Ap, v)
    mod = 1 << N
    budget = 2 ** ((N + rho) / 2)
    mags = np.abs(F)
    # map FFT index j to xi = -j mod 2^N
    order = np.argsort(mags)[::-1][:top]
    print(f"--- {label} N={N} A={A} A'={Ap} v={v} rho={rho}  budget 2^((N+rho)/2)={budget:.1f}")
    print(f"    untwisted |S(0)| = {mags[0]:.2f}  ratio {mags[0]/budget:.4f}")
    for j in order:
        xi = (-int(j)) % mod
        sx = xi if xi <= mod // 2 else xi - mod
        print(f"    xi={sx:>10} v2={v2(xi):>2}  |S|={mags[j]:.2f}  ratio={mags[j]/budget:.4f}")
    # stratum maxima: v2 of xi for each FFT index
    js = np.arange(mod, dtype=np.int64)
    xis = (-js) % mod
    v2arr = np.zeros(mod, dtype=np.int64)
    tmp = xis.copy()
    alive = tmp != 0
    while alive.any():
        even = alive & (tmp % 2 == 0)
        if not even.any():
            break
        v2arr[even] += 1
        tmp[even] //= 2
        alive = even
    v2arr[xis == 0] = 62
    print("    stratum maxima (v2(xi): max ratio):", end=" ")
    for t_ in range(0, min(N, rho + 6)):
        sel = v2arr == t_
        if sel.any():
            print(f"{t_}:{mags[sel].max()/budget:.3f}", end="  ")
    print()
    return F

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "all"

    if mode in ("all", "generic"):
        # generic parameter regression + twist sweep
        for (N, Ap, delta, eta, rho) in [(18, 7, 1, 1, 1), (18, 11, 3, 1, 2), (20, 13, 1, 3, 3),
                                          (20, 245, 1, 1, 1), (18, 45, 1, 1, 1)]:
            A = Ap - (1 << rho) * delta
            v = (1 << (rho + 1)) * eta
            report(N, A, Ap, v, rho, label="generic-scan")

    if mode in ("all", "counter"):
        # THE tuned counterexample: rho=1, delta=1, eta=1, A'=245, A=243, v=4, xi=-248
        for N in [12, 15, 18, 21]:
            F = twisted_spectrum(N, 243, 245, 4)
            mod = 1 << N
            budget = 2 ** ((N + 1) / 2)
            s = S_of_xi(F, (-248) % mod)
            pred = 2 ** (2 * N / 3)
            print(f"N={N}: |S(-248)| = {abs(s):.3f}   predicted 2^(2N/3)={pred:.1f}   "
                  f"ratio-to-budget = {abs(s)/budget:.3f}  maxratio-over-all-xi = {np.abs(F).max()/budget:.3f}")
            # neighboring N classes
            for xiN in [(-248) % mod]:
                pass
