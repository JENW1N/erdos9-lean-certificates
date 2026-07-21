#!/usr/bin/env python3
"""
b1_occupancy_check.py -- audit script for FABLE_B1_OCCUPANCY_AUDIT (A1+A2 of FABLE_BATCH1_TRIAGE).

Verifies, exactly where the claim is exact and numerically where it is analytic:
  PART 1: Postnikov coordinates, LTE v2(5^{2^k}-1)=k+2, primitivity <=> A odd.
  PART 2: quotient-character factorization through 2^{j-d} in a depth-d cell:
          pointwise factorization, parity bookkeeping, injectivity, exact bijection
          cell <-> full dual group mod 2^{j-d} (both parity conventions checked).
  PART 3: fixed-modulus hybrid mean square: kernel bound |int (n/m)^{-it}| <= min(L, 4M/|n-m|),
          log-separation log(n/m) >= |n-m|/(2M), Sobolev sampling |F(t0)|^2 <= 2 int|F|^2 + int|F'|^2,
          Schur row bound <= (8M/c)(1+ln 2M), orthogonality mod c, and the assembled
          END-TO-END certified inequality
            sum_{psi mod c} sum_{t in T_psi} |F_psi(t)|^2
              <= (2+(ln 2M)^2) * (phi(c)L + 4M(1+ln 2M)) * sum|a_n|^2
          on random systems (the (c(1+U)+M log 2M)(log 2M)^{O(1)} form with explicit constants).
  PART 4: occupancy algebra (exact Fractions): V^2 R <= C(Q_I/2^d + M) M  =>  displayed bound;
          trivial cap identity; polarization-scale capacity <= 3 M^2/V^2 under V^2>=q, U<=V^2/q.
  PART 5: telescoping identity in Z[sqrt2] (exact); min-split assembly
          sum_d 2^{th d} min(H + (Q/2^d)/q1, Q/2^d) <= C_th (Q^th H^{1-th} + Q/q1), constants derived.
  PART 6: THE BINDING ARITHMETIC in exact Fractions (X-exponents):
          M=10/13, V=7/13, R=9/13, Q<=2X, th=1/2: 37/26 vs 40/26, saving 3/26;
          saving identity (1-th)(R-H); d=0 consistency; F6-sharpness-adversary exclusion;
          Q_I-budget scope variant.
  PART 7: all-shallow construction: R distinct odd classes mod 2^k => every off-diagonal pair
          has depth < k; generic profile P_r <= C R^2 2^{-r}; energy sum(2^{rho/2}-1) <= C R^2.
ALL ASSERTS MUST PASS.
"""
import math, cmath, random
from fractions import Fraction as F

random.seed(31337)
PASS = 0
def ok(label, cond):
    global PASS
    assert cond, "FAIL: " + label
    PASS += 1

# ---------------------------------------------------------------- PART 1
def v2(n):
    k = 0
    while n % 2 == 0:
        n //= 2; k += 1
    return k

for k in range(0, 19):
    ok("LTE v2(5^{2^k}-1)=k+2 @k=%d" % k, v2(pow(5, 2**k, 1 << (k + 8)) - 1 + (1 << (k + 8))) == k + 2 or v2(5**(2**k) - 1) == k + 2)
# exact big-int form (no modular truncation) for k<=12:
for k in range(0, 13):
    ok("LTE exact @k=%d" % k, v2(5**(2**k) - 1) == k + 2)

def unit_table(j):
    """odd n mod 2^j  ->  (e,x) with n = (-1)^e 5^x, e in {0,1}, 0<=x<2^{j-2} (j>=2: x-range max(1,2^{j-2}))."""
    mod = 1 << j
    o5 = 1 << (j - 2) if j >= 2 else 1
    tbl = {}
    p = 1
    for x in range(max(1, o5)):
        tbl[p % mod] = (0, x)
        tbl[(-p) % mod] = (1, x)
        p = (p * 5) % mod
    return tbl

for j in range(3, 13):
    tbl = unit_table(j)
    ok("Postnikov coords cover (Z/2^%d)^*" % j, len(tbl) == 1 << (j - 1))
    # ord(5) = 2^{j-2} exactly:
    ok("ord_2^%d(5)=2^{j-2}" % j, pow(5, 1 << (j - 2), 1 << j) == 1 and pow(5, 1 << (j - 3), 1 << j) != 1)

