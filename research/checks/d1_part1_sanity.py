from fractions import Fraction as Fr
import random
random.seed(7)

def v2(x):
    if x == 0: return None
    n, d = x.numerator, x.denominator
    c = 0
    while n % 2 == 0: n //= 2; c += 1
    while d % 2 == 0: d //= 2; c -= 1
    return c

germs = [(243,245,4,8),(241,245,8,8),(237,245,16,8),(1017,1023,20,8),(101,113,24,16),(239,241,4,24)]

for (A,Ap,v,s) in germs:
    d = Ap - A
    rho = v2(Fr(d))
    h = Fr(s*d,2); Om = h*h
    pp = (v+h)**2; pm = (v-h)**2
    ms = lambda r: Fr(d,1)/(r*(r+s*d))
    # 1) quad clearing
    for _ in range(20):
        r = Fr(random.randrange(1,10**6,2), random.randrange(1,10**6,2))
        lhs = A*ms(r) - Ap*ms(r-v)
        quad = -d*r*r - (s*d*d + 2*A*v)*r + A*v*(v - s*d)
        rhs = d*quad/(r*(r+s*d)*(r-v)*(r-v+s*d))
        assert lhs == rhs
    # 2) discriminant
    Delta = (s*d*d + 2*A*v)**2 + 4*d*A*v*(v - s*d)
    assert Delta == s*s*d**4 + 4*A*Ap*v*v
    assert v2(Fr(Delta)) == 2*rho + 4
    # Vieta in c-chart
    # r+ + r- = -(sd^2+2Av)/d ; c sum = that + sd
    assert Fr(-(s*d*d + 2*A*v), d) + s*d == Fr(-2*A*v, d)
    # 3) parity of Phi0 in c-chart vs displayed 3-pole forms
    for _ in range(20):
        c = Fr(random.randrange(1,10**6,2), random.randrange(1,10**6,2))
        y = c*c
        # Phi0 as function of a with a = c-h
        a = c - h
        P0 = lambda aa: A*ms(aa) - Ap*ms(aa - v)
        f_c  = P0(a)
        f_mc = P0(-c - h)   # a-value corresponding to c -> -c
        Ev = (f_c + f_mc)/2; Od = (f_c - f_mc)/2
        oprime = A*d/(y-Om) - Fr(Ap,s)*(v+h)/(y-pp) + Fr(Ap,s)*(v-h)/(y-pm)
        psilogp = -Fr(Ap,2*s)*(1/(y-pp) - 1/(y-pm))
        assert Ev == oprime, (A,Ap)
        assert Od == 2*c*psilogp
    # 4) slot factorization
    for _ in range(5):
        t = random.randrange(-500,500)
        y0 = 1 + 8*t
        up = 1/Fr(y0 - pp); um = 1/Fr(y0 - pm)
        assert pp - pm == 2*s*v*d
        for j in range(1,9):
            slot = -Fr(Ap,2*s)*Fr((-1)**(j+1),j)*(up**j - um**j)
            Sig = sum(up**i * um**(j-1-i) for i in range(j))
            assert j*slot == (-1)**j * Ap*v*d*up*um*Sig
            if slot != 0:
                assert v2(slot) == 2*rho+1, (j, v2(slot), 2*rho+1)
    # 5) F' = ms symbolically at random points
    # F(a) = (1/s)(L(a)-L(a+sd)) -> F'(a) = (1/s)(1/a - 1/(a+sd))
    for _ in range(10):
        a = Fr(random.randrange(1,10**6,2), random.randrange(1,10**6,2))
        assert Fr(1,s)*(1/a - 1/(a+s*d)) == ms(a)
    print("germ", (A,Ap,v,s), "rho", rho, "ALL PASS")
print("ALL GERMS PASS")
