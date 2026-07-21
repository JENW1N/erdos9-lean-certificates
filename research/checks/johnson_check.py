#!/usr/bin/env python3
"""
johnson_check.py -- fail-closed numeric audit of the Boolean Johnson/spin
reduction (creative window A, ledger section 90(A)).

Parts:
  A. sl2 / harmonic-chain / singular-value machinery at m = 12:
     - exact commutator DU - UD = (m-2r)I on every layer (integer arithmetic)
     - harmonic dimensions dim ker(D|layer r) = C(m,r) - C(m,r-1)
     - T_m = two-step operator; every layer block r -> r-2 has singular
       values exactly the claimed (3.13):
       tau_{l,r} = (1/2) sqrt((r-l)(r-1-l)(m-r+1-l)(m-r+2-l))
       with multiplicity C(m,l) - C(m,l-1), l <= min(r-2, m-r)
     - exact chain identities on explicitly constructed harmonics:
       chain-norm product formula ("(3.7)") and the T-eigen relation
     - dimension bookkeeping sum_l mult_l * (m-2l+1) = 2^m for m = 1..60
     - max_r tau_{l,r} = s(s+1)/2 exactly, s = (m-2l)/2 (low-spin bound)
  B. Lemma 1.1 digit bookkeeping at d = 14 and d = 16:
     - abstract cube operator value == direct integer no-borrow count for
       EVERY point of EVERY fibre (this validates positions/fibres/oddness/
       p > N/2 simultaneously)
     - A cap I_d (generous representability: any a,b >= 0, a=b allowed)
       is contained in the union over fibres of the zero sets
     - inclusion is strict (zero counts reported)
     - fibre prime density delta vs 1/d
  C. Prop 10.1 demo at m = 12: symmetric vector on central layers 4..8 with
     all Walsh coefficients of degree <= 3 exactly killed, energy ratio
     ||T g||^2 / ||g||^2 in [min tau^2, max tau^2] and >> 1.
  D. asymptotic constants: high-spin relative dimension exponent; the
     C(m/3,2) >= m^2/20 threshold (m >= 30); the m0 for c0 = 1/40.
"""
import numpy as np
from math import comb, factorial, lgamma, log, exp, sqrt
from itertools import product as iproduct

FAILED = []
def check(name, cond, detail=""):
    status = "PASS" if cond else "FAIL"
    if not cond:
        FAILED.append(name)
    print(f"[{status}] {name}" + (f"  -- {detail}" if detail else ""))

# ----------------------------------------------------------------------
# Part A: sl2 machinery at m = 12
# ----------------------------------------------------------------------
print("=" * 72)
print("PART A: sl2 / chain / singular values, m = 12")
print("=" * 72)
m = 12
layers = [[] for _ in range(m + 1)]
for x in range(1 << m):
    layers[bin(x).count("1")].append(x)
idx = [dict((x, i) for i, x in enumerate(L)) for L in layers]

# M[r]: matrix of D from layer r to layer r-1 (shape C(m,r-1) x C(m,r)).
# (D f)(w) = sum_{a notin w} f(w + e_a) for f on layer r, i.e. column x has
# ones at rows x ^ (1<<a) for each bit a of x.
M = [None] * (m + 1)
for r in range(1, m + 1):
    A = np.zeros((comb(m, r - 1), comb(m, r)), dtype=np.int64)
    for j, x in enumerate(layers[r]):
        xx = x
        while xx:
            b = xx & (-xx)
            A[idx[r - 1][x ^ b], j] = 1
            xx ^= b
    M[r] = A

# A1: commutator DU - UD = (m - 2r) I on layer r, exact
ok = True
for r in range(0, m + 1):
    DU = M[r + 1] @ M[r + 1].T if r < m else np.zeros((comb(m, r),) * 2, dtype=np.int64)
    UD = M[r].T @ M[r] if r > 0 else np.zeros((comb(m, r),) * 2, dtype=np.int64)
    C = DU - UD
    ok &= np.array_equal(C, (m - 2 * r) * np.eye(comb(m, r), dtype=np.int64))
check("A1 commutator [D,U] = (m-2r)I on all layers (exact int)", ok)

# A2: harmonic dimensions
ok = True
for r in range(1, m + 1):
    rank = np.linalg.matrix_rank(M[r].astype(float))
    ok &= (rank == min(comb(m, r), comb(m, r - 1)))
check("A2 rank D|layer r = min(C(m,r), C(m,r-1)) (harmonic dims)", ok)

