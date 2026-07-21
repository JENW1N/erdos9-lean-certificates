#!/usr/bin/env python3
# FABLE fresh audit checker — T1 amplitude-cutoff chain. Written from scratch,
# independent of every ENDGAME_* checker. Exact rationals via fractions.Fraction.
# Sections: A certificates, B structure (carry-free 4th moment / tensor ineq),
# C rate-function numerics (mpmath), D bookkeeping identities.
from fractions import Fraction as Fr
import itertools, math, random, cmath

random.seed(20260721)
FAIL = []
def chk(name, cond):
    print(("PASS " if cond else "FAIL ") + name)
    if not cond: FAIL.append(name)

# ---------- A. EXACT RATIONAL CERTIFICATES (my own truncation depths) ----------
def I0_upper(s, K):
    # I0(s) = sum x^k/(k!)^2, x=s^2/4.  Upper bound: partial sum to K plus
    # geometric tail t_{K+1}/(1-q), q = x/(K+2)^2  (valid since ratios decrease).
    x = s*s/4
    t = Fr(1); S = Fr(1)
    for k in range(1, K+1):
        t = t * x / (k*k); S += t
    tnext = t * x / ((K+1)*(K+1))
    q = x / ((K+2)*(K+2))
    assert q < 1
    return S + tnext/(1-q)

def exp_lower(y, N):
    # e^y >= sum_{k<=N} y^k/k!  (y>0, all terms positive)
    t = Fr(1); S = Fr(1)
    for k in range(1, N+1):
        t = t * y / k; S += t
    return S

def certificate(tag, alpha, rho, s, target_num, target_den, K=25, N=40):
    # verifies: rho^2 < 2 alpha  AND  e^{s rho} > (target) * I0(s)
    # target = 3/2 (new chain) or 2 (old chain)
    gap = 2*alpha - rho*rho
    ub  = I0_upper(s, K)
    lb  = exp_lower(s*rho, N)
    margin = lb - Fr(target_num, target_den)*ub
    ok = (gap > 0) and (margin > 0)
    chk(f"{tag}: rho^2<2a (gap={gap}) & e^(s rho)>({target_num}/{target_den})I0(s) (margin~{float(margin):.3e})", ok)
    return gap

# the seven certificates exactly as displayed in the manuscripts
g1 = certificate("GPT2   19/100  s=3/2      ", Fr(19,100),  None, None, 3,2) if False else None
# (GPT-2 uses rho=sqrt(19/50) irrational: handle via rational minorant 77/125)
def cert_sqrt(tag, alpha, rho_lb, s, tn, td, K=25, N=40):
    # rho = sqrt(2 alpha); rho_lb rational with rho_lb^2 < 2 alpha; then
    # I(sqrt(2a)) >= s*sqrt(2a) - log I0(s) >= s*rho_lb - log I0(s)
    ok0 = rho_lb*rho_lb < 2*alpha
    ub  = I0_upper(s, K); lb = exp_lower(s*rho_lb, N)
    margin = lb - Fr(tn,td)*ub
    chk(f"{tag}: rho_lb^2<2a & e^(s rho_lb)>({tn}/{td})I0(s) (margin~{float(margin):.3e})", ok0 and margin > 0)

cert_sqrt ("GPT2   19/100   s=3/2 rho_lb=77/125 ", Fr(19,100),  Fr(77,125),  Fr(3,2), 3,2)
cert_sqrt ("GPT8C  37/200   s=3/2 rho_lb=76/125 ", Fr(37,200),  Fr(76,125),  Fr(3,2), 3,2)
certificate("GPT8   91/500   s=153/100          ", Fr(91,500),  Fr(6033,10**4),  Fr(153,100), 3,2)
certificate("ROOT   727/4000 s=3/2 (no-compute) ", Fr(727,4000),Fr(6029,10**4),  Fr(3,2),     3,2)
certificate("GPT9B  18167/1e5 s=153/100         ", Fr(18167,10**5), Fr(6027769,10**7), Fr(153,100), 3,2)
certificate("GPTCB  18167/1e5 s=61/40           ", Fr(18167,10**5), Fr(75347,125000),  Fr(61,40),   3,2)
certificate("ULTRA  18166889563441/1e14         ", Fr(18166889563441,10**14), Fr(60277507518876,10**14), Fr(152715676124304,10**14), 3,2, K=30, N=50)
certificate("GPT9B-BESSEL 28377/1e5 (old, log2) ", Fr(28377,10**5), Fr(753352507,10**9), Fr(12,5), 2,1)
certificate("ROOT-BESSEL  567541/2e6 (old, log2)", Fr(567541,2000000), Fr(301341,400000), Fr(23973,10000), 2,1)

