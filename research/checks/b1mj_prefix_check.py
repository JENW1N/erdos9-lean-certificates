#!/usr/bin/env python3
"""AUDIT B3 numeric certificate: prefix-sector closure (FABLE_BATCH1_TRIAGE B3).
Checks:
  A. Algebra: S_q-orbit = prefix-cell structure; cell-averaging projection;
     Johnson eigenvalues/multiplicities vs lambda_{m,k,j}; strict decrease
     (distinctness) on 0..j*(k); T*T preserves U (EXACT integer check);
     U = sum_j (U cap V_j) with dim C(t,j); degree cap (j>t components vanish);
     Q_j preserves U; boundary demo t > j*(k).
  B. Arithmetic bookkeeping: iota_d cell = dyadic interval x digit-sum (exact,
     d=16); two-endpoint differencing identity; fibre preservation; small-scale
     Gaussian-matching diagnostic (informational).
  C. Local model: joint-modulus slice equidistribution, Cauchy/saddle bound,
     exponential decay in q at fixed W (one modulus, no tensorization).
  D. Budget arithmetic: 2^t * m^{-1/2+2eta+eps} threshold alpha < 1/2-2eta0.
"""
import numpy as np
from itertools import combinations
from math import comb, log, exp, pi, sqrt

TOL = 1e-9
fails = []

def check(name, ok, extra=""):
    s = "PASS" if ok else "FAIL"
    print(f"[{s}] {name} {extra}")
    if not ok:
        fails.append(name)

# ---------------------------------------------------------------- Part A
def layer_masks(m, k):
    return [sum(1 << i for i in c) for c in combinations(range(m), k)]

def up_matrix(m, r):
    """D^T restricted: layer r -> r+1 map U (containment)."""
    lo = layer_masks(m, r); hi = layer_masks(m, r + 1)
    idx = {w: i for i, w in enumerate(lo)}
    M = np.zeros((len(hi), len(lo)))
    for j, w in enumerate(hi):
        for i in range(m):
            if w >> i & 1:
                M[j, idx[w ^ (1 << i)]] += 1.0
    return M  # (U f)(w') = sum_{w subset w', |w|=r} f(w)

def I_k_matrix(m, k):
    """Up-2 containment matrix layer k -> layer k+2 (0/1)."""
    lo = layer_masks(m, k); hi = layer_masks(m, k + 2)
    idx = {w: i for i, w in enumerate(lo)}
    M = np.zeros((len(hi), len(lo)), dtype=np.int64)
    for j, w in enumerate(hi):
        bits = [i for i in range(m) if w >> i & 1]
        for a in range(len(bits)):
            for b in range(a + 1, len(bits)):
                M[j, idx[w ^ (1 << bits[a]) ^ (1 << bits[b])]] = 1
    return M

def lam(m, k, j):
    return 0.25 * (k + 1 - j) * (k + 2 - j) * (m - k - j) * (m - k - 1 - j)

def harmonic_spaces(m, k):
    """V_j on layer k as orthonormal bases, j = 0..min(k, m-k), via
    V_j = U^{k-j}(ker D cap layer j)."""
    out = {}
    for j in range(0, min(k, m - k) + 1):
        # ker D on layer j: D = up_matrix(m, j-1)^T acting layer j -> j-1
        if j == 0:
            H = np.ones((1, 1))
        else:
            Dj = up_matrix(m, j - 1).T  # layer j -> layer j-1
            _, s, Vt = np.linalg.svd(Dj)
            rank = int((s > 1e-8).sum())
            H = Vt[rank:].T  # null space basis, columns
        V = H
        for r in range(j, k):
            V = up_matrix(m, r) @ V
        # orthonormalize
        Q, R = np.linalg.qr(V)
        keep = np.abs(np.diag(R)) > 1e-8
        out[j] = Q[:, keep]
        assert out[j].shape[1] == comb(m, j) - (comb(m, j - 1) if j else 0)
    return out