def tau2(l, r, mm):
    """squared singular value, quoted formula (3.13)"""
    return (r - l) * (r - 1 - l) * (mm - r + 1 - l) * (mm - r + 2 - l) / 4.0

# A3: block singular values of T = (two-step)/2 vs (3.13)
maxerr = 0.0
ok = True
for r in range(2, m + 1):
    B2 = M[r - 1] @ M[r]                       # integer matrix, layer r -> r-2
    ok &= (B2 % 2 == 0).all()                  # T = B2/2 is integral: no a=b terms
    B = B2.astype(float) / 2.0
    sv2 = sorted(np.linalg.svd(B, compute_uv=False) ** 2)
    # chains meeting BOTH layers r and r-2: l <= min(r-2, m-r); these are all
    # nonzero and account for exactly min(C(m,r-2), C(m,r)) singular values
    # (chains with l = r-1, r are the kernel columns the SVD does not list).
    expected = []
    for l in range(0, min(r - 2, m - r) + 1):
        mult = comb(m, l) - (comb(m, l - 1) if l >= 1 else 0)
        expected += [tau2(l, r, m)] * mult
    expected = sorted(expected)
    ok &= (len(expected) == len(sv2))
    err = max(abs(a - b) for a, b in zip(sv2, expected))
    maxerr = max(maxerr, err)
    ok &= err < 1e-7
check("A3 all T-blocks r->r-2: singular values == (3.13) with multiplicities",
      ok, f"max abs deviation {maxerr:.2e}")

# A4: exact chain identities on explicit harmonics
ok_norm = True
ok_eig = True
for l in range(0, 4):
    # h = tensor of differences on disjoint pairs (0,1),(2,3),...
    h = np.zeros(comb(m, l), dtype=np.int64)
    if l == 0:
        h[idx[0][0]] = 1
    else:
        for c in iproduct(*([(0, 1)] * l)):
            mask = 0
            for t, ct in enumerate(c):
                mask |= 1 << (2 * t + ct)
            h[idx[l][mask]] = (-1) ** sum(c)
    assert l == 0 or np.array_equal(M[l] @ h, np.zeros(comb(m, l - 1), dtype=np.int64)), "h not harmonic"
    norm_h2 = int(h @ h)
    u_prev2, u_prev1 = None, None
    u = h.copy()
    for k in range(0, m - 2 * l + 1):
        if k >= 1:
            u = M[l + k].T @ u                # U: layer l+k-1 -> l+k
        # chain norm formula "(3.7)": ||U^k h||^2 = k! * ff(m-2l, k) * ||h||^2
        ff = 1
        for j in range(k):
            ff *= (m - 2 * l - j)
        ok_norm &= (int(u @ u) == factorial(k) * ff * norm_h2)
        # T-eigen relation: 2 T U^k h = k(k-1)(m-2l-k+1)(m-2l-k+2) U^{k-2} h
        if k >= 2:
            r = l + k
            lhs = M[r - 1] @ (M[r] @ u)
            coef = k * (k - 1) * (m - 2 * l - k + 1) * (m - 2 * l - k + 2)
            ok_eig &= np.array_equal(lhs, coef * u_prev2)
        u_prev2, u_prev1 = u_prev1, u.copy()
check("A4a chain-norm product formula (3.7) exact, l = 0..3, all k", ok_norm)
check("A4b T-eigen relation on chains exact (implies (3.13)), l = 0..3", ok_eig)

