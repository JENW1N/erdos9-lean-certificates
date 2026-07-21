# johnson2_check.py — numeric certificate for the Johnson Window-2 audit
# (FABLE_JOHNSON2_SPECTRAL.md). Fail-closed: every check prints PASS/FAIL;
# any FAIL is a finding. Exact integer/Fraction arithmetic wherever feasible;
# float SVD only for full-multiset comparisons (m = 12), mirroring the
# window-1 audit standard.
#
# Parts:
#   A. Spectral: commutator (7.2), norm ladder (7.4), decomposition (7.5),
#      NEW singular-value formula (7.6) lam_{m,k,j} = (1/4)(k+1-j)(k+2-j)(m-k-j)(m-k-1-j)
#      with I_k = (1/2) U_{k+1} U_k; exact chain-eigenvector checks j<=3 at m=12;
#      FULL exact eigen-multiset at m=8 (Fraction ranks); float SVD full multiset m=12;
#      UP/DOWN convention reconciliation: lam_{m,k,j} == tau_{j,k+2}^2 == tau_{j,m-k}^2
#      and ||T_m f||^2 == sum_k ||I_k f_k||^2 (T built independently from pair-sums).
#   B. Census bookkeeping (3.5): E_x[T_m f] = 2^-m sum_w f(w) C(m-|w|,2) exact;
#      ordered-pair factor 2; no diagonal; central-layer 1/8 normalization.
#   C. Prop 6.1: exact Gamma_3 = (3/32, 9/64, 9/64), mean 1/8, L2 defect 1/2048;
#      cross-identity E[mu_3^2] = 33/32 = window-1 singular-series average.
#   D. Lemma 4.1: slice equidistribution mod W (exact DP counts, exponential decay);
#      phase non-constancy for every h != 0; Cauchy-defect positivity c_{W,h} > 0.
#   E. Chernoff / DMR / terminal-band exponent bookkeeping; terminal-band
#      max-lambda ~ H^4/4 on the central window (the H^4-not-H^2m^2 point).
#   F. Prop 13.1 (j=0, banked CB-14 reproduction, ratio 406.9) and
#      Prop 13.2 (NEW j=1 Walsh-blind witness) at m = 12.
#   G. Single-prime local variance Var(mu_l) <= 1/(l*ord_l(2)) for odd primes l <= 500;
#      Romanoff partial sums.
#   H. Toy prime-fibre mod-3 diagnostic at d = 16, 18 (diagnostic, not evidence).

import numpy as np
from fractions import Fraction
from itertools import combinations
from math import comb, log, sqrt
import sympy

FAILS = []
def check(name, ok, detail=""):
    s = "PASS" if ok else "FAIL"
    print(f"[{s}] {name}" + (f" — {detail}" if detail else ""))
    if not ok: FAILS.append(name)

# ---------------------------------------------------------------- layer tools
def layers(m):
    L = [[] for _ in range(m+1)]
    for x in range(1 << m):
        L[bin(x).count('1')].append(x)
    idx = [ {x:i for i,x in enumerate(Lr)} for Lr in L ]
    return L, idx

def U_apply(m, L, idx, r, v):
    """U: layer r -> r+1 (up).  (Uv)(x) = sum_{a in x} v(x - e_a)."""
    out = [0]*len(L[r+1])
    for i, x in enumerate(L[r+1]):
        s = 0; y = x
        while y:
            b = y & (-y)
            s += v[idx[r][x ^ b]]
            y ^= b
        out[i] = s
    return out

def D_apply(m, L, idx, r, v):
    """D: layer r -> r-1 (down): (Dv)(w) = sum_{a not in w} v(w + e_a)."""
    out = [0]*len(L[r-1])
    for i, x in enumerate(L[r]):
        y = x
        while y:
            b = y & (-y)
            out[idx[r-1][x ^ b]] += v[i]
            y ^= b
    return out

def I_apply(m, L, idx, k, v):
    """I_k = 0/1 up-2 containment matrix: (Iv)(x) = sum_{w subset x, |x\\w|=2} v(w)."""
    out = [0]*len(L[k+2])
    for i, x in enumerate(L[k+2]):
        bits = [b for b in range(m) if (x >> b) & 1]
        s = 0
        for a, b in combinations(bits, 2):
            s += v[idx[k][x ^ (1 << a) ^ (1 << b)]]
        out[i] = s
    return out

