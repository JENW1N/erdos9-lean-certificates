# Validate the L4 certificate design: l1 of folded zeta-coefficient vector of S_N
# S_N = sum_{x mod 2^N} e_{2^N}(A*H(x) - A'*H(x-v)),  H = tied germ, truncated deg K
# folded vector v_j = #{x: Phi(x) = j} - #{x: Phi(x) = j + 2^{N-1}},  j < 2^{N-1}
# check: (sum |v_j|)^2 <= 64 * 2^{N+rho}   (target bound |S|^2 <= 64*2^{N+rho})
import math, cmath, itertools, random

def v2(k):
    r = 0
    while k % 2 == 0:
        k //= 2; r += 1
    return r

def hcoeffs(N, K):
    """coefficients c_k of H mod 2^N, k=3..K: c_k = (-1)^{k+1} 2^{2k-6}/k mod 2^N (2-adically)."""
    mod = 1 << N
    cs = {}
    for k in range(3, K + 1):
        e = 2 * k - 6 - v2(k)
        odd = k >> v2(k)
        if e >= N:
            cs[k] = 0
            continue
        c = (pow(2, e, mod) * pow(odd, -1, mod)) % mod
        if k % 2 == 0:  # (-1)^{k+1} = -1
            c = (-c) % mod
        cs[k] = c
    return cs

def phi_fun(N, K, A, Ap, v):
    mod = 1 << N
    cs = hcoeffs(N, K)
    def H(x):
        return sum(c * pow(x, k, mod) for k, c in cs.items()) % mod
    def phi(x):
        return (A * H(x % mod) - Ap * H((x - v) % mod)) % mod
    return phi

def cert(N, K, A, Ap, v, rho):
    mod = 1 << N
    half = mod >> 1
    phi = phi_fun(N, K, A, Ap, v)
    vec = [0] * half
    for x in range(mod):
        t = phi(x)
        vec[t % half] += 1 if t < half else -1
    l1 = sum(abs(a) for a in vec)
    # true |S|
    S = sum(cmath.exp(2j * math.pi * phi(x) / mod) for x in range(mod))
    bound_sq = 64 * (1 << (N + rho))
    return l1, abs(S), bound_sq, l1 * l1 <= bound_sq, all(a == 0 for a in vec)

random.seed(1)
print("N rho A A' eta | l1  |S|  8*2^((N+rho)/2)  pass  vanishes")
fails = 0
for N in [8, 9, 10, 11, 12]:
    K = 12
    for rho in range(1, min(N - 6, 7) + 1):
        for (A, delta, eta) in [(1, 1, 1), (3, 1, -1), (1, 3, 1), (5, -1, 3), (7, 5, 1)]:
            Ap = A + (delta << rho)
            if Ap % 2 == 0 or delta % 2 == 0 or eta % 2 == 0:
                continue
            v = (eta << (rho + 1))
            l1, absS, bsq, ok, van = cert(N, K, A, Ap, v, rho)
            if not ok:
                fails += 1
            flag = "OK " if ok else "FAIL"
            print(f"{N:2d} {rho} {A:2d} {Ap:3d} {eta:2d} | l1={l1:6d} |S|={absS:9.3f} bd={math.sqrt(bsq):8.1f} {flag} {'ZERO' if van else ''}"
                  + (f"  ratio l1/bd={l1/math.sqrt(bsq):.3f}" if not ok else ""))
print("fails:", fails)
