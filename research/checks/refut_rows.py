# refut_rows.py -- ADVERSARIAL REFUTER independent recomputation of the (H), (I), (K) row laws
# (FABLE_D1_PART2), exact Fractions only, code written from the theorem STATEMENTS.
from fractions import Fraction as F

def v2(x):
    if isinstance(x, F):
        if x == 0: return None
        return v2(x.numerator) - v2(x.denominator)
    if x == 0: return None
    n, k = abs(x), 0
    while n % 2 == 0: n //= 2; k += 1
    return k

def s2(n):
    return bin(n).count('1')

# germs: (A, Aprime, v, s)  -- resonant: v2(d)=rho, v2(v)=rho+1, w=v2(s)>=3
GERMS = [
    (243, 245, 4, 8),      # rho=1 witness
    (241, 245, 8, 8),      # rho=2
    (237, 245, 16, 8),     # rho=3
    (1017, 1023, 20, 8),   # rho=1 delta=3 eta=5
    (101, 113, 24, 16),    # rho=2 delta=3 eta=3
    (239, 241, 4, 8),      # w2=5 adversarial
    (255, 257, 4, 8),      # w2=9
    (1023, 1025, 4, 8),    # w2=11
    (2047, 2049, 4, 8),    # w2=12
    (509, 515, 12, 8),     # w2=10 delta=3 eta=3
    (243, 245, 4, 24),     # non-2-power s
    (211, 243, 64, 8),     # rho=5: d=32, v=64 ok (delta=1, eta=1)
    (179, 243, 128, 40),   # rho=6: d=64, v=128, s=40 non-2-power
]

CENTERS = [1, 9, 17, 25, 33, 65, 1+8*3, 1+8*5, 1+8*(2**10), 1+8*(3*2**7), 1+8*981735]

fails = 0
def chk(cond, msg):
    global fails
    if not cond:
        fails += 1
        print("FAIL:", msg)

print("=== (H): v2(slot_j psi_log) = 2rho+1, lead A'dv*unit; poles at 2rho+2 ===")
for (A, Ap, v, s) in GERMS:
    d = Ap - A; rho = v2(d); w = v2(s); w2 = v2(A+Ap)
    h = F(s*d, 2); pP = (v+h)**2; pM = (v-h)**2
    chk(v2(v) == rho+1, f"stratum v {A},{Ap}")
    chk(v2(pP) == 2*rho+2 and v2(pM) == 2*rho+2, f"(H) pole depth {A},{Ap}")
    chk(v2(pP-pM) == 2*rho+w+2, f"(H) pole sep {A},{Ap}")
    for y0 in CENTERS:
        uP = 1/F(y0 - pP); uM = 1/F(y0 - pM)
        for j in range(1, 9):
            if v2(j) >= 2*rho+w+2: continue
            slot = -F(Ap, 2*s) * F((-1)**(j-1), j) * (uP**j - uM**j)
            chk(v2(slot) == 2*rho+1, f"(H) row germ {A},{Ap},s={s} y0={y0} j={j}: {v2(slot)} != {2*rho+1}")
            lead = slot / (F(Ap)*d*v)
            chk(v2(lead) == 0, f"(H) lead germ {A},{Ap} y0={y0} j={j}")
print("  (H) done")

