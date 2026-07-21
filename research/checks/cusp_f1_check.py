from fractions import Fraction as Fr
import random, cmath, math

random.seed(7)

def v2int(n):
    n=int(n)
    if n==0: return 10**9
    k=0
    while n%2==0: n//=2; k+=1
    return k
def v2fr(q):
    if q==0: return 10**9
    return v2int(q.numerator)-v2int(q.denominator)

# --- Check 1: physical group law g_W(z0+w) = g_W(z0) + g_{W+K z0}(w), exact ---
def g(W,K,z): return Fr(-z, W*(W+K*z))
ok=True
for _ in range(300):
    W=2*random.randint(-500,500)+1; K=2**random.randint(3,8)
    z0=random.randint(-50,50); w=random.randint(-50,50)
    if W+K*z0==0 or W+K*(z0+w)==0: continue
    lhs=g(W,K,z0+w); rhs=g(W,K,z0)+g(W+K*z0,K,w)
    if lhs!=rhs: ok=False; print("GROUP LAW FAIL",W,K,z0,w)
print("check1 group law:", "PASS" if ok else "FAIL")

# --- Check 2: pair-level zero twist: A g_W(z) - A' g_{W-Kv}(z) = const + [A g_W(z) - A' g_W(z-v)] ---
# equivalently g_{W-Kv}(z) - g_W(z-v) independent of z
ok=True
for _ in range(300):
    W=2*random.randint(-500,500)+1; K=2**random.randint(3,8)
    v=random.randint(-30,30)
    if W-K*v==0: continue
    vals=set()
    for z in range(-5,6):
        if W-K*v+K*z==0 or W+K*(z-v)==0: continue
        vals.add(g(W-K*v,K,z)-g(W,K,z-v))
    if len(vals)!=1: ok=False; print("PAIR CONST FAIL",W,K,v,vals)
print("check2 pair-level zero twist:", "PASS" if ok else "FAIL")

# --- Check 3: model-chart derivative valuation: Phi'(x0) = A H'(x0) - A' H'(x0-v),
# H' = 2^{-4}/(1+4x). Claim: v2(2^4 * Phi') = rho exactly, uniform in x0, on resonant stratum
# d = A'-A = 2^rho*delta (delta odd), v = 2^{rho+1}*eta (eta odd).
ok=True
for _ in range(2000):
    rho=random.randint(1,6); delta=2*random.randint(-20,20)+1; eta=2*random.randint(-10,10)+1
    A=2*random.randint(1,10**4)+1; Ap=A+(2**rho)*delta; v=(2**(rho+1))*eta
    x0=random.randint(-10**4,10**4)
    den1=1+4*x0; den2=1+4*(x0-v)
    Phip16 = Fr(A,den1)-Fr(Ap,den2)   # 2^4 * Phi'
    if v2fr(Phip16)!=rho:
        ok=False; print("DERIV VAL FAIL",rho,v2fr(Phip16),A,Ap,v,x0)
print("check3 model derivative valuation == rho uniformly:", "PASS" if ok else "FAIL")

# --- Check 4: Dirichlet completion coefficients of an interval of length ell inside Z/2^N:
# c_xi = sum_{z=a}^{a+ell-1} e(-xi z/2^N); claim: c_xi = 0 iff xi!=0 and v2(xi) >= N - v2(ell);
# in particular every class v2(xi) < N - v2(ell) has c_xi != 0 (cusp class present whenever rho+2 < N - v2(ell)).
ok=True
N=10; Q=2**N
for trial in range(20):
    ell=random.randint(3,600); a=random.randint(0,Q-1)
    ve=v2int(ell)
    for xi in list(range(1,40))+[random.randint(1,Q-1) for _ in range(60)]:
        s=sum(cmath.exp(-2j*math.pi*xi*((a+z)%Q)/Q) for z in range(ell))
        iszero = abs(s)<1e-7
        predzero = (v2int(xi)>=N-ve)
        if iszero!=predzero:
            ok=False; print("DIRICHLET FAIL",ell,ve,xi,v2int(xi),abs(s))
print("check4 completion support {0} u {v2(xi) < N - v2(len)}:", "PASS" if ok else "FAIL")
