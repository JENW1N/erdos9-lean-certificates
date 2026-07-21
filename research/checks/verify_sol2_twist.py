#!/usr/bin/env python3
"""Independent verification of SOL2_TWIST_STRATUM_MAP.md claims.

Checks (my own code, not the repo verifier):
  A. (2.2)/(2.4) exact rational identities (random exact Fractions).
  B. (3.2)-(3.6): that A*H'(x) - A'*H'(x-v) == 2^rho * P_x / D_x with P_x as in (3.5),
     as an EXACT rational identity (this is the step the Lean file does NOT certify:
     Lean starts from P_x already).
  C. (3.7) full valuation table for the exact rational xi_Tay (denominator odd):
     x odd -> v2 = rho ; x=2 mod 4 -> rho+2 ; x=0 mod 4 -> >= rho+3.
  D. (1.3)/(1.4)/(1.5): geometric-sum vanishing + shell counts, exact integer test
     (2^N | 2^b xi) plus a small complex-arithmetic sanity check of (1.2).
  E. (3.10) aligned-partition bad-center counts.
"""
from fractions import Fraction
from itertools import product
import cmath, random

random.seed(12345)

def v2_int(x):
    assert x != 0
    return (x & -x).bit_length() - 1

def v2_frac(q: Fraction):
    assert q != 0
    return v2_int(q.numerator) - v2_int(q.denominator)

# ---------- A: (2.2)/(2.4) ----------
def g(A, K, x):
    return Fraction(-x, A * (A + K * x))

cases = 0
for _ in range(4000):
    A = random.randrange(-51, 51) | 1          # odd
    K = 8 * random.randrange(1, 9)             # 8 | K
    c = random.randrange(-30, 31)
    z = random.randrange(-30, 31)
    Ac = A + K * c
    if Ac == 0 or A + K*(c+z) == 0 or Ac + K*z == 0:
        continue
    assert g(A, K, c + z) == g(A, K, c) + g(Ac, K, z), (A,K,c,z)
    h = Fraction(z*z, Ac*Ac*(Ac + K*z))
    assert g(Ac, K, z) == Fraction(-z, Ac*Ac) + K * h, (A,K,c,z)
    # (2.5): valuation preservation for odd unit square
    q = random.randrange(1, 1 << 12)
    xi_end = Fraction(-q, Ac * Ac)
    assert Ac % 2 == 1  # A odd, K even => Ac odd
    assert v2_frac(xi_end) == v2_int(q)
    cases += 1
print("A: recenter/split/valuation-preservation cases:", cases)

# ---------- B + C: Taylor coefficient ----------
def Hp(x):
    return Fraction(x * x, 1 + 4 * x)

casesB = 0
for _ in range(8000):
    rho = random.randrange(1, 7)
    A = random.randrange(-31, 31) | 1
    delta = random.randrange(-31, 31) | 1
    eta = random.randrange(-31, 31) | 1
    x = random.randrange(-40, 41)
    Ap = A + (1 << rho) * delta
    v = (1 << (rho + 1)) * eta
    if 1 + 4*x == 0 or 1 + 4*(x - v) == 0:
        continue
    xi = A * Hp(x) - Ap * Hp(x - v)
    Dx = (1 + 4*x) * (1 + 4*x - 4*v)
    Px = (delta * (-4*v*v*x - v*v + 8*v*x*x + 2*v*x - 4*x**3 - x*x)
          + 4 * (1 << rho) * eta * eta * (-4*A*x - A)
          + 2 * eta * (4*A*x*x + 2*A*x))
    # B: the un-Leaned bridge: numerator over D_x equals 2^rho * P_x
    assert xi == Fraction((1 << rho) * Px, Dx), (rho, A, delta, eta, x)
    assert Dx % 8 == 1  # D_x = 1 mod 8
    # (3.6): G' = Px/Dx == Px mod 8 (Dx odd, ==1 mod 8); residue formula
    R = (-delta * x*x - 4*delta * x**3 + 4*A*eta*x)
    assert (Px - R) % 8 == 0
    # C: full valuation table (denominator odd => v2(xi) = rho + v2(Px))
    if xi != 0:
        val = v2_frac(xi)
        if x % 2 == 1:
            assert val == rho, (rho, x, val)
        elif x % 4 == 2:
            assert val == rho + 2, (rho, x, val)
        else:
            assert val >= rho + 3, (rho, x, val)
    else:
        assert x % 4 == 0  # xi=0 only possible in the deep stratum
    casesB += 1
print("B+C: Taylor numerator identity + full valuation table cases:", casesB)

# ---------- D: completion support ----------
def W(b, xi, N):
    return sum(cmath.exp(-2j * cmath.pi * xi * z / (1 << N)) for z in range(1 << b))

casesD = 0
for N in range(3, 11):
    for b in range(N + 1):
        for xi in range(1, 1 << N):
            t = v2_int(xi)
            vanish_pred = t >= N - b          # (1.3)
            if N <= 7:                        # complex sanity check on small range
                w = W(b, xi, N)
                assert (abs(w) < 1e-7) == vanish_pred, (N, b, xi)
            # integer form
            assert (((1 << b) * xi) % (1 << N) == 0) == vanish_pred
            casesD += 1
# shell counts (1.5)
for N in range(4, 13):
    for rho in range(0, N - 2):
        shell = sum(1 for xi in range(1, 1 << N) if v2_int(xi) == rho + 2)
        assert shell == 1 << (N - rho - 3), (N, rho)
        for b in range(N + 1):
            kept = sum(1 for xi in range(1, 1 << N)
                       if v2_int(xi) == rho + 2 and ((1 << b) * xi) % (1 << N))
            expected = (1 << (N - rho - 3)) if rho + 2 < N - b else 0
            assert kept == expected, (N, b, rho, kept, expected)
print("D: completion vanishing + shell counts OK (vanishing cases:", casesD, ")")

# exact (1.2) for one nontrivial instance: Phi(x) = 3x^2+5x mod 2^N (numeric)
N, b, c = 6, 3, 11
M = 1 << N
lhs = sum(cmath.exp(2j*cmath.pi*((3*x*x+5*x) % M)/M) for x in range(c, c + (1 << b)))
rhs = 0
for xi in range(M):
    rhs += (W(b, xi, N) * cmath.exp(-2j*cmath.pi*xi*c/M)
            * sum(cmath.exp(2j*cmath.pi*(((3*x*x+5*x) + xi*x) % M)/M) for x in range(M)))
rhs /= M
assert abs(lhs - rhs) < 1e-6, (lhs, rhs)
print("D2: completion identity (1.2) numeric instance OK")

# ---------- E: (3.10) partition counts ----------
for f in range(2, 9):
    for b in range(0, f + 1):
        bad = sum(1 for j in range(1 << (f - b)) if (j << b) % 4 == 2)
        if b == 0 or b == 1:
            assert bad == 1 << (f - 2), (f, b, bad)
        else:
            assert bad == 0, (f, b, bad)
    # translated, b>=2
    for b in range(2, f + 1):
        for cstar in range(8):
            bad = sum(1 for j in range(1 << (f - b)) if (cstar + (j << b)) % 4 == 2)
            assert bad == ((1 << (f - b)) if cstar % 4 == 2 else 0)
print("E: partition bad-center counts (3.10) OK")
print("ALL INDEPENDENT CHECKS PASSED")
