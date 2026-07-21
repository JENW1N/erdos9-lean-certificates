import numpy as np, math, cmath
from math import gcd
d=22; m=d-2
lo=2**(d-1)+1; N=2**m  # odd n = lo + 2t, t=0..N-1
t=np.arange(N,dtype=np.int64); n=lo+2*t
# sieve primes up to 2^d
lim=2**d
sieve=np.ones(lim+1,dtype=bool); sieve[:2]=False
for p in range(2,int(lim**.5)+1):
    if sieve[p]: sieve[p*p::p]=False
isp=sieve[n]
nu=np.where(isp, np.log(n.astype(float))/2.0, 0.0)
def mu(q):
    if q==1: return 1
    r=1; x=q
    for p in range(2,int(q**.5)+1):
        if x%p==0:
            x//=p
            if x%p==0: return 0
            r=-r
    if x>1: r=-r
    return r
def phi(q):
    r=q; x=q; p=2
    while p*p<=x:
        if x%p==0:
            r-=r//p
            while x%p==0: x//=p
        p+=1
    if x>1: r-=r//x
    return r
W=105
print("q  b  |  Re<nu e>   model mu(q)/phi(q)  |  Re<beta e> (exact-ish)")
ok=True
for q in (3,5,7,15,21,35,105,2,6,4,9):
    b=1
    amp=(nu*np.exp(-2j*np.pi*(n%q)*b/q)).sum()/N
    beta=np.where(np.gcd(n,W)==1, W/phi(W),0.0)
    ampb=(beta*np.exp(-2j*np.pi*(n%q)*b/q)).sum()/N
    if q%2==1 and W%q==0:
        tgt=mu(q)/phi(q)
    elif q in (2,):
        tgt=-1.0  # odd fiber: e(n/2)=-1 for n odd
    elif q==6:
        tgt=-mu(3)/phi(3)  # e(n(1/6)) on odds: e(n/6), n odd: = e(n/2)e(n(-1/3))... report empirically
        tgt=None
    else:
        tgt=None
    g=amp-ampb
    print(f"{q:3d} {b}  {amp.real:+.4f}  {('%+.4f'%tgt) if tgt is not None else '  --  '}      {ampb.real:+.4f}   g-amp {abs(g):.4f}")
    if tgt is not None and abs(amp-tgt)>0.06: ok=False
    if tgt is not None and abs(ampb-tgt)>0.02: ok=False
    if q%2==1 and W%q==0 and abs(g)>0.07: ok=False
print("PASS" if ok else "FAIL", "finite-scale matching d=22 (PNT-AP errors ~ few %)")
