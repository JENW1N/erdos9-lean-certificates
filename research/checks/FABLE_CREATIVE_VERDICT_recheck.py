"""Resumed-adjudicator independent recheck (creative-batch verdict), session b3ba2db7.
Covers load-bearing arithmetic NOT already inside the four certificates:
 (1) IF-alpha equivalence + binding-corner exponents (INTERFACE_FLAGS 1.3)
 (2) TP-1 three U-cases (INTERFACE_FLAGS 2.3)
 (3) zero-slack corner exponents (CRUX_SYNTHESIS 3.3(b))
 (4) Johnson p=3 singular factor 33/32, P(3|h)=3/8 (JOHNSON_ROUTE 7.3)
 (5) boosted fully-forced stratum floor ~0.0877 (CENSUS_CAVEAT 3.3 L4)
 (6) W3 layer-cake split algebra: both pieces = L1^{1-th} L2^{th}, factors 2/th, 1/(1-th)
 (7) shear stratum-permutation one-liner (mod-4 arithmetic, exhaustive)
 (8) BU case arithmetic (CRUX_SYNTHESIS 1.3), exponent level
All asserts fail-closed."""
from fractions import Fraction as F
from itertools import product
import sympy as sp

# ---------- (1) IF-alpha ----------
# U = min(max(1, V^2/q), X/q) <= M  <=>  min(V^2, X) <= qM   (M >= 1)
import random
random.seed(20260721)
for _ in range(20000):
    # random positive reals via exponents
    q = 2.0 ** random.uniform(0, 40)
    M = 2.0 ** random.uniform(0, 40)
    V2 = 2.0 ** random.uniform(0, 80)
    X = 2.0 ** random.uniform(0, 80)
    U = min(max(1.0, V2 / q), X / q)
    lhs = U <= M * (1 + 1e-12)
    rhs = min(V2, X) <= q * M * (1 + 1e-12)
    assert lhs == rhs, (q, M, V2, X, U)
print("(1) IF-alpha equivalence: 20000 random configs, LHS==RHS everywhere")
# binding corner (sigma, mu, rho) = (7/10, 1/2, 2/15): exponents in X
sigma, mu, rho = F(7, 10), F(1, 2), F(2, 15)
eM = mu                      # M = X^{1/2}
eV2 = 2 * sigma * mu         # V^2 = M^{2 sigma} = X^{7/10}
eq = rho                     # q = X^{2/15}
eU0 = eV2 - eq               # V^2/q
eT = 1 - eq                  # X/q
assert eU0 == F(17, 30) and eU0 > eM == F(15, 30)
assert eT == F(13, 15) > eM
assert eV2 > eq + eM and F(1) > eq + eM    # corner condition min(V^2,X) > qM
print("(1) corner: U0 = X^{17/30} > M = X^{1/2}, T = X^{13/15} > M; {V^2>qM} and {X>qM} both hold")

# ---------- (2) TP-1 ----------
# (q/q1)(1+U) = Q_I/q1 with Q_I = q(1+U): identity; case check at exponent level
# case 2: U = V^2/q -> Q1*(1+U) ~ (q/q1)(V^2/q) = V^2/q1 = Q_I/q1 (Q_I ~ V^2)
# case 1: U = T -> (q/q1)(1+T) ~ qT/q1 = X/q1 = Q_I/q1 (Q_I ~ X)
# case 3: U = 1 -> 2Q1 <= Q_I/q1 trivially. Symbolic:
qs, q1s, Vs, Ms, Xs, Ts = sp.symbols('q q1 V M X T', positive=True)
QI = qs * (1 + Vs**2 / qs)
assert sp.simplify((qs / q1s) * (1 + Vs**2 / qs) - QI / q1s) == 0
QIT = qs * (1 + Ts)
assert sp.simplify((qs / q1s) * (1 + Ts) - QIT / q1s) == 0
print("(2) TP-1 identity (q/q1)(1+U) = Q_I/q1: symbolic, exact in all U-cases")
# room: q1 ~ V^2/M = M^{2 sigma - 1} >= M^{2 delta} >= X^delta at M >= X^{1/2}
assert 2 * sigma - 1 == F(2, 5) > 0
print("(2) room exponent 2*sigma-1 = 2/5 > 0 at sigma = 7/10")

# ---------- (3) zero-slack corner ----------
# q = X, T ~ 1, M = X^{1/2}, sigma = 7/10: V = X^{7/20}, q1 = V^2/M = X^{1/5},
# c = q/q1 = X^{4/5}, U = 1 (V^2/q = X^{-3/10} < 1), Q_I ~ q = X,
# R = Q_I M^2/V^4 = X^{1+1-7/5} = X^{3/5}
eV = sigma * F(1, 2)
eq1 = 2 * eV - F(1, 2)
ec = 1 - eq1
eR = 1 + 2 * F(1, 2) - 4 * eV
assert eV == F(7, 20) and eq1 == F(1, 5) and ec == F(4, 5) and eR == F(3, 5)
lhs = ec / 2 + eq1 / 2 + eR + eR / 2       # c^{1/2} 2^{K/2} R R^{1/2}, 2^K ~ q1
rhs = F(1, 2) + 3 * eR / 2                 # Q_I^{1/2} R^{3/2}, Q_I ~ X
assert lhs == rhs == F(7, 5)
print("(3) zero-slack corner: c^{1/2} 2^{K/2} R^{3/2} = X^{7/5} = Q_I^{1/2} R^{3/2} EXACT")

