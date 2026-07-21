#!/usr/bin/env python3
# d1p2_check.py -- evaluator for FABLE_D1_PART2.md (Part (ii) of the D1 discharge).
# Verifies every displayed identity and all three symbolic laws (H), corrected (I), (K).
# Exact arithmetic only: Fraction + integer 2-adic valuations. No floats.
import random
from fractions import Fraction as F
from math import comb

random.seed(20260721)

def v2int(n):
    n = abs(n); assert n != 0
    k = 0
    while n % 2 == 0:
        n //= 2; k += 1
    return k

def v2(x):
    if x == 0:
        return None
    if isinstance(x, F):
        return v2int(x.numerator) - v2int(x.denominator)
    return v2int(x)

def s2(n):
    return bin(n).count('1')

FAIL = []
def check(label, cond):
    if not cond:
        FAIL.append(label)
        print("  FAIL:", label)

GERMS = [  # (A, A', v, s)
    (243, 245, 4, 8), (243, 245, 4, 16), (241, 245, 8, 8), (237, 245, 16, 8),
    (1017, 1023, 20, 8), (101, 113, 24, 16),
    (239, 241, 4, 8), (255, 257, 4, 8), (1023, 1025, 4, 8), (2047, 2049, 4, 8),
    (2047, 2049, 12, 24), (509, 515, 12, 8),
    (225, 241, 32, 8), (209, 241, 64, 8), (243, 245, 4, 40), (33, 41, 16, 8),
]

CENTERS_HI = [1, 9, 17, 25, 33, 49, -7, -23, 4097, 16385, 1 + 8 * 987654321]
SQ_CENTERS = [1, 9, 25, 49, 81, 121, 169, 225, 4225]  # odd squares for (K)

JMAX = 8

