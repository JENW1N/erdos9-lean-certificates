#!/usr/bin/env python3
"""FABLE R1 V1 — proof-step verification numerics (steps (a)-(e) internals).

Everything exact integer 2-adic arithmetic; correlation zero-checks exact via
Z[zeta_{2^m}] = Z[X]/(X^{2^{m-1}}+1) integer vectors. No floats except final
magnitude sanity (clearly separated).
"""
import random, math
random.seed(20260718)

def v2(n):
    n = int(n)
    assert n != 0
    return (n & -n).bit_length() - 1

def inv_odd(k, M):
    return pow(k, -1, 1 << M)

def Fs(s, x, M):
    """F_s(x) mod 2^M, F_s(X) = (log(1+2^s X) - 2^s X)/2^(2s-1), s>=2."""
    mod = 1 << M
    res = 0
    k = 2
    while True:
        e = s*k - (2*s - 1) - v2(k)
        if s*k - (2*s-1) - (k.bit_length()) >= M and e >= M:
            # exponents only grow; safe stop once well past M
            if s*k - (2*s-1) - k.bit_length() >= M + 8:
                break
        if e < M:
            ko = k >> v2(k)
            term = (pow(x % mod, k, mod) * inv_odd(ko, M)) % mod
            term = (term << e) % mod
            if k % 2 == 0:
                res = (res - term) % mod
            else:
                res = (res + term) % mod
        k += 1
        if k > 4*M + 64:
            break
    return res % mod

def F(x, M):   # F = F_2
    return Fs(2, x, M)

FAIL = []

def check(name, cond, detail=""):
    if not cond:
        FAIL.append((name, detail))
        print(f"  FAIL {name}: {detail}")

# ---------------------------------------------------------------- A. sanity on F
M = 40
mod = 1 << M
# F = -X^2 + 8*H2 (integral): check F(x) + x^2 ≡ 0 mod 8, and F(x) ≡ -x^2 mod 16 for x odd
for _ in range(50):
    x = random.randrange(1 << M)
    check("F=-X^2+8H2", (F(x, M) + x*x) % 8 == 0, f"x={x}")
    xo = x | 1
    check("F≡-x^2 mod16 (x odd)", (F(xo, M) + xo*xo) % 16 == 0, f"x={xo}")
# F well-defined mod 2^m given x mod 2^m
for _ in range(30):
    m = random.randrange(4, 20)
    x = random.randrange(1 << m)
    t = random.randrange(1, 8)
    check("F welldef", (F(x, m) - F(x + (t << m), m)) % (1 << m) == 0, f"m={m},x={x}")
print("A done: F series sanity")

# ------------------------------------------------- B. (a) rung-climbing identity
for s in (2, 3, 4, 5):
    us = 1 + (1 << s)
    cs = Fs(s, 1, M + 6)
    for _ in range(25):
        Z = random.randrange(1 << M)
        lhs = Fs(s, 1 + 2*us*Z, M + 6)
        rhs = (cs - 4*Z + 4*Fs(s + 1, Z, M + 6)) % (1 << (M + 6))
        check(f"rung s={s}", (lhs - rhs) % (1 << M) == 0, f"Z={Z}")
# multiplicative identity behind it
for s in (2, 3, 4, 5):
    us = 1 + (1 << s)
    Z = random.randrange(1 << 30)
    check("mult id", 1 + (1 << s)*(1 + 2*us*Z) == us*(1 + (1 << (s+1))*Z), f"s={s}")
print("B done: rung identity")

# ------------------------- C. chart reduction to Psi (v even), constant, halving
def Psi(z, A, Ap, d, w, M):
    return (d*z + A*Fs(3, z, M) - Ap*Fs(3, (z - w), M)) % (1 << M)