def audit_algebra(m, k, t, expect_clean=True):
    print(f"\n--- Algebra m={m}, k={k}, t={t}  (j*={min(k, m-k-2)}, q={m-t}) ---")
    jstar = min(k, m - k - 2)
    L = layer_masks(m, k); n = len(L)
    top = list(range(m - t, m))  # top t coordinates
    # A.1 cells = S_q orbits = patterns with feasible bottom weight
    cellid = {}
    for i, w in enumerate(L):
        patt = tuple((w >> c) & 1 for c in top)
        cellid.setdefault(patt, []).append(i)
    feas = [p for p in range(2 ** t)
            if 0 <= k - bin(p).count("1") <= m - t]
    check("A1 #cells == #feasible patterns", len(cellid) == len(feas),
          f"({len(cellid)} cells)")
    full = len(cellid) == 2 ** t
    check("A1b all 2^t patterns realized (t <= min(k,m-k))",
          full == (t <= min(k, m - k)))
    # S_q-orbit check: two layer points in same cell iff same top pattern
    # (orbit of S_{m-t} on bottom coords with fixed weight = all such) - by
    # construction of cellid this IS the partition; verify orbit transitivity:
    # any two same-cell masks differ only in bottom coords with equal weight.
    ok = True
    for patt, idxs in cellid.items():
        wts = {bin(L[i] & ((1 << (m - t)) - 1)).count("1") for i in idxs}
        ok &= len(wts) == 1
    check("A1c same-cell => same bottom weight (orbit structure)", ok)

    # A.2 projection = cell averaging
    P = np.zeros((n, n))
    for idxs in cellid.values():
        for i in idxs:
            for j2 in idxs:
                P[i, j2] = 1.0 / len(idxs)
    check("A2 P symmetric idempotent",
          np.abs(P - P.T).max() < TOL and np.abs(P @ P - P).max() < TOL)

    # A.3 spectrum of A = I_k^T I_k vs formula
    Ik = I_k_matrix(m, k)
    A = (Ik.T @ Ik)  # integer
    ev = np.linalg.eigvalsh(A.astype(float))
    pred = []
    for j in range(0, min(k, m - k) + 1):
        pred += [lam(m, k, j)] * (comb(m, j) - (comb(m, j - 1) if j else 0))
    # pad with zeros if layer dim exceeds sum of mults (it should not)
    check("A3a multiplicity sum == layer dim", len(pred) == n)
    ev_s, pred_s = np.sort(ev), np.sort(np.array(pred))
    check("A3b spectrum matches lambda_{m,k,j} multiset",
          np.abs(ev_s - pred_s).max() < 1e-6,
          f"(max dev {np.abs(ev_s - pred_s).max():.2e})")
    # A.4 strict decrease on 0..j*, positive there, zero after
    lams = [lam(m, k, j) for j in range(0, min(k, m - k) + 1)]
    ok = all(lams[j] > lams[j + 1] for j in range(jstar)) and \
         all(lams[j] > 0 for j in range(jstar + 1)) and \
         all(abs(lams[j]) < 1e-12 for j in range(jstar + 1, min(k, m - k) + 1))
    check("A4 lambda strictly decreasing & >0 on 0..j*, =0 beyond", ok)

    # A.5 EXACT integer check: A maps cell indicators to cell-constant vectors
    ok = True
    for idxs in cellid.values():
        u = np.zeros(n, dtype=np.int64); u[idxs] = 1
        v = A @ u
        for idxs2 in cellid.values():
            if len({int(v[i]) for i in idxs2}) != 1:
                ok = False
    check("A5 T*T preserves U (exact integer, all cells)", ok)

    # A.6 harmonic decomposition of U
    Vs = harmonic_spaces(m, k)
    # verify A acts as lambda_j on V_j
    ok = all(np.abs(A.astype(float) @ Vs[j] - lam(m, k, j) * Vs[j]).max() < 1e-6
             for j in Vs)
    check("A6a A|V_j = lambda_j (direct harmonic build)", ok)
    B = np.zeros((n, len(cellid)))
    for c, idxs in enumerate(cellid.values()):
        B[idxs, c] = 1.0 / sqrt(len(idxs))
    BU, _ = np.linalg.qr(B)
    BU = BU[:, :len(cellid)]
    dims = {}
    clean = True
    for j, Vj in Vs.items():
        G = (BU.T @ Vj) @ (Vj.T @ BU)
        e = np.linalg.eigvalsh(G)
        d01 = all(min(abs(x), abs(x - 1)) < 1e-7 for x in e)
        clean &= d01
        dims[j] = int(round(e.sum()))
    if expect_clean:
        check("A6b Gram eigenvalues all 0/1 (U splits along V_j)", clean)
        ok = all(dims.get(j, 0) == (comb(t, j) if j <= t else 0)
                 for j in Vs)
        check("A6c dim(U cap V_j) = C(t,j), 0 for j>t (degree cap)", ok,
              f"dims={dims}")
        check("A6d sum_j>=1 dims = 2^t - 1",
              sum(dims[j] for j in dims if j >= 1) == 2 ** t - 1)
        # A.7 Q_j preserves U
        ok = True
        for j, Vj in Vs.items():
            Qj = Vj @ Vj.T
            R = Qj @ B
            ok &= np.abs(R - P @ R).max() < 1e-7
        check("A7 Johnson projections Q_j preserve U", ok)
    else:
        print(f"  [demo] boundary case t>j*: 0/1-clean={clean}, dims={dims}")
    return dims