for (A, Ap, v, s) in GERMS:
    d = Ap - A
    rho, w, w2 = v2int(d), v2int(s), v2int(A + Ap)
    h = F(s * d, 2)
    Om = h * h
    pP, pM = (v + h) ** 2, (v - h) ** 2
    print(f"germ A={A} A'={Ap} v={v} s={s}: rho={rho} w={w} w2={w2}")
    assert v2(F(v)) == rho + 1 and w >= 3, "germ not on resonant stratum / s not in 8Z"

    # --- A. skeleton identities (even part = R, odd part = 2c psi_log') ---
    def dPhi(c):
        return F(A, s) * (1 / (c - h) - 1 / (c + h)) - F(Ap, s) * (1 / (c - v - h) - 1 / (c - v + h))
    def R(y):
        return A * d / (y - Om) - F(Ap, s) * (v + h) / (y - pP) + F(Ap, s) * (v - h) / (y - pM)
    def psilogp(y):
        return -F(Ap, 2 * s) * (1 / (y - pP) - 1 / (y - pM))
    for _ in range(25):
        c = F(random.randrange(-10**6, 10**6) * 2 + 1, random.randrange(1, 10**3) * 2 + 1)
        if c in (h, -h, v + h, v - h, -v - h, -v + h):
            continue
        ev = (dPhi(c) + dPhi(-c)) / 2
        od = (dPhi(c) - dPhi(-c)) / 2
        check("A.even=R", ev == R(c * c))
        check("A.odd=2c*psilog'", od == 2 * c * psilogp(c * c))

    # --- B. (H): pole depths + flat law + lead ---
    check("B.v2(p+)=2rho+2", v2(pP) == 2 * rho + 2)
    check("B.v2(p-)=2rho+2", v2(pM) == 2 * rho + 2)
    check("B.v2(p+-p-)=2rho+w+2", v2(pP - pM) == 2 * rho + w + 2)
    for y0 in CENTERS_HI:
        y0 = F(1 + 8 * 0) + (y0 - 1)  # keep as int-valued Fraction
        uP, uM = 1 / (F(y0) - pP), 1 / (F(y0) - pM)
        for j in range(1, JMAX + 1):
            slot = -F(Ap, 2 * s) * F((-1) ** (j - 1), j) * (uP ** j - uM ** j)
            check(f"B.H-flat j={j}", v2(slot) == 2 * rho + 1)
            check(f"B.H-lead j={j}", v2(slot / (Ap * d * v)) == 0)

    # --- C. corrected (I): recentered chart ---
    g0 = F(A * v, d)
    q = [g0 + h, g0 - h, g0 + v + h, g0 + v - h]
    M = [F(A, s), F(-A, s), F(-Ap, s), F(Ap, s)]
    # C1: the four exact pole-shift identities
    check("C1.q2^2-q1^2", q[1] ** 2 - q[0] ** 2 == -2 * A * v * s)
    check("C1.q4^2-q3^2", q[3] ** 2 - q[2] ** 2 == -2 * Ap * v * s)
    check("C1.q4^2-q1^2", q[3] ** 2 - q[0] ** 2 == F(v * (v - s * d) * (A + Ap), d))
    check("C1.q3^2-q2^2", q[2] ** 2 - q[1] ** 2 == F(v * (v + s * d) * (A + Ap), d))
    check("C1.depth-cross", v2(q[3] ** 2 - q[0] ** 2) == rho + 2 + w2)
    check("C1.depth-within", v2(q[1] ** 2 - q[0] ** 2) == rho + w + 2)
    for qi in q:
        check("C1.v2(q^2)=2", v2(qi * qi) == 2)
    # C2: exact (A+A')-factorization N = (A+A')G at random y
    for _ in range(20):
        y = F(random.randrange(-10**5, 10**5) * 2 + 1, 2 * random.randrange(1, 10**3) + 1)
        X = [y - qi ** 2 for qi in q]
        if 0 in X:
            continue
        N = A * A * X[2] * X[3] - Ap * Ap * X[0] * X[1]
        G = (-d * X[0] * X[1]
             - F(A * A * v, d) * ((v + s * d) * X[0] + (v - s * d) * X[1])
             + F(A * A * v * v, d * d) * (v * v - s * s * d * d) * (A + Ap))
        check("C2.N=(A+A')G", N == (A + Ap) * G)
        # C2b: piece decomposition equals psi~' at y
        psit = sum(Mi / (y - qi ** 2) for Mi, qi in zip(M, q)) / 2
        P1 = -F(d, 1) / (X[2] * X[3])
        P2 = -F(A * A * v, d) * (F(v + s * d, 1) / (X[1] * X[2] * X[3]) + F(v - s * d, 1) / (X[0] * X[2] * X[3]))
        P3 = F(A * A * v * v, d * d) * (v * v - s * s * d * d) * (A + Ap) / (X[0] * X[1] * X[2] * X[3])
        check("C2b.pieces", psit == v * (A + Ap) * (P1 + P2 + P3))
    # C3: rows -- pair sub-rows, sum row, Piece1 lead, correction depth
    for y0 in CENTERS_HI:
        u = [1 / (F(y0) - qi ** 2) for qi in q]
        for j in range(1, JMAX + 1):
            sA = F((-1) ** (j - 1), 2 * j) * (M[0] * u[0] ** j + M[1] * u[1] ** j)
            sB = F((-1) ** (j - 1), 2 * j) * (M[2] * u[2] ** j + M[3] * u[3] ** j)
            tot = sA + sB
            check(f"C3.pairA j={j}", v2(sA) == rho + 1 and v2(sA / (A * A * v)) == 0)
            check(f"C3.pairA' j={j}", v2(sB) == rho + 1 and v2(sB / (Ap * Ap * v)) == 0)
            check(f"C3.sum-flat j={j}", v2(tot) == 2 * rho + 1 + w2)
            # Piece1 contribution (exact) and its depth; residual = Piece2+Piece3 bound
            P1slot = F((-1) ** j * (A + Ap) * d, 2 * j * Ap * s) * (u[2] ** j - u[3] ** j)
            check(f"C3.P1-depth j={j}", v2(P1slot) == 2 * rho + 1 + w2)
            resid = tot - P1slot
            if resid != 0:
                check(f"C3.corr-depth j={j}",
                      v2(resid) >= 2 * rho + 3 + w2 + v2int(j + 1))
    # --- D. (K): branch sigma-row via sqrt composition ---
    KMAX = 8
    for y0i in SQ_CENTERS:
        y0 = F(y0i)
        c0 = int(round(y0i ** 0.5))
        assert c0 * c0 == y0i and c0 % 2 == 1
        uO, uP, uM = 1 / (y0 - Om), 1 / (y0 - pP), 1 / (y0 - pM)
        r = [F((-1) ** m, 1) * (A * d * uO ** (m + 1)
             - F(Ap, s) * ((v + h) * uP ** (m + 1) - (v - h) * uM ** (m + 1)))
             for m in range(KMAX + 1)]
        for m in range(KMAX + 1):
            check(f"D.r_m-flat m={m}", v2(r[m]) == 2 * rho)
        check("D.r0-lead", v2(r[0] / (d * d)) == 0)
        # sqrt-series factor: (1/(2 c0)) * C(-1/2,i) y0^-i
        sq = [F(1, 2 * c0) * F((-1) ** i * comb(2 * i, i), 4 ** i) * y0 ** (-i) for i in range(KMAX + 1)]
        for i in range(1, KMAX + 1):
            check(f"D.kummer i={i}", v2(sq[i]) == s2(i) - 2 * i - 1)
        for k in range(0, KMAX):
            conv = sum(r[m] * sq[k - m] for m in range(k + 1))
            slot = conv / (k + 1)
            kap = k + 1
            check(f"D.K-law kappa={kap}", v2(slot) == 2 * rho + s2(kap) - 2 * kap)

# --- E. w2-parity theorem sweep ---
cnt = 0
for A in range(1, 3000, 2):
    for d in (2, 4, 6, 8, 10, 12, 16, 24, 32, 64):
        Ap = A + d
        rho, w2 = v2int(d), v2int(A + Ap)
        check("E.w2-thm", (w2 >= 2) == (rho == 1))
        cnt += 1
print(f"w2-parity sweep: {cnt} pairs")

print("=" * 60)
if FAIL:
    print(f"SUMMARY: {len(FAIL)} FAILURES")
    for f in set(FAIL):
        print(" ", f)
else:
    print("SUMMARY: ALL PASS (0 failures)")
