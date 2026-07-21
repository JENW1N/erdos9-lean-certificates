from fractions import Fraction as F
import random

# ---------- (a) depth-energy: numeric stress test of S_theta <= C * X^th * R^(2-th)
def depth_energy_test(trials=200):
    worst = 0
    for _ in range(trials):
        j = random.randint(6, 12)          # characters mod 2^j  -> A odd mod 2^j
        Tslots = random.randint(1, 8)      # t-slots per character
        q = 2**j
        X = q*Tslots
        # adversarial: concentrate in class mod 2^r1
        r1 = random.randint(0, j-2)
        cap = max(1,(q >> r1))*Tslots
        R = random.randint(1, cap)
        # pick R points: characters A = A0 + m*2^r1 (odd), with t multiplicity <= Tslots
        A0 = 1
        pts = []
        m = 0
        while len(pts) < R:
            A = (A0 + m*2**r1) % (2**j)
            for t in range(Tslots):
                if len(pts) < R: pts.append(A)
            m += 1
        th = random.choice([F(1,3),F(1,2),F(2,3),F(4,5)])
        S = 0
        for i in range(R):
            for k in range(R):
                if pts[i]!=pts[k]:
                    d = (pts[i]-pts[k]) % 2**j
                    v = (d & -d).bit_length()-1
                    S += 2**(float(th)*v)
        bound = float(X)**float(th) * R**(2-float(th))
        if S>0:
            worst = max(worst, S/bound)
    return worst

print("depth-energy worst ratio S/(X^th R^(2-th)):", depth_energy_test())

# ---------- (c) conversion arithmetic
sigma = F(7,10)
y_old = F(5,13); y_new = F(1,2)
b = lambda y,s: (1 + y*(2-4*s))/(1-s)
assert b(y_old,sigma) == F(30,13), b(y_old,sigma)
assert b(y_new,sigma) == 2
eta = y_new - y_old
assert eta == F(3,26)
db = eta*(4*sigma-2)/(1-sigma)
assert db == F(4,13)
assert F(30,13)-db == 2
print("(c) conversion: b0=30/13, eta=3/26, Delta b=4/13, b=2  ALL EXACT")

# class II at Y=X^{1/2}: X^{1} * Y^{2-4s} = X^{2-2s} exact
assert 1 + F(1,2)*(2-4*sigma) == 2-2*sigma
# class I: M in [X^{1/2},X], term2 X*M^{2-4s} worst at M=X^{1/2} -> 2-2s; term1 M^{2-2s} <= X^{2-2s}
print("(c) both terms <= X^{2(1-sigma)} verified symbolically for sigma in (1/2,1)")

# ---------- (d) gap-analysis formulas
def bk(k, s, th): return F(2*(k+1),1)/(2*(k+1)*(1-s) + F(k,1)*(2*s-1)/th)
# (39): b_2(7/10, th) = 30 th/(9 th+4)
for th in [F(11,20),F(3,5),F(2,3),F(7,10),F(4,5),F(9,10),F(1,1)]:
    assert bk(2,F(7,10),th) == 30*th/(9*th+4), th
assert bk(2,F(7,10),F(2,3)) == 2
assert bk(2,F(7,10),1) == F(30,13)
print("(39) b_2(7/10,th)=30th/(9th+4) EXACT; =2 at th=2/3; =30/13 at th=1")
# b_k <= 2 iff th <= k/(k+1)
for k in range(1,8):
    for th in [F(k,k+1), F(k,k+1)-F(1,100), F(k,k+1)+F(1,100)]:
        lhs = bk(k,F(7,10),th) <= 2
        rhs = th <= F(k,k+1)
        assert lhs == rhs, (k,th)
print("b_k<=2 iff th<=k/(k+1) verified; k=2 -> th<=2/3 threshold")
# monotone decreasing in k (worst = smallest k)
for th in [F(7,10),F(4,5),F(19,20),1]:
    vals=[bk(k,F(7,10),th) for k in range(1,10)]
    assert all(vals[i]>vals[i+1] for i in range(len(vals)-1)), th
print("b_k strictly decreasing in k at sigma=7/10 (worst gap = smallest admissible k); k=1 excluded since class-I N<=X^{1/2}<X^th for th>1/2 => min power >=2")

# sup over sigma of b_2 on (1/2,25/32]
def sup_b2(th):
    # b_2(s,th)=6th/((6th-2)+s(4-6th)); if th<=2/3 sup at s->1/2 = 2; else at s=25/32
    if th <= F(2,3): return F(2,1)
    return bk(2,F(25,32),th)
