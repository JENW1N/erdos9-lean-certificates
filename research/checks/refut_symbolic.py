# refut_symbolic.py -- ADVERSARIAL REFUTER independent symbolic recomputation
# Targets: Part1 sec1.6 / Part3 (A1) stationary quadratic + discriminant;
#          Part3 (A2) quintic; Part3 (A3) degree claim (with squares erratum check);
#          Part1 Thm 2.1/2.4 parity split + cross-lock as rational identities;
#          Part2 sec3 Step1 pole shifts + Step2 (A+A')-factorization.
# All symbolic (sympy), written from the STATEMENTS in the deliverables, no code reuse.
import sympy as sp

A, d, v, s, r, y, c, z = sp.symbols('A d v s r y c z')
Ap = A + d          # A' = A + d
h = s*d/2

print("== T1: Part1 1.6 / Part3 (A1): clearing of A*m(r) = A'*m(r-v) ==")
# bracket = A(r-v)(r-v+sd) - A' r(r+sd)
br = sp.expand(A*(r-v)*(r-v+s*d) - Ap*r*(r+s*d))
target = sp.expand(-d*r**2 - (s*d**2 + 2*A*v)*r + A*v*(v - s*d))
print("bracket == -d r^2 -(sd^2+2Av) r + Av(v-sd):", sp.simplify(br - target) == 0)
# discriminant of d r^2 + (sd^2+2Av) r - Av(v-sd) = 0
Delta = sp.expand((s*d**2 + 2*A*v)**2 + 4*d*A*v*(v - s*d))
print("Delta == s^2 d^4 + 4 A A' v^2:", sp.simplify(Delta - (s**2*d**4 + 4*A*Ap*v**2)) == 0)
# Vieta: r+ + r- = -(sd^2+2Av)/d ; midpoint chart c = r + sd/2 -> c+ + c- = -2Av/d
vieta = sp.simplify(-(s*d**2 + 2*A*v)/d + s*d - (-2*A*v/d))
print("c+ + c- == -2Av/d:", vieta == 0)

print("== T2: Part3 (A2): quintic clearing of A*m'(r) = A'*m'(r-v) ==")
msp = lambda x: sp.diff(d/(x*(x+s*d)), x)
expr = sp.together(A*msp(r) - Ap*msp(r).subs(r, r-v))
num = sp.expand(sp.numer(sp.cancel(A*(-d*(2*r+s*d))*( (r-v)**2*(r-v+s*d)**2 ) - Ap*(-d*(2*(r-v)+s*d))*( r**2*(r+s*d)**2 ))))
# use the displayed cleared form directly: A(2r+sd)(r-v)^2(r-v+sd)^2 - A'(2r-2v+sd) r^2 (r+sd)^2
P = sp.expand(A*(2*r+s*d)*(r-v)**2*(r-v+s*d)**2 - Ap*(2*r-2*v+s*d)*r**2*(r+s*d)**2)
Ppoly = sp.Poly(P, r)
print("degree in r:", Ppoly.degree(), "(claimed 5)")
print("leading coeff:", sp.simplify(Ppoly.LC()), "(claimed -2d)")

print("== T3: Part3 (A3) degree claim, with the L(x)=1/2 log(x^2) squares check ==")
# without squares (as displayed): r^A (r-v+sd)^A' - (r+sd)^A (r-v)^A'
for (Ai, di) in [(3,2),(5,2),(3,4),(7,6)]:
    Api = Ai + di
    vv, ss = sp.symbols('vv ss')
    Pd = sp.expand(r**Ai*(r-vv+ss*di)**Api - (r+ss*di)**Ai*(r-vv)**Api)
    Pp = sp.Poly(Pd, r)
    lc = sp.simplify(Pp.LC())
    print(f" A={Ai},d={di}: displayed-form degree {Pp.degree()} (claimed {Ai+Api-1}), lead {lc} (claimed sd*d={di}*ss*di? ->", sp.simplify(lc - ss*di*di)==0, ")")
    # with squares: r^{2A}(r-v+sd)^{2A'} - (r+sd)^{2A}(r-v)^{2A'}
    Pd2 = sp.expand(r**(2*Ai)*(r-vv+ss*di)**(2*Api) - (r+ss*di)**(2*Ai)*(r-vv)**(2*Api))
    Pp2 = sp.Poly(Pd2, r)
    lc2 = sp.simplify(Pp2.LC())
    print(f"   squared-form degree {Pp2.degree()} (= 2(A+A')-1 = {2*(Ai+Api)-1}?), lead {lc2} (= 2sd*d?", sp.simplify(lc2 - 2*ss*di*di)==0, ")")