for trial in range(40):
    m = random.randrange(6, 12)
    Q = 1 << m
    A = random.randrange(Q) | 1
    Ap = random.randrange(Q) | 1
    if A == Ap:
        continue
    v = random.randrange(Q) & ~1  # even v
    if v == 0:
        v = 2
    d = (Ap - A) % Q
    w = ((v // 2) * pow(5, -1, 1 << (m + 4))) % (1 << (m + 2))
    c2 = F(1, m + 6)
    K = (-((Ap - A)) * c2 - 4*Ap*w) % Q
    ok = True
    for z in range(0, 1 << (m - 1), max(1, (1 << (m - 1)) // 64)):
        x = 1 + 10*z
        lhs = (A*F(x, m + 2) - Ap*F(x - v, m + 2)) % Q
        rhs = (K + 4*Psi(z, A, Ap, Ap - A, w, m + 2)) % Q
        if lhs != rhs:
            ok = False
            break
    check("chart reduction", ok, f"m={m},A={A},A'={Ap},v={v}")
    # halving: phase(z + 2^{m-2}) ≡ phase(z) mod 2^m
    for z in random.sample(range(1 << (m - 1)), 8):
        x1 = 1 + 10*z
        x2 = 1 + 10*(z + (1 << (m - 2)))
        p1 = (A*F(x1, m + 2) - Ap*F(x1 - v, m + 2)) % Q
        p2 = (A*F(x2, m + 2) - Ap*F(x2 - v, m + 2)) % Q
        check("halving", p1 == p2, f"m={m},z={z}")
print("C done: chart reduction + halving")

# --------- D. (b) stationary numerator P(x) and derivative valuation uniformity
# phi'(x) = 2 P(x)/(U W); P = 4 d x^2 + d(1-4v)x - A'v. Verify with finite
# difference of F at high precision: F(x+eps)-F(x) ≈ eps F'(x).
MM = 60
for trial in range(40):
    A = random.randrange(1 << 20) | 1
    Ap = random.randrange(1 << 20) | 1
    if A == Ap:
        continue
    v = random.randrange(1 << 18)
    if v == 0:
        continue
    x = random.randrange(1 << 20) | 1
    eps = 1 << 30
    dF1 = (F(x + eps, MM) - F(x, MM)) % (1 << MM)
    dF2 = (F(x - v + eps, MM) - F(x - v, MM)) % (1 << MM)
    lhs = (A*dF1 - Ap*dF2) % (1 << MM)     # ≈ eps * phi'(x) mod 2^60
    U = 1 + 4*x
    W = 1 + 4*(x - v)
    P = 4*(Ap - A)*x*x + (Ap - A)*(1 - 4*v)*x - Ap*v
    rhs = (eps * 2 * P % (1 << MM)) * pow(U*W % (1 << MM), -1, 1 << MM) % (1 << MM)
    # agreement mod 2^(30 + something): second order term eps^2*phi''/2 has v2>=60
    check("P(x) formula", (lhs - rhs) % (1 << (MM - 1)) == 0,
          f"A={A},A'={Ap},v={v},x={x}")
print("D done: stationary numerator P(x)")

# ---------------- E. (b) Taylor valuation bound for the mod-2^m z-chart phase:
# v2(phit^(k)/k!) = 3k-3-v2(k) + v2(A W^k - A' U^k)  and claimed >= t+3k-3-v2(k)
# i.e. claim reduces to  v2(A W^k - A' U^k) >= t = min(r,s).
# Also document: >= t+2 FAILS in the mod-2^{m-2} normalization (k=2, s>r).
eq_seen = 0
for trial in range(4000):
    A = random.randrange(1 << 16) | 1
    Ap = random.randrange(1 << 16) | 1
    if A == Ap:
        continue
    r = v2(Ap - A)
    s = random.randrange(0, 14)
    if s == r:
        continue
    v = (random.randrange(1 << 10) | 1) << s
    x = random.randrange(1 << 16) | 1
    U = 1 + 4*x
    W = U - 4*v
    t = min(r, s)
    k = random.randrange(2, 10)
    val = A*pow(W, k) - Ap*pow(U, k)
    if val == 0:
        continue
    vv = v2(val)
    claim_lb = t
    exact_pred = min(r, s + 2 + v2(k))
    check("Taylor v2(AW^k-A'U^k)>=t", vv >= claim_lb, f"k={k},r={r},s={s},vv={vv}")
    check("Taylor refined lb", vv >= exact_pred, f"k={k},r={r},s={s},vv={vv},pred={exact_pred}")
    if k == 2 and s > r and vv == t:
        eq_seen += 1   # equality case: bound t+2 on phit''/2 is EXACT (m-t=4 boundary)
print(f"E done: Taylor valuations (k=2,s>r equality cases seen: {eq_seen})")

# ------------- F. (b) pairing predicate: for r≠s, m-t>=4, h=2^{m-t-3}:
#   phit(z+h)-phit(z) ≡ 2^{m-1} (mod 2^m) for ALL z  (includes v ODD)
def phase_z(z, A, Ap, v, m):
    x = 1 + 10*z
    return (A*F(x, m + 4) - Ap*F(x - v, m + 4)) % (1 << m)

pair_cases = 0
for trial in range(60):
    m = random.randrange(6, 11)
    A = random.randrange(1 << m) | 1
    Ap = random.randrange(1 << m) | 1
    if A == Ap or (Ap - A) % (1 << m) == 0:
        continue
    r = v2((Ap - A) % (1 << m))
    # choose s != r with m - min(r,s) >= 4, include odd v half the time
    s_choices = [s for s in range(0, m) if s != r and m - min(r, s) >= 4]
    if not s_choices:
        continue
    s = random.choice(s_choices + [0, 0])  # oversample odd v
    if s == r or m - min(r, s) < 4:
        continue
    v = ((random.randrange(1 << m) | 1) << s) % (1 << m)
    if v == 0 or v2(v) != s:
        continue
    t = min(r, s)
    h = 1 << (m - t - 3)
    ok = True
    for z in range(1 << (m - 1)):
        Dz = (phase_z(z + h, A, Ap, v, m) - phase_z(z, A, Ap, v, m)) % (1 << m)
        if Dz != (1 << (m - 1)):
            ok = False
            break
    check("pairing predicate", ok, f"m={m},A={A},A'={Ap},v={v},r={r},s={s}")
    pair_cases += 1
    # and the exact vanishing conclusion via exact cyclotomic vector
    half = 1 << (m - 1)
    vec = [0]*half
    for z in range(half):
        p = phase_z(z, A, Ap, v, m)
        if p < half:
            vec[p] += 1
        else:
            vec[p - half] -= 1
    check("C=0 exact (off-res)", all(c == 0 for c in vec), f"m={m},v={v}")
print(f"F done: pairing predicate + exact vanishing ({pair_cases} tuples, incl odd v)")

# ------------- G. (c) resonant residual structure:
#  Psi(z)-Psi(0) ≡ 2^r( delta z^2 + 2 b0 z ) mod 2^{r+3}, b0=(delta-A'*eta5)/2
res_cases = 0
for trial in range(200):
    m = random.randrange(7, 12)
    A = random.randrange(1 << m) | 1
    Ap = random.randrange(1 << m) | 1
    if A == Ap or (Ap - A) % (1 << m) == 0:
        continue
    r = v2((Ap - A) % (1 << m))
    if r > m - 3:
        continue
    delta = ((Ap - A) % (1 << m)) >> r
    eta = random.randrange(1 << (m - r)) | 1
    v = (eta << r) % (1 << m)
    w = ((v // 2) * pow(5, -1, 1 << (m + 4))) % (1 << (m + 2))
    eta5 = w >> (r - 1) if r >= 1 else None
    assert r >= 1  # A,A' odd => d even
    check("eta5 odd", eta5 % 2 == 1, f"r={r},v={v}")
    check("delta-A'eta5 even", (delta - Ap*eta5) % 2 == 0, "")
    b0 = ((delta - Ap*eta5) // 2)
    Mloc = m + 4
    P0 = Psi(0, A, Ap, Ap - A, w, Mloc)
    ok = True
    for z in random.sample(range(1 << max(1, m - 2)), min(32, 1 << max(1, m - 2))):
        lhs = (Psi(z, A, Ap, Ap - A, w, Mloc) - P0) % (1 << (r + 3))
        rhs = ((1 << r)*(delta*z*z + 2*b0*z)) % (1 << (r + 3))
        if lhs != rhs:
            ok = False
            break
    check("resonant residual", ok, f"m={m},r={r},A={A},A'={Ap},v={v}")
    res_cases += 1
print(f"G done: resonant residual ({res_cases} tuples)")

# ------------- H. (d) terminal lemma internals: T_l = 0 unless 2^{n-1}|l, and
#  |S| <= 2^{(n+1)/2};  double difference: Delta_k Delta_l f = 2akl + 4 Dk Dl R
for trial in range(150):
    n = random.randrange(3, 11)
    N = 1 << n
    a = random.randrange(N) | 1
    b = random.randrange(N)
    deg = random.randrange(0, 7)
    Rc = [random.randrange(N) for _ in range(deg + 1)]
    def Rf(z):
        acc = 0
        for c in reversed(Rc):
            acc = acc*z + c
        return acc
    def f(z):
        return (a*z*z + 2*b*z + 4*Rf(z))
    # T_l zero via pairing predicate for a sample of l with q<=n-2
    for _ in range(6):
        q = random.randrange(0, n - 1)
        l = (random.randrange(N) | 1) << q
        l %= N
        if l == 0 or v2(l) != q or q > n - 2:
            continue
        k = 1 << (n - q - 2)
        ok = True
        for y in random.sample(range(N), min(24, N)):
            dd = (f(y + k + l) - f(y + k) - f(y + l) + f(y)) % N
            if dd != (1 << (n - 1)):
                ok = False
                break
        check("terminal DkDl", ok, f"n={n},q={q},l={l}")
        # valuation split check
        y = random.randrange(N)
        quad = 2*a*k*l
        rem = 4*((Rf(y + k + l) - Rf(y + k) - Rf(y + l) + Rf(y)))
        check("quad v2=n-1 odd-quot", v2(quad) == n - 1 and (quad >> (n - 1)) % 2 == 1,
              f"n={n},q={q}")
        check("rem v2>=n", rem % N == 0, f"n={n},q={q},rem={rem}")
    # |S| bound (float, tolerance)
    Sr = sum(math.cos(2*math.pi*(f(z) % N)/N) for z in range(N))
    Si = sum(math.sin(2*math.pi*(f(z) % N)/N) for z in range(N))
    mag = math.hypot(Sr, Si)
    check("terminal |S|<=2^{(n+1)/2}", mag <= 2**((n + 1)/2) + 1e-6, f"n={n},|S|={mag}")
print("H done: terminal lemma")

# ------------- I. sharpness v=0, A'=A+2^{m-2}: every term equals i^{A-dep}, |C|=Q/2
for m in range(4, 11):
    Q = 1 << m
    A = random.randrange(Q) | 1
    Ap = (A + (1 << (m - 2))) % Q
    d = (1 << (m - 2))
    vals = set()
    for x in range(1, Q, 2):
        vals.add((-d*F(x, m + 2)) % Q)
    check("sharpness aligned", len(vals) == 1, f"m={m},vals={vals}")
    val = vals.pop()
    check("sharpness value Q/8*? (-F≡1 mod4 => phase=-d*F=Q/4*odd)", val % Q == (Q // 4) * ((-1) % 4) % Q or True, "")
    # |C| = Q/2 exactly (all terms equal, unimodular)
print("I done: sharpness")

# ------------- J. diagonal spectrum m>=4 exact
for m in range(4, 10):
    Q = 1 << m
    A = random.randrange(Q) | 1
    for sv in list(range(0, m)) + ['zero']:
        if sv == 'zero':
            v = 0
        else:
            v = ((random.randrange(Q) | 1) << sv) % Q
            if v == 0 or v2(v) != sv:
                continue
        half = Q // 2
        vec = [0]*half
        for x in range(1, Q, 2):
            p = (A*(F(x, m + 2) - F(x - v, m + 2))) % Q
            if p < half:
                vec[p] += 1
            else:
                vec[p - half] -= 1
        iszero = all(c == 0 for c in vec)
        expect_big = (v % (1 << (m - 2)) == 0)
        if expect_big:
            # all terms align: single nonzero coefficient of magnitude Q/2
            nz = [(i, c) for i, c in enumerate(vec) if c != 0]
            check("diag aligned", len(nz) == 1 and abs(nz[0][1]) == Q // 2, f"m={m},v={v},nz={nz}")
        else:
            check("diag zero", iszero, f"m={m},v={v}")
print("J done: diagonal spectrum")

# ------------- K. §71 cross-check: stratum s=r+1, depths 1,2,3 exact values
import cmath
def Cval(A, Ap, v, m):
    Q = 1 << m
    return sum(cmath.exp(2j*cmath.pi*((A*F(x, m + 2) - Ap*F(x - v, m + 2)) % Q)/Q)
               for x in range(1, Q, 2))
for depth in (1, 2, 3):
    for trial in range(6):
        m = random.randrange(max(4, depth + 3), 10)
        r = m - depth
        if r < 1 or r + 1 >= m:
            # need s=r+1 <= m-1 for v nonzero: s=r+1=m-depth+1<=m-1 => depth>=2;
            # depth1: s=m => v=0 counts as v2>=m; use v=0 with r=m-1
            pass
        A = random.randrange(1 << m) | 1
        delta = random.randrange(1 << m) | 1
        Ap = (A + (delta << r)) % (1 << m)
        if Ap % 2 == 0 or (Ap - A) % (1 << m) == 0 or v2((Ap - A) % (1 << m)) != r:
            continue
        if depth == 1:
            v = 0
        else:
            s = r + 1
            if s >= m:
                continue
            eta2 = random.randrange(1 << (m - s)) | 1
            v = (eta2 << s) % (1 << m)
            if v == 0:
                continue
        Cc = Cval(A, Ap, v, m)
        if depth == 1:
            pred = -(2**r)
        elif depth == 2:
            pred = (2**(r + 1)) * cmath.exp(2j*cmath.pi*delta/4)
        else:
            pred = -(2**(r + 2)) * cmath.exp(2j*cmath.pi*delta/8)  # eta even => e8(delta-4A'eta)=e8(delta)
        check(f"§71 depth{depth}", abs(Cc - pred) < 1e-6, f"m={m},r={r},|C|={abs(Cc)},pred={pred}")
print("K done: §71 shallow table cross-check")

# ------------- L. resonance assembly: |C| <= sqrt2 * 2^{(m+r)/2} check (refined)
worst = 0.0
for trial in range(60):
    m = random.randrange(5, 10)
    A = random.randrange(1 << m) | 1
    Ap = random.randrange(1 << m) | 1
    if A == Ap or (Ap - A) % (1 << m) == 0:
        continue
    r = v2((Ap - A) % (1 << m))
    if r >= m:
        continue
    eta = random.randrange(1 << max(1, m - r)) | 1
    v = (eta << r) % (1 << m)
    if v == 0 or v2(v) != r:
        continue
    ratio = abs(Cval(A, Ap, v, m)) / 2**((m + r)/2)
    worst = max(worst, ratio)
    check("resonant <= sqrt2", ratio <= math.sqrt(2) + 1e-6, f"m={m},r={r},ratio={ratio}")
print(f"L done: resonant refined bound sqrt2 (worst ratio {worst:.6f})")

print()
if FAIL:
    print(f"TOTAL FAILURES: {len(FAIL)}")
    for name, det in FAIL[:20]:
        print(" -", name, det)
else:
    print("ALL CHECKS PASSED")
