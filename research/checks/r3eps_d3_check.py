# r3eps_d3_check.py — exact-Fraction verification of the D3 (no-double-spend) chart derivation
# for the epsilon-bit (FABLE_R3_LEDGER §5(1), route D3). All checks exact 2-adic.
from fractions import Fraction as F

def v2(q):
    if q == 0:
        return None  # infinite
    n, d = q.numerator, q.denominator
    v = 0
    while n % 2 == 0:
        n //= 2; v += 1
    while d % 2 == 0:
        d //= 2; v -= 1
    return v

def v2i(n):
    v = 0
    while n % 2 == 0:
        n //= 2; v += 1
    return v

def ell_j(c, j):
    # ell^{[j]}(c) = (-1)^{j+1} 4^{j-1} / ( j (1+4c)^j )   (full Postnikov log, ell = (1/4)log(1+4x))
    return F((-1)**(j+1) * 4**(j-1), 1) / (F(j) * F(1+4*c)**j)

def H2_j(c, j):
    # tail germ H2 Hasse coefficients (P1 §0, s=2)
    if j == 1:
        return F(c*c, 1) / F(1+4*c)
    if j == 2:
        return F(c + 2*c*c, 1) / F(1+4*c)**2
    return F((-4)**(j-3), 1) / (F(j) * F(1+4*c)**j)

germs = []
for (A, Ap) in [(243,245),(1,3),(5,7),(3,5),(7,11),(17,21),(5,13),(11,19),(3,35),(7,39)]:
    d = Ap - A
    rho = v2i(d)
    for eta in (1,3):
        germs.append((A, Ap, d, rho, 2**(rho+1)*eta))

centers = list(range(0,10))
KMAX = 6
nchk = 0; fails = []

for (A, Ap, d, rho, v) in germs:
    Sig = A + Ap
    vS = v2i(Sig)
    # rho=1 forces v2(Sig)>=2 ; rho>=2 forces v2(Sig)=1
    if rho == 1:
        nchk += 1
        if not vS >= 2: fails.append(("Sig-parity", A, Ap))
    else:
        nchk += 1
        if not vS == 1: fails.append(("Sig-parity", A, Ap))
    for x0 in centers:
        X0 = 1 + 4*x0
        C0 = X0 - 2*v          # odd always
        W  = 2*v               # v2 = rho+2
        u  = F(X0 * (X0 - 4*v))  # = C0^2 - W^2, odd unit
        nchk += 1
        if F(C0*C0 - W*W) != u: fails.append(("u-identity", A, Ap, x0))
        # --- C1: polarization split, coefficientwise, k=1..KMAX
        for k in range(1, KMAX+1):
            lk0 = ell_j(x0, k); lkv = ell_j(x0-v, k)
            afull = A*lk0 - Ap*lkv
            Dk = -F(d,2)*(lk0 + lkv)
            Sk =  F(Sig,2)*(lk0 - lkv)
            nchk += 1
            if Dk + Sk != afull: fails.append(("C1-split", A, Ap, x0, k))
            # --- C2: exact rows
            nchk += 1
            if v2(Dk) != rho + 2*(k-1) - v2i(k): fails.append(("C2-Dk", A, Ap, x0, k, v2(Dk)))
            nchk += 1
            if v2(Sk) != rho + vS + 2*k: fails.append(("C2-Sk", A, Ap, x0, k, v2(Sk)))
        # --- C3: y-chart rows and fold transport
        # b_j = -(d/8) (-1)^{j-1} / (j u^j)
        b = {j: -F(d,8)*F((-1)**(j-1),1)/(F(j)*u**j) for j in range(1, KMAX+1)}
        for j in range(1, KMAX+1):
            nchk += 1
            if v2(b[j]) != rho - 3 - v2i(j): fails.append(("C3-bj", A, Ap, x0, j, v2(b[j])))
            # normalized y-ball rows: v2(b_j (8C0)^j) = rho + 3(j-1) - v2(j)
            nchk += 1
            if v2(b[j]*F(8*C0)**j) != rho + 3*(j-1) - v2i(j):
                fails.append(("C3-ynorm", A, Ap, x0, j))
        D1 = -F(d,2)*(ell_j(x0,1) + ell_j(x0-v,1))
        D2 = -F(d,2)*(ell_j(x0,2) + ell_j(x0-v,2))
        lam_y = 8*C0*b[1]
        nchk += 1
        if lam_y != D1: fails.append(("C3-lam=D1", A, Ap, x0))
        nchk += 1
        if 16*b[1] + 64*C0*C0*b[2] != D2: fails.append(("C3-D2-decomp", A, Ap, x0))
        nchk += 1
        if v2(16*b[1]) != rho + 1: fails.append(("C3-shallow", A, Ap, x0))
        nchk += 1
        if v2(64*C0*C0*b[2]) != rho + 2: fails.append(("C3-curv", A, Ap, x0))
        # --- C4: no-double-spend content identity: v2(y-curvature) = 1 + v2(v)
        nchk += 1
        if v2(64*C0*C0*b[2]) != 1 + v2i(v): fails.append(("C4-content", A, Ap, x0))
        # --- C5: a2_full - 2d = 16 q_loc  (R3.4 leg identity, reverified)
        a2full = A*ell_j(x0,2) - Ap*ell_j(x0-v,2)
        qloc = A*H2_j(x0,2) - Ap*H2_j(x0-v,2)
        nchk += 1
        if a2full - 2*d != 16*qloc: fails.append(("C5-leg-id", A, Ap, x0))
        # --- C6: ell^{[j]} = 16 H2^{[j]} for j>=3
        for j in range(3, KMAX+1):
            nchk += 1
            if ell_j(x0, j) != 16*H2_j(x0, j): fails.append(("C6-tail", A, Ap, x0, j))
        # --- C3b: full z-expansion of phi_d vs pullback through y (k=1..4)
        # phi_d z-row k:  -(d/8) (-1)^{k-1} (4^k/k) [ (C0-W)^{-k} + (C0+W)^{-k} ]
        # pullback:      sum_j b_j * [z^k] (8 C0 z + 16 z^2)^j
        from math import comb
        for k in range(1, 5):
            direct = -F(d,8)*F((-1)**(k-1),1)*F(4**k, k) * (F(1,(C0-W)**k) + F(1,(C0+W)**k))
            pull = F(0)
            for j in range(1, k+1):
                m = k - j              # number of z^2 picks
                if m <= j:
                    pull += b[j] * comb(j, m) * F(8*C0)**(j-m) * F(16)**m
            nchk += 1
            if direct != pull: fails.append(("C3b-pullback", A, Ap, x0, k))
            nchk += 1
            if direct != -F(d,2)*(ell_j(x0,k) + ell_j(x0-v,k)): fails.append(("C3b-Dk", A, Ap, x0, k))