print("== T4: Part1 Thm 2.4 parity split at derivative level (rational identities) ==")
# Phi'(a) = A m(a) - A' m(a-v), a = c - h. Even/odd parts in c vs R(y), 2c psi'(y).
m = lambda x: d/(x*(x+s*d))
a_of_c = c - h
Phip = A*m(a_of_c) - Ap*m(a_of_c - v)
Phip_neg = Phip.subs(c, -c)
even = sp.simplify(sp.together((Phip + Phip_neg)/2))
odd  = sp.simplify(sp.together((Phip - Phip_neg)/2))
pP = (v+h)**2; pM = (v-h)**2; Om = h**2
R = A*d/(y-Om) - (Ap/s)*(v+h)/(y-pP) + (Ap/s)*(v-h)/(y-pM)
psip = -(Ap/(2*s))*(1/(y-pP) - 1/(y-pM))
chk_even = sp.simplify(even - R.subs(y, c**2))
chk_odd  = sp.simplify(odd - 2*c*psip.subs(y, c**2))
print("even(Phi') == R(c^2):", chk_even == 0)
print("odd(Phi')  == 2c psi_log'(c^2):", chk_odd == 0)

print("== T5: Part2 sec3 Step1 pole shifts and Step2 factorization ==")
g0 = A*v/d
q1 = g0 + h; q2 = g0 - h; q3 = g0 + v + h; q4 = g0 + v - h
print("q2^2-q1^2 == -2Avs:", sp.simplify(sp.expand(q2**2-q1**2) + 2*A*v*s) == 0)
print("q4^2-q3^2 == -2A'vs:", sp.simplify(sp.expand(q4**2-q3**2) + 2*Ap*v*s) == 0)
print("q4^2-q1^2 == v(v-sd)(A+A')/d:", sp.simplify(sp.expand(q4**2-q1**2) - v*(v-s*d)*(A+Ap)/d) == 0)
print("q3^2-q2^2 == v(v+sd)(A+A')/d:", sp.simplify(sp.expand(q3**2-q2**2) - v*(v+s*d)*(A+Ap)/d) == 0)
X1 = y - q1**2; X2 = y - q2**2; X3 = y - q3**2; X4 = y - q4**2
# psi~'(y) = (1/2)[ (A/s)/X1 - (A/s)/X2 - (A'/s)/X3 + (A'/s)/X4 ]
psit = sp.Rational(1,2)*((A/s)/X1 - (A/s)/X2 - (Ap/s)/X3 + (Ap/s)/X4)
lhs = sp.simplify(sp.together(psit) - sp.together(v*(A**2/(X1*X2) - Ap**2/(X3*X4))))
print("psi~' == v[A^2/Q_A - A'^2/Q_A']:", sp.simplify(lhs) == 0)
# N = A^2 Q_{A'} - A'^2 Q_A ; claimed N = (A+A') * G with G displayed
N = sp.expand(A**2*X3*X4 - Ap**2*X1*X2)
Sig = A + Ap
G = sp.expand(-d*X1*X2 - (A**2*v/d)*((v+s*d)*X1 + (v-s*d)*X2) + A**2*(v**2/d**2)*(v**2-s**2*d**2)*Sig)
print("N == (A+A')*G:", sp.simplify(sp.expand(N - Sig*G)) == 0)
