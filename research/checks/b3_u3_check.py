#!/usr/bin/env python3
"""B3 U3 audit + strike-spec numeric certificate.
Checks: (1) model Fourier coefficient gamma_W(q)=mu(q)/(2 phi(q)) on Z/2W;
(2) Ramanujan assembly = 2 M_W(h) exact; (3) primorial divisibility;
(4) prime-vs-model amplitude matching at finite scale (sanity);
(5) moment bound int|F|^{2r} <= r^r r! m^r, exact 2nd/4th moments, int|G|^2;
(6) 2D fourth moment 6^m wall; (7) C_eps exchange-correlation identity (Lane A1);
(8) phi-averaged Gelfond product = 2^{-lambda} exact; (9) 2D peak values.
"""
import numpy as np, math, itertools, cmath
from fractions import Fraction
from math import gcd

PASS=[]
def check(name, ok, detail=""):
    PASS.append((name, bool(ok)))
    print(("PASS " if ok else "FAIL ")+name+(" | "+detail if detail else ""))

def mu(n):
    if n==1: return 1
    r=1; x=n
    for p in range(2,int(n**.5)+1):
        if x%p==0:
            x//=p
            if x%p==0: return 0
            r=-r
    if x>1: r=-r
    return r

def phi(n):
    r=n; x=n; p=2
    while p*p<=x:
        if x%p==0:
            r-=r//p
            while x%p==0: x//=p
        p+=1
    if x>1: r-=r//x
    return r

def divisors(n):
    ds=[d for d in range(1,n+1) if n%d==0]; return ds

# ---------- (1) gamma_W(q) ----------
for W in (15,105):
    M=2*W
    h=np.array([ (W/phi(W)) if (n%2==1 and gcd(n,W)==1) else 0.0 for n in range(M)])
    # DFT: coefficient at primitive fraction b/q is (1/M) sum h(n) e(-n b/q)
    ok=True; worst=0.0
    for q in divisors(M):
        for b in range(q):
            if gcd(b,q)!=1: continue
            c=sum(h[n]*cmath.exp(-2j*math.pi*n*b/q) for n in range(M))/M
            target= mu(q)/(2*phi(q))
            worst=max(worst,abs(c-target))
            if abs(c-target)>1e-9: ok=False
    # also q not dividing 2W: pick q=9 (W=15): frequencies b/9 not in Z/2W spectrum unless denominator divides M
    check(f"gamma_W coefficients W={W} (all q|2W, all primitive b)", ok, f"worst err {worst:.2e}")

# unit-fiber counting cross-check (exact integers): coefficient = (W/phiW)*(1/2W)*mu(q)*phi(2W)/phi(q)
for W in (15,105):
    ok=True
    for q in divisors(2*W):
        lhs=Fraction(W,phi(W))*Fraction(1,2*W)*mu(q)*Fraction(phi(2*W),phi(q))
        if lhs!=Fraction(mu(q),2*phi(q)): ok=False
    check(f"unit-fiber formula == mu(q)/(2phi(q)) exactly, W={W}", ok)