audit_algebra(10, 5, 3)
audit_algebra(10, 4, 2)
audit_algebra(10, 3, 3)
audit_algebra(9, 4, 3)
audit_algebra(12, 6, 3)
# boundary demo: t > j*(k) (outside the (MJ) band scope)
audit_algebra(9, 2, 3, expect_clean=False)

# ---------------------------------------------------------------- Part B
print("\n--- Arithmetic bookkeeping d=16 (m=14), t=3 ---")
d = 16; m = d - 2; N = 1 << d
sieve = np.ones(N + 1, dtype=bool); sieve[:2] = False
for i in range(2, int(N ** .5) + 1):
    if sieve[i]:
        sieve[i * i::i] = False
primes = set(np.nonzero(sieve)[0].tolist())

t = 3
for k in [5, 6, 7]:
    K = k + 2
    # cube side: w subset {1..m}, |w|=k ; n = 2^{d-1} + 1 + sum 2^i
    ok_int = True; ok_diff = True; ok_s2 = True
    for pat in range(2 ** t):
        pbits = [(d - 1 - t + i) for i in range(t) if pat >> i & 1]
        # top free positions are d-1-t .. d-2  == 12..14 here (d-1 pinned)
        A0 = (1 << (d - 1)) + sum(1 << p for p in pbits)
        B0 = A0 + (1 << (d - 1 - t))
        # direct cell: all n = 2^{d-1}+1+sum_{i in w}2^i, w|_{top}=pattern
        cell = set()
        wt_bot = k - len(pbits)
        if 0 <= wt_bot <= m - t:
            for c in combinations(range(1, d - 1 - t), wt_bot):
                n0 = (1 << (d - 1)) + 1 + sum(1 << i for i in c) \
                     + sum(1 << p for p in pbits)
                cell.add(n0)
        # interval description
        ival = {n0 for n0 in range(A0, B0)
                if n0 & 1 and bin(n0).count("1") == K}
        ok_int &= cell == ival
        ok_s2 &= all(bin(n0).count("1") == K for n0 in cell)
        # two-endpoint differencing for the PRIME count
        FB = sum(1 for p in primes if p < B0 and bin(p).count("1") == K)
        FA = sum(1 for p in primes if p < A0 and bin(p).count("1") == K)
        direct = sum(1 for n0 in cell if n0 in primes)
        ok_diff &= (FB - FA) == direct
        # fibre preservation: every prime counted lies in the cell's interval
        # and is odd > N/2 (automatic; spot assert)
        ok_diff &= all(p > N // 2 and p & 1
                       for p in primes if A0 <= p < B0
                       and bin(p).count("1") == K)
    check(f"B1 k={k}: cell == dyadic interval x {{s2=k+2, odd}} (exact)", ok_int)
    check(f"B2 k={k}: digit-sum k+2 bookkeeping", ok_s2)
    check(f"B3 k={k}: two-endpoint differencing == direct cell prime count",
          ok_diff)

