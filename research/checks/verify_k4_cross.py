import random
from sympy import symbols, diff, simplify, Rational, factor

# ---------- Theorem 1/2: symbolic identities ----------
a, d, s = symbols('a d s')
B = a + s*d
m = d/(a*B)
ma, md = diff(m, a), diff(m, d)
maa, mad, mdd = diff(ma, a), diff(ma, d), diff(md, d)
hessdet = simplify(maa*mdd - mad**2)
print("Hess det == -4/(a^3 B^3):", simplify(hessdet + 4/(a**3*B**3)) == 0)
q = ma/2  # q_s = (1/2) dm/da
jetdet = simplify(ma*diff(q, d) - md*diff(q, a))
print("jet det == -d/(a^3 B^3):", simplify(jetdet + d/(a**3*B**3)) == 0)
h = symbols('h')
q2 = -d*(a+h*d)/(a**2*(a+2*h*d)**2)
print("q formula (1.2) matches (s=2h):", simplify(q.subs(s, 2*h) - q2) == 0)

# jet inverse numerically over Z/2^n
n = 20; MOD = 1 << n
def inv(x): return pow(x, -1, MOD)
w = 3; sv = 1 << w; hv = sv // 2
ok = True
for _ in range(200):
    av = random.randrange(1, MOD, 2); dv = random.randrange(1, MOD, 2)
    Bv = (av + sv*dv) % MOD
    mv = dv * inv(av*Bv % MOD) % MOD
    qv = (-dv*(av+hv*dv) % MOD) * inv(av*av % MOD * Bv % MOD * Bv % MOD) % MOD
    U = (-qv*inv(mv) + hv*mv) % MOD
    V = (-qv*inv(mv) - hv*mv) % MOD
    ar = inv(U); Br = inv(V); dr = mv * inv(U*V % MOD) % MOD
    ok &= (ar == av and Br == Bv and dr == dv)
print("jet inverse (1.4) numeric:", ok)

# ---------- Theorems 5-7: full-object audit for f=7,8 ----------
for f in (7, 8):
    F = 1 << f
    ai = [(1 + 8*i) % F for i in range(F)]
    E = [(i, j) for i in range(F) for j in range(F) if (j - i) % 8 == 1]
    mval = {}
    for (i, j) in E:
        mv = (j - i) * pow(ai[i]*ai[j] % F, -1, F) % F
        mval[(i, j)] = mv
    from collections import Counter
    mu = Counter(mval.values())
    supported = set(mu)
    cosetOK = all(u % 8 == 1 for u in supported) and len(supported) == F//8 \
        and all(mu[u] == F for u in supported)
    print(f"f={f}: Thm5 uniform endpoint classes (B=F, L=F/8):", cosetOK)
    # Theorem 7: r=4, C(rho) over odd rho mod L/2
    Bw = F; L = F // 8
    r = 4; t = f - 4
    Crho = {}
    for rho in range(1, L//2, 2):
        lam = 16 * rho % F
        c = sum(mu[u] * mu.get((u + lam) % F, 0) for u in supported)
        Crho[rho] = c
    constOK = all(c == Bw*Bw*L for c in Crho.values())
    N2 = sum(Crho.values())
    D2 = sum(c*c for c in Crho.values())
    print(f"f={f}: Thm7 C(rho)=B^2 L for all odd rho:", constOK,
          "| N2==F^4/256:", N2 == F**4 // 256,
          "| D2==F^7/2048:", D2 == F**7 // 2048,
          "| centered variance == 0:", all(c == N2/(L//4) for c in Crho.values()))
    # E4 count = B^4 L^3 (via value-level convolution, exact)
    conv = Counter()
    for u1 in supported:
        for u2 in supported:
            conv[(u1 - u2) % F] += mu[u1]*mu[u2]
    E4 = sum(v*v for v in conv.values())
    print(f"f={f}: E4 == F^7/512:", E4 == F**7 // 512)

# ---------- Theorem 8: random finite-box audit ----------
random.seed(1)
allok = True
for trial in range(60):
    Mm = random.randint(3, 8); QM = 1 << (Mm - 1); MOD2 = 1 << Mm
    sv2 = 1 << random.randint(3, 5)
    F0 = random.randint(1, 12)
    D0 = random.randint(1, 4*QM)
    nu, RM = divmod(D0, QM)
    As = [random.randrange(1, 10**6, 2) for _ in range(F0)]
    mu2 = Counter()
    for av in As:
        start = random.randrange(1, 10**6, 2)
        for k in range(D0):
            dv = start + 2*k
            u = dv * pow(av*(av+sv2*dv) % MOD2, -1, MOD2) % MOD2
            mu2[u] += 1
    Bhist = {u: mu2.get(u, 0) - F0*nu for u in range(1, MOD2, 2)}
    ok74 = all(0 <= b <= F0 for b in Bhist.values()) and sum(Bhist.values()) == F0*RM
    # (7.6) for a random even-shift family
    Lam = random.sample(range(0, MOD2, 2), random.randint(1, QM))
    C = {lam: sum(mu2.get(u, 0)*mu2.get((u+lam) % MOD2, 0) for u in range(1, MOD2, 2)) for lam in Lam}
    avg = sum(C.values())/len(C)
    ok76 = max(C.values()) - avg <= F0*F0*RM + 1e-9
    allok &= ok74 and ok76
print("Thm8 (7.4)+(7.6) random audits:", allok)

# sharpness example (7.14)
Mm = 5; MOD2 = 1 << Mm; QM = 1 << (Mm-1)
K = MOD2; sv2 = MOD2  # 2^M | K, s
F0 = 5; A0 = 7
As = [A0 + K*i for i in range(F0)]
RM = QM // 4; D0 = RM  # nu=0 deep range
start = 1
mu2 = Counter()
for av in As:
    for k in range(D0):
        dv = start + 2*k
        u = dv * pow(av*(av+sv2*dv) % MOD2, -1, MOD2) % MOD2
        mu2[u] += 1
lamE = 2*RM*pow(A0*A0, -1, MOD2) % MOD2
C0 = sum(mu2.get(u, 0)**2 for u in range(1, MOD2, 2))
CE = sum(mu2.get(u, 0)*mu2.get((u+lamE) % MOD2, 0) for u in range(1, MOD2, 2))
avg = (C0 + CE)/2
print("(7.14) Delta+ == F0^2 R_M/2:", max(C0, CE) - avg == F0*F0*RM/2)