def chi_frac(eta, A, n, j, tbl, o5):
    """exponent-fraction of chi_{eta,A}(n) mod 2^j: value = e(frac)."""
    e, x = tbl[n % (1 << j)]
    return (F(eta * e, 2) + F(A * x, o5)) % 1

j = 9
tbl9 = unit_table(j); o5 = 1 << (j - 2)
n_star = 1 + (1 << (j - 1))
for A in range(o5):
    for eta in (0, 1):
        prim = (chi_frac(eta, A, n_star, j, tbl9, o5) != 0)
        ok("primitivity<=>A odd (eta=%d,A=%d)" % (eta, A), prim == (A % 2 == 1))
# e(n) determined by n mod 4:
for n in range(1, 1 << j, 2):
    ok("parity e(n)<->n mod 4 @n=%d" % n, tbl9[n][0] == (0 if n % 4 == 1 else 1))

# ---------------------------------------------------------------- PART 2
def dual_group_vectors(jq):
    """all characters mod 2^jq as value-vectors on odd residues mod 2^jq (exponent-fractions)."""
    c = 1 << jq
    t = unit_table(jq); o = 1 << (jq - 2) if jq >= 2 else 1
    vecs = set()
    for eta in (0, 1):
        for A in range(max(1, o)):
            vecs.add(tuple(chi_frac(eta, A, n, jq, t, o) for n in range(1, c, 2)))
    return vecs

