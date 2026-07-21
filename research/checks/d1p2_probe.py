#!/usr/bin/env python3
# Probe for FABLE_D1_PART2: corrected (I) law correction hierarchy in the deep-w2 regime.
# Recentered chart: c' = c + g0, g0 = A*v/d; descended phase (1/2) sum_i M_i L(y' - q_i^2),
# q = (g0+h, g0-h, g0+v+h, g0+v-h), M = (A/s, -A/s, -A'/s, A'/s).
# slot_j = (-1)^(j-1) (1/(2j)) sum_i M_i u_i^j,  u_i = 1/(y0 - q_i^2).
from fractions import Fraction as F

def v2(x):
    if isinstance(x, F):
        if x == 0: return None
        return v2int(x.numerator) - v2int(x.denominator)
    if x == 0: return None
    return v2int(x)

def v2int(n):
    n = abs(n); k = 0
    while n % 2 == 0: n //= 2; k += 1
    return k

def rows(A, Ap, v, s, centers, jmax=8):
    d = Ap - A
    rho = v2int(d)
    w = v2int(s)
    w2 = v2int(A + Ap)
    g0 = F(A * v, d)
    h = F(s * d, 2)
    q = [g0 + h, g0 - h, g0 + v + h, g0 + v - h]
    M = [F(A, s), F(-A, s), F(-Ap, s), F(Ap, s)]
    print(f"germ A={A} A'={Ap} v={v} s={s}: rho={rho} w={w} w2={w2}; predicted flat 2rho+1+w2={2*rho+1+w2}")
    for y0 in centers:
        u = [1 / (F(y0) - qi * qi) for qi in q]
        row = []
        for j in range(1, jmax + 1):
            slot = F(0)
            for Mi, ui in zip(M, u):
                slot += Mi * ui ** j
            slot *= F((-1) ** (j - 1), 2 * j)
            row.append(v2(slot))
        # pair sub-rows
        prA = []; prAp = []
        for j in range(1, jmax + 1):
            sA = F((-1)**(j-1),2*j) * (M[0]*u[0]**j + M[1]*u[1]**j)
            sB = F((-1)**(j-1),2*j) * (M[2]*u[2]**j + M[3]*u[3]**j)
            prA.append(v2(sA)); prAp.append(v2(sB))
        print(f"  y0={y0}: sum row {row}  A-pair {prA}  A'-pair {prAp}")

# deep-w2 germs (rho=1 forced by w2>=2), small s to stress the T-block bound
for (A, Ap, v, s) in [(2047, 2049, 4, 8), (1023, 1025, 4, 8), (255, 257, 4, 8),
                      (239, 241, 4, 8), (2047, 2049, 12, 8), (2047, 2049, 4, 24)]:
    rows(A, Ap, v, s, [1, 9, 17, 25, 4097, 2**14 + 1])
    print()