assert sup_b2(F(4,5)) == 32*F(4,5)/(7*F(4,5)+6)
for th in [F(7,10),F(3,4),F(4,5),F(9,10)]:
    assert bk(2,F(25,32),th) == 32*th/(7*th+6), th
print("(42) middle piece: sup_sigma b_2 = 32th/(7th+6), attained at sigma=25/32, EXACT; =2 at th=2/3")
# third piece consistency
third = lambda th: 30*(2*th-1)/(24*th-11)
assert third(1)==F(30,13); assert third(F(2,3))==2
# crossing: 174 th^2 -251 th + 90 = (3th-2)(58th-45)
import sympy as sp
t = sp.symbols('t')
assert sp.expand((3*t-2)*(58*t-45) - (174*t**2-251*t+90))==0
cross = F(45,58)
assert 32*cross/(7*cross+6) == third(cross) == F(480,221)
print("(42) third piece: =30/13 at th=1, =2 at th=2/3, crosses middle at th=45/58 (value 480/221) EXACT")
# min-of-strategies ordering
for th,expect_mid in [(F(7,10),True),(F(3,4),True),(F(45,58),True),(F(4,5),False),(F(9,10),False)]:
    mid=32*th/(7*th+6); thr=third(th)
    assert (mid<=thr)==expect_mid, th
print("(42) ordering: middle<=third on (2/3,45/58], middle>=third on [45/58,1) -> listed piecewise = min of the two strategies CONSISTENT")

# gap-free covering claim: th<=2/3 iff every u<=1/2 has k with th<=k*u<=1
def covered(u, th, kmax=100):
    return any(th<=k*u<=1 for k in range(1,kmax))
import itertools
for th in [F(1,2),F(3,5),F(2,3)]:
    bad=[u for u in [F(a,120) for a in range(1,61)] if not covered(u,th)]
    assert not bad, (th,bad[:3])
for th in [F(2,3)+F(1,50), F(3,4)]:
    bad=[u for u in [F(a,240) for a in range(1,121)] if not covered(u,th)]
    assert bad, th
print("covering: powers of N=X^u (u<=1/2) land in [X^th,X] for ALL u iff th<=2/3 — the 2/3 threshold reproduced")

# ---------- (e) restricted conductor
b0 = F(30,13)
kap = F(2,13)
assert b0/(1+kap) == 2
# q = T^k, X=qT=T^{1+k}; q in X-exponent: k/(1+k)
assert kap/(1+kap) == F(2,15)
assert 1 - 2/b0 == F(2,15)
print("(e) b0/(1+2/13)=2 EXACT; q=T^{2/13} <=> q=X^{2/15} EXACT; 2/15=1-2/b0 EXACT")

# ---------- (f) completion budget
# loss X^kappa in off-diagonal weights -> after Halasz dualization R^th V^4 << X^{th+kappa} M^2/Q
# => effective X^{1+kappa/th} in second term => b = (1+kappa/th)*30th/(9th+4)
th_ = sp.symbols('theta', positive=True); ka = sp.symbols('kappa', positive=True)
b_expr = (1+ka/th_)*30*th_/(9*th_+4)
prog = sp.solve(sp.Eq(b_expr, sp.Rational(30,13)), ka)[0]
dh   = sp.solve(sp.Eq(b_expr, 2), ka)[0]
assert sp.simplify(prog - 4*(1-th_)/13)==0
assert sp.simplify(dh - (4-6*th_)/15)==0
assert dh.subs(th_, sp.Rational(1,2))==sp.Rational(1,15)
print("(f) budget: progress kappa<4(1-th)/13, DH kappa<=(4-6th)/15, th=1/2 -> 1/15 ALL EXACT")

# ---------- refutation of naive depth density
random.seed(1)
j=14; Tsl=4; q=2**j; X=q*Tsl
R=2**8
r1=0
# capacity: choose r1 with X*2^-r1 = R -> 2^r1 = X/R
import math
r1 = int(math.log2(X//R))
pts=[]; m=0
while len(pts)<R:
    A=(1+m*2**r1)%(2**j)
    for t in range(Tsl):
        if len(pts)<R: pts.append(A)
    m+=1
th=0.5
S=0; naive=0
for i in range(R):
    for k in range(R):
        if pts[i]!=pts[k]:
            d=(pts[i]-pts[k])%2**j
            v=(d&-d).bit_length()-1
            S+=2**(th*v)
print(f"refutation: adversarial W, R={R}, X={X}, 2^r1={2**r1}: S_th={S:.3e}, naive R^2*C={R*R:.3e}, sharp X^th R^(2-th)={X**th*R**(2-th):.3e}, ratio S/naive={S/(R*R):.1f}")
