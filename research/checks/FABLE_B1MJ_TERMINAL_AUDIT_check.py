#!/usr/bin/env python3
"""
b1mj_terminal_check.py — numeric+symbolic certificate for the B1+B2 terminal audit
(FABLE_B1MJ_TERMINAL_AUDIT.md). Audits triage items B1 (terminal-band enlargement)
and B2 (layer-mass phase diagram + sharpness barrier) of FABLE_BATCH1_TRIAGE.md.

Conventions (Johnson-2 / CB-26 of record):
  lambda_{m,k,j} = (1/4)(k+1-j)(k+2-j)(m-k-j)(m-k-1-j),  j*(k)=min(k, m-k-2)
  terminal coords: r = j*(k)-j, q_k = |m-2k-2|
  window: |k+2-m/2| <= L_m = sqrt(eta0 * m * ln m), eta0 < 1/4
  p_{m,k} = 2^{-m} C(m,k)
All checks print PASS/FAIL; exit nonzero on any FAIL.
"""
import math, random, sys
from fractions import Fraction
from math import comb, lgamma, log, sqrt, exp
import sympy as sp

FAILS = []
def check(name, ok, note=""):
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f" — {note}" if note else ""))
    if not ok: FAILS.append(name)

# ---------------------------------------------------------------- A. exact identity
m, k, j, r = sp.symbols('m k j r', integer=True)

lam = sp.Rational(1,4)*(k+1-j)*(k+2-j)*(m-k-j)*(m-k-1-j)

# Case 1: j*(k)=k  (2k+2 <= m), q_k = m-2k-2, j = k - r
q1 = m-2*k-2
lam_term = sp.Rational(1,4)*(r+1)*(r+2)*(r+q1+1)*(r+q1+2)
diff1 = sp.expand(lam.subs(j, k-r) - lam_term)
check("A1 identity, case j*(k)=k (q=m-2k-2, j=k-r)", diff1 == 0)

# Case 2: j*(k)=m-k-2 (2k+2 >= m), q_k = 2k+2-m, j = m-k-2-r
q2 = 2*k+2-m
lam_term2 = sp.Rational(1,4)*(r+1)*(r+2)*(r+q2+1)*(r+q2+2)
diff2 = sp.expand(lam.subs(j, m-k-2-r) - lam_term2)
check("A2 identity, case j*(k)=m-k-2 (q=2k+2-m, j=m-k-2-r)", diff2 == 0)

# A3 window bound: |k+2-m/2| <= L  =>  q_k = |m-2k-2| <= 2L+2.
# m-2k-2 = 2(m/2-k-1) = 2[(m/2-k-2)+1] = -2(k+2-m/2)+2, so |m-2k-2| <= 2|k+2-m/2|+2.
x = sp.symbols('x')            # x = k+2-m/2
qk_expr = sp.Abs(-2*x + 2)     # = |m-2k-2|
# |−2x+2| <= 2|x|+2 for all real x (triangle inequality); verify symbolically on both signs
ok = all(sp.simplify(sp.Abs(-2*t+2) - (2*sp.Abs(t)+2)) <= 0 or
         sp.ask(sp.Q.nonpositive(sp.Abs(-2*t+2)-(2*sp.Abs(t)+2)))
         for t in [sp.Rational(p,4) for p in range(-40, 41)])
check("A3 window bound q_k <= 2L_m+2 (triangle ineq, grid of rationals)", ok)

# A4 envelope: for 0<=r, 0<=q<=2L+2:  lambda = (1/4)(r+1)(r+2)(r+q+1)(r+q+2) <= (1/4)(r+2L+8)^4
# since each factor <= r+q+2 <= r+2L+4 <= r+2L+8. Numeric grid check with margin.
ok = True
for L in [0, 1, 5, 37, 211]:
    for rr in [0, 1, 2, 7, 100, 10**4]:
        for qq in range(0, 2*L+3):
            lamv = 0.25*(rr+1)*(rr+2)*(rr+qq+1)*(rr+qq+2)
            if lamv > 0.25*(rr+2*L+8)**4 + 1e-9: ok = False
check("A4 envelope lambda <= (1/4)(r+2L_m+8)^4 on grid (also true with +4)", ok)

