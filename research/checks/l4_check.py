import math, cmath

def inv(m, Q):
    return pow(m, -1, Q)

def Hmod(x, N):
    # H(X) = sum_{k>=3} (-1)^{k+1} 2^{2k-6-v2(k)} / odd(k) * X^k, truncated:
    # terms k>=9 have v2(coeff) >= 12, so vanish mod 2^N for N <= 12.
    Q = 1 << N
    i3, i5, i7 = inv(3,Q), inv(5,Q), inv(7,Q)
    val = (i3*pow(x,3,Q) - pow(x,4,Q) + 16*i5*pow(x,5,Q)
           - 32*i3*pow(x,6,Q) + 256*i7*pow(x,7,Q) - 128*pow(x,8,Q))
    return val % Q

def check_trunc(N):
    # verify dropped terms k=9..40 all have 2k-6-v2(k) >= N
    for k in range(9, 60):
        v2 = (k & -k).bit_length() - 1
        assert 2*k - 6 - v2 >= N, (k, N)

def instance(N, A, Ap, v):
    Q = 1 << N
    counts = [0]*Q
    for x in range(Q):
        phi = (A*Hmod(x, N) - Ap*Hmod((x - v) % Q, N)) % Q
        counts[phi] += 1
    H = Q // 2
    a = [counts[r] - counts[r+H] for r in range(H)]
    l1 = sum(abs(t) for t in a)
    S = sum(cnt*cmath.exp(2j*math.pi*j/Q) for j, cnt in enumerate(counts))
    return l1, abs(S), a

def v2(n):
    return (n & -n).bit_length() - 1 if n else 999

print("N  rho  A  A'   v   l1    |S|      bound=8*2^((N+rho)/2)  l1^2<=64*2^(N+rho)?")
for N in (10, 12):
    check_trunc(N)
    tests = [
        (1, 1, 3, 4),    # rho=1 eta=1: expect S=0
        (1, 3, 5, 12),   # rho=1 (d=2), v=4*3, eta=3: expect S=0
        (2, 1, 5, 8),    # rho=2: expect S=0
        (2, 3, 7, 24),   # rho=2 eta=3
        (3, 1, 9, 16),   # rho=3 delta=1 eta=1
        (3, 5, 13, 48),  # rho=3 delta=1 eta=3, A=5
        (4, 1, 17, 32),  # rho=4
        (4, 3, 19, 32),  # rho=4 d=16 delta=1
        (5, 1, 33, 64),  # rho=5
    ]
    for rho, A, Ap, v in tests:
        d = Ap - A
        assert v2(d) == rho and v2(v) == rho + 1, (d, v)
        l1, aS, a = instance(N, A, Ap, v)
        bound = 8 * 2**((N+rho)/2)
        ok = l1*l1 <= 64 * 2**(N+rho)
        nz = sum(1 for t in a if t)
        print(f"{N:2d} {rho:3d} {A:3d} {Ap:3d} {v:4d} {l1:5d} {aS:9.3f}  {bound:10.2f}  {'OK' if ok else 'FAIL'}  nonzero_a={nz}")
