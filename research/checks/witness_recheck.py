import cmath, math
# S_N = sum_{x mod 2^N} e( (A*H(x) - A'*H(x-v) + xi*x)/2^N ),  H = 2^{-6} log(1+4x)  (2-adic)
# work with 64*H = L = log(1+4x) mod 2^{N+6}: e-phase = (A L(x) - A' L(x-v) + 64 xi x)/2^{N+6}
def make_L(NP):  # returns L(x) mod 2^NP (NP = N+6+guard)
    M = 1 << NP
    kmax = NP  # 2k - v2(k) >= NP guaranteed well before k=NP
    def inv(o): return pow(o, -1, M)
    coef = []
    for k in range(1, kmax+1):
        v2k = (k & -k).bit_length()-1
        odd = k >> v2k
        val = 2*k - v2k
        if val >= NP: coef.append(0); continue
        c = (pow(2, val, M) * inv(odd)) % M
        if k % 2 == 0: c = (-c) % M
        coef.append(c)
    def L(x):
        s = 0; xp = 1
        for c in coef:
            xp = (xp * x) % M
            s = (s + c * xp) % M
        return s
    return L
A, Ap, v, xi = 243, 245, 4, -248
for N in (12, 14, 15, 18):
    NP = N + 6
    M = 1 << NP
    L = make_L(NP)
    S = 0j
    for x in range(1 << N):
        ph = (A*L(x) - Ap*L((x-v) % (1<<N)) + 64*xi*x) % M
        S += cmath.exp(2j*math.pi*ph/M)
    print(N, round(abs(S),3), "law:", 2**((2*N)//3) if N%3==0 else (2**((2*N+1)//3) if N%3==1 else 0))
