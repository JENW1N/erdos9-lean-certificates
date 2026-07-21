from fractions import Fraction as F
from itertools import product

def order(a,n):
    d=1; x=a%n
    while x!=1:
        x=(x*a)%n; d+=1
    return d

def subgroup(r):
    # <2> mod r
    H=set(); x=1%r
    for _ in range(r):
        H.add(x); x=(x*2)%r
        if x==1%r: break
    return sorted(H)

def Eplus(H,r):
    # additive energy #{x1+x2=x3+x4 mod r}
    from collections import Counter
    c=Counter()
    for x in H:
        for y in H:
            c[(x+y)%r]+=1
    return sum(v*v for v in c.values())

def S(r):
    H=subgroup(r); d=len(H)
    E=Eplus(H,r)
    return F(E,d**4), d, E

# shared-order prime pairs
def report(l,m):
    r=l*m
    Sr,dr,Er=S(r)
    Sl,dl,_=S(l); Sm,dm,_=S(m)
    cov=Sr-Sl*Sm
    print(f"r={l}*{m}={r}: ord_l={dl},ord_m={dm},d_r={dr}  E+={Er} (<=d_r^3={dr**3}: {Er<=dr**3})")
    print(f"   S_r={float(Sr):.6f} <=1/d_r={float(F(1,dr)):.6f}: {Sr<=F(1,dr)}   Cov=S_r-S_l*S_m={float(cov):+.4f}")

for l,m in [(23,89),(3,5),(7,73),(17,5),(3,7)]:
    report(l,m)
# ELEM partial re-check first decade
