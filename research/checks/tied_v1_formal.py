"""FABLE_TIED_V1 part A: formal power-series checks of I1, I2 (exact, over Q),
I3 reduced to I2, plus exact 2-adic spot checks of I3 and the content factorization (i).
"""
from fractions import Fraction
import random

ORD = 40

def v2(k):
    v = 0
    while k % 2 == 0:
        k //= 2; v += 1
    return v

def Hs_series(s, ORD):
    # H_s = sum_{k>=3} (-1)^{k+1} 2^{(k-3)s}/k * X^k
    c = [Fraction(0)] * (ORD + 1)
    for k in range(3, ORD + 1):
        c[k] = Fraction((-1) ** (k + 1) * 2 ** ((k - 3) * s), k)
    return c

print("== I1: H_s'(X) == X^2/(1+2^s X)  (formal, order", ORD, ") ==")
for s in range(2, 8):
    c = Hs_series(s, ORD)
    ok = True
    for i in range(0, ORD):          # coeff of X^i in H_s'
        lhs = (i + 1) * c[i + 1]
        # X^2 * sum_j (-2^s)^j X^j -> coeff of X^i is (-2^s)^(i-2) for i>=2 else 0
        rhs = Fraction((-2 ** s) ** (i - 2)) if i >= 2 else Fraction(0)
        if lhs != rhs:
            ok = False; print("  I1 FAIL s=", s, "i=", i, lhs, rhs)
    print("  s =", s, ":", "PASS" if ok else "FAIL")

print("== I2: H_s(2X) == 8*H_{s+1}(X)  (formal) ==")
for s in range(2, 8):
    c = Hs_series(s, ORD); c1 = Hs_series(s + 1, ORD)
    ok = all(c[k] * 2 ** k == 8 * c1[k] for k in range(ORD + 1))
    print("  s =", s, ":", "PASS" if ok else "FAIL")

# ---- exact 2-adic evaluation of H_s mod 2^P ----
def H_eval(x, s, P):
    mod = 1 << P
    tot = 0
    k = 3
    while (k - 3) * s - k.bit_length() < P:
        vk = v2(k); e = (k - 3) * s - vk
        if e < P:
            term = (pow(2, e, mod) * pow(k >> vk, -1, mod)) % mod
            term = (term * pow(x % mod, k, mod)) % mod
            if k % 2 == 0:
                term = (-term) % mod
            tot = (tot + term) % mod
        k += 1
    return tot

print("== I3 (equivalent form): H_s(2x) - H_s(2x-2w) == 8*(H_{s+1}(x) - H_{s+1}(x-w))  mod 2^60 ==")
P = 60
rng = random.Random(1)
ok = True
for trial in range(200):
    s = rng.randint(2, 6)
    x = rng.randint(0, (1 << P) - 1)
    w = rng.randint(1, 1 << 30)
    lhs = (H_eval(2 * x, s, P) - H_eval(2 * x - 2 * w, s, P)) % (1 << P)
    rhs = (8 * (H_eval(x, s + 1, P) - H_eval(x - w, s + 1, P))) % (1 << P)
    if lhs != rhs:
        ok = False; print("  I3 FAIL", s, x, w)
print("  200 random (s,x,w):", "PASS" if ok else "FAIL")

print("== (i) content factorization: A*H(x) - A'*H(x-v) == 2^rho * (2A'eta*J_{2,v}(x) - delta*H(x))  mod 2^60 ==")
# J_{2,v}(x) = (H(x)-H(x-v))/v ; verify Phi*  = 2^rho * G  with exact division
ok = True
for trial in range(200):
    rho = rng.randint(1, 8)
    delta = rng.choice([1, 3, 5, 7, -1, -3])
    eta = rng.choice([1, 3, 5, -1, -5])
    Ap = rng.choice([1, 3, 5, 7, 9, 11, -3])
    d = (2 ** rho) * delta
    A = Ap - d
    v = (2 ** (rho + 1)) * eta
    Pw = P + rho + rho + 4   # working precision
    mod = 1 << Pw
    Phi = (A * H_eval(x0 := rng.randint(0, mod - 1), 2, Pw) - Ap * H_eval(x0 - v, 2, Pw)) % mod
    # G = 2A'eta*J + delta-part; J = (H(x)-H(x-v))/v: exact division by v=2^{rho+1}eta
    diff = (H_eval(x0, 2, Pw) - H_eval(x0 - v, 2, Pw)) % mod
    if diff % (2 ** (rho + 1)) != 0:
        ok = False; print("  J not integral!", rho); continue
    J = (diff >> (rho + 1)) * pow(eta, -1, mod >> (rho + 1)) % (mod >> (rho + 1))
    G = (2 * Ap * eta * J - delta * H_eval(x0, 2, Pw)) % (mod >> (rho + 1))
    lhs = Phi % (1 << P)
    rhs = ((2 ** rho) * G) % (1 << P)
    if lhs != rhs:
        ok = False; print("  (i) FAIL", rho, delta, eta, Ap)
print("  200 random instances:", "PASS" if ok else "FAIL")
