"""FABLE_TIED_V1 part D+E: terminal quadratic lemma (random + adversarial),
refutation of the claimed v2(f'(x)-f'(y)) = 1+v2(x-y) counting step,
and the single-character sharpness claim |S_N(A*H_2)| = 2^{2N/3} for N=0 mod 3.
"""
import numpy as np, random

def v2(k):
    v = 0
    while k % 2 == 0:
        k //= 2; v += 1
    return v

def S_poly(coeffs, n):
    """|sum_{Z mod 2^n} e_{2^n}(f(Z))| for integer-coefficient poly f (list, f[k]=coeff Z^k)."""
    mod = 1 << n
    mask = np.uint64(mod - 1)
    x = np.arange(mod, dtype=np.uint64)
    acc = np.zeros_like(x)
    for k in range(len(coeffs) - 1, -1, -1):
        acc = (acc * x + np.uint64(coeffs[k] % mod)) & mask
    ph = acc.astype(np.float64)
    return abs(np.exp(2j * np.pi * ph / mod).sum())

print("== counting-step COUNTEREXAMPLE: f = Z^2 + 2Z^3 (a=1,b=0,c=1,R~=0) ==")
fp = lambda z: 2 * z + 6 * z * z         # f'
print("  f'(1)-f'(0) =", fp(1) - fp(0), " v2 =", v2(fp(1) - fp(0)),
      " claimed 1+v2(1-0) = 1  -> claim FALSE for odd x-y when c odd")
for (x, y) in [(3, 0), (5, 2), (1, 2)]:
    print(f"  v2(f'({x})-f'({y})) = {v2(fp(x)-fp(y))}   1+v2(x-y) = {1+v2(x-y)}")

print("== terminal lemma: ratio |S_n|/2^{n/2}, random f = aZ^2+2bZ+2cZ^3+4R~ ==")
rng = random.Random(7)
worst = 0.0; worst_f = None
for trial in range(400):
    a = 2 * rng.randint(-8, 8) + 1
    b = rng.randint(-16, 16)
    c = rng.randint(-16, 16)
    deg = rng.randint(0, 7)
    R = [rng.randint(-10, 10) for _ in range(deg + 1)]
    f = [0, 2 * b, a, 2 * c] + [0] * max(0, deg - 2)
    for k, r in enumerate(R):
        f[k] = f[k] + 4 * r if k < len(f) else None
    # rebuild cleanly
    f = [0, 2 * b, a, 2 * c]
    for k, r in enumerate(R):
        while len(f) <= k: f.append(0)
        f[k] += 4 * r
    n = rng.choice([8, 10, 12, 14, 16])
    S = S_poly(f, n)
    r_ = S / 2 ** (n / 2)
    if r_ > worst:
        worst = r_; worst_f = (f, n)
print("  max ratio over 400 random f:", worst)
print("  argmax:", worst_f)

print("== adversarial: c odd, b even (Case-C top), deep n ==")
worstC = 0.0; wf = None
for trial in range(150):
    a = 2 * rng.randint(-8, 8) + 1
    b = 2 * rng.randint(-8, 8)
    c = 2 * rng.randint(-8, 8) + 1
    R = [rng.randint(-10, 10) for _ in range(8)]
    f = [0, 2 * b, a, 2 * c]
    for k, r in enumerate(R):
        while len(f) <= k: f.append(0)
        f[k] += 4 * r
    for n in [16, 18]:
        S = S_poly(f, n)
        r_ = S / 2 ** (n / 2)
        if r_ > worstC:
            worstC = r_; wf = (f, n)
print("  max ratio (c odd, b even):", worstC, "at", wf)

print("== adversarial: c odd, b odd -> predicted S_n = 0 for n>=4 ==")
allz = True
for trial in range(80):
    a = 2 * rng.randint(-8, 8) + 1
    b = 2 * rng.randint(-8, 8) + 1
    c = 2 * rng.randint(-8, 8) + 1
    R = [rng.randint(-10, 10) for _ in range(8)]
    f = [0, 2 * b, a, 2 * c]
    for k, r in enumerate(R):
        while len(f) <= k: f.append(0)
        f[k] += 4 * r
    S = S_poly(f, rng.choice([8, 12, 14]))
    if S > 1e-6:
        allz = False; print("  NONZERO:", f, S)
print("  all zero:", allz)

# ---------- sharpness ----------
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
    return c

def S_single(N, A, s=2):
    mod = 1 << N
    mask = np.uint64(mod - 1)
    c = np.array(H_coeffs_mod(s, N), dtype=np.uint64)
    x = np.arange(mod, dtype=np.uint64)
    acc = np.zeros_like(x)
    for k in range(len(c) - 1, -1, -1):
        acc = (acc * x + c[k]) & mask
    ph = ((np.uint64(A % mod) * acc) & mask).astype(np.float64)
    return abs(np.exp(2j * np.pi * ph / mod).sum())

print("== sharpness: |S_N(A*H_2)| vs 2^{2N/3} ==")
for N in [3, 6, 9, 12, 15, 18]:
    for A in [1, 3, 5, 7, 11]:
        S = S_single(N, A)
        print(f"  N={N} A={A}: |S|={S:.6f}  2^(2N/3)={2**(2*N/3):.6f}  ratio={S/2**(2*N/3):.9f}")
print("== other residues mod 3 ==")
for N in [7, 8, 10, 11, 13, 14]:
    S = S_single(N, 3)
    k = {1: 0.0, 2: 2 * 4 ** ((N - 2) / 3)}[N % 3] if N % 3 else None
    print(f"  N={N} (N mod 3={N%3}): |S|={S:.4f}   predicted={k}")
