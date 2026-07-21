# u6_g4_moment.py — numeric certificate for FABLE_U6_TOOLKIT_AUDIT (Audit T)
# Fail-closed: every test asserts; script prints PASS count. Pure stdlib.
# Conventions (P5 setup): bits a = 1..m; J2(x)=Sum x_a 2^a; markers:
#   base-3 2D lift  : phases (J2(x), J3(x)),  J3(x)=Sum x_a 3^a       [banked B3-L2]
#   base-4 1D marker: c4(x) = Sum x_a 4^(a-1); tau4(A)=Sum_{a in A}4^(a-1)  [76m/74m]
#   base-5 2D lift  : phases (J2(x), J5(x)),  J5(x)=Sum x_a 5^a       [73m]
import itertools, math, cmath, random
from fractions import Fraction
random.seed(20260721)

PASS = 0
def ok(cond, label):
    global PASS
    assert cond, "FAIL: " + label
    PASS += 1
    print("PASS  " + label)

# ---------- helpers ----------
def bits(x, m): return [(x >> (a-1)) & 1 for a in range(1, m+1)]   # x_a, a=1..m
def J(x, m, base, shift=1):  # Sum x_a base^(a-shift'ed) ; shift=0 -> base^a
    s = 0
    for a in range(1, m+1):
        if (x >> (a-1)) & 1: s += base**(a-1) if shift == 1 else base**a
    return s
def two_sets(m): return list(itertools.combinations(range(1, m+1), 2))
def rnd_field(m): return [complex(random.gauss(0,1), random.gauss(0,1)) for _ in range(2**m)]

# ================= T1. kernel-freeness: b >= h+1 exactly =================
def kernel_count(b, h, m):
    cnt = 0
    for c in itertools.product(range(-h, h+1), repeat=m):
        if any(c) and sum(ci * b**(i+1) for i, ci in enumerate(c)) == 0: cnt += 1
    return cnt
for (b, h, m, expect_zero) in [(3,2,7,True), (4,2,7,True), (5,2,6,True), (2,2,7,False),
                               (4,3,6,True), (5,3,6,True), (3,3,6,False),
                               (5,4,5,True), (4,4,5,False), (5,5,4,False)]:
    n = kernel_count(b, h, m)
    ok((n == 0) == expect_zero, f"T1 kernel base {b} height {h} m={m}: nonzero-count {n} ({'trivial' if expect_zero else 'NONTRIVIAL as predicted'})")

# ================= T2. the displayed geometric inequalities =================
ok(all(2 * (4**(r-1) - 1) // 3 * 3 == 2*(4**(r-1)-1) and 2*(4**(r-1)-1) < 3 * 4**(r-1)
       for r in range(1, 25)), "T2 base-4 height-2 display: 2(4^(r-1)-1)/3 < 4^(r-1), r=1..24 (exact int)")
ok(all(3*(5**j - 5) < 3 * 5**j and 3*(5**j-5)//4*4 == 3*(5**j-5) if j >= 1 else True
       for j in range(1, 25)), "T2 base-5 height-3 display: 3(5^j-5)/4 < (3/4)5^j  (i.e. 5^j-5 < 5^j), j=1..24")
ok(all(3 * sum(5**a for a in range(0, j)) < 5**j for j in range(1, 25)),
   "T2 base-5 height-3 from a=0: 3*(5^j-1)/4 < 5^j")
for B in (3, 4, 5):
    ok(all(2 * sum(B**a for a in range(0, j)) < B**j for j in range(1, 25)), f"T2 height-2 criterion base {B}: 2*Sum_(a<j) B^a < B^j")
ok(any(2 * sum(2**a for a in range(0, j)) >= 2**j for j in range(1, 3)), "T2 base-2 FAILS height-2 criterion (j=1 already: 2 >= 2)")
ok(all(3 * sum(4**a for a in range(0, j)) < 4**j for j in range(1, 25)), "T2 base-4 ALSO passes height-3: 3*(4^j-1)/3 = 4^j-1 < 4^j (boundary b=h+1)")

# ================= T3. exact G4 fourth moment =================
def g4_moment4(m):
    taus = [sum(4**(a-1) for a in A) for A in two_sets(m)]
    conv = {}
    for t1 in taus:
        for t2 in taus: conv[t1+t2] = conv.get(t1+t2, 0) + 1
    return sum(v*v for v in conv.values())
def g4_classcount(m):
    A2 = two_sets(m); M = len(A2); byclass = [0,0,0]
    for A in A2:
        for B in A2:
            i = len(set(A) & set(B)); byclass[i] += 1
    return M, byclass  # byclass[2]=A=B, [1]=overlap-1, [0]=disjoint