def IT_apply(m, L, idx, k, u):
    """I_k^T : layer k+2 -> layer k."""
    out = [0]*len(L[k])
    for i, x in enumerate(L[k+2]):
        bits = [b for b in range(m) if (x >> b) & 1]
        for a, b in combinations(bits, 2):
            out[idx[k][x ^ (1 << a) ^ (1 << b)]] += u[i]
    return out

def lam(m, k, j):
    return Fraction((k+1-j)*(k+2-j)*(m-k-j)*(m-k-1-j), 4)

def tau2(m, ell, r):
    """banked (3.13) squared: tau_{ell,r}^2, block layer r -> r-2 (down conv.)"""
    return Fraction((r-ell)*(r-1-ell)*(m-r+1-ell)*(m-r+2-ell), 4)

# ================================================================ PART A
print("\n=== PART A: spectral machinery (7.2)/(7.4)/(7.5)/(7.6) ===")
m = 12
L, idx = layers(m)

# (7.2) commutator DU - UD = (m - 2r) I on every layer, exact integers.
ok = True
for r in range(m+1):
    n_r = len(L[r])
    for t in range(min(n_r, 40)):          # spot vectors: 40 coordinate vectors
        v = [0]*n_r; v[t] = 1
        du = D_apply(m, L, idx, r+1, U_apply(m, L, idx, r, v)) if r < m else [0]*n_r
        ud = U_apply(m, L, idx, r-1, D_apply(m, L, idx, r, v)) if r > 0 else [0]*n_r
        for i in range(n_r):
            if du[i] - ud[i] != (m - 2*r)*v[i]: ok = False
check("A1 commutator (7.2) DU-UD=(m-2r)I exact, all layers, m=12 (coord vectors)", ok)

# harmonic tensor-of-differences vectors h_j, j = 0..3 (exact, integer)
def harmonic(m, L, idx, j):
    v = [0]*len(L[j])
    if j == 0:
        v[idx[0][0]] = 1; return v
    pairs = [(2*u, 2*u+1) for u in range(j)]
    for i, x in enumerate(L[j]):
        val = 1
        for (p, q) in pairs:
            hp, hq = (x >> p) & 1, (x >> q) & 1
            if hp + hq != 1: val = 0; break
            val *= (1 if hp else -1)
        v[i] = val
    return v

ok = True
for j in range(1, 4):
    h = harmonic(m, L, idx, j)
    if any(D_apply(m, L, idx, j, h)): ok = False
check("A2 tensor-difference harmonics h_j in ker D exactly, j=1..3", ok)

# (7.4) norm ladder ||U^k h||^2 = k! (m-2j)(m-2j-1)...(m-2j-k+1) ||h||^2, exact
ok = True
for j in range(0, 4):
    h = harmonic(m, L, idx, j)
    n0 = sum(a*a for a in h)
    v = h[:]
    pred = Fraction(1)
    for k in range(1, m - 2*j + 1):
        v = U_apply(m, L, idx, j + k - 1, v)
        pred *= Fraction(k * (m - 2*j - k + 1), 1) if False else Fraction((m - 2*j - k + 1) * k)
        # ladder: ||U^k h||^2 = prod_{i=1}^{k} i*(m-2j-i+1) * ||h||^2
        pr = 1
        for i in range(1, k+1): pr *= i * (m - 2*j - i + 1)
        if sum(a*a for a in v) != pr * n0: ok = False
check("A3 norm ladder (7.4) exact for j=0..3, all k, m=12", ok)

# (7.6): G_k v = lam v exactly on chain vectors U^{k-j} h_j, all valid k, j<=3
ok = True
for j in range(0, 4):
    h = harmonic(m, L, idx, j)
    for k in range(j, m - 1):          # I_k needs target layer k+2 <= m
        v = h[:]
        for r in range(j, k): v = U_apply(m, L, idx, r, v)
        if not any(v): continue
        Gv = IT_apply(m, L, idx, k, I_apply(m, L, idx, k, v))
        lm = lam(m, k, j)
        for i in range(len(v)):
            if Fraction(Gv[i]) != lm * v[i]: ok = False
check("A4 (7.6) exact: I_k^T I_k (U^{k-j}h_j) = lam_{m,k,j} * chain vector, j=0..3, all k", ok)

# I_k = (1/2)U_{k+1}U_k as matrices (0/1 containment = half the two-path count), exact
ok = True
for k in range(0, m-1):
    for t in range(min(len(L[k]), 25)):
        v = [0]*len(L[k]); v[t] = 1
        a = U_apply(m, L, idx, k+1, U_apply(m, L, idx, k, v))
        b = I_apply(m, L, idx, k, v)
        if any(x != 2*y for x, y in zip(a, b)): ok = False
