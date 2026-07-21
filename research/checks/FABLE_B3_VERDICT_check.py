#!/usr/bin/env python3
# b3_verdict_check.py — ADJUDICATOR'S independent certificate for FABLE_B3_VERDICT.md
# Fresh code: reuses nothing from b3_carry_check.py / b3_lift_check.py / b3_u3_check.py.
# Checks V1..V20 as cited in the verdict. Exit 0 iff all pass.
import math, cmath, random, sys
from fractions import Fraction
from itertools import combinations

random.seed(20260721)
FAILS = []
def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + (("  | " + detail) if detail else ""))
    if not ok: FAILS.append(name)

def popcount(n): return bin(n).count("1")

# ---------------- V1: exact height-2 ternary no-carry inequality ----------------
ok1 = all(2*sum(3**a for a in range(1,k)) == 3**k-3 and 3**k-3 < 3**k for k in range(1,61))
ok1 = ok1 and all(2*sum(3**a for a in range(0,k)) == 3**k-1 and 3**k-1 < 3**k for k in range(1,61))
check("V1 ternary height-2 inequality exact (2*sum_{a<k}3^a = 3^k-3 < 3^k; both index bases; k<=60)", ok1)

# ---------------- V2: ternary height-2 kernel enumeration m=6,7 ----------------
def kernel_count(base, height, m):
    cnt = 0
    vals = list(range(-height, height+1))
    idx = [0]*m
    total = (2*height+1)**m
    for t in range(total):
        s, tt = 0, t
        for a in range(1, m+1):
            c = vals[tt % (2*height+1)]; tt //= (2*height+1)
            s += c * base**a
        if s == 0: cnt += 1
    return cnt - 1  # exclude c = 0

k36 = kernel_count(3,2,6); k37 = kernel_count(3,2,7)
check("V2 ternary height-2 kernel trivial (m=6: 5^6 enum; m=7: 5^7 enum)", k36==0 and k37==0, f"nonzero solutions {k36},{k37}")

# ---------------- V3: binary height-2 kernel counts (audit cross-check) ----------------
k26 = kernel_count(2,2,6); k28 = kernel_count(2,2,8)
check("V3 binary height-2 kernel counts match audits (m=6: 98, m=8: 576)", k26==98 and k28==576, f"got {k26},{k28}")

# ---------------- V4: base-minimality boundary b >= h+1 ----------------
ok4 = True
for h in (1,2,3):
    for b in (2,3,4):
        free = (kernel_count(b,h,5) == 0)
        ok4 = ok4 and (free == (b >= h+1))
check("V4 base-b kernel-free at height h iff b>=h+1 (grid h,b in {1,2,3}x{2,3,4}, m=5)", ok4)

# ---------------- V5+V6: the lift identity, honest joint-frequency hash, m=6,8 ----------------
def lift_identity_test(m, f):
    N = 2**m
    twosets = list(combinations(range(1,m+1),2))
    SA = {A: sum(2**a for a in A) for A in twosets}
    TA = {A: sum(3**a for a in A) for A in twosets}
    J2 = [sum(2**(a+1) for a in range(m) if (x>>a)&1) for x in range(N)]
    J3 = [sum(3**(a+1) for a in range(m) if (x>>a)&1) for x in range(N)]
    H = {}
    for x in range(N):
        fx = f[x]
        if fx == 0: continue
        for A in twosets:
            key = (J2[x]+SA[A], J3[x]+TA[A])
            H[key] = H.get(key, 0) + fx
    LHS = sum(abs(v)**2 for v in H.values()) / N
    # RHS in the hash orientation: pairs y = x + 1_A - 1_B (x=0 on A, 1 on B)
    diag = math.comb(m,2) * sum(abs(v)**2 for v in f) / N
    d1 = 0
    for a in range(1,m+1):
        for b in range(1,m+1):
            if a==b: continue
            for x in range(N):
                if not (x>>(a-1))&1 and (x>>(b-1))&1:
                    y = x + (1<<(a-1)) - (1<<(b-1))
                    d1 += f[x]*f[y].conjugate()
    d1 /= N
    d2 = 0
    for A in twosets:
        for B in twosets:
            if set(A)&set(B): continue
            mA = (1<<(A[0]-1))|(1<<(A[1]-1)); mB = (1<<(B[0]-1))|(1<<(B[1]-1))
            for x in range(N):
                if (x & mA)==0 and (x & mB)==mB:
                    y = x + mA - mB
                    d2 += f[x]*f[y].conjugate()
    d2 /= N
    RHS = d2 + (m-2)*d1 + diag
    return LHS, RHS