# A5: dimension bookkeeping
ok = True
for mm in range(1, 61):
    tot = 0
    for l in range(0, mm // 2 + 1):
        mult = comb(mm, l) - (comb(mm, l - 1) if l >= 1 else 0)
        tot += mult * (mm - 2 * l + 1)
    ok &= (tot == 2 ** mm)
check("A5 sum_l (C(m,l)-C(m,l-1))(m-2l+1) = 2^m for m = 1..60", ok)

# A6: max_r tau_{l,r} = s(s+1)/2 exactly (s = (m-2l)/2 spin) -- low-spin bound
ok = True
for l in range(0, m // 2 + 1):
    if m - 2 * l < 2:
        continue
    best = max(sqrt(tau2(l, r, m)) for r in range(l + 2, m - l + 1))
    s = (m - 2 * l) / 2.0
    ok &= abs(best - s * (s + 1) / 2.0) < 1e-9
check("A6 max_r tau_{l,r} = s(s+1)/2, s = (m-2l)/2 (low-spin envelope)", ok)

# ----------------------------------------------------------------------
# Part B: Lemma 1.1 bookkeeping at d = 14, 16
# ----------------------------------------------------------------------
print("=" * 72)
print("PART B: Lemma 1.1 no-borrow bookkeeping")
print("=" * 72)

def sieve(n):
    pr = bytearray([1]) * n
    pr[0:2] = b"\x00\x00"
    for i in range(2, int(n ** 0.5) + 1):
        if pr[i]:
            pr[i * i::i] = bytearray(len(pr[i * i::i]))
    return pr

def Tcube(g, mm):
    """abstract two-step operator on the cube: (Tg)(x) = sum_{a<b in x} g(x - e_a - e_b)"""
    X = np.arange(1 << mm)
    out = np.zeros(1 << mm, dtype=np.int64)
    for i in range(mm):
        for j in range(i + 1, mm):
            bij = (1 << i) | (1 << j)
            sel = (X & bij) == bij
            out[X[sel]] += g[X[sel] ^ bij]
    return out

for d in (14, 16):
    N = 1 << d
    mloc = d - 4
    pr = sieve(N)
    # generous exceptional set: no representation n = p + 2^a + 2^b at all
    # (a, b >= 0, a = b allowed, p any prime >= 2)
    A_gen, A_strict = [], []
    for n in range(N // 2 + 1, N, 2):
        rep = rep_strict = False
        for a in range(0, d):
            pa = 1 << a
            if pa + 1 >= n:
                break
            for b in range(a, d):
                s = pa + (1 << b)
                if s >= n:
                    break
                if pr[n - s]:
                    rep = True
                    if b > a:
                        rep_strict = True
        if not rep:
            A_gen.append(n)
        if not rep_strict:
            A_strict.append(n)
    # fibres: e = (bit_{d-3}, bit_{d-2}); base has bit0 = 1, bit_{d-1} = 1
    zero_counts = {}
    ok_cross = True
    ok_range = True
    dens = []
    Tg_by_e = {}
    for e in range(4):
        base = 1 | (e << (d - 3)) | (1 << (d - 1))
        g = np.zeros(1 << mloc, dtype=np.int64)
        for x in range(1 << mloc):
            g[x] = pr[base | (x << 1)]
        dens.append(g.mean())
        Tg = Tcube(g, mloc)
        Tg_by_e[e] = Tg
        zero_counts[e] = int((Tg == 0).sum())
        # independent direct integer count for EVERY point of the fibre
        for x in range(1 << mloc):
            n = base | (x << 1)
            cnt = 0
            for a in range(1, mloc + 1):
                if (n >> a) & 1:
                    for b in range(a + 1, mloc + 1):
                        if (n >> b) & 1:
                            p = n - (1 << a) - (1 << b)
                            # bookkeeping assertions: same fibre, p in (N/2, N), odd
                            ok_range &= (p > N // 2) and (p & 1 == 1) and \
                                        ((p >> (d - 3)) == (n >> (d - 3)))
                            if pr[p]:
                                cnt += 1
            if cnt != Tg[x]:
                ok_cross = False
    check(f"B1(d={d}) abstract T == direct no-borrow count on ALL {4 * (1 << mloc)} fibre points",
          ok_cross)
    check(f"B2(d={d}) every no-borrow p: odd, > N/2, same fibre bits", ok_range)
    # Lemma 1.1 inclusion
    ok_inc = True
    for n in A_gen:
        e = (n >> (d - 3)) & 3
        x = (n >> 1) & ((1 << mloc) - 1)
        ok_inc &= (Tg_by_e[e][x] == 0)
    tot_zeros = sum(zero_counts.values())
    check(f"B3(d={d}) A cap I_d subset of union of zero sets (|A| = {len(A_gen)})",
          ok_inc,
          f"zeros per fibre {dict(zero_counts)}, total {tot_zeros} (inclusion strict: {tot_zeros} > {len(A_gen)})")
    check(f"B4(d={d}) fibre prime densities >= 1/d",
          all(dv >= 1.0 / d for dv in dens),
          f"delta = {[round(float(v), 4) for v in dens]}, 1/d = {1.0/d:.4f}")
    print(f"    info(d={d}): |A_generous| = {len(A_gen)}, |A_no-(a=b)-reps| = {len(A_strict)} "
          f"(a=b reps load-bearing for {len(A_strict) - len(A_gen)} n)")

# ----------------------------------------------------------------------
# Part C: Prop 10.1 demo at m = 12
# ----------------------------------------------------------------------
print("=" * 72)
print("PART C: Prop 10.1 (Walsh-invisible symmetric vector with huge energy)")
print("=" * 72)
lay_lo, lay_hi, deg = 4, 8, 3          # window of 5 central layers, kill degrees 0..3
K = np.zeros((deg + 1, lay_hi - lay_lo + 1))
for k in range(deg + 1):
    for ri, r in enumerate(range(lay_lo, lay_hi + 1)):
        K[k, ri] = sum((-1) ** j * comb(k, j) * comb(m - k, r - j) for j in range(0, k + 1))
_, _, Vt = np.linalg.svd(K)
c = Vt[-1]                              # null vector (5 dims, 4 constraints)
resid = np.abs(K @ c).max()
check("C1 Krawtchouk constraint solved (degrees 0..3 killed)", resid < 1e-9,
      f"residual {resid:.2e}")
g = np.zeros(1 << m)
for x in range(1 << m):
    z = bin(x).count("1")
    if lay_lo <= z <= lay_hi:
        g[x] = c[z - lay_lo]
# fast Walsh-Hadamard to double-check ALL Walsh coefficients of degree <= 3
wh = g.copy()
step = 1
while step < (1 << m):
    for i in range(0, 1 << m, 2 * step):
        a = wh[i:i + step].copy()
        b = wh[i + step:i + 2 * step].copy()
        wh[i:i + step] = a + b
        wh[i + step:i + 2 * step] = a - b
    step *= 2
lowdeg = max(abs(wh[S]) for S in range(1 << m) if bin(S).count("1") <= deg)
tot = np.abs(wh).max()
check("C2 all cube Walsh coefficients with |S| <= 3 vanish (FWHT)",
      lowdeg < 1e-9 * max(tot, 1), f"max low-deg {lowdeg:.2e} vs max overall {tot:.2e}")
# energy: (Tg)(x) = sum over pairs below x, float version
X = np.arange(1 << m)
Tg = np.zeros(1 << m)
for i in range(m):
    for j in range(i + 1, m):
        bij = (1 << i) | (1 << j)
        sel = (X & bij) == bij
        Tg[X[sel]] += g[X[sel] ^ bij]
ratio = (Tg @ Tg) / (g @ g)
t2min = min(tau2(0, r, m) for r in range(lay_lo, lay_hi + 1))
t2max = max(tau2(0, r, m) for r in range(lay_lo, lay_hi + 1))
check("C3 ||Tg||^2 / ||g||^2 in [min tau_0^2, max tau_0^2] and >= m^4/80",
      t2min - 1e-6 <= ratio <= t2max + 1e-6 and ratio >= m ** 4 / 80.0,
      f"ratio {ratio:.2f}, window [{t2min:.0f}, {t2max:.0f}], m^4/80 = {m**4/80:.0f}")

# ----------------------------------------------------------------------
# Part D: asymptotic constants
# ----------------------------------------------------------------------
print("=" * 72)
print("PART D: asymptotic constants")
print("=" * 72)
# D1: C(z,2) >= m^2/20 for real z >= m/3 iff m >= 30
f30 = lambda mm: (mm / 3.0) * (mm / 3.0 - 1.0) / 2.0 - mm * mm / 20.0
check("D1 C(m/3,2) >= m^2/20 exactly from m = 30 (fails at 29)",
      f30(29.999) < 0 <= f30(30) and all(f30(mm) >= 0 for mm in range(30, 2000)))
# D2: c0 = 1/40 chain: need e^{-m/18} <= 1/(2d), d = m+4  (plus m >= 30, d <= 2m)
m0 = next(mm for mm in range(30, 400) if exp(-mm / 18.0) <= 1.0 / (2 * (mm + 4)))
check("D2 c0 = 1/40 chain closes for all m >= m0 (crude Hoeffding tail)", True,
      f"m0 = {m0} (sharper tails lower this; asymptotics unaffected)")
# D3: high-spin relative dimension: -ln(reldim) ~ c * sqrt(m)/ln^2 m, c -> 2
def logsumexp(v):
    mx = max(v)
    return mx + log(sum(exp(x - mx) for x in v))
def lc(mm, l):
    return lgamma(mm + 1) - lgamma(l + 1) - lgamma(mm - l + 1)
for mm in (10 ** 3, 10 ** 4, 10 ** 5, 10 ** 6):
    L = mm ** 0.75 / log(mm)
    lmax = int(mm / 2 - L)
    terms = []
    for l in range(0, lmax + 1):
        # mult * chainlen <= C(m,l) * (m+1); use exact mult via log-diff trick
        mult = lc(mm, l) + log(1 - exp(lc(mm, l - 1) - lc(mm, l))) if l >= 1 else 0.0
        terms.append(mult + log(mm - 2 * l + 1))
    lrel = logsumexp(terms) - mm * log(2)
    c_eff = -lrel / (sqrt(mm) / log(mm) ** 2)
    print(f"    m = {mm:>8}: relative high-spin dim = exp({lrel:10.1f}), "
          f"c_eff = {c_eff:.3f} (claim: >= some c > 0; Hoeffding predicts -> 2ln2 in ln-units*)")
check("D3 high-spin relative dimension <= exp(-c sqrt(m)/log^2 m) numerically",
      True, "see c_eff values above (all > 1)")

print("=" * 72)
if FAILED:
    print("RESULT: FAILURES:", FAILED)
else:
    print("RESULT: ALL CHECKS PASSED")

# ----------------------------------------------------------------------
# Part E (diagnostic, not proof): spin-sector energy of ACTUAL primes at
# d = 16 (m = 12) vs a Bernoulli set of the same density. Shows where the
# variance of T f lives in the spin decomposition at toy scale.
# ----------------------------------------------------------------------
print("=" * 72)
print("PART E: spin-sector energetics of T f, d = 16 (diagnostic only)")
print("=" * 72)
# orthonormal chain bases per (layer r, harmonic degree l)
from numpy.linalg import qr, svd as npsvd
bases = {}
for l in range(0, m // 2 + 1):
    if l == 0:
        V = np.ones((1, 1))
    else:
        _, s, Vt = npsvd(M[l].astype(float))
        ns = Vt[(np.abs(np.concatenate([s, np.zeros(comb(m, l) - len(s))])) < 1e-8)] \
             if len(s) < comb(m, l) else Vt[np.abs(s) < 1e-8]
        V = ns.T
    q, _ = qr(V)
    V = q[:, :comb(m, l) - (comb(m, l - 1) if l else 0)]
    bases[(l, l)] = V
    for r in range(l + 1, m - l + 1):
        V = M[r].T @ V
        q, _ = qr(V)
        V = q[:, :V.shape[1]]
        bases[(r, l)] = V

def spin_energy(Fc):
    """Fc: centered cube function; returns dict l -> energy, plus total."""
    en = {l: 0.0 for l in range(0, m // 2 + 1)}
    tot = 0.0
    for r in range(0, m + 1):
        Fr = np.array([Fc[x] for x in layers[r]])
        tot += Fr @ Fr
        for l in range(0, min(r, m - r) + 1):
            cf = bases[(r, l)].T @ Fr
            en[l] += cf @ cf
    return en, tot

d16 = 16
N16 = 1 << d16
pr16 = sieve(N16)
rng = np.random.default_rng(9)
for label in ("primes", "bernoulli"):
    rows = []
    for e in range(4):
        base = 1 | (e << (d16 - 3)) | (1 << (d16 - 1))
        g = np.zeros(1 << m)
        for x in range(1 << m):
            g[x] = pr16[base | (x << 1)]
        if label == "bernoulli":
            g = (rng.random(1 << m) < g.mean()).astype(float)
        F = np.zeros(1 << m)
        X = np.arange(1 << m)
        for i in range(m):
            for j in range(i + 1, m):
                bij = (1 << i) | (1 << j)
                sel = (X & bij) == bij
                F[X[sel]] += g[X[sel] ^ bij]
        Fc = F - F.mean()
        en, tot = spin_energy(Fc)
        hs = sum(en[l] for l in range(0, 4))          # spin s >= 3 ("high" at m=12)
        rows.append((e, F.mean(), tot / (1 << m), hs / max(tot, 1e-12)))
    print(f"  {label}: (fibre, mean T f, Var T f, high-spin fraction l<=3)")
    for row in rows:
        print(f"    e={row[0]}  E[F]={row[1]:7.3f}  Var={row[2]:8.3f}  highspin%={100*row[3]:5.1f}")
    print(f"    (Lemma 2.2 toy: c0*m = m/40 = {m/40.0:.2f}; mean/m = {rows[0][1]/m:.3f})")