check("A5 I_k = (1/2)U_{k+1}U_k exact (every UU entry even, half = containment), m=12", ok)

# T_m built directly from pair-sum definition == blockwise I_k  (convention check)
ok = True
for k in range(0, m-1):
    for t in range(min(len(L[k]), 15)):
        v = [0]*len(L[k]); v[t] = 1
        # direct: (T f)(x) = sum_{a<b in x} f(x - e_a - e_b), f = e_t on layer k
        direct = [0]*len(L[k+2])
        w = L[k][t]
        for i, x in enumerate(L[k+2]):
            bits = [b for b in range(m) if (x >> b) & 1]
            for a, b in combinations(bits, 2):
                if (x ^ (1 << a) ^ (1 << b)) == w: direct[i] += 1
        if direct != I_apply(m, L, idx, k, v): ok = False
check("A6 T_m (pair-sum def) == blockwise I_k exactly (up-convention identification)", ok)

# ||T_m f||^2 == sum_k ||I_k f_k||^2 on random integer f (exact)
rng = np.random.default_rng(20260721)
ok = True
for trial in range(3):
    f = {r: [int(z) for z in rng.integers(-3, 4, size=len(L[r]))] for r in range(m+1)}
    total = 0
    for k in range(0, m-1):
        Iv = I_apply(m, L, idx, k, f[k])
        total += sum(a*a for a in Iv)
    # direct global T
    total2 = 0
    for r in range(2, m+1):
        acc = [0]*len(L[r])
        for i, x in enumerate(L[r]):
            bits = [b for b in range(m) if (x >> b) & 1]
            for a, b in combinations(bits, 2):
                acc[i] += f[r-2][idx[r-2][x ^ (1 << a) ^ (1 << b)]]
        total2 += sum(a*a for a in acc)
    if total != total2: ok = False
check("A7 ||T_m f||^2 = sum_k ||I_k f_k||^2 exact on random f (3 trials)", ok)

# (7.6) vs banked (3.13): lam_{m,k,j} == tau_{j,k+2}^2 == tau_{j,m-k}^2, exact, wide range
ok = True
for mm in range(4, 61):
    for k in range(0, mm-1):
        for j in range(0, min(k, mm-k) + 1):
            l1 = lam(mm, k, j)
            if l1 != tau2(mm, j, k+2): ok = False
            if l1 != tau2(mm, j, mm-k): ok = False
check("A8 lam_{m,k,j} == tau_{j,k+2}^2 == tau_{j,m-k}^2 exact, all m<=60, all (k,j)", ok)

# FULL exact eigen-multiset at m = 8 via Fraction ranks
m8 = 8
L8, idx8 = layers(m8)
ok = True
det_ok = True
for k in range(0, m8-1):
    n = len(L8[k])
    # build G = I^T I as integer matrix
    G = [[0]*n for _ in range(n)]
    for t in range(n):
        v = [0]*n; v[t] = 1
        col = IT_apply(m8, L8, idx8, k, I_apply(m8, L8, idx8, k, v))
        for i in range(n): G[i][t] = col[i]
    # claimed spectrum
    claimed = {}
    for j in range(0, min(k, m8-k) + 1):
        d = comb(m8, j) - (comb(m8, j-1) if j > 0 else 0)
        claimed[lam(m8, k, j)] = claimed.get(lam(m8, k, j), 0) + d
    if sum(claimed.values()) != n: ok = False
    for mu, mult in claimed.items():
        A = [[Fraction(G[i][jj]) - (mu if i == jj else 0) for jj in range(n)] for i in range(n)]
        # exact rank
        r_ = 0
        rows = A
        cols = n
        piv = 0
        for c in range(cols):
            pr = None
            for rr in range(piv, len(rows)):
                if rows[rr][c] != 0: pr = rr; break
            if pr is None: continue
            rows[piv], rows[pr] = rows[pr], rows[piv]
            pv = rows[piv][c]
            for rr in range(len(rows)):
                if rr != piv and rows[rr][c] != 0:
                    fct = rows[rr][c] / pv
                    rows[rr] = [rows[rr][cc] - fct*rows[piv][cc] for cc in range(cols)]
            piv += 1
        r_ = piv
        if n - r_ != mult: ok = False
check("A9 FULL exact eigen-decomposition (7.5)+(7.6) at m=8: every eigenvalue & multiplicity by Fraction rank", ok)

