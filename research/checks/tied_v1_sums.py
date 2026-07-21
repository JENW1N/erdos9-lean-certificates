"""FABLE_TIED_V1 parts C-E: brute-force verification of the FULL sum
S_N = sum_{x mod 2^N} e_{2^N}(A*H(x) - A'*H(x-v)), the terminal quadratic lemma,
the rho=1 / rho=2 vanishing predictions, and the single-character sharpness claim.
All phase arithmetic exact (uint64 masked); only the final exp/sum is float.
"""
import numpy as np

def v2(k):
    v = 0
    while k % 2 == 0:
        k //= 2; v += 1
    return v

def H_coeffs_mod(s, N):
    mod = 1 << N
    K = 3
    while (K - 3) * s - K.bit_length() < N:
        K += 1
    c = [0] * (K + 1)
    for k in range(3, K + 1):
        vk = v2(k); e = (k - 3) * s - vk
        if e < N:
            t = ((1 << e) * pow(k >> vk, -1, mod)) % mod
            c[k] = t if k % 2 == 1 else (mod - t) % mod
    return np.array(c, dtype=np.uint64)

def poly_eval(c, x, mask):
    acc = np.zeros_like(x)
    for k in range(len(c) - 1, -1, -1):
        acc = (acc * x + c[k]) & mask
    return acc

def S_main(N, rho, delta, eta, Ap, s=2):
    mod = 1 << N
    mask = np.uint64(mod - 1)
    d = (pow(2, rho, mod) * (delta % mod)) % mod
    A = (Ap - d) % mod
    v = (pow(2, rho + 1, mod) * (eta % mod)) % mod
    c = H_coeffs_mod(s, N)
    x = np.arange(mod, dtype=np.uint64)
    H1 = poly_eval(c, x, mask)
    H2 = poly_eval(c, (x - np.uint64(v)) & mask, mask)
    ph = ((np.uint64(A) * H1 - np.uint64(Ap % mod) * H2) & mask).astype(np.float64)
    return abs(np.exp(2j * np.pi * ph / mod).sum())

def S_single(N, A, s=2):
    mod = 1 << N
    mask = np.uint64(mod - 1)
    c = H_coeffs_mod(s, N)
    x = np.arange(mod, dtype=np.uint64)
    ph = ((np.uint64(A % mod) * poly_eval(c, x, mask)) & mask).astype(np.float64)
    return abs(np.exp(2j * np.pi * ph / mod).sum())

# ---------- Part C: main theorem grid ----------
print("== MAIN SUM grid: ratio |S_N| / 2^{(N+rho)/2} ==")
worst = 0.0; worst_par = None
worst_r3 = 0.0; worst_r3_par = None
zeros_r1 = True; zeros_r2 = True
rows = []
for N in [8, 10, 12, 14, 16, 18]:
    for rho in range(1, min(7, N - 3)):
        for delta in [1, -1, 3, 5]:
            for eta in [1, -1, 3]:
                for Ap in [1, 3, 7, 11]:
                    S = S_main(N, rho, delta, eta, Ap)
                    r = S / 2 ** ((N + rho) / 2)
                    if r > worst:
                        worst = r; worst_par = (N, rho, delta, eta, Ap)
                    if rho >= 3 and r > worst_r3:
                        worst_r3 = r; worst_r3_par = (N, rho, delta, eta, Ap)
                    if rho == 1 and N >= 10 and S > 1e-6:
                        zeros_r1 = False; print("  rho=1 NONZERO:", N, delta, eta, Ap, S)
                    if rho == 2 and N >= 12 and S > 1e-6:
                        zeros_r2 = False; print("  rho=2 NONZERO:", N, delta, eta, Ap, S)
    print(f"  N={N} done, running max ratio {worst:.4f} at {worst_par}")
print("MAX ratio over grid:", worst, "at (N,rho,delta,eta,A')=", worst_par)
print("MAX ratio rho>=3   :", worst_r3, "at", worst_r3_par)
print("rho=1 sums all EXACTLY 0 (N>=10):", zeros_r1)
print("rho=2 sums all EXACTLY 0 (N>=12):", zeros_r2)

# spot checks N=20,21,22
print("== spot checks big N ==")
for (N, rho, delta, eta, Ap) in [(20, 3, 1, 1, 1), (20, 4, 3, -1, 7), (20, 5, -1, 3, 3),
                                  (21, 3, 5, 1, 11), (22, 3, 1, 1, 3), (22, 6, -3, 5, 7),
                                  (20, 1, 1, 1, 3), (20, 2, 3, 1, 1), (21, 2, -1, -1, 5)]:
    S = S_main(N, rho, delta, eta, Ap)
    print(f"  N={N} rho={rho} d={delta} eta={eta} A'={Ap}:  |S|={S:.3f}  ratio={S/2**((N+rho)/2):.4f}")

# large rho boundary
print("== boundary rho close to N ==")
for N in [12, 14]:
    for rho in [N - 4, N - 3, N - 2]:
        S = S_main(N, rho, 1, 1, 3)
        print(f"  N={N} rho={rho}: ratio={S/2**((N+rho)/2):.4f}")