print("=== (I): recentered chart: sum rows flat 2rho+1+w2 (lead -(A+A')dv), pair rows flat rho+1, corrections >= 2rho+3+w2+v2(j+1) ===")
for (A, Ap, v, s) in GERMS:
    d = Ap - A; rho = v2(d); w = v2(s); w2 = v2(A+Ap)
    h = F(s*d, 2); g0 = F(A*v, d)
    q = [g0+h, g0-h, g0+v+h, g0+v-h]
    M = [F(A,s), -F(A,s), -F(Ap,s), F(Ap,s)]
    chk(all(v2(qi**2) == 2 for qi in q), f"(I) q^2 depth {A},{Ap}")
    for y0 in CENTERS:
        X = [F(y0) - qi**2 for qi in q]
        u = [1/x for x in X]
        # Piece1 slot for comparison: (1/j) * v(A+A') * (-d) * [z^{j-1}] 1/(X3 X4)
        for j in range(1, 9):
            if max(v2(j), v2(j+1)) >= rho+w+2: continue
            slot = sum(F((-1)**(j-1),1) * Mi * ui**j for Mi, ui in zip(M, u)) / (2*j)
            chk(v2(slot) == 2*rho+1+w2, f"(I) sum row {A},{Ap} y0={y0} j={j}: {v2(slot)} != {2*rho+1+w2}")
            lead = slot / (F(-(A+Ap))*d*v)
            chk(v2(lead) == 0, f"(I) lead {A},{Ap} y0={y0} j={j}")
            # pair sub-rows
            slotA = F((-1)**(j-1),1)*(M[0]*u[0]**j + M[1]*u[1]**j)/(2*j)
            slotB = F((-1)**(j-1),1)*(M[2]*u[2]**j + M[3]*u[3]**j)/(2*j)
            chk(v2(slotA) == rho+1, f"(I) A-pair {A},{Ap} y0={y0} j={j}")
            chk(v2(slotB) == rho+1, f"(I) A'-pair {A},{Ap} y0={y0} j={j}")
            chk(v2(slotA/(F(A*A)*v)) == 0, f"(I) A-pair lead {A},{Ap} y0={y0} j={j}")
            chk(v2(slotB/(F(Ap*Ap)*v)) == 0, f"(I) A'-pair lead {A},{Ap} y0={y0} j={j}")
            # Piece1 contribution and residual (correction stratum lower bound)
            c34 = F((-1)**(j-1),1)*(u[2]**j - u[3]**j)/(q[2]**2 - q[3]**2)  # [z^{j-1}] 1/(X3X4) ... via partial fractions
            piece1 = F(v*(A+Ap),1)*(-d)*c34 / j
            resid = slot - piece1
            if resid != 0:
                chk(v2(resid) >= 2*rho+3+w2+v2(j+1), f"(I) correction {A},{Ap} y0={y0} j={j}: {v2(resid)} < {2*rho+3+w2+v2(j+1)}")
print("  (I) done")

print("=== w2-parity theorem: w2>=2 <=> rho=1 ===")
for A in range(1, 2000, 2):
    for rho_ in (1,2,3,4):
        for delta in (1,3,5):
            d = 2**rho_*delta; Ap = A + d
            w2 = v2(A+Ap)
            chk((w2 >= 2) == (rho_ == 1), f"w2 parity A={A} d={d}")
print("  w2 theorem done")

print("=== (K): branch slots v2 = 2rho + s2(k) - 2k in the y-chart ===")
# independent implementation: r_m from partial fractions of R(y0+z);
# sqrt factor (1+z/y0)^(-1/2) by Fraction binomial; t_k = conv; slot_{k+1} = t_k/(2 c0 (k+1)),
# v2(slot) = v2(t_k) - 1 - v2(k+1) since c0 is an odd unit.
KMAX = 8
def binom_half_minus(i):
    # C(-1/2, i) as Fraction
    out = F(1)
    for t in range(i):
        out *= (F(-1,2) - t) / (t+1)
    return out

for (A, Ap, v, s) in GERMS:
    d = Ap - A; rho = v2(d); w = v2(s)
    h = F(s*d, 2); Om = h**2; pP = (v+h)**2; pM = (v-h)**2
    for y0 in [9, 25, 49, 81, 121, 169, 289, (1+8*17)**2]:
        # y0 must be an odd square (torsor center realized as c0^2) -- use odd squares
        uO = 1/(F(y0) - Om); uP = 1/(F(y0) - pP); uM = 1/(F(y0) - pM)
        r = []
        for m_ in range(KMAX+1):
            rm = F((-1)**m_,1) * (A*d*uO**(m_+1) - F(Ap,s)*((v+h)*uP**(m_+1) - (v-h)*uM**(m_+1)))
            r.append(rm)
            chk(v2(rm) == 2*rho, f"(K) r_m flat {A},{Ap} y0={y0} m={m_}: {v2(rm)}")
        chk(v2(r[0]/(d*d)) == 0, f"(K) r0 unit {A},{Ap} y0={y0}")
        # convolution with binomial series in z/y0
        for k in range(0, KMAX):
            t_k = sum(r[m_] * binom_half_minus(i) * F(1, y0)**i for i in range(k+1) for m_ in [k-i])
            kap = k+1
            val = v2(t_k) - 1 - v2(kap)
            chk(val == 2*rho + s2(kap) - 2*kap, f"(K) slot {A},{Ap} y0={y0} kappa={kap}: {val} != {2*rho+s2(kap)-2*kap}")
print("  (K) done")

print("TOTAL FAILURES:", fails)