for d in (1, 3, 6, 7):
    jq = j - d; c = 1 << jq
    tq = unit_table(jq); oq = 1 << (jq - 2) if jq >= 2 else 1
    full_dual = dual_group_vectors(jq)
    ok("dual size phi(c) d=%d" % d, len(full_dual) == 1 << (jq - 1))
    for a in range(1, 1 << d, 2):
        cell = [(eta, A) for eta in (0, 1) for A in range(1, o5, 2) if A % (1 << d) == a]
        ok("cell size d=%d a=%d" % (d, a), len(cell) == 2 * (o5 >> d) // (2 if d == j - 2 and False else 1) or len(cell) == 2 * ((1 << (j - 2 - d)) if j - 2 - d >= 0 else 0) + (0))
        Aref = a  # reference chi_{0,a}
        vecs = []
        for (eta, A) in cell:
            # psi = chi_{eta,A} * conj(chi_{0,Aref}); factorization: value depends only on n mod c
            psi = {}
            okflag = True
            for n in range(1, 1 << j, 2):
                v = (chi_frac(eta, A, n, j, tbl9, o5) - chi_frac(0, Aref, n, j, tbl9, o5)) % 1
                r = n % c
                if r in psi:
                    okflag = okflag and (psi[r] == v)
                else:
                    psi[r] = v
            ok("factorization thru 2^{j-d} d=%d a=%d (eta=%d,A=%d)" % (d, a, eta, A), okflag)
            vecs.append(tuple(psi[n] for n in range(1, c, 2)))
        ok("injectivity d=%d a=%d" % (d, a), len(set(vecs)) == len(vecs))
        ok("bijection cell->full dual mod c, d=%d a=%d" % (d, a), set(vecs) == full_dual)
        # parity bookkeeping: each parity class maps injectively; sizes phi(c)/2 each
        for eta0 in (0, 1):
            sub = [vecs[i] for i, (eta, A) in enumerate(cell) if eta == eta0]
            ok("parity-split class size d=%d a=%d eta=%d" % (d, a, eta0), len(sub) == len(cell) // 2)
            ok("parity-split injective d=%d a=%d eta=%d" % (d, a, eta0), len(set(sub)) == len(sub))

# ---------------------------------------------------------------- PART 3
# (a) kernel bound + log-separation
for _ in range(400):
    M = random.randint(40, 4000)
    n = random.randint(M + 1, 2 * M); m = random.randint(M + 1, 2 * M)
    if n == m: continue
    lam = math.log(n / m)
    ok("log-sep", abs(lam) >= abs(n - m) / (2 * M) - 1e-15)
    L = random.uniform(0.1, 50)
    I = abs((1 - cmath.exp(-1j * L * lam)) / (1j * lam))
    ok("kernel<=min(L,4M/|n-m|)", I <= min(L, 4 * M / abs(n - m)) + 1e-9)

# (b) Sobolev sampling |F(t0)|^2 <= 2 int_J |F|^2 + int_J |F'|^2, J=[t0-1/2,t0+1/2]
def quad(f, a, b, N=3000):
    h = (b - a) / N
    s = 0.5 * (f(a) + f(b)) + sum(f(a + i * h) for i in range(1, N))
    return s * h

for trial in range(60):
    K = random.randint(2, 14); M = random.randint(50, 500)
    ns = random.sample(range(M + 1, 2 * M + 1), K)
    cs = [complex(random.gauss(0, 1), random.gauss(0, 1)) for _ in range(K)]
    t0 = random.uniform(-20, 20)
    Fv = lambda t: sum(c * cmath.exp(-1j * t * math.log(n)) for c, n in zip(cs, ns))
    Fp = lambda t: sum(c * (-1j * math.log(n)) * cmath.exp(-1j * t * math.log(n)) for c, n in zip(cs, ns))
    lhs = abs(Fv(t0)) ** 2
    rhs = 2 * quad(lambda t: abs(Fv(t)) ** 2, t0 - 0.5, t0 + 0.5) + quad(lambda t: abs(Fp(t)) ** 2, t0 - 0.5, t0 + 0.5)
    ok("Sobolev sampling trial %d" % trial, lhs <= rhs * (1 + 1e-6) + 1e-9)

# (c) Schur row bound: max_n sum_{m!=n, m=n mod c, M<m<=2M} min(L,4M/|n-m|) <= (8M/c)(1+ln 2M)
for (M, c, L) in [(10000, 8, 1.0), (10000, 64, 37.0), (5000, 512, 5.5), (3000, 16, 200.0)]:
    worst = 0.0
    for n in range(M + 1, 2 * M + 1, max(1, M // 200)):
        s = sum(min(L, 4 * M / abs(n - m)) for m in range(M + 1, 2 * M + 1) if m != n and (m - n) % c == 0)
        worst = max(worst, s)
    ok("Schur row bound M=%d c=%d L=%s" % (M, c, L), worst <= (8 * M / c) * (1 + math.log(2 * M)) + 1e-9)

# (d) orthogonality mod c on odd residues
jq = 5; c = 1 << jq
tq = unit_table(jq); oq = 1 << (jq - 2)
chars = [(eta, A) for eta in (0, 1) for A in range(oq)]
for n in range(1, c, 2):
    for m in range(1, c, 2):
        s = sum(cmath.exp(2j * math.pi * float((chi_frac(eta, A, n, jq, tq, oq) - chi_frac(eta, A, m, jq, tq, oq)) % 1)) for (eta, A) in chars)
        target = len(chars) if n == m else 0.0
        ok("orthogonality mod 32 (%d,%d)" % (n, m), abs(s - target) < 1e-8)

# (e) END-TO-END certified hybrid inequality on random systems, c=32
for trial in range(25):
    M = 300; U = 6.0; L = U + 1
    ns = list(range(M + 1, 2 * M + 1, 2))
    a = {n: complex(random.gauss(0, 1), random.gauss(0, 1)) for n in ns}
    if trial % 5 == 0:  # adversarial: align to one character/frequency
        eta0, A0 = random.choice(chars); t00 = random.uniform(0, U)
        a = {n: cmath.exp(-2j * math.pi * float(chi_frac(eta0, A0, n, jq, tq, oq))) * cmath.exp(1j * t00 * math.log(n)) for n in ns}
    S2 = sum(abs(v) ** 2 for v in a.values())
    LHS = 0.0
    for (eta, A) in chars:
        # random 1-separated T_psi in [0,U]
        pts = []
        t = random.uniform(0, 1)
        while t <= U:
            if random.random() < 0.8: pts.append(t)
            t += 1 + random.uniform(0, 0.7)
        for t in pts:
            Fv = sum(a[n] * cmath.exp(2j * math.pi * float(chi_frac(eta, A, n, jq, tq, oq))) * cmath.exp(-1j * t * math.log(n)) for n in ns)
            LHS += abs(Fv) ** 2
    phi_c = len(chars)
    RHS = (2 + math.log(2 * M) ** 2) * (phi_c * L + 4 * M * (1 + math.log(2 * M))) * S2
    ok("end-to-end hybrid MS trial %d" % trial, LHS <= RHS)

# ---------------------------------------------------------------- PART 4 (exact algebra, random Fractions)
for _ in range(300):
    Mf = F(random.randint(2, 10 ** 6), random.randint(1, 100))
    Vf = F(random.randint(2, 10 ** 6), random.randint(1, 100))
    QIf = F(random.randint(2, 10 ** 6), random.randint(1, 100))
    twod = F(2) ** random.randint(0, 40)
    Rf = (QIf / twod + Mf) * Mf / Vf ** 2          # RHS of mean-value step / V^2
    ok("occupancy algebra", Rf == Mf * QIf / (twod * Vf ** 2) + Mf ** 2 / Vf ** 2)
# trivial cap identity: phi(2^{j-d})(1+U) = Q_I/2^{d+1}
for _ in range(100):
    jj = random.randint(4, 30); dd = random.randint(0, jj - 2); Uf = F(random.randint(0, 10 ** 5), random.randint(1, 97))
    q = F(2) ** jj
    ok("trivial cap identity", F(2) ** (jj - dd - 1) * (1 + Uf) == q * (1 + Uf) / F(2) ** (dd + 1))
# polarization capacity: 2^d = q1 = V^2/M, U <= V^2/q, V^2 >= q  =>  M Q_I/(2^d V^2) <= 2 M^2/V^2
for _ in range(300):
    q = F(2) ** random.randint(3, 40)
    Vf = q * F(random.randint(1, 50))              # V^2 >= q  (sample V^2 directly)
    V2 = Vf
    Mf = F(random.randint(1, 10 ** 4), random.randint(1, 13))
    if V2 / Mf < 1: continue
    Uf = V2 / q * F(random.randint(0, 100), 100)   # 0 <= U <= V^2/q
    QIf = q * (1 + Uf)
    q1 = V2 / Mf
    ok("capacity @polarization", Mf * QIf / (q1 * V2) <= 2 * Mf ** 2 / V2)

# ---------------------------------------------------------------- PART 5
# telescoping in Z[sqrt2]: 2^{d/2} = (a,b) ~ a + b*sqrt2
def pw(d):  # 2^{d/2} exactly
    return (2 ** (d // 2), 0) if d % 2 == 0 else (0, 2 ** ((d - 1) // 2))
def sub(u, v): return (u[0] - v[0], u[1] - v[1])
def addt(u, v): return (u[0] + v[0], u[1] + v[1])
for v in range(0, 41):
    for K in range(1, 21):
        s = (0, 0)
        for d in range(1, min(v, K) + 1):
            s = addt(s, sub(pw(d), pw(d - 1)))
        ok("telescoping v=%d K=%d" % (v, K), s == sub(pw(min(v, K)), (1, 0)))
# min-split assembly with derived constants
for _ in range(300):
    th = random.choice([0.25, 0.5, 0.75])
    Q = 2.0 ** random.randint(10, 60); H = 2.0 ** random.randint(0, 25)
    q1 = 2.0 ** random.randint(0, 20); dmax = random.randint(5, 70)
    if H > Q: continue
    tot = sum(2 ** (th * d) * min(H + (Q / 2 ** d) / q1, Q / 2 ** d) for d in range(1, dmax + 1))
    Cmid = 1 / (1 - 2 ** (-th)) + 1 / (1 - 2 ** (th - 1))
    C3 = 1 / (1 - 2 ** (th - 1))
    bound = Cmid * Q ** th * H ** (1 - th) + C3 * Q / q1
    ok("min-split assembly", tot <= bound * (1 + 1e-9))
# P_d <= R max_a R(d,a) on random partitions
for _ in range(200):
    cells = [random.randint(0, 30) for _ in range(random.randint(1, 40))]
    Rtot = sum(cells)
    Pd = sum(x * (x - 1) for x in cells)
    ok("P_d <= R max", Pd <= Rtot * max(cells) if cells else True)

# ---------------------------------------------------------------- PART 6 (exact Fractions; X-exponents)
Mx = F(10, 13); Vx = F(7, 13); Rx = F(9, 13); Qx = F(1); th = F(1, 2)
Hx = 2 * Mx - 2 * Vx
q1x = 2 * Vx - Mx
ok("H = 6/13", Hx == F(6, 13))
ok("q1 = 4/13", q1x == F(4, 13))
ok("V^2 >= q at binding", 2 * Vx >= Qx)          # V^2 = X^{14/13} >= q <= Q = X^1
ok("V >= M^{1/2+d0}, sigma=7/10", Vx == F(7, 10) * Mx and Vx > Mx / 2)
ok("q1 <= q/4 feasible (V^2<=qM/4)", 2 * Vx <= Qx + Mx)   # exponents: 14/13 <= 23/13
t_R2 = 2 * Rx
t_mid = Rx + th * Qx + (1 - th) * Hx
t_3 = Rx + Qx - q1x
ok("R^2 term = 36/26", t_R2 == F(36, 26))
ok("middle term = 37/26", t_mid == F(37, 26))
ok("RQ/q1 term = 36/26", t_3 == F(36, 26))
ok("binding max = 37/26", max(t_R2, t_mid, t_3) == F(37, 26))
t_F6 = th * Qx + (2 - th) * Rx
ok("F6 generic = 40/26", t_F6 == F(40, 26))
ok("saving = 3/26 EXACT", t_F6 - max(t_R2, t_mid, t_3) == F(3, 26))
ok("saving identity (1-th)(R-H)", (1 - th) * (Rx - Hx) == F(3, 26))
ok("R-H = Q_I-M (log ratio)", Rx - Hx == Qx - Mx)
ok("d=0 occupancy reproduces R", Mx + Qx - 2 * Vx == Rx)   # M Q_I/V^2 = X^{9/13} = R
# F6-sharpness adversary (all R rows in one cell at 2^{r0} = X/R) excluded by occupancy:
r0 = Qx - Rx
cap = max(Hx, Mx + Qx - r0 - 2 * Vx)
ok("F6-sharp config: occupancy cap = 6/13", cap == F(6, 13))
ok("F6-sharp config EXCLUDED (cap < R)", cap < Rx)
# scope variant: Q_I as large as q+V^2 ~ X^{14/13} (if the 2X budget is NOT imposed):
QI2 = 2 * Vx
t_mid2 = Rx + th * QI2 + (1 - th) * Hx
t_32 = Rx + QI2 - q1x
ok("variant middle = 38/26", t_mid2 == F(38, 26))
ok("variant total = 38/26", max(t_R2, t_mid2, t_32) == F(38, 26))
ok("variant saving vs ambient F6 = 2/26", t_F6 - F(38, 26) == F(2, 26))
ok("variant saving vs per-interval F6 = 3/26", (th * QI2 + (2 - th) * Rx) - F(38, 26) == F(3, 26))
# E_{1/2} at polarization-capped K: exponent = R + max(H + th*q1, M + Q_I - 2V) ; <= M+R form
E_pol = Rx + max(Hx + th * q1x, Mx + Qx - 2 * Vx)
ok("E_{1/2}(K_pol) = 18/13", E_pol == F(18, 13))
ok("E-form <= MR max(1,q/V^2)", E_pol <= Mx + Rx)          # q<=V^2: max=1

# ---------------------------------------------------------------- PART 7
k = 6; Rn = 32; jbig = 12
A_list = [2 * i + 1 for i in range(Rn)]            # R=32 distinct odd classes mod 2^6=2R
ok("feasible R<=2^{k-1}", Rn <= 1 << (k - 1))
ok("k <= j-2", k <= jbig - 2)
depths = []
for i in range(Rn):
    for l in range(Rn):
        if i == l: continue
        rho = v2(A_list[i] - A_list[l])
        depths.append(rho)
        ok("pair depth >=1 (odd-odd)", rho >= 1)
        ok("pair depth < k (distinct classes)", rho < k)
ok("all R(R-1) off-diag pairs shallow", len(depths) == Rn * (Rn - 1))
for r in range(1, k):
    Pr = sum(1 for rho in depths if rho >= r)
    ok("generic profile P_r <= 2 R^2 2^{-r} @r=%d" % r, Pr <= 2 * Rn * Rn / 2 ** r)
Es = sum(2 ** (0.5 * rho) - 1 for rho in depths)
ok("energy sum(2^{rho/2}-1) <= 3 R^2", Es <= 3 * Rn * Rn)
# and the same for a random spread (any set of R distinct odd classes):
for _ in range(20):
    Al = random.sample(range(1, 1 << k, 2), Rn)
    ok("random spread: all pairs depth<k", all(v2(a - b) < k for i, a in enumerate(Al) for b in Al[:i]))

print("ALL %d CHECKS PASS" % PASS)
