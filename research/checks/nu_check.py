import random
random.seed(9)
def v2(x, cap=10**9):
    if x == 0: return cap
    n = 0
    while x % 2 == 0: x //= 2; n += 1
    return n

print("== A. Postnikov-log ledger: w_k = v2(4^k/k) ==")
print([ (k, 2*k - v2(k)) for k in range(1,9) ])
s2 = lambda k: bin(k).count('1')
print("L-4 ledger k(b-2)+s2(k) at b=3:", [(k, k*1+s2(k)) for k in range(1,7)])

print("\n== B. Level-1 discriminant Delta = d^2 l^2 + 4AA'v^2 (anisotropy/cap/tie) ==")
ok = True
for trial in range(4000):
    delta = random.choice([3,4,5,6]); d0 = random.randrange(1,2**10,2)
    A = random.randrange(1,2**12,2); lam = random.randrange(1,2**10,2)
    d = d0 << delta; Ap = A + d
    bp = random.randrange(0, delta+3); v = random.randrange(1,2**10,2) << bp
    D = d*d*lam*lam + 4*A*Ap*v*v
    vD = v2(D)
    if bp < delta-1: pred = 2+2*bp
    elif bp > delta-1: pred = 2*delta
    else: pred = 2*delta+1          # tie stratum: ODD valuation => nonsquare => no crit pt
    if vD != pred: ok = False; print("MISMATCH", delta,bp,vD,pred); break
    if bp == delta-1:
        assert vD % 2 == 1          # Delta not a 2-adic square
print("cap/tie law holds on 4000 samples:", ok, "(tie stratum always odd v2 => empty critical locus)")

print("\n== C. Hessian block det = -4/(a^3 B^3): identity sd(3a^2+3asd+s^2d^2)+a^3=(a+sd)^3 ==")
a,s,d = 37, 8, 11
print((s*d*(3*a*a+3*a*s*d+s*s*d*d)+a**3) == (a+s*d)**3)

print("\n== D. Alternant valuation (AGENT2 5.5): v2 det Gamma = 8k + sum v2(xi-xj), actual curve ==")
N = 300; MOD = 1 << N
kap = 3; K = 1 << kap; A = 1000003  # odd
inv = lambda x: pow(x, -1, MOD)
def row(x):
    u = inv((A + K*x) % MOD)
    g = (-x * inv(A) % MOD) * u % MOD           # g(x) = -x/(A(A+Kx))
    return [g] + [ (pow(-1,n) * pow(K,n-1) * pow(u,n+1,MOD)) % MOD for n in (1,2,3) ]
def det4(M):
    from itertools import permutations
    tot = 0
    for p in permutations(range(4)):
        sgn = 1
        for i in range(4):
            for j in range(i+1,4):
                if p[i]>p[j]: sgn = -sgn
        t = sgn
        for i in range(4): t = t*M[i][p[i]]
        tot += t
    return tot % MOD
good = True
for trial in range(300):
    xs = random.sample(range(0, 1<<12), 4)
    pred = 8*kap + sum(v2(xs[i]-xs[j]) for i in range(4) for j in range(i+1,4))
    got = v2(det4([row(x) for x in xs]), cap=N)
    if got != pred: good = False; print("MISMATCH", xs, got, pred); break
print("v2(alternant) = 8*kappa + V(x) exactly, 300 random tuples:", good)

print("\n== E. Sublevel exponent of V(x): #{V>=beta} ~ 2^{-beta/2} (nu_eff = 2) ==")
n = 14; T = 400000; counts = {}
for _ in range(T):
    xs = [random.randrange(1<<n) for _ in range(4)]
    V = sum(min(v2(xs[i]-xs[j]), n) for i in range(4) for j in range(i+1,4))
    counts[V] = counts.get(V,0)+1
tail = 0; res = []
for beta in range(24, 1, -2):
    tail = sum(c for V,c in counts.items() if V >= beta)
    if tail: res.append((beta, tail/T, (tail/T)*(2**(beta/2))))
print("beta, P(V>=beta), P*2^{beta/2} (should be ~const if exponent 1/2):")
for r in res[::-1]: print("  %2d  %.2e  %.3f" % r)