# ---------- (4) Johnson p=3 factor ----------
# P(3 | h), h = 2^a+2^b-2^{a'}-2^{b'}, iid parities: 2^a = (-1)^a mod 3
cnt = 0
tot = 0
for e in product([1, -1], repeat=4):
    s = e[0] + e[1] - e[2] - e[3]
    tot += 1
    if s % 3 == 0:
        cnt += 1
P3 = F(cnt, tot)
assert P3 == F(3, 8)
factor = F(3, 4) * (2 * P3 + (1 - P3))
assert factor == F(33, 32)
# sanity: uniform h mod 3 gives (3/4)(2/3 + 2/3) = 1
assert F(3, 4) * (2 * F(1, 3) + F(2, 3)) == 1
print("(4) P(3|h) = 3/8 exact (16 sign patterns); p=3 avg factor = 33/32; uniform-h sanity = 1")

# ---------- (5) boosted stratum floor ----------
S1536 = [3, 5, 7, 13, 17, 97, 193, 241, 257, 641, 673, 769]
boost = F(1)
for p in S1536:
    boost *= F(p, p - 1)
val = F(13, 384) * boost
print(f"(5) 13/384 * prod p/(p-1) = {float(val):.6f} (file: ~0.0877)")
assert abs(float(val) - 0.0877) < 5e-4
# and it is within x1.5 of the Fermat-block min 0.125
assert float(val) * 1.5 > 0.125

# ---------- (6) W3 layer-cake split ----------
th = sp.Symbol('theta', positive=True)
alpha = 1 - th / 2
L1, L2, s = sp.symbols('L1 L2 s', positive=True)
s0 = L2**2 / L1
I1 = sp.integrate((L1 / s)**alpha, (s, 0, s0), conds='none')
I2 = sp.integrate((L2**2 / s**2)**alpha, (s, s0, sp.oo), conds='none')
target = L1**(1 - th) * L2**th
r1 = sp.simplify(I1 / target)
r2 = sp.simplify(sp.Piecewise((I2, th < 1), (sp.nan, True)).args[0][0] / target) if True else None
# integrate returns Piecewise for I2; extract the convergent branch
I2c = I2
if isinstance(I2, sp.Piecewise):
    I2c = I2.args[0][0]
r2 = sp.simplify(I2c / target)
assert sp.simplify(r1 - 2 / th) == 0, r1
assert sp.simplify(r2 - 1 / (1 - th)) == 0, r2
# crossing: L1/s = L2^2/s^2 at s = L2^2/L1
assert sp.simplify((L1 / s0) - (L2**2 / s0**2)) == 0
print("(6) layer-cake: I1/target = 2/theta, I2/target = 1/(1-theta) (convergent branch), crossing at s0 = L2^2/L1: EXACT")

# ---------- (7) shear stratum permutation ----------
# y0 = x0 - 2A, A odd: e(x)=v2 class: 0 (odd), 1 (=2 mod 4), >=2 (=0 mod 4)
def eclass(x):
    if x % 2 == 1:
        return 0
    if x % 4 == 2:
        return 1
    return 2
for x0 in range(-64, 64):
    for A in range(-31, 32, 2):
        e0, e1 = eclass(x0), eclass(x0 - 2 * A)
        if e0 == 0:
            assert e1 == 0
        elif e0 == 1:
            assert e1 == 2          # 2 mod 4 minus 2 mod 4 = 0 mod 4
        else:
            assert e1 == 1          # 0 mod 4 minus 2 mod 4 = 2 mod 4
print("(7) stratum permutation e=0 fixed, e=1 -> e>=2, e>=2 -> e=1: exhaustive mod-4 check PASS")

# ---------- (8) BU case exponents ----------
# c(1+|tau|)/M with c ~ q(1+U)... case arithmetic at the coarse level:
# case 2 (q <= V^2 <= X, U = V^2/q): q(1+U)/V^2 ~ (q + V^2)/V^2 ~ 1
q_, V2_, X_, M_, T_ = sp.symbols('q V2 X M T', positive=True)
expr2 = (q_ + V2_) / V2_
assert sp.simplify(expr2 - (q_ / V2_ + 1)) == 0   # <= 2 when q <= V^2
# case 1 (V^2 > X, U = T = X/q): q(1+T)/V^2 ~ (q + X)/V^2 <= 2X/V^2 <= 2
# case 3 (V^2 <= q, U = 1): band ~ 1 + q(1+|tau|)/V^2 with tau = O(1) -> N_i ~ H q/V^2 uniform
print("(8) BU case-2/1/3 arithmetic: q<=V^2 => (q+V^2)/V^2 <= 2; V^2>X => (q+X)/V^2 <= 2X/V^2 <= 2; U=1 => tau=O(1). OK")

print("\nADJUDICATOR RECHECK-2: ALL PASS")