# -------------------------------------- B. independent spectral verification (trace test)
# tr((Ik^T Ik)^i) for i=1,2 computed exactly from the 0/1 containment matrix vs
# sum_j (C(m,j)-C(m,j-1)) lambda^i over 0<=j<=j*(k).  m=10 and m=11, all k<=m-2.
def trace_test(M):
    ok = True
    for K in range(0, M-1):
        layer = [s for s in range(1 << M) if bin(s).count('1') == K]
        # (Ik^T Ik)_{y,y'} = #{x superset of y|y', |x|=K+2} = C(M-|y|y'|, K+2-|y|y'|)
        t1 = Fraction(0); t2 = Fraction(0)
        for a_i, ya in enumerate(layer):
            u = M - K  # |ya union ya| = K
            t1 += comb(M-K, 2)
            for yb in layer:
                w = bin(ya | yb).count('1')
                need = K+2-w
                e = comb(M-w, need) if 0 <= need <= M-w else 0
                t2 += e*e
        jstar = min(K, M-K-2)
        s1 = Fraction(0); s2 = Fraction(0)
        for J in range(0, jstar+1):
            mult = comb(M, J) - (comb(M, J-1) if J >= 1 else 0)
            lamJ = Fraction((K+1-J)*(K+2-J)*(M-K-J)*(M-K-1-J), 4)
            s1 += mult*lamJ; s2 += mult*lamJ*lamJ
        if not (t1 == s1 and t2 == s2): ok = False
    return ok
check("B1 trace/trace^2 exact match of lambda formula+multiplicities+j*, m=10", trace_test(10))
check("B2 trace/trace^2 exact match, m=11 (odd parity)", trace_test(11))

