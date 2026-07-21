from fractions import Fraction as F
from math import gcd

def order2(p):
    o=1; x=2%p
    while x!=1:
        x=(x*2)%p; o+=1
    return o

# ---- 1. Orders of 2 mod Fermat primes + others ----
fermat=[3,5,17,257,65537]
print("Fermat prime : ord_2 : v2(ord) : is power of 2?")
for p in fermat:
    o=order2(p); print(f"  {p:6d} : {o:3d} : {o.bit_length()-1 if (o&(o-1))==0 else 'NA'} : {(o&(o-1))==0}")

# generic primes: show orders are NOT pure powers of 2 (they have odd factors)
print("\nGeneric odd primes (order of 2, odd part of order):")
for p in [7,11,13,19,23,31,41,43,97,193,241,577,673]:
    o=order2(p)
    odd=o
    while odd%2==0: odd//=2
    print(f"  p={p:5d} ord={o:5d} oddpart={odd}")

# ---- 2. Rung structure: for -1 in <2>, kill (N=0 class) <=> 2^(a-b)=-1 <=> a-b = ord/2 mod ord ----
print("\nFermat rung: kill at N=0 <=> v2(a-b)=k, k_p and P(v2=k):")
for p in [3,5,17,257]:
    o=order2(p); half=o//2
    # a-b = half mod o means v2(a-b)=v2(half)=log2(half) since o=2^(k+1), half=2^k
    k=half.bit_length()-1
    print(f"  p={p:4d} ord={o:2d} half={half} => v2(a-b)={k}, P= 1/2^{k+1} = {F(1,2**(k+1))}")

# ---- 3. Confirm core constants exactly ----
Bset=[3,5,17,257]
prod_norm=F(1)
for p in Bset: prod_norm*=F(p,p-1)
print("\nprod p/(p-1) over Fermat block =",prod_norm,"=",float(prod_norm))
indep_survival=F(1)
for p in Bset:
    k=(order2(p)//2).bit_length()-1
    indep_survival*=(1-F(1,2**(k+1)))
print("independence survival (1/2)(3/4)(7/8)(15/16) =",indep_survival,"=",float(indep_survival))
joint_survival=1-sum(F(1,2**(k+1)) for k in range(4))
print("joint survival 1-(1/2+1/4+1/8+1/16) =",joint_survival,"=",float(joint_survival))
banked=indep_survival*prod_norm
true =joint_survival*prod_norm
print("banked factor prod sigma_p(0) =",banked,"=",float(banked))
print("true joint factor            =",true,"=",float(true))
print("ratio banked/true =",banked/true,"=",float(banked/true))
print("inverse (true/banked) =",true/banked,"=",float(true/banked))
