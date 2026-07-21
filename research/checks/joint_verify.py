from fractions import Fraction as F
from itertools import product
# Fermat primes, order of 2
primes={3:2,5:4,17:8,257:16}
D=16  # lcm of orders; a,b mod 16 determine 2^a mod each Fermat prime
def pow2mod(a,p): return pow(2,a% (primes[p] if False else 1000000),p)  # just pow
# Build joint census over (u,w) in Z/16 x Z/16 (256 cells), at N with fixed residues.
# kill indicator: p | N - 2^u - 2^w
def joint_factor(Nres):
    # Nres: dict p-> N mod p. average over (u,w) of prod_p (p/(p-1))*[p nmid N-2^u-2^w]
    tot=F(0); cnt=0
    for u in range(D):
        for w in range(D):
            prod=F(1); ok=True
            val=F(1)
            for p in primes:
                h=(pow(2,u,p)+pow(2,w,p))%p
                divides = ((Nres[p]-h)%p==0)
                if divides:
                    val=F(0); break
                else:
                    val*=F(p,p-1)
            tot+=val; cnt+=1
    return tot/cnt
def prod_factor(Nres):
    # independent product of per-prime sigma_p(N mod p)
    r=F(1)
    for p in primes:
        # sigma_p = (p/(p-1))*P_{u,w}(p nmid N-2^u-2^w)
        cnt=0; kill=0
        dp=primes[p]
        for u in range(dp):
            for w in range(dp):
                h=(pow(2,u,p)+pow(2,w,p))%p
                cnt+=1
                if (Nres[p]-h)%p==0: kill+=1
        Pok=F(cnt-kill,cnt)
        r*=F(p,p-1)*Pok
    return r
# fingerprint class: N ≡ 0 mod each Fermat prime (65535|N)
N0={p:0 for p in primes}
jf=joint_factor(N0); pf=prod_factor(N0)
print("fingerprint N=0 mod all: joint=",jf,float(jf)," prod=",pf,float(pf)," ratio=",pf/jf,float(pf/jf))

# marginal preservation: E over N mod p of joint conditional == lambda_p ? Check E[joint | N mod 3]=lambda_3
# and full E_N[joint]=1 (normalized by product p/(p-1)? here factor already includes p/(p-1))
# average joint_factor over all N residue combos mod D_full = prod primes
from itertools import product as prod_it
resspaces=[range(p) for p in primes]
tot=F(0);cnt=0
for combo in prod_it(*resspaces):
    Nres=dict(zip(primes.keys(),combo))
    tot+=joint_factor(Nres);cnt+=1
print("E_N[joint] over all classes =",tot/cnt,float(tot/cnt),"(expect 1)")

# marginal: fix N mod 3, average joint over other primes; compare to lambda_3(Nmod3)
def lambda_p_marg(p,Nr):
    dp=primes[p];cnt=0;kill=0
    for u in range(dp):
        for w in range(dp):
            h=(pow(2,u,p)+pow(2,w,p))%p;cnt+=1
            if (Nr-h)%p==0:kill+=1
    return F(p,p-1)*F(cnt-kill,cnt)
for r3 in range(3):
    tot=F(0);cnt=0
    for combo in prod_it(range(5),range(17),range(257)):
        Nres={3:r3,5:combo[0],17:combo[1],257:combo[2]}
        tot+=joint_factor(Nres);cnt+=1
    Ej=tot/cnt
    print(f"E[joint | N=={r3} mod3]={float(Ej):.6f}  lambda_3={float(lambda_p_marg(3,r3)):.6f}")
