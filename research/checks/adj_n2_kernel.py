# adj_n2_kernel.py -- ADJUDICATOR's new check (FABLE_D1_VERDICT §1b).
# Purpose: close the refuter's self-declared weakest step ("my R-1 rests on a
# presentation-independence argument, not a computation of the n=2 kernel's own sum")
# by COMPUTING the n=2 kernel's completed sum and comparing it with T_N.
#
# Phi   (n=1, log level)      = A F(a)  - A' F(a-v),   F  = (1/s)[L(a)-L(a+sd)], F' = m_s
# Phi2  (n=2, B3 danger height) = A F2(a) - A' F2(a-v),  F2' = F  (one y/a-integration up)
# Closed form used:  F2(x) = -(x/s) log(1+sd/x) - d L(x+sd)     [F2' = F, checked 2 ways]
# Series form used as independent route:  F2 = -d L(x) + sum_{k>=2} c_k x^{1-k}/(k-1),
#   c_k = (-1)^{k+1} s^{k-1} d^k / k   (so that F = -sum c_k x^{-k}).
# The two antiderivatives may differ by a CONSTANT only (both primitives of F);
# a constant shifts Phi2 by -d*const = global phase, harmless for zero/nonzero and v_lambda.
#
# Findings reported:  (1) is T2_N equal to T_N as an element of Z[zeta]? (they are different
# functions -- the sums should differ);  (2) T2's xi=0 value and selection behaviour vs T's
# (T: exact zero at xi=0, selection coset of -Phi' with plateau 97/16 etc.);
# (3) lambda-digits of T2 on its own stationary classes (xi = -Phi2' = -Phi values).
import sys
sys.path.insert(0, '.')
from refut_opsum import v2int, F_val, Phi, T_sum, lam_val, digits
from fractions import Fraction

def log1p_val(t, W):
    # log(1+t) mod 2^W for v2(t) >= 3, exact integer arithmetic
    modW = 1 << (W + 8)
    tot = 0
    tk = t % modW
    k = 1
    vt = v2int(t) if t else W
    while k * vt - (k.bit_length()) < W + 2:
        tv = v2int(k)
        odd = k >> tv
        term = (tk >> tv) * pow(odd, -1, modW) % modW if tv else tk * pow(odd, -1, modW) % modW
        # careful: tk has v2 >= k*vt >= tv, so shifting the residue is exact mod 2^{W+8-tv}
        if k % 2 == 1: tot = (tot + term) % modW
        else: tot = (tot - term) % modW
        k += 1
        tk = tk * (t % modW) % modW
    return tot % (1 << W)