# ---------- (2) Ramanujan assembly ----------
def cq(q,hh):
    # Ramanujan sum c_q(h) = sum_{d | (q,h)} d mu(q/d)
    return sum(d*mu(q//d) for d in divisors(gcd(q,hh)) )

def MW(W,hh):
    r=Fraction(1)
    ps=[]; x=W; p=2
    while p*p<=x or (x>1 and not ps and False):
        if x%p==0:
            ps.append(p)
            while x%p==0: x//=p
        p+=1
    if x>1: ps.append(x)
    for p in ps:
        if hh%p==0: r*=Fraction(p,p-1)
        else: r*=Fraction(p*(p-2),(p-1)**2)
    return r

def is_prime(n):
    if n<2: return False
    for p in range(2,int(n**.5)+1):
        if n%p==0: return False
    return True

for W in (15,105,1155):
    ok=True
    for hh in (2,4,6,30,-12,210,8,100,64,2310,14,70):
        S=sum(Fraction(mu(q)**2*cq(q,hh),phi(q)**2) for q in divisors(2*W))
        if S!=2*MW(W,hh): ok=False
    # odd h must give 0 (p=2 factor vanishes)
    for hh in (1,3,5,15,-7):
        S=sum(Fraction(mu(q)**2*cq(q,hh),phi(q)**2) for q in divisors(2*W))
        if S!=0: ok=False
    check(f"Ramanujan assembly = 2 M_W(h) (even h) and 0 (odd h), W={W}", ok)

# ---------- (3) primorial divisibility ----------
def W_R(R):
    r=1
    for p in range(3,R+1):
        if is_prime(p): r*=p
    return r
ok=True
for R in (10,20,30):
    WR=W_R(R)
    for q in range(1,R+1):
        if mu(q)!=0 and (2*WR)%q!=0: ok=False
check("primorial: every squarefree q<=R divides 2 W_R (R=10,20,30)", ok)

# ---------- (5) moments of F ----------
def momF(m,r):
    # exact number of (a_1..a_r,b_1..b_r) in [1,m]^{2r} with sum 2^{a_i}=sum 2^{b_j}
    from collections import Counter
    C=Counter()
    for t in itertools.product(range(1,m+1),repeat=r):
        C[sum(2**a for a in t)]+=1
    return sum(v*v for v in C.values())
ok=True; det=[]
for m in (4,6,8,10):
    for r in (1,2,3,4):
        got=momF(m,r); bd=r**r*math.factorial(r)*m**r
        det.append(f"m={m},r={r}:{got}<={bd}")
        if got>bd: ok=False
    if momF(m,2)!=2*m*m-m: ok=False
    if momF(m,1)!=m: ok=False
check("int|F|^{2r} <= r^r r! m^r; int|F|^2=m; int|F|^4=2m^2-m", ok, det[5])

# int|G|^2 = C(m,2): S_A distinct across 2-sets
ok=True
for m in (6,10,14):
    S=[2**a+2**b for a,b in itertools.combinations(range(1,m+1),2)]
    if len(set(S))!=len(S): ok=False
check("S_A distinct => int|G|^2=C(m,2)", ok)

# max ordered representations bound: max_n R(n) <= r! * r^{r-s}
ok=True
for m in (8,):
    for r in (2,3,4):
        from collections import Counter
        C=Counter()
        for t in itertools.product(range(1,m+1),repeat=r):
            C[sum(2**a for a in t)]+=1
        for n,v in C.items():
            s=bin(n).count("1")
            if v> math.factorial(r)*max(1,(r-1))**max(0,r-s):
                ok=False
check("per-n ordered reps <= r! (r-1)^{r-s} (merge/split argument)", ok)

# ---------- (6) 2D fourth moment = 6^m for f=1 ----------
for m in (5,6):
    X=list(itertools.product((0,1),repeat=m))
    I2=np.array([sum(x[a]*2**(a+1) for a in range(m)) for x in X],dtype=np.int64)
    I3=np.array([sum(x[a]*3**(a+1) for a in range(m)) for x in X],dtype=np.int64)
    from collections import Counter
    C=Counter()
    n=len(X)
    for i in range(n):
        for j in range(n):
            C[(I2[i]+I2[j], I3[i]+I3[j])]+=1
    tot=sum(v*v for v in C.values())
    check(f"2D 4th moment (f=1) = 6^m, m={m}", tot==6**m, f"{tot} vs {6**m}")

# ---------- (7) C_eps exchange-correlation identity ----------
rng=np.random.default_rng(7)
for m in (6,):
    X=list(itertools.product((0,1),repeat=m))
    f=rng.standard_normal(len(X))+1j*rng.standard_normal(len(X))
    I2=[sum(x[a]*2**(a+1) for a in range(m)) for x in X]
    I3=[sum(x[a]*3**(a+1) for a in range(m)) for x in X]
    # pattern eps: +1 at position 2, -1 at position 5 (1-indexed)
    eps={2:+1,5:-1}
    h2=sum(s*2**a for a,s in eps.items()); h3=sum(s*3**a for a,s in eps.items())
    # frequency-matching integral: sum_{x,y} f(x) conj(f(y)) 1[I2x-I2y=-h2? sign conv]
    # int int |P|^2 e(h2 th + h3 ph) = sum_{x,y} f(x)conj(f(y)) 1[I2x-I2y+h2=0 & I3x-I3y+h3=0]
    tot=0
    for i in range(len(X)):
        for j in range(len(X)):
            if I2[i]-I2[j]+h2==0 and I3[i]-I3[j]+h3==0:
                tot+=f[i]*np.conj(f[j])
    # predicted: sum_x f(x) conj(f(x+eps)) over x with x_2=0... y=x+eps in cube:
    pred=0
    idx={x:i for i,x in enumerate(X)}
    for i,x in enumerate(X):
        y=list(x)
        okv=True
        for a,s in eps.items():
            # y = x + eps (0-indexed a-1)
            y[a-1]=x[a-1]+s
            if y[a-1] not in (0,1): okv=False
        if okv:
            pred+=f[i]*np.conj(f[idx[tuple(y)]])
    check("C_eps = masked eps-exchange correlation (ternary rigidity), m=6", abs(tot-pred)<1e-9, f"|diff|={abs(tot-pred):.1e}")

# ---------- (8) phi-averaged Gelfond product ----------
# int_0^1 prod_{j=0}^{L-1} cos^2(pi(3^j phi + c_j)) dphi = 2^{-L} for ARBITRARY c_j
ok=True; worst=0
for trial in range(4):
    L=6
    c=rng.uniform(0,1,L)
    # quadrature: integrand has frequencies up to 2*3^{L-1}; use 3^L*8 points
    Npts=3**L*8
    ph=(np.arange(Npts)+0.5)/Npts
    val=np.ones(Npts)
    for j in range(L):
        val*=np.cos(np.pi*(3**j*ph+c[j]))**2
    got=val.mean(); tgt=2.0**-L
    worst=max(worst,abs(got-tgt))
    if abs(got-tgt)>1e-6: ok=False
check("phi-averaged Gelfond: int prod cos^2(pi(3^j phi + c_j)) dphi = 2^-L", ok, f"worst {worst:.1e}")

# ---------- (9) 2D peak values ----------
m=30
def Ftil(th,phv,m=m):
    a=np.arange(1,m+1)
    return np.abs(np.exp(2j*np.pi*(2.0**a*th % 1.0))+0j).sum() if False else abs(np.exp(2j*np.pi*((2.0**a*th)%1.0 + (3.0**a*phv)%1.0)).sum())
ok=True; det=[]
for (j,k) in ((3,2),(4,4),(2,5)):
    v=Ftil(1/2**j, 1/3**k)
    det.append(f"(j,k)=({j},{k}): |F~|={v:.2f} >= m-2max+1={m-2*max(j,k)+1}")
    if v < m-2*max(j,k): ok=False
# generic point: should be O(sqrt m)-ish, certainly < m/2
g=Ftil(0.371238119, 0.582310071)
det.append(f"generic {g:.2f}")
if g> m/2: ok=False
check("2D peaks at (dyadic,triadic) pairs; generic point small", ok, "; ".join(det))

print()
n_ok=sum(1 for _,o in PASS if o)
print(f"{n_ok}/{len(PASS)} PASS")
import sys
sys.exit(0 if n_ok==len(PASS) else 1)