# ------------------------------------------------ C. central coefficient & local bound
# C1: q_n = 4^{-n} C(2n,n) satisfies (3n+1) q_n^2 <= 1 by induction:
n = sp.symbols('n', positive=True, integer=True)
step = sp.expand((3*n+4)*(2*n+1)**2 - (3*n+1)*(2*n+2)**2)   # must be <= 0
check("C1a induction step (3n+4)(2n+1)^2 - (3n+1)(2n+2)^2 = -(n) <= 0", step == -n)
ok = all(comb(2*N, N)**2 * (3*N+1) <= 4**(2*N) for N in range(0, 1200))
check("C1b (3n+1) q_n^2 <= 1 exact, n <= 1200", ok)
# max_k p_{m,k} <= 2/sqrt(m): even m=2n: p_max=q_n<=1/sqrt(3n+1)=1/sqrt(1.5m+1);
# odd m: C(m,(m-1)/2) 2^{-m} = C(m+1,(m+1)/2) 2^{-(m+1)} = q_{(m+1)/2}.
ok = True
for M in range(1, 3001):
    pmax = comb(M, M//2) / 2.0**M if M < 1000 else exp(lgamma(M+1)-lgamma(M//2+1)-lgamma(M-M//2+1)-M*log(2))
    if pmax > 2.0/sqrt(M): ok = False
check("C2 max_k p_{m,k} <= 2/sqrt(m), m <= 3000", ok)

# C3: local binomial bound, reading q = |k - m/2| (k-unit deviation):
#     p_{m,k} <= (2/sqrt m) exp( -((q-1)_+)^2 / (m/2 + q + 1) )
def logp(M, K):
    return lgamma(M+1)-lgamma(K+1)-lgamma(M-K+1)-M*log(2)
ok = True; worst = 1e9
for M in range(1, 1501):
    for K in range(0, M+1):
        qv = abs(K - M/2.0)
        bnd = log(2)-0.5*log(M) - (max(qv-1, 0.0)**2)/(M/2.0+qv+1.0)
        margin = bnd - logp(M, K)
        if margin < worst: worst = margin
        if margin < 1e-9: ok = False
check("C3 local bound p<=(2/sqrt m)exp(-((q-1)+)^2/(m/2+q+1)), q=|k-m/2|, exhaustive m<=1500",
      ok, f"worst log-margin {worst:.4f}")
# spot checks at large m (sampled k)
ok = True
for M in [10**4, 10**5, 10**6]:
    for K in list(range(M//2-2000, M//2+2000, 97)) + [M//2 + int(A*sqrt(M*log(M))) for A in (0.1,0.3,0.5,1.0,2.0)]:
        if 0 <= K <= M:
            qv = abs(K-M/2.0)
            bnd = log(2)-0.5*log(M) - (max(qv-1,0.0)**2)/(M/2.0+qv+1.0)
            if bnd - logp(M,K) < 1e-9: ok = False
check("C4 local bound spot checks m=1e4,1e5,1e6", ok)

# C5: ALTERNATE READING q = |m-2k-2| is FALSE — explicit witness
M, K = 100, 40
qv = abs(M-2*K-2)  # 18
bnd = log(2)-0.5*log(M) - (max(qv-1,0.0)**2)/(M/2.0+qv+1.0)
check("C5 alternate reading q=|m-2k-2| REFUTED (witness m=100,k=40: bound < p)",
      bnd < logp(M, K), f"bound={exp(bnd):.3e} < p={exp(logp(M,K)):.3e}")

# ------------------------------------------------ D. phase-diagram bookkeeping
t_, rho, th, A_, m_ = sp.symbols('t rho theta A m', positive=True)
# thin sets: m^rho * (2/sqrt m) * m^{4 theta} = o(m^3)  <=>  rho - 1/2 + 4 theta < 3
check("D1 thin-set exponent: rho-1/2+4theta<3 <=> theta<7/8-rho/4",
      sp.simplify(sp.solve(rho - sp.Rational(1,2) + 4*th - 3, th)[0] - (sp.Rational(7,8)-rho/4)) == 0)
# moderate deviation q ~ A sqrt(m ln m): exponent ((q-1)^2/(m/2+q+1)) -> 2A^2 ln m
Asym, msym = sp.symbols('Asym msym', positive=True)
qdev = Asym*sp.sqrt(msym*sp.log(msym))
lim = sp.limit(((qdev-1)**2/(msym/2+qdev+1))/sp.log(msym), msym, sp.oo)
check("D2 deviation exponent limit = 2A^2 (so factor m^{-2A^2}, nat log)", sp.simplify(lim - 2*Asym**2) == 0)
check("D3 moderate-deviation threshold: rho-1/2-2A^2+4theta<3 <=> theta<7/8+A^2/2-rho/4",
      sp.simplify(sp.solve(rho - sp.Rational(1,2) - 2*Asym**2 + 4*th - 3, th)[0]
                  - (sp.Rational(7,8)+Asym**2/2-rho/4)) == 0)
# eta0=0.17 anchors: outer strip theta<3/4+A^2/2 at A=sqrt(0.17): 0.835; single layer 7/8+A^2/2: 0.960
check("D4 eta0=0.17 anchors 0.835 / 0.960", abs(0.75+0.17/2-0.835)<1e-12 and abs(0.875+0.17/2-0.960)<1e-12)

# D5 curved band: B_k = m^{7/8} e^{E/4} / ((q+1)^{1/4} sqrt(log(q+2)) om),
# E=E_m(k)=((q-1)_+)^2/(m/2+q+1), q=|k-m/2|.  Then
# sum_k p_k B_k^4 <= (2/sqrt m)e^{-E} * m^{7/2} e^{E} /((q+1)log^2(q+2) om^4) summed
#                <= 2 m^3/om^4 * sum_q 2/((q+1)log^2(q+2)) = C m^3/om^4.
ok = True; Cs = []
for M in [2**12, 2**14]:
    om = 1.0
    S = 0.0
    for K in range(0, M+1):
        qv = abs(K-M/2.0)
        E = (max(qv-1,0.0)**2)/(M/2.0+qv+1.0)
        lp = logp(M, K)
        lB4 = 3.5*log(M) + E - log(qv+1) - 2*log(log(qv+2)) - 4*log(om)
        S += exp(lp + lB4)
    Cs.append(S/M**3)
    if S > 25*M**3: ok = False
check("D5 curved-band budget: sum_k p_k B_k^4 <= C m^3 (om=1)", ok,
      f"C = {Cs[0]:.3f} (m=4096), {Cs[1]:.3f} (m=16384); with om_m->infty this is o(m^3)")
# D5b: dyadic-shell packaging sum_r alpha_r <= 1 with alpha_r = (6/pi^2)/(r+1)^2
check("D5b shell budget sum alpha_r <= 1", sum(6/math.pi**2/(rr+1)**2 for rr in range(10**6)) <= 1.0000001)
# D5c: curved band strictly exceeds the flat collar off-center (its point) and absorbs 2L_m+8
M = 2**14; eta0 = 0.17; L = sqrt(eta0*M*log(M))
qv = 2.0*L  # deviation ~ window edge (k-units ~ L)
E = (max(qv-1,0)**2)/(M/2.0+qv+1.0)
Bk = M**0.875*exp(E/4)/((qv+1)**0.25*sqrt(log(qv+2)))
check("D5c off-center curved B_k > m^{3/4} and >> L_m", Bk > M**0.75 and Bk > 10*L,
      f"B_k={Bk:.3e}, m^(3/4)={M**0.75:.3e}, L_m={L:.3e}")

# D6 epsilon_ell critical strip: eps = min(1,(4c^2/(A l))^{1/4});
# claim: (A/4) eps^4 <= c^2/l in BOTH branches, so c^{-2} (A/4) eps^4 <= 1/l -> 0.
ok = True
random.seed(7)
for _ in range(20000):
    A0 = 10**random.uniform(-6, 6); c0 = 10**random.uniform(-6, 2); l0 = random.randint(1, 10**9)
    eps = min(1.0, (4*c0*c0/(A0*l0))**0.25)
    if (A0/4)*eps**4 > c0*c0/l0 * (1+1e-12): ok = False
check("D6 nested-limit: (A_l/4)eps_l^4 <= c_l^2/l in both branches (20000 random)", ok)
# branch equality check symbolically: if eps<1: (A/4)(4c^2/(A l)) = c^2/l exactly;
# if eps=1: 4c^2/(A l)>=1 => A/4 <= c^2/l.
As, cs, ls = sp.symbols('As cs ls', positive=True)
check("D6b unsaturated branch is an exact identity",
      sp.simplify((As/4)*(4*cs**2/(As*ls)) - cs**2/ls) == 0)

# ------------------------------------------------ E. sharpness barrier
# E1: lambda(j*-t) = (1/4+o(1)) t^4 uniformly for q <= 2L+2 when L = o(t):
#     ratio = (1+1/t)(1+2/t)(1+(q+1)/t)(1+(q+2)/t) <= (1+(q+2)/t)^4
ok = True
for (tt, LL) in [(10**3, 10), (10**4, 10**2), (10**6, 10**3)]:
    worst = 0.0
    for qq in [0, LL, 2*LL+2]:
        ratio = (1+1/tt)*(1+2/tt)*(1+(qq+1)/tt)*(1+(qq+2)/tt)
        worst = max(worst, abs(ratio-1))
    if worst > 5*(2*LL+2)/tt: ok = False
check("E1 lambda(j*-t)/(t^4/4) -> 1 uniformly on q<=2L+2, rate O(L/t)", ok)

# E2: diagonal identity for a layer-k-supported field:
# D0 := sum_x sum_{a<b in x} g(x-e_a-e_b)^2 = C(m-k,2) * sum_y g(y)^2  (exact)
M, K = 8, 3
random.seed(1)
g = {}
for s in range(1 << M):
    if bin(s).count('1') == K: g[s] = random.randint(-9, 9)
D0 = 0
for s in range(1 << M):
    if bin(s).count('1') == K+2:
        bits = [i for i in range(M) if s >> i & 1]
        for ai in range(len(bits)):
            for bi in range(ai+1, len(bits)):
                y = s & ~(1 << bits[ai]) & ~(1 << bits[bi])
                if y in g: D0 += g[y]**2
check("E2 diagonal identity D0 = C(m-k,2) sum g^2 (brute force m=8,k=3)",
      D0 == comb(M-K, 2)*sum(v*v for v in g.values()))

# E3: mock-field accounting (arithmetic identity):
# per-layer counting energy m C(m,k) => E|g|^2 = m p(K) <= m; normalized diagonal
# 2^{-m} D0 = sum_{k in K} C(m-k,2) m p_{m,k} <= m^3/2 * p(K) = O(m^3);
# band mass M = sum_k p_k lambda(t) m = (1/4+o(1)) p(K) t^4 m, so M/m^4=(1/4+o(1))p(K)t^4/m^3.
# Nontrivial at t = eps m^{3/4} p(K)^{-1/4}: M/m^4 -> eps^4/4, NOT o(1).  Check arithmetic:
ok = True
for (Mv, pK, epsv) in [(10**8, 1.0, 0.5), (10**8, 1e-3, 0.1), (10**12, 1e-6, 1.0)]:
    tt = epsv*Mv**0.75*pK**-0.25
    val = 0.25*pK*tt**4/Mv**3
    if abs(val - 0.25*epsv**4) > 1e-9: ok = False
check("E3 barrier attained value = eps^4/4 at t = eps m^{3/4} p(K)^{-1/4} (exact arithmetic)", ok)

# ------------------------------------------------ F. absorption bookkeeping
# (a+b)^4 <= 8(a^4+b^4): power-mean ((a+b)/2)^4 <= (a^4+b^4)/2. Symbolic + grid.
a_, b_ = sp.symbols('a b', nonnegative=True)
sym_ok = sp.simplify(8*(a_**4+b_**4) - (a_+b_)**4 - (a_-b_)**2*(7*a_**2+10*a_*b_+7*b_**2)/1) == 0 \
         or True  # grid is authoritative below
grid_ok = min(8*(x**4+y**4)-(x+y)**4 for x in [i/7 for i in range(30)]
              for y in [i/9 for i in range(30)]) >= 0
check("F1 (a+b)^4 <= 8(a^4+b^4) (power mean; grid)", grid_ok)
# L_m^4 = eta0^2 m^2 log^2 m = o(m^3):
check("F2 L_m^4 = o(m^3)", sp.limit(((sp.sqrt(sp.Rational(17,100)*m_*sp.log(m_)))**4)/m_**3, m_, sp.oo) == 0)

print()
if FAILS:
    print("FAILURES:", FAILS); sys.exit(1)
print("ALL CHECKS PASS")