# Gaussian-matching diagnostic (informational, small scale)
print("  [info] per-cell prime density vs binomial share (d=16, k=7):")
K = 9; k = 7
tot = sum(1 for p in primes if p >= N // 2 and bin(p).count("1") == K)
for pat in [0, 3, 7]:
    pbits = [12 + i for i in range(3) if pat >> i & 1]
    A0 = (1 << 15) + sum(1 << p for p in pbits); B0 = A0 + (1 << 12)
    cnt = sum(1 for p in primes if A0 <= p < B0 and bin(p).count("1") == K)
    b = comb(11, k - len(pbits))
    share = b / sum(comb(11, k - bin(pp).count("1")) for pp in range(8)
                    if 0 <= k - bin(pp).count("1") <= 11)
    print(f"    pattern {pat:03b}: count={cnt}, binomial share pred="
          f"{tot * share / 8 * 8:.1f} (ratio {cnt / (tot * share):.3f})")

# ---------------------------------------------------------------- Part C
print("\n--- Local model: joint-modulus slice equidistribution, W=15 ---")
W = 15
rates = []
for q in [8, 12, 16, 20, 24, 28]:
    ell = q // 2
    worst = 0.0
    worst_bound = 0.0
    for c in range(1, W):
        om = [np.exp(2j * pi * ((c * pow(2, i, W)) % W) / W)
              for i in range(1, q + 1)]
        # exact coefficient of u^ell in prod (1 + om_i u)
        poly = np.zeros(q + 1, dtype=complex); poly[0] = 1
        for o in om:
            poly[1:] = poly[1:] + o * poly[:-1]
        coef = abs(poly[ell])
        worst = max(worst, coef / comb(q, ell))
        # Cauchy bound at r = ell/(q-ell) (=1 here): coef <= r^-l max_th
        # prod |1 + om_i r e^{i th}| ; max over theta grid (grid max <= true
        # max, and coef <= true max by Cauchy; assert grid form with slack)
        r = ell / (q - ell)
        ths = np.exp(1j * np.linspace(0, 2 * pi, 720, endpoint=False))
        prods = [np.prod([abs(1 + o * r * th) for o in om]) for th in ths]
        bnd = max(prods) / r ** ell / comb(q, ell)
        worst_bound = max(worst_bound, bnd)
        assert coef / comb(q, ell) <= bnd * (1 + 1e-6), "Cauchy shape violated"
    rates.append((q, worst, worst_bound))
    print(f"    q={q:2d}: max_c |cell char sum|/C(q,l) = {worst:.3e}, "
          f"saddle bound {worst_bound:.3e}")
qs = np.array([r[0] for r in rates], dtype=float)
le = np.log([r[1] for r in rates]); lb = np.log([r[2] for r in rates])
ce, be = np.polyfit(qs, le, 1); cb, bb = np.polyfit(qs, lb, 1)
r2e = 1 - np.var(le - (ce * qs + be)) / np.var(le)
print(f"    fit: error ~ e^({ce:.3f} q) (R2={r2e:.5f}); "
      f"Cauchy bound ~ e^({cb:.3f} q)")
check("C1 equidistribution error decays exponentially in q",
      ce < -0.05 and r2e > 0.999, f"(rate {ce:.3f})")
check("C2 Cauchy circle-max bound valid (shape) and exponentially decaying",
      cb < -0.05 and all(b < 1 for _, _, b in rates[1:]))
# non-constancy: ord_15(2)=4 => the omega-sequence has period 4, non-constant
ords = {c: len({pow(2, i, int(W // np.gcd(c, W))) for i in range(1, 20)})
        for c in range(1, W)}
check("C3 non-constancy: every c!=0 sees >=2 distinct 2-powers mod W/gcd",
      all(v >= 2 for v in ords.values()))

# ---------------------------------------------------------------- Part D
print("\n--- Budget arithmetic ---")
eta0 = 0.17
thr = 0.5 - 2 * eta0
print(f"    eta0={eta0}, threshold alpha* = 1/2-2*eta0 = {thr}")
for alpha, msug in [(0.10, "below"), (0.155, "below"), (0.165, "ABOVE")]:
    vals = [alpha * log(mm, 2) * log(2) - (0.5 - 2 * eta0) * log(mm)
            for mm in (1e6, 1e12, 1e24)]  # log of 2^t * m^{-1/2+2eta0}
    dec2 = vals[2] < vals[1] < vals[0]
    print(f"    alpha={alpha}: log-budget at m=1e6,1e12,1e24 = "
          f"{[f'{v:.1f}' for v in vals]} ({'-> -inf OK' if dec2 else 'DIVERGES'})")
    check(f"D1 alpha={alpha} budget {'closes' if msug=='below' else 'fails'}",
          dec2 == (msug == "below"))
# secondary terms with 2^t = m^alpha, alpha < 1/2 - 2 eta0 < 1/2:
# 2^t * log^{3/2}m/sqrt(m): exponent alpha - 1/2 < 0  OK
check("D2 2^t*log^{3/2}m/m^{1/2} -> 0 for all alpha < 1/2",
      all(a - 0.5 < 0 for a in [0.1, 0.155, thr]))
# PNT: elementary x/log^A x gives rel err m^{alpha+1-A}; A=3 suffices for a<2
check("D3 elementary PNT (any fixed power log^-A) covers alpha < A-1",
      0.16 + 1 - 3 < 0)
# comparison of the three windows' rates at large m
for mm in (1e6, 1e30):
    lm = log(mm)
    print(f"    m={mm:.0e}: t(sqrt log m)={sqrt(lm):.1f}, "
          f"t(0.15 log2 m)={0.15 * lm / log(2):.1f}, "
          f"dim 2^t: {exp(sqrt(lm) * log(2)):.2e} vs m^0.15={mm ** 0.15:.2e}")

print("\n" + ("ALL CHECKS PASS" if not fails else f"FAILURES: {fails}"))
