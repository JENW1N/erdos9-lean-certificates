import cmath, math
# H(x) = sum_{k>=3} c_k x^k, c_k = (-1)^{k+1} 2^{2k-6-v2(k)} / odd(k)  (2-integral for k>=3)
# S_N = sum_{x mod 2^N} e_{2^N}( A H(x) - A' H(x-v) + xi x )
def make_H(N):
    M = 1 << N
    def inv(o): return pow(o, -1, M)
    kmax = max(8, (N+8)//2 + 2)
    coef = {}
    for k in range(3, kmax+1):
        v2k = (k & -k).bit_length()-1
        odd = k >> v2k
        val = 2*k - 6 - v2k
        if val >= N: continue
        c = (pow(2, val, M) * inv(odd)) % M
        if k % 2 == 0: c = (-c) % M
        coef[k] = c
    def H(x):
        s = 0
        for k, c in coef.items():
            s = (s + c * pow(x, k, M)) % M
        return s
    return H
A, Ap, v, xi = 243, 245, 4, -248
for N in (12, 14, 15, 18):
    M = 1 << N
    H = make_H(N)
    S = 0j
    for x in range(M):
        ph = (A*H(x) - Ap*H(x-v) + xi*x) % M
        S += cmath.exp(2j*math.pi*ph/M)
    law = 2**((2*N)//3) if N % 3 == 0 else (2**((2*N+1)//3) if N % 3 == 1 else 0)
    print(N, round(abs(S),4), "expected:", law)
# controls off the bad stratum at N=15: xi in {-2,-16,0}
N=15; M=1<<N; H=make_H(N)
for xic in (-2,-16,0,8):
    S=0j
    for x in range(M):
        ph=(A*H(x)-Ap*H(x-4)+xic*x)%M
        S+=cmath.exp(2j*math.pi*ph/M)
    print("control xi=",xic,"|S|=",round(abs(S),4),"ratio to 2^{(N+1)/2}:",round(abs(S)/2**8,3))
