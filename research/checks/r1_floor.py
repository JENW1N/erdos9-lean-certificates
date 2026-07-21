from fractions import Fraction as F
from itertools import product
from collections import defaultdict

Bset=[3,5,17,257]; D=16
prodnorm=F(1)
for p in Bset: prodnorm*=F(p,p-1)

def surv(c):
    goodJ=0; single={p:0 for p in Bset}
    for a,b in product(range(D),range(D)):
        allok=True
        for p in Bset:
            if (c[p]-pow(2,a,p)-pow(2,b,p))%p!=0: single[p]+=1
            else: allok=False
        if allok: goodJ+=1
    j=F(goodJ,256)
    pr=F(1)
    for p in Bset: pr*=F(single[p],256)
    return j*prodnorm, pr*prodnorm

tot=3*5*17*257
# distribution of correction ratio r = block_joint/block_prod
rdist=defaultdict(int)
for c3 in range(3):
 for c5 in range(5):
  for c17 in range(17):
   for c257 in range(257):
    j,pr=surv({3:c3,5:c5,17:c17,257:c257})
    r=j/pr
    rdist[r]+=1
print("=== Correction ratio r(c)=block_joint/block_prod over",tot,"classes ===")
print("r values (r : density):")
for r in sorted(rdist):
    print(f"  r={float(r):.5f} = {r}   density={rdist[r]/tot:.6e}  ({rdist[r]} classes)")
Prlt1=sum(cnt for r,cnt in rdist.items() if r<1)/tot
print(f"\nP(r<1)  [classes product OVERSTATES the mean] = {float(Prlt1):.6e} = ", 
      F(sum(cnt for r,cnt in rdist.items() if r<1),tot))
Emin=min(rdist)
print("min r =",float(min(rdist)),"=",min(rdist),"(= 64/315, at fingerprint)")
# mean of r weighted (should be <1 since product overstates on average? no: E[joint]=E[prod]=1 so E[r*prod]/...)
# uniform floor correction:
banked_floor=F(411633,1000000)  # 0.411633 approx; exact reconstruct:
# exact banked block-min part = prod sigma_p(0):
blockmin_prod=F(315,1024)*prodnorm
blockmin_joint=F(1,16)*prodnorm
print("\n=== Uniform floor ===")
print("banked 𝔰_S min (file) = 0.411633")
restmin=F(411633,1000000)/blockmin_prod   # = 2*rest_min
corrected=blockmin_joint*restmin
print("implied 2*rest_min =",float(restmin))
print("corrected uniform floor min 𝔰^joint =",float(corrected))
print("  = 0.411633 * (64/315) =",0.411633*64/315)
print("POSITIVE:",corrected>0,"  drop factor =",float(blockmin_prod/blockmin_joint),"= 315/64")
