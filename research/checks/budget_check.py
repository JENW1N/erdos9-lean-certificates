from fractions import Fraction as F

# RUNG14 amplifier ledger, all in V-units (V = q^beta).
# moment order 2k = 2d+6 ; amplifier mass q2*q1 = V^(2d+2) ; W-1: q2 <= V^6 <=> d<=3.
# Three constraints as functions of (d, beta):
def W1(d):            # MW absorption q2<=V^6  (beta-FREE): 2d<=6
    return d <= 3
def W2(d,beta):       # digit budget (3d-1)beta<=1
    return (3*d-1)*beta <= 1
def MASS(d,beta):     # amplifier mass ceiling (2d+2)beta<=1
    return (2*d+2)*beta <= 1

print("== wall vs beta: max admissible d under each constraint ==")
for beta in [F(1,6),F(1,8),F(1,10),F(1,11),F(1,16),F(1,100)]:
    dW1 = 3
    dW2 = max([d for d in range(1,50) if W2(d,beta)])
    dM  = max([d for d in range(1,50) if MASS(d,beta)])
    dbind = min(dW1,dW2,dM)
    print(f"beta={str(beta):>6}: W1<=3  W2<={dW2}  mass<={dM}  => binding d<={dbind}  (2k={2*dbind+6})")

print("\n== triple coincidence at beta=1/8 ==")
b=F(1,8)
print("d=3:  W1",W1(3),"W2",(3*3-1)*b,"(<=1?",W2(3,b),")  mass",(2*3+2)*b,"(<=1?",MASS(3,b),")")
print("d=4:  W1",W1(4),"W2",(3*4-1)*b,"(<=1?",W2(4,b),")  mass",(2*4+2)*b,"(<=1?",MASS(4,b),")")

print("\n== beta that would OPEN d=4 under the beta-dependent walls, vs W1 ==")
# d=4 admissible under W2 & mass iff beta <= min(1/11,1/10)=1/11
print("d=4 needs beta<=1/11 (W2) and <=1/10 (mass); at beta=1/11:",
      "W2",W2(4,F(1,11)),"mass",MASS(4,F(1,11)),"but W1 d<=3 ->",W1(4))

print("\n== FB-2 numbers (zero-density layer, different V) ==")
def nu(bb): return (3-5*bb)/(19-26*bb)
b2=F(25,32)
print("nu(25/32) =",nu(b2),"= 29/42?",nu(b2)==F(29,42))
# balanced pinch delta* and T2=T4 exponent (informational)
print("29/37 tier-i threshold: nu(29/37)=",nu(F(29,37)),"<=2/3?",nu(F(29,37))<=F(2,3))
# FB-2 detector large-value of L relative to x: V=N^{25/32}, N=x^{29/42}
print("FB-2 detector V = x^",F(25,32)*F(29,42),"(a detector-sum scale, NOT |L(1/2)| large-value)")

print("\n== dial-moving rung needs theta_k<1/13 => e_k=2 => 2k>=26 => d>=10 ==")
for twok in [12,16,26,28]:
    d=(twok-6)//2
    print(f"2k={twok}: d={d}, cap=2+4/({twok}//2 if e=2)... theta=1/({twok//2}) <1/13? {F(1,twok//2)<F(1,13)}")