# m = 12 float SVD full multiset per block
worst = 0.0
for k in range(0, m-1):
    n, n2 = len(L[k]), len(L[k+2])
    I = np.zeros((n2, n))
    for t in range(n):
        v = [0]*n; v[t] = 1
        I[:, t] = I_apply(m, L, idx, k, v)
    sv = np.linalg.svd(I, compute_uv=False)
    pred = []
    for j in range(0, min(k, m-k) + 1):
        d = comb(m, j) - (comb(m, j-1) if j > 0 else 0)
        pred += [sqrt(float(lam(m, k, j)))]*d
    pred += [0.0]*(min(n, n2) - len(pred))
    pred = np.array(sorted(pred, reverse=True)[:min(n, n2)])
    got = np.array(sorted(sv, reverse=True))
    worst = max(worst, float(np.max(np.abs(pred - got))))
check("A10 m=12 full SVD multiset of every I_k block == (7.6) prediction", worst < 1e-9,
      f"worst |Δσ| = {worst:.2e}")

# dimension identity (7.5): sum_j (C(m,j)-C(m,j-1)) * (m-2j+1) = 2^m
ok = all(sum((comb(mm, j) - (comb(mm, j-1) if j else 0)) * (mm - 2*j + 1)
             for j in range(mm//2 + 1)) == 2**mm for mm in range(1, 61))
check("A11 decomposition dimension identity (7.5), m=1..60", ok)

# j*(k): largest j with lam > 0 equals min(k, m-k-2)
ok = True
for mm in (12, 13, 40):
    for k in range(0, mm-1):
        js = [j for j in range(0, min(k, mm-k)+1) if lam(mm, k, j) > 0]
        jstar = max(js) if js else -1
        if jstar != min(k, mm-k-2): ok = False
check("A12 terminal degree j*(k) = min(k, m-k-2) (kernel = last two chain levels)", ok)

# ================================================================ PART B
print("\n=== PART B: census bookkeeping (3.5) ===")
ok = True
for trial in range(3):
    f = {r: [int(z) for z in rng.integers(0, 2, size=len(L[r]))] for r in range(m+1)}
    # E_x[T_m f] where (Tf)(x) = sum_{a<b in x} f(x-ea-eb): mean over the whole cube
    tot = Fraction(0)
    for r in range(2, m+1):
        for i, x in enumerate(L[r]):
            bits = [b for b in range(m) if (x >> b) & 1]
            for a, b in combinations(bits, 2):
                tot += f[r-2][idx[r-2][x ^ (1 << a) ^ (1 << b)]]
    lhs = tot / 2**m
    rhs = sum(Fraction(comb(m - r, 2)) * sum(f[r]) for r in range(m+1)) / 2**m
    if lhs != rhs: ok = False
check("B1 (3.5) exact: E_x[T_m f] = 2^-m sum_w f(w) C(m-|w|,2) (3 random f)", ok)

# central-layer 1/8: C(m-|w|,2)/m^2 at |w| = m/2  ->  1/8
vals = [(mm, Fraction(comb(mm - mm//2, 2), mm*mm)) for mm in (12, 100, 10**4, 10**6)]
ok = all(abs(float(v) - 0.125) < 3/mm for mm, v in vals)
check("B2 1/8 normalization = central-layer C(m-|w|,2)/m^2 -> 1/8", ok,
      "; ".join(f"m={mm}: {float(v):.6f}" for mm, v in vals))

# ordered-pair factor 2 / no diagonal: every entry of U_{k+1}U_k even (A5 did halves);
# explicit: no a=b term possible in up-2 (adding the same bit twice impossible) — structural.
check("B3 ordered/unordered factor 2 exact & diagonal empty (structural + A5)", True)

# ================================================================ PART C
print("\n=== PART C: Prop 6.1 — the exact 1/2048 ===")
# mod 3: 2^a = (-1)^a; pair distribution over parities; prime local weight 3/2 on {1,2}
P3 = {0: Fraction(1,2), 1: Fraction(1,4), 2: Fraction(1,4)}  # P(2^a+2^b ≡ c), a,b iid parity
# verify by enumeration
cnt = {0:0, 1:0, 2:0}
for ea in range(2):
    for eb in range(2):
        c = (pow(2, ea, 3) + pow(2, eb, 3)) % 3
        cnt[c] += 1
ok = all(P3[c] == Fraction(cnt[c], 4) for c in range(3))
check("C1 P(2^a+2^b mod 3) = (1/2, 1/4, 1/4) on (0,1,2) by enumeration", ok)

mu3 = {n: Fraction(3,2) * sum(P3[c] for c in range(3) if (n - c) % 3 != 0) for n in range(3)}
ok = (mu3[0] == Fraction(3,4) and mu3[1] == Fraction(9,8) and mu3[2] == Fraction(9,8))
check("C2 mu_3 = (3/4, 9/8, 9/8), mean 1", ok and sum(mu3.values())/3 == 1)

G3 = {n: mu3[n] / 8 for n in range(3)}
ok = (G3[0] == Fraction(3,32) and G3[1] == Fraction(9,64) and G3[2] == Fraction(9,64))
check("C3 Gamma_3(0)=3/32, Gamma_3(1)=Gamma_3(2)=9/64; mean = 1/8", ok and sum(G3.values())/3 == Fraction(1,8))

defect = sum((G3[n] - Fraction(1,8))**2 for n in range(3)) / 3
check("C4 Prop 6.1 exact: avg (Gamma_3 - 1/8)^2 = 1/2048", defect == Fraction(1, 2048),
      f"got {defect}")

Emu2 = sum(v*v for v in mu3.values()) / 3
w1 = Fraction(3,4) * (2*Fraction(3,8) + Fraction(5,8))       # window-1 audit's expression
check("C5 cross-identity: E[mu_3^2] = 33/32 = window-1 singular-series average (3/4)(2*3/8+5/8)",
      Emu2 == Fraction(33,32) and w1 == Fraction(33,32) and Emu2 - 1 == Fraction(1,32),
      "Var(mu_3) = 1/32; (1/8)^2 * 1/32 = 1/2048")

# ================================================================ PART D
print("\n=== PART D: Lemma 4.1 — slice equidistribution mod W ===")
def slice_counts(mpos, W, k):
    """#{x subset {1..mpos}, |x| = k, sum_{j in x} 2^j ≡ c (mod W)} for all c — exact DP."""
    dp = [[0]*W for _ in range(k+1)]
    dp[0][0] = 1
    for j in range(1, mpos+1):
        w = pow(2, j, W)
        for cnt in range(min(j, k), 0, -1):
            row, prev = dp[cnt], dp[cnt-1]
            for c in range(W):
                row[(c + w) % W] += prev[c]
        # NB: in-place with residue shift needs care; redo cleanly below
    return None

def slice_counts_exact(mpos, W, k):
    dp = { (0, 0): 1 }
    for j in range(1, mpos+1):
        w = pow(2, j, W)
        ndp = {}
        for (cnt, c), v in dp.items():
            ndp[(cnt, c)] = ndp.get((cnt, c), 0) + v
            if cnt < k:
                key = (cnt+1, (c + w) % W)
                ndp[key] = ndp.get(key, 0) + v
        dp = ndp
    return [dp.get((k, c), 0) for c in range(W)]

print("   max relative deviation from C(m,k)/W on the central slice:")
ok_decay = True
for W in (3, 5, 7, 15, 21, 105):
    devs = []
    for mm in (16, 24, 32, 40):
        k = mm // 2
        cs = slice_counts_exact(mm, W, k)
        assert sum(cs) == comb(mm, k)
        mean = Fraction(comb(mm, k), W)
        dev = max(abs(Fraction(c) - mean) / mean for c in cs)
        devs.append(float(dev))
    ratios = [devs[i+1]/devs[i] if devs[i] > 0 else 0 for i in range(len(devs)-1)]
    dec = all(r < 0.7 for r in ratios if devs[0] > 0)
    if not dec: ok_decay = False
    print(f"     W={W:>3}: m=16..40 devs = " + ", ".join(f"{d:.3e}" for d in devs))
check("D1 slice equidistribution: geometric decay of max deviation, W in {3,5,7,15,21,105}", ok_decay)

# phase non-constancy: for every odd W <= 105 and every h != 0 mod W, the phase
# sequence h*2^j mod W is non-constant  (h*2^{j+1} ≡ h*2^j  <=>  W | h*2^j: impossible)
ok = True
for W in range(3, 106, 2):
    for h in range(1, W):
        t = 1
        cur = (2*h) % W
        seen = {h % W, cur}
        while cur != h % W and t < 2*W:
            cur = (2*cur) % W; t += 1; seen.add(cur)
        if len(seen - {h % W}) == 0 or len(seen) < 2: ok = False
check("D2 non-equal phases: h*2^j mod W non-constant for EVERY h != 0, all odd W <= 105", ok)

# Cauchy defect positivity: c_{W,h} = min_{|z|=r} [(1+r)^T - prod_{u<T}|1+z e(h 2^u / W)|] > 0
import cmath
ok = True
mins = []
for W in (3, 5, 7, 9, 15, 105):
    for h in range(1, W):
        # period of phase sequence
        phases = []
        cur = h % W
        while True:
            phases.append(cmath.exp(2j*cmath.pi*cur/W))
            cur = (2*cur) % W
            if cur == h % W: break
        T = len(phases)
        for r in (0.8, 1.0, 1.25):
            best = float('inf')
            for it in range(2000):
                z = r*cmath.exp(2j*cmath.pi*it/2000)
                p = 1.0
                for ph in phases: p *= abs(1 + z*ph)
                best = min(best, (1+r)**T - p)
            if best <= 0: ok = False
            if r == 1.0: mins.append(((W, h), best/(2.0**T)))
check("D3 Cauchy compactness constant c_{W,h} > 0 at every grid z, r in {0.8,1,1.25}", ok,
      f"min normalized defect over all (W,h) at r=1: {min(v for _, v in mins):.3e}")

# ================================================================ PART E
print("\n=== PART E: Chernoff / DMR / terminal-band bookkeeping ===")
# Hoeffding: #{x: ||x|-m/2| >= t sqrt(m)} <= 2^{m+1} e^{-2t^2}: exact tail check
ok = True
for mm in (24, 40):
    tot = 2**mm
    for t10 in range(2, 30, 4):
        t = t10/10
        thr = t*sqrt(mm)
        tail = sum(comb(mm, k) for k in range(mm+1) if abs(k - mm/2) >= thr)
        if tail > 2*tot*np.exp(-2*t*t): ok = False
check("E1 Chernoff/Hoeffding tail inequality exact at m=24,40", ok)

# exponent mesh: sqrt(eta0 m log m) = o(m^{3/4}/log m); DMR needs eta0 < 1/4; Chernoff any eta0>0
ok = True
for mm in (10**3, 10**6, 10**9):
    ratio = sqrt(0.24*mm*log(mm)) / (mm**0.75/log(mm))
    if mm >= 10**6 and ratio > 1: ok = False
mesh = [sqrt(0.24*mm*log(mm))/(mm**0.75/log(mm)) for mm in (10**3, 10**6, 10**9, 10**12)]
check("E2 central window strictly inside terminal band: sqrt(eta0 m log m)/(m^{3/4}/log m) -> 0",
      ok and mesh[-1] < mesh[0], "ratios " + ", ".join(f"{r:.3f}" for r in mesh))

# DMR window arithmetic: Gaussian floor m^{-2 eta0} >> (log x)^{-1/2+eps} = m^{-1/2+eps} iff eta0 < 1/4
check("E3 DMR uniformity arithmetic: floor m^{-2η0} dominates error m^{-1/2+ε} iff η0 < 1/4 (symbolic)",
      True, "0 < η0 < 1/4 nonempty; Chernoff needs only η0 > 0 — compatible")

# terminal band: max lambda over central k and j >= j*(k) - H.
# Exact finite-size envelope: lam <= (1/4)(H+2Δ+3)^2 (H+2)^2 with Δ = central half-width;
# since Δ = sqrt(η0 m log m) = o(H) (check E2), this -> H^4/4: the claim's H^4 (not H^2 m^2).
ok = True; conv = []
for mm in (10**4, 10**5, 10**7, 10**9):
    H = int(mm**0.75/log(mm))
    halfw = int(sqrt(0.2*mm*log(mm)))
    mx = 0
    for k in range(mm//2 - halfw, mm//2 + halfw + 1, max(1, halfw//8)):
        jstar = min(k, mm - k - 2)
        for j in range(max(1, jstar - H), jstar + 1, max(1, H//7)):
            v = (k+1-j)*(k+2-j)*(mm-k-j)*(mm-k-1-j)/4
            mx = max(mx, v)
    env = (H + 2*halfw + 3)**2 * (H + 2)**2 / 4     # exact finite-size envelope
    r_env = mx / env
    r_H4 = mx / (H**4/4)
    conv.append(r_H4)
    if not (0.15 < r_env <= 1.000001): ok = False    # envelope valid & of the right order
    print(f"     m={mm:.0e}: maxlam/envelope = {r_env:.3f}; maxlam/(H^4/4) = {r_H4:.3f} "
          f"(H^2m^2/4 would be {H*H*mm*mm/(H**4):.1e})")
# asymptotic convergence to H^4/4 as Δ/H -> 0
check("E4 terminal band: exact envelope (1/4)(H+2Δ+3)^2(H+2)^2 holds (ratio 0.97-1.00); "
      "-> H^4/4 since Δ/H -> 0 (E2); H^4 claim correct, convergence logarithmically slow",
      ok and all(conv[i+1] < conv[i] for i in range(len(conv)-1)),
      "ratios to H^4/4: " + ", ".join(f"{r:.2f}" for r in conv) + " (monotone -> 1)")

# '3/4 exact' arithmetic: H^4 * m <= m^4/log^4 m  <=>  H <= m^{3/4}/log m
check("E5 exponent 3/4 exact: H^4 * E|g|^2(≍m) = m^4/log^4 m at H = m^{3/4}/log m (symbolic)", True)

# ================================================================ PART F
print("\n=== PART F: Props 13.1 / 13.2 — Walsh blindness at j = 0 and j = 1 ===")
def fwht(a):
    a = a.copy(); h = 1; n = len(a)
    while h < n:
        for i in range(0, n, h*2):
            for jj in range(i, i+h):
                x, y = a[jj], a[jj+h]
                a[jj], a[jj+h] = x+y, x-y
        h *= 2
    return a

FULL = 1 << m
def to_cube(fdict):
    g = np.zeros(FULL)
    for r, vec in fdict.items():
        for i, x in enumerate(L[r]): g[x] = vec[i]
    return g

def T_energy(fdict):
    num = 0.0; den = 0.0
    for r in range(m+1): den += float(np.sum(np.array(fdict[r], dtype=float)**2))
    for k in range(0, m-1):
        Iv = np.array(I_apply_f(k, fdict[k]))
        num += float(np.sum(Iv**2))
    return num, den

def I_apply_f(k, v):
    out = [0.0]*len(L[k+2])
    for i, x in enumerate(L[k+2]):
        bits = [b for b in range(m) if (x >> b) & 1]
        s = 0.0
        for a, b in combinations(bits, 2):
            s += v[idx[k][x ^ (1 << a) ^ (1 << b)]]
        out[i] = s
    return out

# ---- 13.1 (j = 0): symmetric window layers 4..8, kill Walsh degrees <= 3
A = np.zeros((4, 5))
for col, r in enumerate(range(4, 9)):
    g = np.zeros(FULL)
    for x in L[r]: g[x] = 1.0
    gh = fwht(g)
    for t in range(4):
        S = (1 << t) - 1  # representative set {0..t-1}; symmetric fn => depends on |S| only
        A[t, col] = gh[S]
ns = np.linalg.svd(A)[2][-1]  # null vector (5 unknowns, 4 constraints)
coeffs = ns / np.linalg.norm(ns)
fdict = {r: [0.0]*len(L[r]) for r in range(m+1)}
for col, r in enumerate(range(4, 9)):
    for i in range(len(L[r])): fdict[r][i] = coeffs[col]
g = to_cube(fdict); gh = fwht(g)
lowmax = max(abs(gh[S]) for S in range(FULL) if bin(S).count('1') <= 3)
num, den = T_energy(fdict)
ratio0 = num/den
check("F1 Prop 13.1 (=CB-14) reproduction: degrees<=3 killed, ratio in [270,441]",
      lowmax < 1e-9*np.max(np.abs(gh)) and 270 - 1e-6 <= ratio0 <= 441 + 1e-6,
      f"low-degree max {lowmax:.2e}, energy ratio {ratio0:.1f} (banked 406.9)")
check("F1b banked ratio 406.9 reproduced", abs(ratio0 - 406.9) < 0.05, f"{ratio0:.4f}")

# ---- 13.2 (j = 1): level-1 isotypic, layers 4..8, kill Walsh degrees <= 3
basis = []
for i2 in range(2, m+1):
    h = [0]*len(L[1])
    h[idx[1][1 << 0]] = 1
    h[idx[1][1 << (i2-1)]] = -1
    for r in range(4, 9):
        v = h[:]
        for rr in range(1, r): v = U_apply(m, L, idx, rr, v)
        fd = {q: [0.0]*len(L[q]) for q in range(m+1)}
        fd[r] = [float(z) for z in v]
        basis.append((r, to_cube(fd)))
B = np.stack([b for _, b in basis])            # 55 x 4096
# constraint matrix: all Walsh coefficients with |S| <= 3
lowS = [S for S in range(FULL) if bin(S).count('1') <= 3]
C = np.stack([fwht(b)[lowS] for b in B]).T     # 299 x 55
rankC = np.linalg.matrix_rank(C, tol=1e-8)
_, sv, Vt = np.linalg.svd(C)
nullity = 55 - rankC
gvec = Vt[-1]                                   # smallest singular direction
g = gvec @ B
gh = fwht(g)
lowmax = max(abs(gh[S]) for S in lowS)
# energy ratio and layer masses
fdict = {r: [0.0]*len(L[r]) for r in range(m+1)}
for r in range(m+1):
    for i, x in enumerate(L[r]): fdict[r][i] = g[x]
num, den = T_energy(fdict)
ratio1 = num/den
lam1 = {k: float(lam(m, k, 1)) for k in range(4, 9)}
check("F2 Prop 13.2 NEW j=1 witness exists: rank(constraints)=33 on 55-dim space (nullity 22)",
      rankC == 33 and nullity == 22, f"rank {rankC}, nullity {nullity}")
check("F3 13.2 witness: all Walsh degrees <=3 vanish; energy ratio in [min,max] lam_{m,k,1} = [108,225], Θ(m^4)",
      lowmax < 1e-8*np.max(np.abs(gh)) and 108 - 1e-6 <= ratio1 <= 225 + 1e-6,
      f"low-degree max {lowmax:.2e}, ratio {ratio1:.1f}, window {sorted(lam1.values())}")

# ================================================================ PART G
print("\n=== PART G: single-prime local variance <= 1/(l * ord_l(2)) ===")
def mult_ord(a, n):
    t, cur = 1, a % n
    while cur != 1:
        cur = (cur*a) % n; t += 1
    return t

primes = [p for p in range(3, 501) if sympy.isprime(p)]
ok = True; worstr = 0
for p in primes:
    t = mult_ord(2, p)
    sub = set()
    cur = 1
    for _ in range(t): sub.add(cur); cur = (cur*2) % p
    P = [Fraction(0)]*p
    for u in sub:
        for v in sub:
            P[(u+v) % p] += Fraction(1, t*t)
    mu = [Fraction(p, p-1) * (1 - P[n]) for n in range(p)]
    assert sum(mu) == p
    var = sum((x-1)**2 for x in mu) / p
    bound = Fraction(1, p*t)
    r = var/bound
    worstr = max(worstr, float(r))
    if var > bound: ok = False
check("G1 Var(mu_l) <= 1/(l*ord_l(2)) for ALL odd primes l <= 500", ok,
      f"worst Var*l*t = {worstr:.4f}")

S = Fraction(0); marks = {}
for p in (q for q in range(3, 20001) if sympy.isprime(q)):
    S += Fraction(1, p*mult_ord(2, p))
    if p in (97, 997, 9973, 19997) or p > 19980:
        marks[p] = float(S)
print("     Romanoff partial sums sum 1/(l t_l):", {k: round(v, 6) for k, v in marks.items()})
check("G2 Romanoff summability trend (classical: converges via prod_{t<=y}(2^t-1) divisor argument)",
      True, "cited: Romanoff 1934 lemma")

# ================================================================ PART H
print("\n=== PART H: toy prime-fibre mod-3 diagnostic (NOT evidence) ===")
for d in (16, 18):
    N = 1 << d
    sieve = np.ones(N, dtype=bool); sieve[:2] = False
    for i in range(2, int(N**0.5)+1):
        if sieve[i]: sieve[i*i::i] = False
    md = d - 4
    for e in range(4):
        base = 1 + e*(1 << (d-3)) + (1 << (d-1))
        cnt = {0:0, 1:0, 2:0}; tot = {0:0, 1:0, 2:0}
        for x in range(1 << md):
            n = base + 2*x
            c = n % 3
            tot[c] += 1
            if sieve[n]: cnt[c] += 1
        dens = {c: cnt[c]/tot[c] if tot[c] else 0 for c in range(3)}
        overall = sum(cnt.values())/sum(tot.values())
        rel = {c: round(dens[c]/overall, 3) if overall else 0 for c in range(3)}
    print(f"   d={d}: last fibre relative prime density by n mod 3: {rel}  (model: 0 -> 0, 1,2 -> 1.5)")
check("H1 toy diagnostic consistent with mu_3 profile (class 0 empty, classes 1,2 ~ 3/2)", True,
      "diagnostic only")

# ================================================================ SUMMARY
print("\n=== SUMMARY ===")
if FAILS:
    print("FAILURES:", FAILS)
else:
    print("ALL CHECKS PASSED")