def L_val(x, W):
    # L(x) = (1/2) log(x^2) for odd x, mod 2^W
    u = (x * x - 1) % (1 << (W + 9))
    lg = log1p_val(u, W + 1)
    assert lg % 2 == 0
    return (lg // 2) % (1 << W)

def F2_closed(x, d, s, W):
    # F2(x) = -(x/s) log(1+sd/x) - d L(x+sd)   mod 2^W  (s = 2^w * odd allowed)
    w = v2int(s); sodd = s >> w
    modW = 1 << (W + w + 4)
    xinv = pow(x % modW, -1, modW)
    lg = log1p_val(s * d % modW * xinv % modW, W + w + 2)   # v2 >= w+rho >= 4
    t1 = x % modW * lg % modW
    assert v2int(t1) >= w or t1 == 0
    t1 = (t1 >> w) * pow(sodd, -1, 1 << W) % (1 << W)
    t2 = d * L_val((x + s * d) % (1 << (W + 9)), W) % (1 << W)
    return (-t1 - t2) % (1 << W)

def F2_series(x, d, s, W):
    # independent route: -d L(x) + sum_{k>=2} c_k x^{1-k}/(k-1)
    modW = 1 << (W + 8)
    rho = v2int(d); w = v2int(s)
    tot = (-d * L_val(x, W)) % (1 << W)
    xinv = pow(x % modW, -1, modW)
    k = 2
    while (k - 1) * w + k * rho - k.bit_length() - (k - 1).bit_length() < W + 2:
        num = s ** (k - 1) * d ** k
        den = k * (k - 1)
        tv = v2int(den)
        odd = den >> tv
        assert v2int(num) >= tv
        term = (num >> tv) % modW * pow(xinv, k - 1, modW) % modW * pow(odd, -1, modW) % modW
        if k % 2 == 0: term = (-term) % modW   # c_k = (-1)^{k+1} s^{k-1} d^k / k
        tot = (tot + term) % (1 << W)
        k += 1
    return tot % (1 << W)

def Phi2(a, A, Ap, v, s, N, W=None):
    if W is None: W = N
    d = Ap - A
    modW = 1 << (W + 9)
    return (A * F2_closed(a % modW, d, s, W) - Ap * F2_closed((a - v) % modW, d, s, W)) % (1 << W)

def T2_sum(A, Ap, v, s, N, xi):
    mod = 1 << N; m = mod >> 1
    coeff = [0] * m
    for a in range(1, mod, 2):
        e = (Phi2(a, A, Ap, v, s, N) + xi * a) % mod
        if e < m: coeff[e] += 1
        else: coeff[e - m] -= 1
    return coeff

A, Ap, v, s = 243, 245, 4, 8
d = Ap - A

print("== sanity 0: the two antiderivative routes differ by a germ-uniform CONSTANT ==")
W = 20
consts = set()
for x in (1, 3, 5, 9, 17, 251, 1023, 4097, 12345, 99999):
    c = (F2_closed(x, d, s, W) - F2_series(x, d, s, W)) % (1 << W)
    consts.add(c)
print("  distinct differences over 10 points:", len(consts), "(1 = both are primitives of the same F)")

print("== sanity 1: F2' = F by symmetric finite difference at high precision ==")
# (F2(x+h)-F2(x-h))/(2h) ≡ F(x) mod 2^(W-...) for h = 2^12, W = 30
Wp = 30; h = 1 << 12
ok = True
for x in (1, 5, 251, 1023):
    lhs = (F2_closed(x + h, d, s, Wp) - F2_closed(x - h, d, s, Wp)) % (1 << Wp)
    # divide by 2h exactly
    assert v2int(lhs) >= 13 or lhs == 0
    lhs = (lhs >> 13) % (1 << (Wp - 14))
    rhs = F_val(x, A, d, s, Wp - 14) % (1 << (Wp - 14))
    # F2(x+h)-F2(x-h) = 2h F(x) + 2 h^3 F''(x)/6 + ...; error v2 >= 3*12 - small
    if (lhs - rhs) % (1 << (Wp - 16)) != 0: ok = False
print("  F2' == F (mod 2^14, 4 points):", ok)

print("== sanity 2: Phi2 mod 2^N is well-defined on residues mod 2^N ==")
N = 9
ok = True
import random
random.seed(7)
for _ in range(20):
    a = random.randrange(1, 1 << N, 2); t = random.randrange(1, 512)
    if (Phi2(a, A, Ap, v, s, N, W=N+14) - Phi2(a + (t << N), A, Ap, v, s, N, W=N+14)) % (1 << N) != 0:
        ok = False
print("  residue-invariance (20 random lifts):", ok)

for N in (9, 10):
    print(f"== G1 (243,245,4)@8, N={N}: the n=2 kernel's OWN completed sum vs T_N ==")
    mod = 1 << N
    # (1) same xi, both sums: are they the same element of Z[zeta]?
    for xi in (0, 20):
        c1 = T_sum(A, Ap, v, s, N, xi)
        c2 = T2_sum(A, Ap, v, s, N, xi)
        same = (c1 == c2)
        v1, z1 = lam_val(c1); v2_, z2 = lam_val(c2)
        d1 = 'ZERO' if z1 else digits(v1, N)
        d2 = 'ZERO' if z2 else digits(v2_, N)
        print(f"  xi={xi}: T_N {d1} | T2_N {d2} | identical elements of Z[zeta]: {same}")
    # (2) T2's own stationary classes: xi = -Phi2' = -Phi values
    img = sorted({(-Phi(a, A, Ap, v, s, N)) % mod for a in range(1, mod, 2)})
    print(f"  image of -Phi (T2's own stationary classes): {len(img)} classes; sample {img[:4]}")
    seen = {}
    for xi in img[:6] + [(img[0] + (1 << j)) % mod for j in (0, 1, 2, 3, 4, 5)]:
        c2 = T2_sum(A, Ap, v, s, N, xi)
        v2_, z2 = lam_val(c2)
        seen[xi] = 'ZERO' if z2 else digits(v2_, N)
    print("  T2 lambda-digits over its own classes / perturbations:")
    for xi, dg in seen.items(): print(f"    xi={xi}: {dg}")
print("done")
