#!/usr/bin/env python3
"""
AUDIT B (U9 b,c,d,e,f) numeric certificate.
Conventions (pinned to FABLE_B2_D2_AUDIT.md / MATH_NOTES setup):
  free exponents a in {1..m}; iota_d(x) = 2^{d-1}+1+sum x_a 2^a, m = d-2;
  pairs A = {a,b} subset {1..m}, S_A = 2^a+2^b; G(theta) = sum_{|A|=2} e(S_A theta);
  Q_m = ordered pairs (A,B), A,B disjoint 2-subsets; h_Q = S_B - S_A (or S_A-S_B; sign
  irrelevant); X = 2^d (dyadic block scale; cube has 2^m points = odd integers in
  (2^{d-1}, 2^d)).
All asserts must pass.
"""
import itertools, math, cmath, random
from fractions import Fraction

random.seed(9)
PASS = []

def ok(name, cond):
    assert cond, f"FAIL: {name}"
    PASS.append(name)
    print("PASS:", name)

# ---------------------------------------------------------------- PART 1: census
def pairs(m):
    return [frozenset(p) for p in itertools.combinations(range(1, m+1), 2)]

def SA(A):
    return sum(2**a for a in A)

def E_formula(m, j):
    H = m - j + 1
    return math.comb(H,2)**2 + (j-1)*H**2 + math.comb(j-1,2)

def E_direct(m, j):
    # ordered pairs (A,B) with S_A == S_B mod 2^j  (includes diagonal)
    from collections import Counter
    c = Counter(SA(A) % 2**j for A in pairs(m))
    return sum(v*v for v in c.values()), c

for (m, j) in [(8,3), (10,4), (12,6), (9,2), (11,5), (13,7), (10,9)]:
    Ed, c = E_direct(m, j)
    ok(f"census E_{j}({m}) direct {Ed} == formula {E_formula(m,j)}", Ed == E_formula(m,j))
    # three residue types
    H = m - j + 1
    ok(f"type0 ({m},{j}): mult(0) == C(H,2)", c.get(0,0) == math.comb(H,2))
    t1 = all(c.get(2**u % 2**j, 0) == H for u in range(1, j))
    ok(f"type1 ({m},{j}): mult(2^u) == H for u=1..j-1", t1)
    two_below = [2**u + 2**v for u, v in itertools.combinations(range(1, j), 2)]
    ok(f"type2 ({m},{j}): C(j-1,2) residues of mult 1",
       all(c.get(r % 2**j, 0) == 1 for r in two_below) and len(two_below) == math.comb(j-1,2))
    # no other residues
    ok(f"census ({m},{j}): residue support exhausted",
       len(c) == 1 + (j-1) + math.comb(j-1,2) - (1 if H < 2 else 0)*0)

# orthogonality: (1/2^j) sum_{a mod 2^j} |G(a/2^j)|^2 == E_j  (exact rational via counting)
def G_at(m, num, den):
    return sum(cmath.exp(2j*math.pi*SA(A)*num/den) for A in pairs(m))

