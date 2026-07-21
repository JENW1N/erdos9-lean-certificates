import itertools, math
from fractions import Fraction

def mu(n):
    r=1; p=2
    while p*p<=n:
        if n%p==0:
            n//=p
            if n%p==0: return 0
            r=-r
        p+=1
    if n>1: r=-r
    return r
def phi(n):
    r=n; p=2; nn=n
    while p*p<=nn:
        if nn%p==0:
            while nn%p==0: nn//=p
            r-=r//p
        p+=1
    if nn>1: r-=r//nn
    return r
def divisors(n): return [d for d in range(1,n+1) if n%d==0]
def cq(q,t):  # Ramanujan sum
    return sum(1 for a in range(q) if math.gcd(a,q)==1) if t%q==0 else \
           sum(Fraction(0),) if False else sum(Fraction(math.cos(2*math.pi*a*t/q)) for a in [])
# exact Ramanujan via Moebius: c_q(t) = sum_{d | gcd(q,t)} d mu(q/d)
def cq(q,t):
    g=math.gcd(q,abs(t)) if t!=0 else q
    return sum(d*mu(q//d) for d in divisors(q) if (t%d==0 if t!=0 else True) and d<=g and g%d==0)

def SW_euler(W,h):  # Euler product over odd p | W
    r=Fraction(1); n=W; p=3
    ps=[]
    pp=2; nn=W
    while pp*pp<=nn:
        if nn%pp==0:
            ps.append(pp)
            while nn%pp==0: nn//=pp
        pp+=1
    if nn>1: ps.append(nn)
    for p in ps:
        if p==2: continue
        r *= Fraction(p,p-1) if h%p==0 else Fraction(p*(p-2),(p-1)**2)
    return r

# CHECK 3: sum_{q|W} mu^2(q) c_q(t)/phi(q)^2 == S_W Euler product (t=h/2; p odd => p|t <=> p|h)
for W in (7,15,105):
    ok=True
    for t in range(-40,41):
        lhs=sum(Fraction(mu(q)**2*cq(q,t),phi(q)**2) for q in divisors(W))
        rhs=SW_euler(W,2*t)
        if lhs!=rhs: ok=False; print("MISMATCH",W,t,lhs,rhs)
    print(f"CHECK3 W={W}: Ramanujan assembly == Euler product S_W for all t in [-40,40]: {ok}")

# CHECK 4: (1/16) sum_{Q_m} S_W(h_Q)  vs  M_W m^4,
# M_W = (1/(64 r^4)) sum_{i,i',j,j' mod r} s_W(2^j+2^j'-2^i-2^i'), r = ord_W(2)
def ordW2(W):
    r=1; v=2%W
    while v!=1: v=v*2%W; r+=1
    return r
for (m,W) in ((30,7),(60,7),(30,5),(60,5)):
    r=ordW2(W)
    tot=Fraction(0); cnt=0
    for A in itertools.combinations(range(1,m+1),2):
        for B in itertools.combinations(range(1,m+1),2):
            if set(A)&set(B): continue
            h=sum(1<<b for b in B)-sum(1<<a for a in A)
            tot+=SW_euler(W,h); cnt+=1
    lhs=tot/16
    S=Fraction(0)
    pow2=[pow(2,i,W) for i in range(r)]
    for i in range(r):
        for i2 in range(r):
            for j in range(r):
                for j2 in range(r):
                    hmod=(pow2[j]+pow2[j2]-pow2[i]-pow2[i2])%W
                    # s_W depends only on h mod p for p|W
                    S+=SW_euler(W,hmod if hmod!=0 else W)  # h≡0 mod p handled via residue
    # careful: h mod W = 0 residue means p|h for all p|W; SW_euler(W, W*k) gives p|h branch; ok
    MW=S/Fraction(64*r**4)
    print(f"CHECK4 m={m} W={W}: (1/16)Sum S_W = {float(lhs):.3f}, M_W*m^4 = {float(MW*m**4):.3f}, ratio = {float(lhs/(MW*m**4)):.4f}, labels={cnt} (~m^4/4={m**4/4:.0f})")
