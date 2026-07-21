import numpy as np, math

def v2(n):
    n = int(n)
    if n == 0: return 10**9
    return (n & -n).bit_length() - 1

def inv_mod(a, m):
    return pow(int(a), -1, int(m))

def H_coeffs(N):
    """coeffs c_k mod 2^N of H(X)=sum_{k>=3} (-1)^{k+1} 2^{2k-6}/k X^k, k up to cutoff."""
    kmax = (N + 12) // 2 + 3
    cs = {}
    for k in range(3, kmax + 1):
        val = 2 * k - 6 - v2(k)
        if val >= N:
            continue
        odd = k >> v2(k)
        c = (pow(2, val, 2**N) * inv_mod(odd, 2**N)) % 2**N
        if (k + 1) % 2 == 1:  # (-1)^{k+1} negative when k even
            pass
        if k % 2 == 0:
            c = (-c) % 2**N
        cs[k] = c
    return cs

def eval_H(xs, cs, N):
    """vector eval of H at xs (numpy int64 array) mod 2^N via Horner"""
    M = 2**N
    ks = sorted(cs.keys(), reverse=True)
    res = np.zeros_like(xs)
    # Horner from top degree down to 0
    top = ks[0]
    poly = [0] * (top + 1)
    for k, c in cs.items():
        poly[k] = c
    for coef in reversed(poly):
        res = (res * xs + coef) % M
    return res

def total_sum(N, A, Ap, v):
    M = 2**N
    xs = np.arange(M, dtype=object)
    cs = H_coeffs(N)
    Hx = eval_H(xs, cs, N)
    Hxv = eval_H((xs - v) % M, cs, N)
    phase = (A * Hx - Ap * Hxv) % M
    ang = np.exp(2j * np.pi * np.array([int(p) for p in phase]) / M)
    return ang.sum()

print("=== companion: single-character A=A', v=0: |Sum e(A H(x))| vs 2^{2N/3} ===")
for N in [6, 9, 12, 15]:
    for A in [1, 3, 5]:
        S = total_sum(N, A, 0*A, 0) if False else None
    # single char: A' = 0? no -- single sum means Sum e(A H(x)) only
for N in [6, 9, 12, 15]:
    M = 2**N
    xs = np.arange(M, dtype=object)
    cs = H_coeffs(N)
    Hx = eval_H(xs, cs, N)
    for A in [1, 3, 7]:
        phase = (A * Hx) % M
        S = np.exp(2j*np.pi*np.array([int(p) for p in phase])/M).sum()
        print(f"N={N} A={A}: |S|={abs(S):.3f}  2^(2N/3)={2**(2*N/3):.3f}")

print("=== main claim: |Sum e(A H(x) - A' H(x-v))| <= C 2^{N/2} 2^{rho/2}, resonant v2(v)=rho+1 ===")
rng = np.random.default_rng(0)
worst = 0.0
for N in [10, 12, 14]:
    M = 2**N
    for trial in range(12):
        rho = int(rng.integers(1, 6))
        delta = int(rng.integers(0, 2**(N-rho-1))) * 2 + 1
        A = int(rng.integers(0, 2**(N-1))) * 2 + 1
        Ap = (A + delta * 2**rho) % M
        eta = int(rng.integers(0, 2**(N-rho-2) or 1)) * 2 + 1
        vshift = (eta * 2**(rho+1)) % M
        S = total_sum(N, A, Ap, vshift)
        ratio = abs(S) / (2**(N/2) * 2**(rho/2))
        worst = max(worst, ratio)
        tag = " VANISH" if abs(S) < 1e-6 else ""
        print(f"N={N} rho={rho} |S|={abs(S):9.2f}  |S|/(2^(N/2+rho/2))={ratio:.3f}{tag}")
print(f"WORST ratio (claim: <= 8, maybe 32): {worst:.3f}")

print("=== rho=1 vanishing claim ===")
for N in [10, 12]:
    M = 2**N
    for trial in range(4):
        A = int(rng.integers(0, 2**(N-1))) * 2 + 1
        delta = int(rng.integers(0, 2**(N-2))) * 2 + 1
        Ap = (A + 2 * delta) % M
        eta = int(rng.integers(0, 2**(N-3))) * 2 + 1
        vshift = (4 * eta) % M
        S = total_sum(N, A, Ap, vshift)
        print(f"N={N} rho=1 |S|={abs(S):.6f}")

print("=== OFF-resonant probe: v2(v) != rho+1 (is the stratum condition load-bearing?) ===")
for N in [12]:
    M = 2**N
    for (rho, vv) in [(3, 2), (3, 3), (3, 5), (3, 6), (2, 1), (2, 2), (2, 4)]:
        A = 12345 % M | 1
        delta = 777 | 1
        Ap = (A + delta * 2**rho) % M
        eta = 5
        vshift = (eta * 2**vv) % M
        S = total_sum(N, A, Ap, vshift)
        ratio = abs(S) / (2**(N/2) * 2**(rho/2))
        print(f"N={N} rho={rho} v2(v)={vv} (resonant would be {rho+1}): |S|/(2^(N/2+rho/2))={ratio:.3f}")

print("=== TWISTED probe: add odd linear twist xi*x (the completion/ball twist our block needs) ===")
for N in [12, 14]:
    M = 2**N
    xs = np.arange(M, dtype=object)
    cs = H_coeffs(N)
    rho = 3
    A = 12345 | 1
    delta = 777
    Ap = (A + (delta|1) * 2**rho) % M
    eta = 5
    vshift = (eta * 2**(rho+1)) % M
    Hx = eval_H(xs, cs, N)
    Hxv = eval_H((xs - vshift) % M, cs, N)
    for xi in [0, 1, 3, 2, 8]:
        phase = (A * Hx - Ap * Hxv + xi * xs) % M
        S = np.exp(2j*np.pi*np.array([int(p) for p in phase])/M).sum()
        ratio = abs(S) / (2**(N/2) * 2**(rho/2))
        print(f"N={N} xi={xi} (v2(xi)={'inf' if xi==0 else v2(xi)}): |S|/(2^(N/2+rho/2))={ratio:.3f}")