for (m, j) in [(8,3), (10,4), (12,6)]:
    q = 2**j
    tot = sum(abs(G_at(m, a, q))**2 for a in range(q)) / q
    ok(f"orthogonality ({m},{j}): float {tot:.6f} ~ E_j {E_formula(m,j)}",
       abs(tot - E_formula(m,j)) < 1e-6 * E_formula(m,j))
    # primitive (odd-numerator) average = 2E_j - E_{j-1};  E_0 := C(m,2)^2
    E_prev = E_formula(m, j-1) if j >= 2 else math.comb(m,2)**2
    odd_avg = sum(abs(G_at(m, a, q))**2 for a in range(1, q, 2)) / (q//2)
    ok(f"primitive avg ({m},{j}): {odd_avg:.6f} ~ 2E_j-E_(j-1) = {2*E_formula(m,j)-E_prev}",
       abs(odd_avg - (2*E_formula(m,j) - E_prev)) < 1e-6 * max(1, 2*E_formula(m,j)-E_prev))
    # exact-count version: sum_{a odd} |G|^2 = 2^j E_j - 2^{j-1} E_{j-1}
    odd_sum_exact = q*E_formula(m,j) - (q//2)*E_prev
    ok(f"primitive exact-count ({m},{j})",
       abs(sum(abs(G_at(m,a,q))**2 for a in range(1,q,2)) - odd_sum_exact) < 1e-5*max(1,odd_sum_exact))

# leading term: 2E_j - E_{j-1} at j = alpha*m has leading (1-alpha)^4 m^4 / 4 (exact polynomial)
import sympy as sp
mm, jj = sp.symbols('m j', positive=True)
HH = mm - jj + 1
Ej   = (sp.binomial(HH,2))**2 + (jj-1)*HH**2 + sp.binomial(jj-1,2)
Ejm1 = (sp.binomial(HH+1,2))**2 + (jj-2)*(HH+1)**2 + sp.binomial(jj-2,2)
prim = sp.expand(2*Ej - Ejm1)
al = sp.Symbol('alpha', positive=True)
lead = sp.limit(prim.subs(jj, al*mm) / mm**4, mm, sp.oo)
ok(f"primitive leading term = (1-alpha)^4/4 : sympy gives {sp.simplify(lead)}",
   sp.simplify(lead - (1-al)**4/4) == 0)
# closed form of the leading block: 2C(H,2)^2 - C(H+1,2)^2 = (H^2/4)(H^2-6H+1)
Hs = sp.Symbol('H')
blk = sp.expand(2*(Hs*(Hs-1)/2)**2 - ((Hs+1)*Hs/2)**2 - (Hs**2/4)*(Hs**2-6*Hs+1))
ok("2C(H,2)^2-C(H+1,2)^2 == (H^2/4)(H^2-6H+1)", blk == 0)
# positivity sanity of the closed form (it is an average of |G|^2)
neg = [(m,j) for m in range(4, 26) for j in range(1, m+1)
       if 2*E_formula(m,j) - (E_formula(m,j-1) if j >= 2 else math.comb(m,2)**2) < 0]
ok(f"primitive-average closed form nonnegative for 4<=m<=25 (violations: {neg})", not neg)

# wall arithmetic: sup and average of |G|^2 on the level-j spine are both >= c*m^4
for (m, j) in [(12,6), (14,7)]:
    q = 2**j
    vals = [abs(G_at(m, a, q))**2 for a in range(1, q, 2)]
    H = m - j + 1
    ok(f"spine sup ({m},{j}): sup|G|^2 = {max(vals):.1f} >= C(H,2)^2 = {math.comb(H,2)**2}",
       max(vals) >= math.comb(H,2)**2 - 1e-6)
    ok(f"spine avg ({m},{j}) ~ m^4-scale: avg = {sum(vals)/len(vals):.1f} >= (1/8)C(H,2)^2",
       sum(vals)/len(vals) >= math.comb(H,2)**2/8)

# 2^{-m} * sum nu^2  ~  (ln2/2) m   (PNT sanity, nu = (log iota)/2 on primes)
from sympy import isprime
for m in [12, 14, 16]:
    d = m + 2
    s = sum((math.log(n)/2)**2 for n in range(2**(d-1)+1, 2**d, 2) if isprime(n))
    ratio = (s / 2**m) / (math.log(2)/2 * m)
    ok(f"2^-m sum nu^2 ~ (ln2/2)m at m={m}: ratio {ratio:.3f} in (0.6,1.6)", 0.6 < ratio < 1.6)

# ---------------------------------------------------- PART 2: dispersion identity
def check_dispersion(q, N, trials=4, odd_support=False):
    for t in range(trials):
        c = [complex(random.gauss(0,1), random.gauss(0,1)) for _ in range(N)]
        if odd_support:
            c = [v if n % 2 == 1 else 0.0 for n, v in enumerate(c)]
        beta = random.uniform(0, 1)
        P = lambda th: sum(c[n]*cmath.exp(2j*math.pi*n*th) for n in range(N))
        lhs = sum(abs(P(a/q + beta))**2 for a in range(1, q, 2))
        S = lambda u: sum(c[n]*cmath.exp(2j*math.pi*n*beta) for n in range(N) if n % q == u)
        rhs = (q/2) * sum(abs(S(u) - S(u + q//2))**2 for u in range(q//2))
        if abs(lhs - rhs) > 1e-8 * max(1.0, abs(lhs)):
            return False
    return True

ok("dispersion identity q=8 (random c, random beta)", check_dispersion(8, 40))
ok("dispersion identity q=8 (odd support)", check_dispersion(8, 48, odd_support=True))
ok("dispersion identity q=16", check_dispersion(16, 64))

# Ramanujan-type evaluation: sum_{a odd mod q} e(ta/q) = q/2 if q|t; -q/2 if q/2||t; 0 else
for q in [8, 16]:
    good = True
    for t in range(0, 2*q):
        s = sum(cmath.exp(2j*math.pi*t*a/q) for a in range(1, q, 2))
        if t % q == 0:            want = q/2
        elif t % (q//2) == 0:     want = -q/2
        else:                     want = 0.0
        good &= abs(s - want) < 1e-9
    ok(f"c_q evaluation (odd-numerator sum) q={q}", good)

# Haar telescope: sum_j (2^{j-1}/N) D_j = sum|a_n|^2 - |sum a_n|^2/N,  N = 2^mtel
def check_telescope(mtel, trials=4):
    N = 2**mtel
    for _ in range(trials):
        a = [complex(random.gauss(0,1), random.gauss(0,1)) for _ in range(N)]
        tot = 0.0
        for j in range(1, mtel+1):
            q = 2**j
            Sv = [sum(a[n] for n in range(N) if n % q == v) for v in range(q)]
            Dj = sum(abs(Sv[u] - Sv[u + q//2])**2 for u in range(q//2))
            # consistency with dispersion identity at beta=0:
            Pj = sum(abs(sum(a[n]*cmath.exp(2j*math.pi*n*od/q) for n in range(N)))**2
                     for od in range(1, q, 2))
            if abs(Pj - (q/2)*Dj) > 1e-7*max(1.0, Pj):
                return False
            tot += (2**(j-1)/N) * Dj
        want = sum(abs(x)**2 for x in a) - abs(sum(a))**2/N
        if abs(tot - want) > 1e-8*max(1.0, abs(want)):
            return False
    return True

ok("Haar telescope (N=32) + per-level dispersion consistency", check_telescope(5))
ok("Haar telescope (N=64)", check_telescope(6, trials=2))

# --------------------------------------------------------------- PART 3: eta(W)
def squarefree_odd(n):
    if n % 2 == 0: return False
    k, p = n, 3
    while p*p <= k:
        if k % p == 0:
            k //= p
            if k % p == 0: return False
        else: p += 2
    return True

def phi(n):
    return sp.totient(n)

def ord2(n):  # multiplicative order of 2 mod n, n odd
    return sp.n_order(2, n)

# u(r)/ord = mu^2/(phi * ord) exactly (squarefree => prod(p-1) = phi)
chk = all(math.prod(p-1 for p in sp.primefactors(r)) == phi(r)
          for r in range(3, 400, 2) if squarefree_odd(r))
ok("u(r)/ord_r(2) == mu^2/(phi(r) ord_r(2)) [prod(p-1)=phi on squarefree]", chk)

# Romanoff partial sums (u-series) grow slowly / bounded; v-series Euler product converges
Rcuts = [10**3, 10**4, 5*10**4]
u_part = []
s = 0.0
r = 3
for R in Rcuts:
    while r <= R:
        if squarefree_odd(r):
            s += 1.0/(int(phi(r))*int(ord2(r)))
        r += 2
    u_part.append(s)
print("   Romanoff u-series partials at", Rcuts, "=", [f"{x:.6f}" for x in u_part])
ok("u-series partial sums increase by <0.02 per decade past 10^3 (convergence trend)",
   u_part[2] - u_part[0] < 0.04)

primes = list(sp.primerange(3, 10**6))
v_prod = 1.0
for p in primes: v_prod *= 1 + 1.0/(p-1)**2
ok(f"v-series Euler product Pi(1+(p-1)^-2) converges: {v_prod:.6f} < 1.5", v_prod < 1.5)
# eta(primorial) -> 0 : v-tail(z) = prod_all - prod_{p<=z}
for z in [10, 100, 1000]:
    pz = 1.0
    for p in primes:
        if p <= z: pz *= 1 + 1.0/(p-1)**2
    tail = v_prod - pz
    print(f"   v-tail(z={z}) ~ {tail:.6f}")
ok("v-tail(1000) < 2e-4", v_prod - math.prod(1+1.0/(p-1)**2 for p in primes if p <= 1000) < 2e-4)

# singular-series expansion: sum_{q odd sqfree} mu^2 c_q(h)/phi(q)^2 == C2 * prod_{p|h,p>2}(p-1)/(p-2)
def c_q(q, h):  # Ramanujan sum, q squarefree: mu(q/(q,h)) phi(q)/phi(q/(q,h))
    d = math.gcd(q, h)
    s = q // d
    return int(sp.mobius(s)) * int(phi(q)) // int(phi(s))

C2 = 1.0
for p in primes: C2 *= 1 - 1.0/(p-1)**2
for h in [2, 4, 6, 30, 150, 63426, 2**7+2**4-2**2-2**1]:
    Q = 10**4
    ssum = sum(c_q(q, h)/int(phi(q))**2 for q in range(1, Q, 2) if squarefree_odd(q) or q == 1)
    prod = C2 * math.prod((p-1)/(p-2) for p in sp.primefactors(h) if p > 2)
    ok(f"S_odd({h}): expansion {ssum:.6f} == product {prod:.6f}",
       abs(ssum - prod) < 5e-3 * prod)

# |c_q(h)| = phi((q,h)) for squarefree q (Hoelder)
chk = all(abs(c_q(q,h)) == int(phi(math.gcd(q,h))) or int(sp.mobius(q//math.gcd(q,h))) == 0
          for q in range(3, 200, 2) if squarefree_odd(q) for h in range(1, 60))
ok("|c_q(h)| = phi((q,h)) mu^2(q/(q,h)) on squarefree q", chk)

# two-series split mechanism, numerically: T(W,R,m) = sum_Q sum_{q<=R, q!|W} mu^2|c_q(h_Q)|/phi^2
# vs eta_trunc(W)*m^4 ; decreasing in W along primorials
def labels(m):
    idx = list(range(1, m+1))
    out = []
    for A in itertools.combinations(idx, 2):
        rest = [i for i in idx if i not in A]
        for B in itertools.combinations(rest, 2):
            out.append(2**B[0]+2**B[1]-2**A[0]-2**A[1])
    return out  # h_Q over ordered (A,B)

def eta_trunc(W, R):
    e1 = sum(1.0/(int(phi(r))*int(ord2(r))) for r in range(3, R, 2)
             if squarefree_odd(r) and W % r != 0)
    e2 = sum(1.0/int(phi(sq))**2 for sq in range(3, R, 2)
             if squarefree_odd(sq) and W % sq != 0)
    return e1 + e2

m0, R0 = 11, 1500
hs = labels(m0)
print(f"   |Q_{m0}| = {len(hs)} (formula C(m,2)C(m-2,2) = {math.comb(m0,2)*math.comb(m0-2,2)})")
ok("|Q_m| == C(m,2)C(m-2,2)", len(hs) == math.comb(m0,2)*math.comb(m0-2,2))
prev = None
rows = []
for W in [3, 15, 105, 1155, 15015, 255255]:
    T = 0.0
    for q in range(3, R0, 2):
        if not squarefree_odd(q) or W % q == 0: continue
        pq2 = int(phi(q))**2
        T += sum(abs(c_q(q, h)) for h in hs) / pq2
    ratio = T / m0**4
    et = eta_trunc(W, R0)
    rows.append((W, T, ratio, et, ratio/et if et > 0 else float('inf')))
    print(f"   W={W:<7d} T={T:9.2f}  T/m^4={ratio:.5f}  eta_trunc={et:.5f}  (T/m^4)/eta={ratio/et:7.3f}")
    if prev is not None:
        assert T <= prev + 1e-9, "tail sum must shrink as W grows"
    prev = T
ok("averaged tail decreases along primorial W and (T/m^4)/eta_trunc stays O(1) "
   f"(max {max(r[4] for r in rows):.2f})", max(r[4] for r in rows) < 40)

# N_q incidence sanity at m0 (banked bound, re-anchored)
for q in [3, 7, 73, 151]:
    e = int(ord2(q))
    Nq = sum(1 for h in hs if h % q == 0)
    bound = 4 * m0**3 * (m0/e + 1)
    ok(f"N_q(m={m0},q={q}): {Nq} <= 4m^3(m/e+1) = {bound:.0f}", Nq <= bound)

# ------------------------------------------------------- PART 4: archimedean
m4 = 10; d4 = m4 + 2; X4 = 2**d4
cube = list(itertools.product([0,1], repeat=m4))
iotas = sorted(2**(d4-1) + 1 + sum(x[a-1]*2**a for a in range(1, m4+1)) for x in cube)
ok("iota image = all odd integers in (2^{d-1}, 2^d)",
   iotas == list(range(2**(d4-1)+1, 2**d4, 2)))

random.seed(17)
quads = random.sample([ (i,ip,j,jp) for i,ip,j,jp in itertools.permutations(range(1,m4+1), 4)
                        if i < ip and j < jp ], 40)
alphas = []
for (i,ip,j,jp) in quads:
    h = 2**j+2**jp-2**i-2**ip
    if h == 0: continue
    # masked pair count: x_i=x_ip=1, x_j=x_jp=0  -> exactly 2^{m-4}, exchange stays in cube
    masked = sum(1 for x in cube if x[i-1]==1 and x[ip-1]==1 and x[j-1]==0 and x[jp-1]==0)
    ok_m = masked == 2**(m4-4)
    # interval pair count: odd n in block with n+h also in block
    lo, hi = 2**(d4-1)+1, 2**d4-1
    inter = sum(1 for n in range(lo, hi+1, 2) if lo <= n+h <= hi)
    ok_i = inter == 2**m4 - abs(h)//2
    alpha = 1 - 2*abs(h)/X4
    ok_a = abs(inter/2**m4 - alpha) < 1e-12
    assert ok_m and ok_i and ok_a, (i,ip,j,jp,h,masked,inter)
    alphas.append(alpha)
    # deconditioning ratio = 1/(16 alpha) exactly at count level
    assert abs(masked/inter - 1/(16*alpha)) < 1e-12
ok("masked count == 2^{m-4}; interval count == 2^m - |h|/2; ratio == 1/(16 alpha_X), X=2^d", True)
hmax = 2**m4 + 2**(m4-1) - 2**1 - 2**2
ok(f"max|h| = 3*2^(m-1)-6 = {hmax}; alpha_min = 1/4 + 12/X exactly",
   hmax == 3*2**(m4-1) - 6 and Fraction(1) - Fraction(2*hmax, X4) == Fraction(1,4) + Fraction(12, X4))
print(f"   alpha range over sampled labels at m={m4}: [{min(alphas):.4f}, {max(alphas):.4f}]"
      f" (non-constant: spread {max(alphas)-min(alphas):.3f})")
ok("alpha non-constant over labels (spread > 0.3)", max(alphas)-min(alphas) > 0.3)

# ---------------------------------------------------------- PART 5: collar
# separated 4-subsets: all consecutive gaps > T  <->  C(m-3T, 4)
for (mc, T) in [(20,2), (20,3), (15,1), (25,4)]:
    cnt = sum(1 for s in itertools.combinations(range(1, mc+1), 4)
              if all(s[k+1]-s[k] > T for k in range(3)))
    ok(f"gap census: #(all gaps>{T}) at m={mc}: {cnt} == C(m-3T,4) = {math.comb(mc-3*T,4)}",
       cnt == math.comb(mc-3*T, 4))
# density limit 1-(1-3eps)^4
for mc in [200, 2000]:
    eps = 0.05; T = int(eps*mc)
    dens = 1 - math.comb(mc-3*T,4)/math.comb(mc,4)
    print(f"   collar density m={mc}, eps=0.05: {dens:.5f} vs 1-(1-3eps)^4 = {1-(1-3*eps)**4:.5f}")
ok("collar density -> 1-(1-3eps)^4 (m=2000 within 0.003)",
   abs(1 - math.comb(2000-300,4)/math.comb(2000,4) - (1-(1-0.15)**4)) < 3e-3)

# collar incidence: labels with a consecutive gap in Delta and q | h_Q  <= C |Delta| m^2 (m/e+1)
mc = 12
lab4 = [ (A,B) for A in itertools.combinations(range(1,mc+1),2)
         for B in itertools.combinations([x for x in range(1,mc+1) if x not in A],2) ]
def gaps(A,B):
    s = sorted(set(A)|set(B)); return [s[k+1]-s[k] for k in range(3)]
Delta = [1,2]   # |Delta| = 2
for q in [3, 7, 73]:
    e = int(ord2(q))
    n = sum(1 for A,B in lab4
            if any(g in Delta for g in gaps(A,B))
            and (2**B[0]+2**B[1]-2**A[0]-2**A[1]) % q == 0)
    bound = 24*len(Delta)*mc**2*(mc/e+1)   # constant 24 covers gap-position/sign labelings
    ok(f"collar incidence m={mc}, q={q}: {n} <= 24|D|m^2(m/e+1) = {bound:.0f}", n <= bound)

# trade arithmetic: eps_l = min(1/12, c^2/(l C)) => C eps/c^2 <= 1/l ; alpha_l <= 12/l if c^2<=C
cS, CS, lS = sp.symbols('c C l', positive=True)
epsS = sp.Min(sp.Rational(1,12), cS**2/(lS*CS))
ok("trade: C*eps/c^2 <= 1/l (symbolic via Min <= second arg)",
   sp.simplify(CS*(cS**2/(lS*CS))/cS**2 - 1/lS) == 0)
# alpha = 1-(1-3e)^4 <= 12e for e in [0,1/12]
ee = sp.Symbol('e', nonnegative=True)
ok("1-(1-3e)^4 <= 12e on [0,1/3]",
   sp.expand(12*ee - (1-(1-3*ee)**4) - (54*ee**2 - 108*ee**3 + 81*ee**4)) == 0
   and all(54*t**2-108*t**3+81*t**4 >= -1e-15 for t in [k/100 for k in range(34)]))

print(f"\nALL {len(PASS)} CHECKS PASS")
