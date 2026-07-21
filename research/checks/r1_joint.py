from fractions import Fraction as F
from itertools import product

Bset=[3,5,17,257]
D=16  # lcm of orders 2,4,8,16
def order2(p):
    o=1;x=2%p
    while x!=1: x=(x*2)%p;o+=1
    return o
ords={p:order2(p) for p in Bset}

# Direct enumeration over (a,b) mod D=16. 2^a mod p depends on a mod ord_p, all divide 16.
# Joint census value at class c=(c3,c5,c17,c257): normalized survival * prod p/(p-1)
prodnorm=F(1)
for p in Bset: prodnorm*=F(p,p-1)

def joint_survival(c):
    # fraction of (a,b) in (Z/16)^2 with p ∤ c_p-2^a-2^b for all p
    good=0
    for a,b in product(range(D),range(D)):
        ok=True
        for p in Bset:
            if (c[p]-pow(2,a,p)-pow(2,b,p))%p==0: ok=False;break
        if ok: good+=1
    return F(good,D*D)

def prod_survival(c):
    # product over primes of single-prime survival
    s=F(1)
    for p in Bset:
        good=sum(1 for a,b in product(range(D),range(D)) if (c[p]-pow(2,a,p)-pow(2,b,p))%p!=0)
        s*=F(good,D*D)
    return s

# Fingerprint class c=0 for all
c0={p:0 for p in Bset}
js=joint_survival(c0); ps=prod_survival(c0)
print("=== Direct enumeration, fingerprint class N≡0 mod 3,5,17,257 ===")
print("joint survival (enum) =",js,"=",float(js),"  closed-form 1/16 =",F(1,16))
print("product survival(enum)=",ps,"=",float(ps),"  closed-form 315/1024 =",F(315,1024))
print("joint census value =",js*prodnorm,"=",float(js*prodnorm))
print("prod  census value =",ps*prodnorm,"=",float(ps*prodnorm))
print("ratio =",(ps/js),"=",float(ps/js))

# Full distribution of joint census over the block, weighting each residue class by 1/(3*5*17*257)
from collections import defaultdict
tot=3*5*17*257
distJ=defaultdict(int); distP=defaultdict(int)
minJ=None;minP=None; meanJ=F(0);meanP=F(0)
for c3 in range(3):
 for c5 in range(5):
  for c17 in range(17):
   for c257 in range(257):
    c={3:c3,5:c5,17:c17,257:c257}
    vj=joint_survival(c)*prodnorm
    vp=prod_survival(c)*prodnorm
    distJ[vj]+=1; distP[vp]+=1
    meanJ+=vj; meanP+=vp
    if minJ is None or vj<minJ: minJ=vj
    if minP is None or vp<minP: minP=vp
meanJ/=tot; meanP/=tot
print("\n=== Full Fermat-block distribution (all",tot,"residue classes) ===")
print("mean joint census =",meanJ,"=",float(meanJ),"  (should equal prod-mean)")
print("mean prod  census =",meanP,"=",float(meanP))
print("min joint census =",minJ,"=",float(minJ))
print("min prod  census =",minP,"=",float(minP))
print("min-ratio prod/joint =",float(minP/minJ))
# tail: fraction of classes with joint census < threshold (block only; block mean ~ ?)
for thr in [F(1,2),F(3,4),F(1),F(6,5)]:
    fj=sum(cnt for v,cnt in distJ.items() if v<thr)/tot
    fp=sum(cnt for v,cnt in distP.items() if v<thr)/tot
    print(f"  P(block census < {float(thr):.2f}): joint={float(fj):.6e}  prod={float(fp):.6e}")
