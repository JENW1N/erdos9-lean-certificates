#!/usr/bin/env python3
"""U10 audit numerics: growing-base lift (77m) + ternary near-peak spine (74m).
Pure python + cmath/math only. Fail-closed: every check prints PASS/FAIL."""
import math, cmath, random

PASS = True
def check(name, ok, detail=""):
    global PASS
    tag = "PASS" if ok else "FAIL"
    if not ok: PASS = False
    print(f"[{tag}] {name} {detail}")

# ---------- (1) exact multinomial moment identity, r < Q ----------
def F(theta, t, m, Q):
    return sum(cmath.exp(2j*math.pi*((2**a)*theta + (Q**a)*t)) for a in range(m))

def moment_numeric(theta, m, Q, r, N):
    # trapezoid on N points is exact for trig polys of bandwidth < N
    s = 0.0
    for k in range(N):
        t = k / N
        s += abs(F(theta, t, m, Q))**(2*r)
    return s / N

def multinomial_sum(m, r):
    # sum over nu_1+..+nu_m = r of (r!/prod nu_j!)^2
    out = 0
    def rec(j, rem, coef):  # coef = r!/prod nu!
        nonlocal out
        if j == m - 1:
            out += (coef // math.factorial(rem) * 1)**2 if False else (coef / math.factorial(rem))**2
            return
        for v in range(rem + 1):
            rec(j + 1, rem - v, coef / math.factorial(v))
    rec(0, r, float(math.factorial(r)))
    return out

def bessel_coeff(m, r):
    # (r!)^2 [z^r] I0(2 sqrt z)^m ; I0(2 sqrt z) = sum z^k/(k!)^2
    poly = [0.0]*(r+1); poly[0] = 1.0
    base = [1.0/(math.factorial(k)**2) for k in range(r+1)]
    for _ in range(m):
        new = [0.0]*(r+1)
        for i in range(r+1):
            if poly[i] == 0: continue
            for j in range(r+1-i):
                new[i+j] += poly[i]*base[j]
        poly = new
    return (math.factorial(r)**2) * poly[r]

print("== (1) growing-base exact moments ==")
for (m, r) in [(3,2),(3,3),(4,2),(4,3)]:
    Q = m*m + 1
    pred = multinomial_sum(m, r)
    bes  = bessel_coeff(m, r)
    N = 4*r*(Q**(m-1)) + 11   # > bandwidth 2r*Q^{m-1}
    for theta in [0.0, 0.37, 0.7182]:
        num = moment_numeric(theta, m, Q, r, N)
        check(f"moment m={m} Q={Q} r={r} th={theta}", abs(num-pred) < 1e-6*max(1,pred),
              f"num={num:.8f} pred={pred:.8f}")
    check(f"bessel-form m={m} r={r}", abs(bes-pred) < 1e-9*max(1,pred), f"bes={bes:.8f}")
    check(f"bound r!m^r m={m} r={r}", pred <= math.factorial(r)*m**r + 1e-9,
          f"{pred:.4f} <= {math.factorial(r)*m**r}")

# r >= Q must BREAK (carry aliasing) -- demonstrate on tiny case m=2,Q=2(artificial)
def moment_generic_base(theta,m,B,r,N):
    s=0.0
    for k in range(N):
        t=k/N
        z=sum(cmath.exp(2j*math.pi*((2**a)*theta+(B**a)*t)) for a in range(m))
        s+=abs(z)**(2*r)
    return s/N
mB, B, rr = 3, 2, 3   # r=3 >= B=2: alias {1,1,1} vs {0,0,2} (2+2+2 = 1+1+4)
num = moment_generic_base(0.29, mB, B, rr, 4*rr*(B**(mB-1))+7)
pred = multinomial_sum(mB, rr)
check("(1b) r>=Q breaks (sanity of the r<Q hypothesis)", abs(num-pred) > 1e-3,
      f"aliased num={num:.6f} vs carry-free pred={pred:.6f}")

# ---------- (2) pair generator: 2H = F^2 - F_{Q,2}; norm bound ----------
print("== (2) pair generator ==")
def H(theta,t,m,Q):
    return sum(cmath.exp(2j*math.pi*((2**a+2**b)*theta+(Q**a+Q**b)*t))
               for a in range(m) for b in range(a+1,m))
def FQ2(theta,t,m,Q):
    return sum(cmath.exp(2j*math.pi*((2**(a+1))*theta+(2*Q**a)*t)) for a in range(m))
m,Q = 4,17
for _ in range(50):
    th, t = random.random(), random.random()
    lhs = 2*H(th,t,m,Q); rhs = F(th,t,m,Q)**2 - FQ2(th,t,m,Q)
    if abs(lhs-rhs) > 1e-9: check("2H=F^2-F_{Q,2}", False, f"{lhs} vs {rhs}"); break
else:
    check("2H=F^2-F_{Q,2} (50 random pts)", True)

# numeric ||H||_{2r} vs bound (1/2)((2r)!)^{1/2r} m + (1/2)(r!)^{1/2r} sqrt m
r = 2
N = 4*(2*r)*(Q**(m-1)) + 13
th = 0.41
num = (sum(abs(H(th,k/N,m,Q))**(2*r) for k in range(N))/N)**(1/(2*r))
bnd = 0.5*(math.factorial(2*r)**(1/(2*r)))*m + 0.5*(math.factorial(r)**(1/(2*r)))*math.sqrt(m)
check("(2) ||H||_4 <= bound (m=4,Q=17)", num <= bnd + 1e-9, f"num={num:.5f} bnd={bnd:.5f}")

# ---------- (3) tail-constant algebra: (r/(e lam))^{2r} at r=floor(lam) ----------
print("== (3) fiberwise tail constant ==")
ok = True
for lam in [10, 40, 160, 640]:
    r = int(lam)
    val = -2*r*math.log(r/(math.e*lam))/lam   # should -> 2
    if not (1.8 < val <= 2.0 + 1e-12): ok = False
    print(f"   lam={lam}: exponent-rate={val:.4f}")
check("(3) rate -> 2 from below-ish", ok)

# ---------- (5) Bessel-rate LD: I0 bounds, I(rho)>=rho^2, alpha* ----------
print("== (5) Bessel-rate large deviations ==")
def I0(s):
    tot, term, k = 1.0, 1.0, 0
    while True:
        k += 1
        term *= (s*s/4)/(k*k)
        tot += term
        if term < 1e-18*tot: return tot

ok = all(I0(s) <= math.exp(s*s/4)+1e-12 for s in [x*0.1 for x in range(1,120)])
check("I0(s) <= e^{s^2/4} on (0,12]", ok)

def Irate(rho):
    # sup_s rho*s - log I0(s); concave in s -> ternary search
    lo, hi = 0.0, 60.0
    for _ in range(200):
        s1, s2 = lo+(hi-lo)/3, hi-(hi-lo)/3
        f1, f2 = rho*s1-math.log(I0(s1)), rho*s2-math.log(I0(s2))
        if f1 < f2: lo = s1
        else: hi = s2
    s = (lo+hi)/2
    return rho*s - math.log(I0(s)), s

ok = True
for rho in [0.1,0.3,0.5,0.7534,0.9]:
    Iv,_ = Irate(rho)
    if Iv < rho*rho - 1e-9: ok = False
check("I(rho) >= rho^2 (from I0<=e^{s^2/4})", ok)

# solve I(sqrt(2 alpha)) = log 2
lo, hi = 0.15, 0.40
for _ in range(80):
    mid = (lo+hi)/2
    Iv,_ = Irate(math.sqrt(2*mid))
    if Iv < math.log(2): lo = mid
    else: hi = mid
alpha_star = (lo+hi)/2
Iv, s_star = Irate(math.sqrt(2*alpha_star))
check("alpha* ~= 0.2838", abs(alpha_star-0.2838) < 5e-4,
      f"alpha*={alpha_star:.6f} rho*={math.sqrt(2*alpha_star):.6f} s*={s_star:.4f} I={Iv:.6f} log2={math.log(2):.6f}")
# elementary threshold consistency
check("log2/2 = 0.34657 > alpha* (elementary bound weaker, consistent)",
      math.log(2)/2 > alpha_star, f"log2/2={math.log(2)/2:.5f}")
# single-point rigorization example: alpha=0.29, s=2.5
rho = math.sqrt(2*0.29); v = rho*2.5 - math.log(I0(2.5))
check("alpha=0.29 closes via single eval s=2.5", v > math.log(2), f"rate={v:.5f} > log2")

# ---------- (6) ternary near-peak spine numerics ----------
print("== (6) ternary spine ==")
check("sin(pi/9) > 1/4", math.sin(math.pi/9) > 0.25, f"sin(pi/9)={math.sin(math.pi/9):.5f}")
check("4 sin^2(pi/9) > 1/4", 4*math.sin(math.pi/9)**2 > 0.25, f"={4*math.sin(math.pi/9)**2:.5f}")
rho_ = 1e-3
val = rho_*math.log(3*math.e/rho_)
check("rho log(3e/rho) @ rho=1e-3 ~= 0.00901", abs(val-0.009006) < 1e-5, f"={val:.6f}")
margin = math.log(3) - val - math.log(2)
check("log3 - 0.00901 - log2 = 0.3964 > 0.32", margin > 0.32, f"margin={margin:.5f}")
check("64*eps0 < 1/1000 (eps0=1e-5)", 64e-5 < 1e-3, f"64e-5={64e-5}")
# m0 threshold: 32(eps0+2/m)m + 64? -> b <= 32 eps0 m + 64 <= m/1000 needs m >= 94118
m0 = 64/(1e-3 - 32e-5)
print(f"   explicit-constant threshold: b<=32eps0*m+64 <= m/1000 for m >= {m0:.0f}")

# digit-equality claim: ||2x|| <= 1/9  ==>  first two ternary digits of x equal
def ternary_digits(x, k=2):
    d=[]
    for _ in range(k):
        x*=3; d.append(int(x)); x-=int(x)
    return d
ok=True; okset=True
for _ in range(200000):
    x=random.random()
    dist=min(abs(2*x-round(2*x)), 1.0)  # ||2x||
    dist=abs(2*x-round(2*x))
    inset = (x<=1/18) or (4/9<=x<=5/9) or (x>=17/18)
    if (dist<=1/9) != inset:
        # boundary fuzz tolerance
        if min(abs(x-1/18),abs(x-4/9),abs(x-5/9),abs(x-17/18))>1e-9: okset=False
    if dist<=1/9 - 1e-12:
        d=ternary_digits(x)
        if d[0]!=d[1] and min(abs(x-5/9),)>1e-9: ok=False
check("(6) {||2x||<=1/9} = [0,1/18]u[4/9,5/9]u[17/18,1)", okset)
check("(6) good => two consecutive ternary digits equal (a.e.)", ok)

# |z_{a+1}-z_a| = 2 sin(pi ||2 3^a t||)
ok=True
for _ in range(1000):
    t=random.random(); a=random.randrange(6)
    lhs=abs(cmath.exp(2j*math.pi*3**(a+1)*t)-cmath.exp(2j*math.pi*3**a*t))
    x=(2*(3**a)*t)%1.0; rhs=2*abs(math.sin(math.pi*x))
    if abs(lhs-rhs)>1e-9: ok=False
check("(6) |z_{a+1}-z_a| = 2|sin(pi 2 3^a t)|", ok)

# Chernoff-style final comparison: 3^{-m} e^{0.00901 m} <= 2^{-m} e^{-0.3964 m}
ok = all(3*(m_+1)*math.exp(-(math.log(3)-0.00901)*m_) <= 3*(m_+1)*(2**-m_)*math.exp(-0.32*m_)
         for m_ in [50,100,500,1000])
check("(6) cylinder bound => 3(m+1)2^{-m}e^{-0.32m} (margin holds)", ok)

# ---------- summary ----------
print("ALL PASS" if PASS else "SOME CHECKS FAILED")
