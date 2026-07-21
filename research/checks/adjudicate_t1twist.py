import cmath, math

def v2(n):
    n = abs(n); t = 0
    while n % 2 == 0: n //= 2; t += 1
    return t

def H_coeffs(N):
    # c_k = (-1)^{k+1} 2^{2k-6-v2(k)} * inv(odd(k)) mod 2^N, k>=3
    cs = {}
    k = 3
    while 2*k - 6 - v2(k) < N:
        val = 2*k - 6 - v2(k)
        odd = k >> v2(k)
        inv = pow(odd, -1, 1 << N)
        c = ((-1)**(k+1)) * (1 << val) * inv % (1 << N)
        cs[k] = c
        k += 1
    return cs

def phase_array(N, A, Ap, v, xi):
    mod = 1 << N
    cs = H_coeffs(N)
    ks = sorted(cs, reverse=True)
    def H(x):
        acc = 0
        for k in ks:
            acc = (acc * x + 0) % mod  # placeholder, do Horner properly below
        return acc
    # Horner over degrees from max down to 3
    kmax = ks[0]
    def Hval(x):
        acc = 0
        for k in range(kmax, 2, -1):
            acc = (acc * x + cs.get(k, 0)) % mod
        # now multiply by x^3
        return acc * pow(x, 3, mod) % mod
    S = 0+0j
    tw = 2*math.pi/mod
    for x in range(mod):
        ph = (A*Hval(x) - Ap*Hval((x - v) % mod) + xi*x) % mod
        S += cmath.exp(1j*tw*ph)
    return abs(S)

tests = [
    # (N, A, Ap, v, xi, expected)
    (12, 243, 245, 4, -248, "2^8=256"),
    (15, 243, 245, 4, -248, "2^10=1024"),
    (14, 243, 245, 4, -248, "0"),
    (18, 243, 245, 4, -248, "2^12=4096"),
    # off-stratum controls at N=18, rho=1: v2(xi)=1 (rho) -> <=2^{5/2}*2^{9.5}; v2(xi)=4 -> <=8*2^{9.5} (0 at rho=1)
    (18, 243, 245, 4, -2,   "<= 2.828*2^9.5 = 2048"),
    (18, 243, 245, 4, -16,  "0 or <=8*2^9.5 (rho=1 deep)"),
    (18, 243, 245, 4, 0,    "0 (banked rho=1 vanishing)"),
]
for (N, A, Ap, v, xi, exp) in tests:
    s = phase_array(N, A, Ap, v, xi % (1 << N))
    print(f"N={N} xi={xi}: |S|={s:.4f}  ratio_to_2^((N+1)/2)={s/2**((N+1)/2):.4f}  expected {exp}")