ok5 = True; worst = 0.0
for m in (6,8):
    N = 2**m
    fields = [[complex(random.gauss(0,1),random.gauss(0,1)) for _ in range(N)] for _ in range(2)]
    fields.append([1.0+0j]*N)
    delta = [0j]*N; delta[N//3] = 1.0+0j; fields.append(delta)
    for f in fields:
        L,R = lift_identity_test(m,f)
        rel = abs(L-R)/max(1e-30,abs(R))
        worst = max(worst,rel); ok5 = ok5 and rel < 1e-9
check("V5a lift identity exact (honest hash, no c=0 assumption; m=6,8; random/const/delta)", ok5, f"worst rel err {worst:.2e}")

# sector multiplicities directly (m=6): diagonal C(m,2); one-exchange m-2; two-exchange 1; H8-alias 0 (checked in V7)
m = 6
twosets6 = list(combinations(range(1,m+1),2))
def count_AB(m, twosets, h2, h3):
    c2 = 0; cJ = 0
    for A in twosets:
        sA2 = sum(2**a for a in A); sA3 = sum(3**a for a in A)
        for B in twosets:
            sB2 = sum(2**b for b in B); sB3 = sum(3**b for b in B)
            if sA2 - sB2 == h2:
                c2 += 1
                if sA3 - sB3 == h3: cJ += 1
    return c2, cJ
okd = count_AB(6, twosets6, 0, 0)[1] == math.comb(6,2)
ok1e = True
x0 = 0b001101  # bits a=1,3,4 set (a-th bit = position a-1)
for a in range(1,7):
    for b in range(1,7):
        if a==b: continue
        if not (x0>>(a-1))&1 and (x0>>(b-1))&1:
            h2 = 2**a - 2**b; h3 = 3**a - 3**b   # J2(y)-J2(x) for y = x+e_a-e_b
            c2,cJ = count_AB(6,twosets6,h2,h3)
            ok1e = ok1e and (cJ == m-2)
ok2e = True
for (A,B) in [(((1,2)),((3,5))), (((2,6)),((1,4)))]:
    h2 = sum(2**a for a in A) - sum(2**b for b in B)
    h3 = sum(3**a for a in A) - sum(3**b for b in B)
    c2,cJ = count_AB(6,twosets6,h2,h3)
    ok2e = ok2e and (cJ == 1)
check("V5b lift sector multiplicities by direct (A,B) enumeration (diag C(m,2); one-exch m-2; two-exch 1)", okd and ok1e and ok2e)

# V6: exact rational counting case
ok6 = True
for m in (6,8):
    N = 2**m
    twosets = list(combinations(range(1,m+1),2))
    H = {}
    for x in range(N):
        j2 = sum(2**(a+1) for a in range(m) if (x>>a)&1)
        j3 = sum(3**(a+1) for a in range(m) if (x>>a)&1)
        for A in twosets:
            key = (j2+sum(2**a for a in A), j3+sum(3**a for a in A))
            H[key] = H.get(key,0)+1
    LHS = Fraction(sum(v*v for v in H.values()), N)
    N2 = math.comb(m,2)*math.comb(m-2,2)  # ordered disjoint pairs of 2-sets
    RHS = Fraction(N2,16) + Fraction((m-2)*m*(m-1),4) + math.comb(m,2)
    ok6 = ok6 and LHS == RHS
    if m==6: ok6 = ok6 and LHS == Fraction(405,8)
    if m==8: ok6 = ok6 and LHS == Fraction(553,4)
check("V6 counting case exact in Q (m=6: 405/8 = 50.625; m=8: 553/4 = 138.25)", ok6)

# ---------------- V7: Hamming-8 alias family census, m=9,10 + lift-exclusion ----------------
def h8_census(m):
    quads = []
    endpoints_range = range(1, m)  # e <= m-1
    for E in combinations(endpoints_range, 4):
        if any(E[i+1]-E[i] < 2 for i in range(3)): continue
        for A in combinations(E, 2):
            B = tuple(sorted(set(E)-set(A)))
            blocks = set()
            for e in E: blocks |= {e, e+1}
            free = [p for p in range(1,m+1) if p not in blocks]
            for fb in range(2**len(free)):
                x = 0; y = 0
                for a in A:
                    x |= 1<<(a+1-1)          # x_{a+1}=1, x_a=0
                    y |= 1<<(a-1)            # y_a=1, y_{a+1}=0
                for b in B:
                    x |= 1<<(b-1)            # x_b=1
                    y |= 1<<(b+1-1)          # y_{b+1}=1
                for i,p in enumerate(free):
                    if (fb>>i)&1:
                        x |= 1<<(p-1); y |= 1<<(p-1)
                quads.append((A,B,x,y))
    return quads

ok7 = True
for m,total in ((9,60),(10,360)):
    quads = h8_census(m)
    ok7 = ok7 and len(quads)==total
    seps = sum(1 for E in combinations(range(1,m),4) if all(E[i+1]-E[i]>=2 for i in range(3)))
    ok7 = ok7 and seps == math.comb(m-4,4)
    pair2label = {}
    for (A,B,x,y) in quads:
        hAB = sum(2**b for b in B) - sum(2**a for a in A)
        iota = lambda z: 2**(m+1) + 1 + 2*z  # d = m+2; value shift only
        ok7 = ok7 and (iota(y)-iota(x) == hAB)                      # same integer shift
        ok7 = ok7 and popcount(x)==popcount(y)                      # same layer
        ok7 = ok7 and popcount(x ^ y) == 8                          # Hamming distance 8 (not any 2-exchange)
        ok7 = ok7 and all(not (x>>(a-1))&1 for a in A)              # mask reversed at A (D2 needs 1)
        ok7 = ok7 and all((x>>(b-1))&1 for b in B)                  # mask reversed at B (D2 needs 0)
        key = (x,y)
        ok7 = ok7 and key not in pair2label                         # labels recoverable/pairs distinct
        pair2label[key] = (A,B)
    ok7 = ok7 and len(pair2label)==total
check("V7a H8 family census exact (m=9: 60; m=10: 360 = 6*C(6,4)*4; per-pair shift/layer/HD8/mask asserts; label bijection)", ok7)

# lift-exclusion on ALL 360 pairs at m=10: binary equation solvable, joint (binary+ternary) NOT
m = 10
twosets10 = list(combinations(range(1,m+1),2))
ST = [(sum(2**a for a in A), sum(3**a for a in A)) for A in twosets10]
ok7b = True
for (A,B,x,y) in h8_census(10):
    J2 = lambda z: sum(2**(a+1) for a in range(m) if (z>>a)&1)
    J3 = lambda z: sum(3**(a+1) for a in range(m) if (z>>a)&1)
    h2 = J2(y)-J2(x); h3 = J3(y)-J3(x)
    c2 = sum(1 for (s1,_) in ST for (s2,_) in ST if s1-s2==h2)
    cJ = sum(1 for (s1,t1) in ST for (s2,t2) in ST if s1-s2==h2 and t1-t2==h3)
    ok7b = ok7b and c2 >= 1 and cJ == 0
check("V7b lift kills every H8 alias (m=10, all 360 pairs: scalar (A,B)-solutions >=1, joint solutions = 0)", ok7b)

# ---------------- V8: Hamming-6 identity + 1/4-cylinder ----------------
ok8 = True
for (a,b,c,dd) in [p for p in combinations(range(1,9),4)]:
    for perm in ((a,b,c,dd),(a,c,b,dd),(b,a,c,dd),(c,dd,a,b),(dd,c,b,a),(b,dd,a,c)):
        pa,pb,pc,pd = perm
        lhs = 2**pb + 2**pd - 2**pa - 2**pc
        rhs = (2**pa + 2**(pb+1) + 2**pd) - (2**(pa+1) + 2**pb + 2**pc)
        ok8 = ok8 and lhs == rhs
m = 10; a_,b_,c_,d_ = 1,3,5,7
alias = sum(1 for x in range(2**m) if not (x>>(a_-1))&1 and (x>>(a_+1-1))&1 and (x>>(b_-1))&1
            and not (x>>(b_+1-1))&1 and (x>>(c_-1))&1 and not (x>>(d_-1))&1)
intended = sum(1 for x in range(2**m) if (x>>(a_-1))&1 and (x>>(c_-1))&1
               and not (x>>(b_-1))&1 and not (x>>(d_-1))&1)
ok8 = ok8 and alias == 16 and intended == 64
check("V8 H6 identity (all labels in [1,8]) + 1/4-cylinder exact (m=10: 16 vs 64)", ok8)

# ---------------- V9: prime witnesses + lift-exclusion at m=16 ----------------
def is_prime_td(n):
    if n < 2: return False
    if n % 2 == 0: return n == 2
    f = 3
    while f*f <= n:
        if n % f == 0: return False
        f += 2
    return True
okp = all(is_prime_td(p) for p in (229469,166043,131,149))
xbits = {2,3,4,6,15,16}; ybits = {1,3,4,7,11,15}
okp = okp and 131073 + sum(2**a for a in xbits) == 229469
okp = okp and 131073 + sum(2**a for a in ybits) == 34970 + 131073 == 166043
okp = okp and 166043-229469 == -63426 == (2**6+2**11)-(2**1+2**16)
okp = okp and len(xbits)==6==len(ybits)
okp = okp and (1 not in xbits) and (6 in xbits)      # masks violated at 1 (needs 1) and 6 (needs 0)
okp = okp and 149-131 == 18 == (2**3+2**4)-(2**1+2**2) and (131-129) == 2  # x = {1}: x_2 = 0 mask fails
m16 = 16
twosets16 = list(combinations(range(1,m16+1),2))
ST16 = [(sum(2**a for a in A), sum(3**a for a in A)) for A in twosets16]
h2w = sum(2**a for a in ybits) - sum(2**a for a in xbits)
h3w = sum(3**a for a in ybits) - sum(3**a for a in xbits)
c2w = sum(1 for (s1,_) in ST16 for (s2,_) in ST16 if s1-s2==h2w)
cJw = sum(1 for (s1,t1) in ST16 for (s2,t2) in ST16 if s1-s2==h2w and t1-t2==h3w)
okp = okp and h2w == -63426 and c2w >= 1 and cJw == 0
check("V9 witnesses re-proved (trial division) + expansions/shift/mask exact + lift excludes the witness pair", okp,
      f"scalar solutions {c2w}, joint {cJw}")

# ---------------- V10: gamma_W(q) = mu(q)/(2 phi(q)) DFT at W=15 ----------------
def mu(n):
    if n==1: return 1
    r = 1; nn = n; p = 2
    while p*p <= nn:
        if nn % p == 0:
            nn //= p
            if nn % p == 0: return 0
            r = -r
        p += 1
    if nn > 1: r = -r
    return r
def phi(n):
    r = n; nn = n; p = 2
    while p*p <= nn:
        if nn % p == 0:
            while nn % p == 0: nn //= p
            r -= r//p
        p += 1
    if nn > 1: r -= r//nn
    return r
W = 15; M2 = 2*W
ok10 = True; worst10 = 0
for bp in range(M2):
    g = math.gcd(bp, M2); q = M2//g
    coef = sum((Fraction(W,phi(W)) if (n%2==1 and math.gcd(n,W)==1) else 0) *
               cmath.exp(-2j*math.pi*n*bp/M2) for n in range(M2))/M2
    tgt = Fraction(mu(q), 2*phi(q))
    err = abs(coef - complex(tgt))
    worst10 = max(worst10, err); ok10 = ok10 and err < 1e-12
check("V10 model DFT gamma_W(q) = mu(q)/(2phi(q)) at W=15 (all 30 frequencies)", ok10, f"worst {worst10:.1e}")

# ---------------- V11: Ramanujan assembly = 2 M_W(h) exact in Q ----------------
def cq(q,h):  # Ramanujan sum, exact
    return sum(Fraction(d)*mu(q//d) for d in range(1,q+1) if q%d==0 and h%d==0)
def divisors(n): return [d for d in range(1,n+1) if n%d==0]
def MW(W,h):
    r = Fraction(1)
    nn = W; p = 2
    fac = []
    while p*p <= nn:
        if nn%p==0:
            fac.append(p)
            while nn%p==0: nn//=p
        p += 1
    if nn>1: fac.append(nn)
    for p in fac:
        r *= Fraction(p,p-1) if h%p==0 else Fraction(p*(p-2),(p-1)**2)
    return r
ok11 = True
for W in (15,105,1155):
    for h in (2,4,6,12,30,100,210,63426):
        S = sum(Fraction(mu(q)**2)*cq(q,h)/phi(q)**2 for q in divisors(2*W))
        ok11 = ok11 and S == 2*MW(W,h)
    for h in (1,3,15,105,999):
        S = sum(Fraction(mu(q)**2)*cq(q,h)/phi(q)**2 for q in divisors(2*W))
        ok11 = ok11 and S == 0
check("V11 Ramanujan assembly exact in Q: sum = 2*M_W(h) (even h), 0 (odd h); W=15,105,1155", ok11)

# ---------------- V12: primorial divisibility ----------------
WR = 3*5*7*11*13*17*19*23*29
sq = [q for q in range(1,31) if mu(q)!=0]
ok12 = all((2*WR) % q == 0 for q in sq)
check("V12 every squarefree q<=30 divides 2*W_30", ok12)

# ---------------- V13: Euler-factor identities exact ----------------
ok13 = True
for p in [x for x in range(3,100) if is_prime_td(x)]:
    ok13 = ok13 and 1 + Fraction(p-1,(p-1)**2) == Fraction(p,p-1)
    ok13 = ok13 and 1 - Fraction(1,(p-1)**2) == Fraction(p*(p-2),(p-1)**2)
ok13 = ok13 and 1 + Fraction(1,1) == 2 and 1 + Fraction(-1,1) == 0  # p=2: c_2(h)=(-1)^h
check("V13 Euler factors: p|h -> p/(p-1); p∤h -> p(p-2)/(p-1)^2; p=2 -> 2 (h even) / 0 (h odd)", ok13)

# ---------------- V14: phi-averaged Gelfond display + ternary dissociativity ----------------
ok14 = True
for lam in (4,6):
    Ngrid = 3**lam
    t = [random.random() for _ in range(lam)]
    s = 0.0
    for i in range(Ngrid):
        ph = i/Ngrid
        pr = 1.0
        for j in range(lam):
            pr *= math.cos(math.pi*(3**j*ph + t[j]))**2
        s += pr
    s /= Ngrid
    ok14 = ok14 and abs(s - 2.0**(-lam)) < 1e-12
cnt = 0
for t in range(3**12):
    tt = t; ssum = 0
    for j in range(12):
        c = tt%3 - 1; tt//=3
        ssum += c*3**j
    if ssum == 0: cnt += 1
ok14 = ok14 and cnt == 1
check("V14 phi-averaged Gelfond = 2^-lambda exact (lam=4,6, exact trig grid) + height-1 ternary dissociativity (3^12 enum)", ok14)

# ---------------- V15: the 6^m wall ----------------
m = 5; N = 2**m
J2v = [sum(2**(a+1) for a in range(m) if (x>>a)&1) for x in range(N)]
J3v = [sum(3**(a+1) for a in range(m) if (x>>a)&1) for x in range(N)]
Hp = {}
for x in range(N):
    for y in range(N):
        key = (J2v[x]+J2v[y], J3v[x]+J3v[y])
        Hp[key] = Hp.get(key,0)+1
quart = sum(v*v for v in Hp.values())
Hs = {}
for x in range(N):
    key = (J2v[x],J3v[x]); Hs[key] = Hs.get(key,0)+1
sec = sum(v*v for v in Hs.values())
check("V15 6^m wall: int|P|^4 = 6^5 = 7776 vs (int|P|^2)^2 = 4^5; 2D Parseval = 2^m", quart==7776 and sec==32)

# ---------------- V16: census Gram multiplicities (m-k-1 side) ----------------
m = 6
ok16 = True
for k in (2,3):
    Vk = [x for x in range(2**m) if popcount(x)==k]
    Vk2 = [x for x in range(2**m) if popcount(x)==k+2]
    idx2 = {z:i for i,z in enumerate(Vk2)}
    E = [[0]*len(Vk) for _ in range(len(Vk2))]
    for j,x in enumerate(Vk):
        zeros = [a for a in range(m) if not (x>>a)&1]
        for A in combinations(zeros,2):
            z = x | (1<<A[0]) | (1<<A[1])
            E[idx2[z]][j] += 1
    for i,x in enumerate(Vk):
        for j,y in enumerate(Vk):
            gram = sum(E[r][i]*E[r][j] for r in range(len(Vk2)))
            hd = popcount(x^y)
            if x==y: expect = math.comb(m-k,2)
            elif hd==2: expect = m-k-1
            elif hd==4: expect = 1
            else: expect = 0
            ok16 = ok16 and gram==expect
check("V16 census Gram multiplicities re-derived (m=6, k=2,3: diag C(m-k,2); one-exch m-k-1; two-exch 1; else 0)", ok16)

# ---------------- V17: A1 budget arithmetic + indicator majorant ----------------
ok17 = True
for r in (4,16,100):
    for mm in (100,10000):
        lam = math.sqrt(r/(2*mm))
        ok17 = ok17 and abs(lam*math.sqrt(mm*r)/math.sqrt(2) - r/2) < 1e-9
        ok17 = ok17 and abs(lam*lam*mm/2 - r/4) < 1e-9
for _ in range(200):
    z = complex(random.gauss(0,3), random.gauss(0,3)); u = abs(random.gauss(0,3)); lam = abs(random.gauss(0,1))+.01
    if abs(z) > u:
        S = math.exp(lam*z.real)+math.exp(-lam*z.real)+math.exp(lam*z.imag)+math.exp(-lam*z.imag)
        ok17 = ok17 and math.exp(-lam*u/math.sqrt(2))*S >= 1 - 1e-12
check("V17 A1 budget exact (e^{-r/2}, e^{r/4} at lam = sqrt(r/2m)) + 4-direction indicator majorant", ok17)

# ---------------- V18: G-tilde identity and bound ----------------
m = 12
ok18 = True
twosets12 = list(combinations(range(1,m+1),2))
for _ in range(60):
    th = random.random(); ph = random.random()
    F = sum(cmath.exp(2j*math.pi*(2**a*th + 3**a*ph)) for a in range(1,m+1))
    H2 = sum(cmath.exp(2j*math.pi*(2**(a+1)*th + 2*3**a*ph)) for a in range(1,m+1))
    G = sum(cmath.exp(2j*math.pi*(sum(2**a for a in A)*th + sum(3**a for a in A)*ph)) for A in twosets12)
    ok18 = ok18 and abs(F*F - H2 - 2*G) < 1e-7
    ok18 = ok18 and abs(G) <= (abs(F)**2 + m)/2 + 1e-9
check("V18 F^2 = H2 + 2G (doubled phase 2*3^a) and |G| <= (|F|^2+m)/2 (m=12, 60 random points)", ok18)

# ---------------- V19: uniform-in-phi tail sanity ----------------
m = 14; r = 9; u = math.sqrt(m*r)
ok19 = True
for _ in range(3):
    ph = random.random()
    cnt = 0; NG = 40000
    for i in range(NG):
        th = i/NG
        F = sum(cmath.exp(2j*math.pi*(2**a*th + 3**a*ph)) for a in range(1,m+1))
        if abs(F) > u: cnt += 1
    ok19 = ok19 and cnt/NG <= 4*math.exp(-r/4)
check("V19 tail sanity: meas{|F| > sqrt(mr)} <= 4e^{-r/4} (m=14, r=9, 3 random phi, 40k grid)", ok19)

# ---------------- V20: THE DECISIVE ITEM on the true prime field (d=16) ----------------
d = 16; m = d-2; N = 2**m
LIM = 2**d
sieve = bytearray([1])*(LIM+1); sieve[0]=sieve[1]=0
for i in range(2,int(LIM**0.5)+1):
    if sieve[i]:
        sieve[i*i::i] = bytearray(len(sieve[i*i::i]))
eta0 = 0.17; Lm = math.sqrt(eta0*m*math.log(m))
K = set(k for k in range(m+1) if abs(k-m/2) <= Lm)
results = {}
for W in (3,15):
    BW = Fraction(W,phi(W))
    g = [0.0]*N
    for x in range(N):
        iota = 2**(d-1) + 1 + 2*x
        nu = math.log(iota)/2 if sieve[iota] else 0.0
        be = float(BW) if math.gcd(iota,W)==1 else 0.0
        g[x] = nu - be
    Eg2 = sum(v*v for v in g)/N
    census = 0.0; liftsum = 0.0; Mtot = 0.0
    persh = {}
    for x in range(N):
        gx = g[x]
        if gx == 0.0: pass
        k = popcount(x)
        ink = k in K
        for c in range(1,m+1):
            if not (x>>(c-1))&1: continue
            for a in range(1,m+1):
                if (x>>(a-1))&1: continue
                y = x - (1<<(c-1)) + (1<<(a-1))
                prod = gx*g[y]
                Mtot += abs(prod)
                persh[(a,c)] = persh.get((a,c),0.0) + abs(prod)
                if ink:
                    census += (m-k-1)*prod
                    liftsum += prod
    D1_census = census/N
    D1form = liftsum/N
    M1 = m*Mtot/N
    maxratio = max(v/N/(1+ (abs(2**a-2**c)/phi(abs(2**a-2**c)))) for (a,c),v in persh.items())
    results[W] = (Eg2, D1_census, D1form, M1, maxratio)
    print(f"  [V20 d={d} W={W}] E|g|^2/m={Eg2/m:.4f}  D1_census={D1_census:.3f}  (m-2)*|D1form|={(m-2)*abs(D1form):.3f}  M1={M1:.1f}  M1/m^3={M1/m**3:.4f}  maxA/(1+H/phiH)={maxratio:.4f}")
Eg2,D1c,D1f,M1,mr3 = results[3]
ok20 = abs(D1c) <= M1 and (m-2)*abs(D1f) <= M1
ok20 = ok20 and abs(D1c - 8.857) < 0.02 and abs(M1/m**3 - 0.5314) < 0.01 and abs(Eg2/m - 0.2774) < 0.003 and abs(mr3 - 0.1949) < 0.005
Eg2b,D1cb,D1fb,M1b,mr15 = results[15]
ok20 = ok20 and abs(D1cb) <= M1b and (m-2)*abs(D1fb) <= M1b and abs(D1cb - 3.883) < 0.02 and abs(M1b/m**3 - 0.4427) < 0.01
check("V20 DECISIVE: both weightings covered by one absolute majorant on the true prime field (d=16, W=3,15); D1-audit table reproduced with fresh code", ok20)

print()
if FAILS:
    print("FAILURES:", FAILS); sys.exit(1)
print(f"ALL CHECKS PASS (V1..V20)")
sys.exit(0)