for m in range(2, 10):
    M = m*(m-1)//2
    formula = M * (3*m*m - 11*m + 11)
    direct = g4_moment4(m)
    ok(direct == formula, f"T3 int|G4|^4 m={m}: direct {direct} == C(m,2)(3m^2-11m+11) = {formula}")
    Mc, bc = g4_classcount(m)
    ok(bc[2] == M and bc[1] == m*(m-1)*(m-2) and bc[0] == M * ((m-2)*(m-3)//2),
       f"T3 class counts m={m}: A=B {bc[2]}=M, overlap-1 {bc[1]}=m(m-1)(m-2), disjoint {bc[0]}=M*C(m-2,2)")
    ok(1*bc[2] + 2*bc[1] + 6*bc[0] == direct, f"T3 decomposition-multiplicity check m={m}: 1*M + 2*ov1 + 6*disj == moment")
for m in range(2, 51):
    M = Fraction(m*(m-1), 2)
    ok2 = M * (1 + 4*(m-2) + 3*(m-2)*(m-3)) == M * (3*m*m - 11*m + 11)
    assert ok2
ok(True, "T3 symbolic: M[1+4(m-2)+3(m-2)(m-3)] == M(3m^2-11m+11), m=2..50 (exact rationals)")
for m in (5, 8):
    taus = [sum(4**(a-1) for a in A) for A in two_sets(m)]
    ok(len(set(taus)) == len(taus), f"T3 tau4 injective on 2-sets m={m} => int|G4|^2 = C(m,2)")
# Markov arithmetic: meas{|G4|>m^{7/6}} <= moment/m^{14/3} ~ 1.5 m^{-2/3}
for m in (10**2, 10**4, 10**6):
    bound = (m*(m-1)/2) * (3*m*m - 11*m + 11) / m**(14/3)
    ok(bound <= 1.5 * m**(-2/3) * (1 + 1e-9), f"T3 Markov: moment/m^(14/3) <= 1.5 m^(-2/3) at m={m}")
    ok((m**(7/3)) * m == m**(10/3) and m**(10/3) < m**4, f"T3 hard-core low part: T^2 * m = m^(10/3) = o(m^4) at m={m}")

# ================= T4. base-4 1D marker identity (+ cross-coding equality) ==========
def lhs_pair_hash(m, f, xkey, Akey, A2):
    conv = {}
    for x in range(2**m):
        kx = xkey(x)
        for i, A in enumerate(A2):
            k = tuple(a+b for a, b in zip(kx, Akey[i])) if isinstance(kx, tuple) else kx + Akey[i]
            conv[k] = conv.get(k, 0) + f[x]
    return sum(abs(v)**2 for v in conv.values()) / 2**m
def boolean_rhs(m, f):
    A2 = two_sets(m); Q = sum(abs(v)**2 for v in f) / 2**m
    D2 = 0.0
    for A in A2:
        for B in A2:
            if set(A) & set(B): continue
            for x in range(2**m):
                if all((x >> (a-1)) & 1 for a in A) and not any((x >> (b-1)) & 1 for b in B):
                    y = x
                    for a in A: y &= ~(1 << (a-1))
                    for b in B: y |= 1 << (b-1)
                    D2 += (f[x] * f[y].conjugate()).real
    D1 = 0.0
    for a in range(1, m+1):
        for b in range(1, m+1):
            if a == b: continue
            for x in range(2**m):
                if ((x >> (a-1)) & 1) and not ((x >> (b-1)) & 1):
                    y = (x & ~(1 << (a-1))) | (1 << (b-1))
                    D1 += (f[x] * f[y].conjugate()).real
    return D2 / 2**m, D1 / 2**m, Q
for m in (6, 7):
    A2 = two_sets(m)
    tau4 = [sum(4**(a-1) for a in A) for A in A2]
    fields = [rnd_field(m), [1.0+0j]*2**m, [1.0+0j if x == 5 else 0j for x in range(2**m)]]
    for fi, f in enumerate(fields):
        D2, D1, Q = boolean_rhs(m, f)
        rhs = D2 + (m-2)*D1 + (m*(m-1)/2) * Q
        def lhs1d():
            conv = {}
            for x in range(2**m):
                c = J(x,m,4,1)
                for t in tau4: conv[c+t] = conv.get(c+t, 0) + f[x]
            return sum(abs(v)**2 for v in conv.values()) / 2**m
        def lhs2d(markerbase):
            conv = {}
            for x in range(2**m):
                k2, km = J(x,m,2,0), J(x,m,markerbase,0)
                for A in A2:
                    k = (k2 + sum(2**a for a in A), km + sum(markerbase**a for a in A))
                    conv[k] = conv.get(k, 0) + f[x]
            return sum(abs(v)**2 for v in conv.values()) / 2**m
        v3, v4, v5 = lhs2d(3), lhs1d(), lhs2d(5)
        for name, v in (("base3-2D", v3), ("base4-1D", v4), ("base5-2D", v5)):
            ok(abs(v - rhs) <= 1e-9 * max(1.0, abs(rhs)), f"T4 identity {name} m={m} field#{fi}: LHS == D2+(m-2)D1+C(m,2)Q  [{v:.6f} vs {rhs:.6f}]")
        ok(abs(v3-v4) + abs(v4-v5) <= 1e-9 * max(1.0, abs(v4)), f"T4 interchangeability m={m} field#{fi}: base3-2D == base4-1D == base5-2D")
    # exact counting case f = 1 (integers)
    f1 = [1]*2**m
    taus = [sum(4**(a-1) for a in A) for A in A2]
    conv = {}
    for x in range(2**m):
        c = J(x,m,4,1)
        for t in taus: conv[c+t] = conv.get(c+t, 0) + 1
    lhs_int = sum(v*v for v in conv.values())        # = 2^m * LHS
    M = m*(m-1)//2
    rhs_16 = M*((m-2)*(m-3)//2) + 4*(m-2)*m*(m-1) + 16*M   # = 16*RHS, exact ints
    ok(lhs_int * 16 == rhs_16 * 2**m, f"T4 exact f=1, m={m}: 16*Sum cnt^2 == 2^m*[M C(m-2,2) + 4(m-2)m(m-1) + 16M]  ({lhs_int} vs {rhs_16}/16*2^m)")
ok(abs((90/16 + 4*7.5 + 15) - 50.625) == 0, "T4 cross-check banked lift-audit value m=6, f=1: 50.625 reproduced")

# ================= T5. base-5 2D: E1, D-term (height 3), doubling ==========
for m in (6, 7):
    f = rnd_field(m); A2 = two_sets(m)
    Q = sum(abs(v)**2 for v in f) / 2**m
    # E1 = 2^-m iint |P~|^2 |F5~|^2 via joint hashing
    conv = {}
    for x in range(2**m):
        k2, k5 = J(x,m,2,0), J(x,m,5,0)
        for a in range(1, m+1):
            k = (k2 + 2**a, k5 + 5**a); conv[k] = conv.get(k, 0) + f[x]
    E1 = sum(abs(v)**2 for v in conv.values()) / 2**m
    # S1 boolean
    S1 = 0.0
    for a in range(1, m+1):
        for b in range(1, m+1):
            if a == b: continue
            for x in range(2**m):
                if ((x >> (a-1)) & 1) and not ((x >> (b-1)) & 1):
                    y = (x & ~(1 << (a-1))) | (1 << (b-1))
                    S1 += (f[x] * f[y].conjugate()).real
    S1 /= 2**m
    ok(abs(E1 - (S1 + m*Q)) <= 1e-9 * max(1.0, abs(E1)), f"T5 E1 identity m={m}: E1 == S1 + mQ  [{E1:.6f} vs {S1 + m*Q:.6f}]")
    D2, D1, _ = boolean_rhs(m, f)
    ok(abs(D1 - S1) <= 1e-9 * max(1.0, abs(S1)), f"T5 D1form == S1 (orientation reconcile) m={m}")
    ok(abs(E1 - (((m-2)*S1)/(m-2) + m*Q)) <= 1e-9, f"T5 E1 == D1lift/(m-2) + mQ arithmetic m={m}")
    # D-term: 2^-m iint |P~|^2 |H5~|^2 == m Q  (height-3, base-5)
    conv = {}
    for x in range(2**m):
        k2, k5 = J(x,m,2,0), J(x,m,5,0)
        for a in range(1, m+1):
            k = (k2 + 2**(a+1), k5 + 2 * 5**a); conv[k] = conv.get(k, 0) + f[x]
    Dterm = sum(abs(v)**2 for v in conv.values()) / 2**m
    ok(abs(Dterm - m*Q) <= 1e-9 * max(1.0, m*Q), f"T5 D-term exact m={m}: 2^-m iint|P~|^2|H5~|^2 == mQ  [{Dterm:.6f} vs {m*Q:.6f}]")
    # doubling identity G5~ = (F5~^2 - H5~)/2 at random points
    for _ in range(12):
        th, ph = random.random(), random.random()
        F5 = sum(cmath.exp(2j*math.pi*(2**a*th + 5**a*ph)) for a in range(1, m+1))
        H5 = sum(cmath.exp(2j*math.pi*(2**(a+1)*th + 2*5**a*ph)) for a in range(1, m+1))
        G5 = sum(cmath.exp(2j*math.pi*(sum(2**a for a in A)*th + sum(5**a for a in A)*ph)) for A in A2)
        assert abs(G5 - (F5*F5 - H5)/2) < 1e-7
    ok(True, f"T5 doubling G5~ == (F5~^2 - H5~)/2, m={m}, 12 random (theta,phi)")

# ================= T6. preimage-grid sampling ==================
m = 8
for r in (2, 3):
    ok(all(J(x,m,4,1) % 4**r == J(x % 2**r, r, 4, 1) for x in range(2**m)),
       f"T6 congruence: c4(x) mod 4^r == c4(prefix_r(x)), m={m}, r={r}")
    ok(len({J(xi, r, 4, 1) for xi in range(2**r)}) == 2**r, f"T6 prefix injectivity mod 4^r, r={r}")
    g = rnd_field(m)
    for trial in range(3):
        v = random.random() / 4**r + random.random() * 1e-3   # alpha/4^r + u
        lhs = 0.0
        for j in range(4**r):
            Qv = sum(g[x] * cmath.exp(2j*math.pi*J(x,m,4,1)*(j/4**r + v)) for x in range(2**m))
            lhs += abs(Qv)**2
        rhs = 0.0; csbound = 0.0
        for xi in range(2**r):
            inner = sum(g[x] * cmath.exp(2j*math.pi*J(x,m,4,1)*v) for x in range(2**m) if x % 2**r == xi)
            rhs += abs(inner)**2
            csbound += 2**(m-r) * sum(abs(g[x])**2 for x in range(2**m) if x % 2**r == xi)
        rhs *= 4**r; csbound *= 4**r
        ok(abs(lhs - rhs) <= 1e-6 * max(1.0, abs(rhs)), f"T6 discrete orthogonality m={m} r={r} trial{trial}: Sum_j|Q|^2 == 4^r Sum_xi |inner|^2")
        ok(lhs <= csbound * (1 + 1e-9), f"T6 CS step m={m} r={r} trial{trial}: <= 4^r 2^(m-r) Sum|g|^2")
# final-bound bookkeeping in exact rationals: 4^r * (2C 4^-m) * 2^(m-r) == 2C 2^(r-m)
for (mm, rr) in ((20, 7), (30, 18)):
    C = Fraction(5, 2)
    ok(Fraction(4**rr) * (2*C*Fraction(1, 4**mm)) * Fraction(2**(mm-rr)) == 2*C*Fraction(2**rr, 2**mm),
       f"T6 bound arithmetic exact: 4^r * 2C4^-m * 2^(m-r) == 2C 2^(r-m)  (m={mm}, r={rr})")
# consequence chain arithmetic
for mm in (10**3, 10**6):
    eps = 0.1; rr = int(mm - (1+eps)*math.log2(mm))
    ok(mm**5 * 2**(rr-mm) <= mm**(4-eps) * (1+1e-6) or mm**5 * 2.0**(rr-mm) <= mm**(4-eps)*1.01,
       f"T6 r <= m-(1+eps)log2 m  =>  m^5 2^(r-m) <= ~m^(4-eps)  (m={mm})")
# fixed points of x4 on T, nesting, |F4| on grids
A0 = [Fraction(0), Fraction(1,3), Fraction(2,3)]
ok(sorted(set(Fraction(k,3) % 1 for k in range(3))) == sorted(A0) and
   all((4*al) % 1 == al for al in A0), "T6 A0 = {0,1/3,2/3} = Fix(x4), each 4a == a mod 1")
def grid(rr): return {(Fraction(j) + al) / 4**rr % 1 for j in range(4**rr) for al in A0}
g1, g2, g3 = grid(1), grid(2), grid(3)
ok(set(A0) <= g1 and g1 <= g2 and g2 <= g3, "T6 nesting: A0 <= grid_1 <= grid_2 <= grid_3 (exact fractions)")
m12 = 12
for rr in (2, 3, 5):
    worst = 1e9
    for al in A0:
        for j in range(4**rr):
            th = (j + float(al)) / 4**rr
            F4 = sum(cmath.exp(2j*math.pi*(4**(a-1)*th)) for a in range(1, m12+1))
            tail = sum(cmath.exp(2j*math.pi*(4**(a-1)*th)) for a in range(rr+1, m12+1))
            assert abs(abs(tail) - (m12-rr)) < 1e-7   # tail = (m-r) e(alpha) exactly
            worst = min(worst, abs(F4))
    ok(worst >= m12 - 2*rr - 1e-7, f"T6 grids inside high-|F4|: min|F4| = {worst:.4f} >= m-2r = {m12-2*rr}  (m=12, r={rr})")

# ================= T7. Haar-variance identity ==================
s = 4; q = 2**s
for trial in range(3):
    N = 400
    c = {n: complex(random.gauss(0,1), random.gauss(0,1)) for n in range(1, N, 2)}   # odd support
    beta = random.random() * 1e-2
    lhs = 0.0
    for b in range(q):
        if b % 2 == 1:
            P = sum(cv * cmath.exp(2j*math.pi*n*(b/q + beta)) for n, cv in c.items())
            lhs += abs(P)**2
    A = [sum(cv * cmath.exp(2j*math.pi*n*beta) for n, cv in c.items() if n % q == rr) for rr in range(q)]
    rhs = (q/2) * sum(abs(A[rr] - A[rr + q//2])**2 for rr in range(q//2))
    ok(abs(lhs - rhs) <= 1e-8 * max(1.0, abs(rhs)), f"T7 Haar-variance s={s} trial{trial}: Sum_(b odd)|P|^2 == 2^(s-1) Sum_r |A_r - A_(r+2^(s-1))|^2")
    # intermediate steps: full Parseval mod q; even b = classes mod q/2; A_(q/2,r) = A_(q,r)+A_(q,r+q/2)
    full = sum(abs(sum(cv * cmath.exp(2j*math.pi*n*(b/q + beta)) for n, cv in c.items()))**2 for b in range(q))
    ok(abs(full - q * sum(abs(x)**2 for x in A)) <= 1e-8 * max(1.0, full), f"T7 full Parseval mod q trial{trial}")
    even = sum(abs(sum(cv * cmath.exp(2j*math.pi*n*(b/ (q//2) + beta)) for n, cv in c.items()))**2 for b in range(q//2))
    Ah = [A[rr] + A[rr + q//2] for rr in range(q//2)]
    ok(abs(even - (q//2) * sum(abs(x)**2 for x in Ah)) <= 1e-8 * max(1.0, even), f"T7 even-b subtraction == Parseval mod q/2, classes merge trial{trial}")
for _ in range(50):
    u = complex(random.gauss(0,1), random.gauss(0,1)); v = complex(random.gauss(0,1), random.gauss(0,1))
    assert abs(2*abs(u)**2 + 2*abs(v)**2 - abs(u+v)**2 - abs(u-v)**2) < 1e-9
ok(True, "T7 |u-v|^2 parallelogram identity (50 random)")

# ================= T8. c_l-adapted threshold arithmetic ==================
Cstar, cl, l = 3.0, 0.1, 7
expo_prev = 0.0
for mm in (10**3, 10**6, 10**9, 10**12):
    LW = math.log(mm)**2
    rho = min(1.0, cl / (l * math.sqrt(Cstar * LW)))
    low = 0.5 * rho**2 * Cstar * LW * mm**4
    ok(low <= 0.5 * (cl/l)**2 * mm**4 * (1+1e-12), f"T8 low sector <= (1/2)(c_l/l)^2 m^4 under rho_(l,m)  (m={mm})")
    expo = rho**2 * mm / 4
    ok(expo > expo_prev, f"T8 exponent rho^2 m/4 strictly increasing in m (fixed l): {expo:.3g}  (m={mm})")
    expo_prev = expo
ok(expo_prev > 25 and 4*math.exp(-expo_prev) < 1e-9,
   "T8 high-set measure 4e^(-rho^2 m/4) -> 0 (fixed l; exponent > 25 by m=10^12; asymptotic-only, constants kick in late)")
# 4th-moment Markov alternative (effective earlier): meas{|F|>rho m} <= 2m^2/(rho m)^4 = O_l(L_W^2/m^2)
for mm in (10**3, 10**6):
    LW = math.log(mm)**2
    rho = min(1.0, cl / (l * math.sqrt(Cstar * LW)))
    ok(2*mm**2 / (rho*mm)**4 <= (2*(l*l*Cstar/cl**2)**2) * LW**2 / mm**2 * (1+1e-9),
       f"T8 Markov-route high-set measure = O_l(L_W^2/m^2)  (m={mm})")

print(f"\nALL {PASS} TESTS PASS")