# --- C7: full-object fiber checks (Hasse selection) on the complete sum, one germ, N=13
N = 13
A, Ap, d, rho, v = 243, 245, 2, 1, 4
Sig = A + Ap
KTR = N//2 + 8
def ell_val(x):
    # truncated ell(x) as exact Fraction, error depth >= 2(KTR)-v2 >= N+8
    s = F(0)
    for k in range(1, KTR+1):
        s += F((-1)**(k+1)*4**(k-1), 1) * F(x)**k / F(k)
    return s
Q2 = 2**(N-1)
import random
random.seed(7)
for x in random.sample(range(2**N), 40):
    Phi_a = A*ell_val(x)        - Ap*ell_val(x-v)
    Phi_b = A*ell_val(x+Q2)     - Ap*ell_val(x+Q2-v)
    dPhi  = Phi_b - Phi_a
    nchk += 1
    if not (v2(dPhi) is None or v2(dPhi) >= N-1+rho):
        fails.append(("C7-fiber", x, v2(dPhi)))
    phid_a = -F(d,2)*(ell_val(x)+ell_val(x-v))
    phid_b = -F(d,2)*(ell_val(x+Q2)+ell_val(x+Q2-v))
    nchk += 1
    if not (v2(phid_b-phid_a) is None or v2(phid_b-phid_a) >= N-1+rho):
        fails.append(("C7-phid-fiber", x))
    # pointwise derivative identity  Phi' = -(dC + 2v*Sig)/(C^2 - W^2)
    X = 1+4*x; C = X-2*v; W = 2*v
    lhs = F(A,X) - F(Ap, X-4*v)
    rhs = -F(d*C + 2*v*Sig, C*C - W*W)
    nchk += 1
    if lhs != rhs: fails.append(("C7-deriv", x))

print("germs:", len(germs), " centers:", len(centers), " total checks:", nchk)
print("FAILURES:", len(fails))
for f in fails[:20]:
    print("  ", f)