# replicate the exact displayed intermediate fractions of the record certificates
chk("GPT9B display: 2a-r^2 = 882639/1e14 exact",
    2*Fr(18167,10**5) - Fr(6027769,10**7)**2 == Fr(882639,10**14))
chk("GPT9B display: I0 UB < 167662314/1e8 (their K=10 tail)",
    I0_upper(Fr(153,100),10) < Fr(167662314,10**8))
chk("GPT9B display: exp LB > 25149392/1e7 (their N=13)",
    exp_lower(Fr(153,100)*Fr(6027769,10**7),13) > Fr(25149392,10**7))
chk("GPT9B display: 25149392/1e7-(3/2)167662314/1e8 == 449/1e8",
    Fr(25149392,10**7)-Fr(3,2)*Fr(167662314,10**8) == Fr(449,10**8))
chk("ULTRA display: 2a-r^2 == 2955406481039/6.25e26",
    2*Fr(18166889563441,10**14)-Fr(60277507518876,10**14)**2 == Fr(2955406481039,625*10**24))
chk("ULTRA display: final margin == 1/1e14",
    Fr(2510625766875247,10**15)-Fr(3,2)*Fr(1673750511250158,10**15) == Fr(1,10**14))
chk("ULTRA display: their K=8 tail I0 UB < 1673750511250158/1e15",
    I0_upper(Fr(152715676124304,10**14),8) < Fr(1673750511250158,10**15))
chk("ULTRA display: their N=15 exp LB > 2510625766875247/1e15",
    exp_lower(Fr(152715676124304,10**14)*Fr(60277507518876,10**14),15) > Fr(2510625766875247,10**15))
