#!/usr/bin/env python3
"""R3 T1-LEDGER check: ball-wise normal form of the tied block in the two candidate charts.

Chart objects (all exact rationals with odd denominators; v2 well-defined):
  Tail/model germ  H2:  H^{[1]}(c)=c^2/(1+4c); H^{[2]}(c)=(c+2c^2)/(1+4c)^2;
                        H^{[j]}(c)=(-4)^{j-3}/(j(1+4c)^j)  (j>=3)
  Full Postnikov log l: l^{[j]}(c)=(-1)^{j+1} 4^{j-1}/(j(1+4c)^j)  (j>=1)
  (identity: l^{[j]} = 16*H^{[j]} for j>=3; l - 16*H2 = x - 2x^2, the k<=2 legs)

Pair coefficients at ball center x0, resonant stratum d=A'-A=2^rho*delta (delta odd),
v=2^{rho+1}*eta (eta odd):
  a_j(x0) = A*G^{[j]}(x0) - A'*G^{[j]}(x0-v),  G in {H2, l}.

CLAIMS TO VERIFY (exact, fail-closed):
 C1 (tail, j>=3):   v2(a_j) = rho + 2(j-3) - v2(j)  EXACTLY, for ALL centers (any e=v2(x0))
                    => per-ball LOG ledger, quintic gap v2(a5)-v2(a4) = 4, unit cubic+quartic after /2^rho.
 C2 (tail, j=2):    v2(q_loc) = rho   (e=0);  = rho+1 (e>=2);  >= rho+2 (e=1, forced parity cancellation).
 C3 (full, all j):  v2(a_j^full) = rho + 2(j-1) - v2(j)  ( = rho + w_j - 2 )  UNIFORMLY in x0.
                    In particular v2(a2^full) = rho+1 uniformly (incl. e=0,1).
 C4 (leg algebra):  a2^full = 2d + 16*q_loc  exactly.
 C5 (a1 full):      v2(a1^full) = rho uniformly.
"""
from fractions import Fraction
import random

def v2_int(n):
    n = abs(n)
    if n == 0: return None  # +infinity
    k = 0
    while n % 2 == 0:
        n //= 2; k += 1
    return k

def v2(fr):
    if fr == 0: return None
    return v2_int(fr.numerator) - v2_int(fr.denominator)

def H(j, c):
    c = Fraction(c)
    if j == 1: return c*c/(1+4*c)
    if j == 2: return (c + 2*c*c)/(1+4*c)**2
    return Fraction((-4)**(j-3), j) / (1+4*c)**j

def l(j, c):
    c = Fraction(c)
    return Fraction((-1)**(j+1) * 4**(j-1), j) / (1+4*c)**j

def pair(G, j, A, Ap, v, x0):
    return A*G(j, x0) - Ap*G(j, x0 - v)

random.seed(12345)
fails = []
germs = []
for rho in (1, 2, 3):
    for _ in range(6):
        A = 2*random.randrange(1, 1 << 12) + 1
        delta = 2*random.randrange(0, 1 << 10) + 1
        eta = 2*random.randrange(0, 1 << 10) + 1
        Ap = A + (1 << rho)*delta
        v = (1 << (rho+1))*eta
        germs.append((A, Ap, v, rho))

def centers(v):
    out = []
    for e in range(0, 6):
        for _ in range(6):
            x1 = 2*random.randrange(1, 1 << 12) + 1   # odd
            out.append(((x1 << e) if e > 0 else x1, e))
    return out

n_checks = 0
for (A, Ap, v, rho) in germs:
    d = Ap - A
    for (x0, e) in centers(v):
        # C1: tail ledger j=3..8
        for j in range(3, 9):
            a = pair(H, j, A, Ap, v, x0)
            want = rho + 2*(j-3) - v2_int(j)
            got = v2(a)
            n_checks += 1
            if got != want:
                fails.append(("C1", A, Ap, v, rho, x0, e, j, got, want))
        # C2: q_loc law
        q = pair(H, 2, A, Ap, v, x0)
        gq = v2(q); n_checks += 1
        if e == 0:
            ok = (gq == rho)
        elif e == 1:
            ok = (gq is None) or (gq >= rho + 2)
        else:
            ok = (gq == rho + 1)
        if not ok:
            fails.append(("C2", A, Ap, v, rho, x0, e, 2, gq, "law"))
        # C3: full-chart ledger j=1..8
        for j in range(1, 9):
            af = pair(l, j, A, Ap, v, x0)
            want = rho + 2*(j-1) - v2_int(j)
            got = v2(af)
            n_checks += 1
            if got != want:
                fails.append(("C3", A, Ap, v, rho, x0, e, j, got, want))
        # C4: leg algebra
        af2 = pair(l, 2, A, Ap, v, x0)
        n_checks += 1
        if af2 != 2*d + 16*q:
            fails.append(("C4", A, Ap, v, rho, x0, e, 2, "identity", "fail"))

print(f"germs: {len(germs)}, total checks: {n_checks}, FAILURES: {len(fails)}")
for f in fails[:20]:
    print("FAIL:", f)

# Also: the F3 witness germ exactly (A,A',v)=(243,245,4), rho=1 — spot table
A, Ap, v, rho = 243, 245, 4, 1
d = Ap - A
print("\nwitness germ (243,245,4) rho=1:")
for x0 in (1, 2, 3, 4, 6, 8, 12, 16, 5, 7):
    e = v2_int(x0)
    row = [v2(pair(H, j, A, Ap, v, x0)) for j in (1, 2, 3, 4, 5)]
    rowf = [v2(pair(l, j, A, Ap, v, x0)) for j in (1, 2, 3, 4, 5)]
    print(f" x0={x0:3d} e={e}: tail v2(a1..a5)={row}   full v2(a1..a5)={rowf}")