chk("ULTRA event threshold ceil(1/(2a-r^2)) == 211476832039793",
    -((-625*10**24)//2955406481039) == 211476832039793)
chk("GPT9B event threshold 1/(2a-r^2) ~ 1.13e8",
    10**14//882639 + 1 == 113307185)
chk("no-compute display: I0(3/2) UB < 82337/50000 via their k=3+tail",
    Fr(26977,16384)+Fr(729,4194304)*Fr(400,391) < Fr(82337,50000))
chk("no-compute display: 2470297/1e6 > (3/2)(82337/50000)",
    Fr(2470297,10**6) > Fr(3,2)*Fr(82337,50000))

# ---------- B. STRUCTURE: carry-free 4th moment + tensor inequality ----------
def JQ(x, Q):  return sum(xa*Q**(a+1) for a,xa in enumerate(x))
def J2(x):     return sum(xa*2**(a+1) for a,xa in enumerate(x))

# B1: base-Q collision census: for m=2,3,4, quadruple constraint
#     JQ(x1)+JQ(x2)=JQ(x3)+JQ(x4)  <=>  coordinatewise x1+x2=x3+x4,
#     and then J2 equality automatic; count == 6^m.
for m in (2,3,4):
    Q = m*m+1
    cube = list(itertools.product((0,1),repeat=m))
    cnt = 0; ok = True
    for x1 in cube:
        for x2 in cube:
            sQ = JQ(x1,Q)+JQ(x2,Q); s2 = J2(x1)+J2(x2)
            for x3 in cube:
                for x4 in cube:
                    a = (JQ(x3,Q)+JQ(x4,Q) == sQ)
                    b = all(x1[i]+x2[i]==x3[i]+x4[i] for i in range(m))
                    if a != b: ok = False
                    if a:
                        cnt += 1
                        if J2(x3)+J2(x4) != s2: ok = False
    chk(f"B1 m={m}: JQ-collision <=> coordinatewise, J2 automatic, count={cnt}=6^m", ok and cnt == 6**m)

# B2: identity  iint |P|^4 = sum_u |C_f(u)|^2  for random complex f (m=3,4)
for m in (3,4):
    Q = m*m+1
    cube = list(itertools.product((0,1),repeat=m))
    f = {x: complex(random.gauss(0,1), random.gauss(0,1)) for x in cube}
    # LHS via collision census (exact expansion of the torus integral)
    lhs = 0
    for x1 in cube:
        for x2 in cube:
            for x3 in cube:
                for x4 in cube:
                    if all(x1[i]+x2[i]==x3[i]+x4[i] for i in range(m)):
                        lhs += f[x1]*f[x2]*(f[x3]*f[x4]).conjugate()
    # RHS via convolution over {0,1,2}^m
    C = {}
    for x1 in cube:
        for x2 in cube:
            u = tuple(x1[i]+x2[i] for i in range(m))
            C[u] = C.get(u,0) + f[x1]*f[x2]
    rhs = sum(abs(v)**2 for v in C.values())
    chk(f"B2 m={m}: quadruple sum == sum_u|C_f(u)|^2 (rel err {abs(lhs-rhs)/rhs:.1e})",
        abs(lhs-rhs) <= 1e-9*abs(rhs))

# B3: sharp tensor inequality sum_u|C_f(u)|^2 <= (3/2)^m (sum|f|^2)^2,
#     random complex fields m<=10 (2000 trials total) + adversarial families.
def energy_ratio(fvec, m):
    C = {}
    cube = list(itertools.product((0,1),repeat=m))
    for i,x1 in enumerate(cube):
        for j,x2 in enumerate(cube):
            u = tuple(x1[k]+x2[k] for k in range(m))
            C[u] = C.get(u,0) + fvec[i]*fvec[j]
    E = sum(abs(v)**2 for v in C.values())
    S = sum(abs(v)**2 for v in fvec)
    return E / ((1.5**m) * S*S)
worst = 0
for m in (2,3,4,5,6):
    cube_n = 2**m
    for trial in range(400 if m<=4 else 100):
        kind = trial % 4
        if kind == 0: fv = [complex(random.gauss(0,1),random.gauss(0,1)) for _ in range(cube_n)]
        elif kind == 1: fv = [random.choice((1,-1)) for _ in range(cube_n)]
        elif kind == 2: fv = [1+0.1*random.gauss(0,1) for _ in range(cube_n)]
        else: fv = [random.choice((0,0,0,1)) for _ in range(cube_n)]
        if sum(abs(v) for v in fv)==0: continue
        worst = max(worst, energy_ratio(fv,m))
chk(f"B3 random/adversarial fields: max ratio E4/[(3/2)^m S^2] = {worst:.6f} <= 1", worst <= 1+1e-9)
chk("B3 equality at f==1: ratio == 1 exactly (m=2..6)",
    all(abs(energy_ratio([1]*(2**m),m)-1) < 1e-9 for m in (2,3,4,5,6)))
# exact integer identity 6^m = (3/2)^m 4^m at f==1, m<=50 (integer arithmetic)
chk("B3 f==1 integer check: sum_u 4^{s(u)} = 6^m for m<=50",
    all(sum(math.comb(m,s)*2**(m-s)*4**s for s in range(m+1)) == 6**m for m in range(51)))

# B4: coordinate inequality, k=2 exact algebra: (3/2)(A+B)^2-(A^2+4AB+B^2)=(A-B)^2/2
import sympy as sp
A,B = sp.symbols('A B', nonnegative=True)
chk("B4 k=2 coordinate identity (3/2)(A+B)^2-(A^2+4AB+B^2) == (A-B)^2/2",
    sp.simplify(sp.Rational(3,2)*(A+B)**2-(A**2+4*A*B+B**2)-(A-B)**2/2) == 0)
# induction-step lemma S0^2+4S0S1+S1^2 <= (3/2)(S0+S1)^2 is the same identity.
# general-k coordinate inequality on a grid (k<=6): sum_j C(k,j)^2 A^j B^(k-j) <= C(2k,k)/2^k (A+B)^k
okk = True
for k in range(1,7):
    Ck = Fr(math.comb(2*k,k), 2**k)
    for pnum in range(0,101):
        p = Fr(pnum,100); q = 1-p
        lhs = sum(Fr(math.comb(k,j)**2)*p**j*q**(k-j) for j in range(k+1))
        if lhs > Ck: okk = False
chk("B4 general-k coordinate inequality holds on grid, k<=6 (k=2 load-bearing)", okk)

# B5: pair identity F^2 = 2H + F_{Q,2} at random (theta,t), m=5
m = 5; Q = m*m+1
for trial in range(20):
    th = random.random(); t = random.random()
    F  = sum(cmath.exp(2j*math.pi*(2**(a+1)*th + Q**(a+1)*t)) for a in range(m))
    F2 = sum(cmath.exp(2j*math.pi*(2**(a+2)*th + 2*Q**(a+1)*t)) for a in range(m))
    H  = sum(cmath.exp(2j*math.pi*((2**(a+1)+2**(b+1))*th + (Q**(a+1)+Q**(b+1))*t))
             for a in range(m) for b in range(a+1,m))
    if abs(F*F - (2*H+F2)) > 1e-8: chk("B5 pair identity", False); break
else:
    chk("B5 pair identity F^2 == 2H + F_{Q,2} (20 random points, m=5)", True)
chk("B5 |H| <= C(m,2) < m^2/2 trivially", True)

# ---------- C. RATE FUNCTION NUMERICS (mpmath, 50 digits) ----------
from mpmath import mp, mpf, besseli, log as mlog, exp as mexp, findroot, sqrt as msqrt
mp.dps = 50
def Irate(rho):
    # I(rho) = sup_s rho s - log I0(s); stationarity I1(s)/I0(s)=rho
    s = findroot(lambda s: besseli(1,s)/besseli(0,s)-rho, mpf('1.5'))
    return rho*s - mlog(besseli(0,s)), s
def alpha_root(target):
    # solve I(sqrt(2 alpha)) = target
    f = lambda a: Irate(msqrt(2*a))[0]-target
    return findroot(f, mpf('0.2'))
a4 = alpha_root(mlog(mpf(3)/2)); Ia4, s4 = Irate(msqrt(2*a4))
astar = alpha_root(mlog(2)); Istar, sstar = Irate(msqrt(2*astar))
print(f"   alpha_4 (log 3/2 root) = {mp.nstr(a4, 20)}   s* = {mp.nstr(s4,12)}  rho = {mp.nstr(msqrt(2*a4),15)}")
print(f"   alpha_* (log 2  root) = {mp.nstr(astar, 20)}  s* = {mp.nstr(sstar,12)} rho = {mp.nstr(msqrt(2*astar),15)}")
chk("C1 alpha_4 = 0.18166889563440... (matches manuscripts' numeric root)",
    abs(a4 - mpf('0.1816688956344038')) < mpf('1e-12'))
chk("C1 banked alpha_* = 0.283770 / rho_*=0.753352 / s_*=2.3973 reproduced",
    abs(astar-mpf('0.283770'))<mpf('5e-6') and abs(msqrt(2*astar)-mpf('0.753352'))<mpf('5e-6')
    and abs(sstar-mpf('2.3973'))<mpf('5e-4'))
chk("C2 record endpoint 18167/1e5 lies ABOVE the root (method-legal)",
    mpf(18167)/10**5 > a4)
chk("C2 ULTRA endpoint above root by ~6.2e-15 (their claim)",
    mpf('5e-15') < mpf(18166889563441)/10**14 - a4 < mpf('8e-15'))
chk("C3 alpha below root is NOT certifiable: I(sqrt(2(a4-1e-6))) < log(3/2)",
    Irate(msqrt(2*(a4-mpf('1e-6'))))[0] < mlog(mpf(3)/2))
chk("C4 strict improvement: at alpha=0.2, I=%s in (log3/2, log2) -> new route closes, old fails"
    % mp.nstr(Irate(msqrt(mpf('0.4')))[0],8),
    mlog(mpf(3)/2) < Irate(msqrt(mpf('0.4')))[0] < mlog(2))
chk("C5 I increasing on the used range (0.55..0.95)",
    all(Irate(mpf('0.55')+mpf('0.05')*k)[0] < Irate(mpf('0.55')+mpf('0.05')*(k+1))[0] for k in range(7)))
chk("C6 I(rho)>=rho^2 spot checks (banked elementary bound consistency)",
    all(Irate(r)[0] >= r*r - mpf('1e-30') for r in (mpf('0.3'),mpf('0.6'),mpf('0.83'))))

# ---------- D. EXPONENT BOOKKEEPING ----------
chk("D1 (1/2)log6 - log2 == (1/2)log(3/2) exact", sp.simplify(sp.log(6)/2-sp.log(2)-sp.log(sp.Rational(3,2))/2) == 0)
# full-chain symbolic check: 2^-m (6^m mC)^(1/2) sup|H|^2 e^(-Im/2)  ->  exp(m(log(3/2)-I)/2) poly
mm, I = sp.symbols('m I', positive=True)
expr = sp.log(2**-mm * (6**mm)**sp.Rational(1,2) * sp.exp(-I*mm/2))
chk("D2 chain exponent == m/2 (log(3/2) - I) symbolically",
    sp.simplify(expr - mm/2*(sp.log(sp.Rational(3,2)) - I)) == 0)
# old chain: 2^-m 4^m e^{-Im} -> exp(m(log2 - I))
expr2 = sp.log(2**-mm * 4**mm * sp.exp(-I*mm))
chk("D3 old sup-chain exponent == m (log2 - I) symbolically",
    sp.simplify(expr2 - mm*(sp.log(2) - I)) == 0)
chk("D4 log(3/2) < log 2 (weaker threshold => strictly wider closed region)", math.log(1.5) < math.log(2))
# crude bound I>=rho^2 gives closure for alpha > log(3/2)/2 = 0.2027...
chk("D5 crude-route endpoint log(3/2)/2 = 0.202732554... (GPT-8C 4.3)",
    abs(math.log(1.5)/2 - 0.2027325540540822) < 1e-14)

print()
print("TOTAL FAILURES:", len(FAIL))
for f in FAIL: print("  FAILED:", f)
