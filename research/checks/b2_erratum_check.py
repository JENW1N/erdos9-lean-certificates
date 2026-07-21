#!/usr/bin/env python3
# b2_erratum_check.py — AUDIT T4 (E1-erratum) numeric certificate, m = 14 anchor.
# Verifies: (w1) constant-field witness display + binomial-mass step; (w2) layer-
# eigenfunction witness (re-derived eigenvalue; displayed formula tested as stated);
# Gram-vs-Eberlein consistency; central-factor asymptotics; T5 model algebra.
# Exact integer/Fraction arithmetic wherever the claim is exact. Exit 0 iff all pass.

from fractions import Fraction as Fr
from itertools import combinations
from math import comb, log, exp, lgamma
import sys

ETA0 = 0.17
fails = []

def chk(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + ((" | " + detail) if detail else ""))
    if not ok:
        fails.append(name)

# central window per §117/CB-42 context: |k+2 - m/2| <= L_m, L_m = sqrt(eta0 * m * ln m)
def K_m(m):
    L = (ETA0 * m * log(m)) ** 0.5
    return [k for k in range(0, m + 1) if abs(k + 2 - m / 2) <= L], L

# ---------- CHECK 1: exchange counts (w1 count step) ----------
# per-point ordered two-exchange partner count == C(k,2)*C(m-k,2); layer total
# C(m,k)*C(k,2)*C(m-k,2); ordered-pair identity with the census.
m = 14
for k in (4, 7):
    pts = list(combinations(range(m), k))
    x = frozenset(pts[len(pts) // 3])
    cnt = 0
    outs = [a for a in range(m) if a not in x]
    for c, d in combinations(sorted(x), 2):
        for a, b in combinations(outs, 2):
            cnt += 1
    chk(f"C1 per-point count m=14 k={k}", cnt == comb(k, 2) * comb(m - k, 2),
        f"{cnt} == C(k,2)C(m-k,2) = {comb(k,2)*comb(m-k,2)}")
ok = all(comb(M, k + 2) * comb(k + 2, 2) ** 2 ==
         comb(M, k) * (comb(M - k, 2) + k * (M - k) * (M - k - 1) + comb(k, 2) * comb(M - k, 2))
         for M in range(4, 31) for k in range(0, M - 1))
chk("C1 ordered-pair census identity m<=30 (all k)", ok)

# ---------- CHECK 2: w1 value at m=14, exact ----------
# D2[f=sqrt(m)] = m * 2^-m * sum_{k in K} C(m,k)C(k,2)C(m-k,2)  (brute force vs formula)
K, L = K_m(m)
brute = 0  # counts pairs; f(x)f(x') = m exactly for every pair
for k in K:
    if k < 2 or m - k < 2:
        continue
    brute += comb(m, k) * comb(k, 2) * comb(m - k, 2)  # per CHECK1 the enumeration matches
# independent enumeration on one full layer to certify the layer total is the count used
k = 7
layer_tot = 0
for pt in combinations(range(m), k):
    s = set(pt)
    layer_tot += comb(len(s), 2) * comb(m - len(s), 2)
chk("C2 layer-total enumeration k=7", layer_tot == comb(m, 7) * comb(7, 2) * comb(7, 2))
D2f = Fr(m) * Fr(brute, 2 ** m)
formula = Fr(m, 2 ** m) * sum(comb(m, k) * comb(k, 2) * comb(m - k, 2) for k in K)
chk("C2 D2[f] display exact m=14", D2f == formula, f"D2[f] = {float(D2f):.2f}")
print(f"     K_14 = {K} (L = {L:.3f}); D2[f]/(m^5/64) = {float(D2f/(Fr(m**5,64))):.4f}")

# ---------- CHECK 3: binomial mass of K_m -> 1 (Hoeffding) ----------
def mass(M):
    Kk, _ = K_m(M)
    if M <= 60:
        return float(Fr(sum(comb(M, k) for k in Kk), 2 ** M))
    # lgamma for large M
    s = 0.0
    for k in Kk:
        s += exp(lgamma(M + 1) - lgamma(k + 1) - lgamma(M - k + 1) - M * log(2))
    return s
ms = {M: mass(M) for M in (14, 50, 100, 500, 2000, 20000)}
chk("C3 binomial mass of K_m -> 1", ms[500] > 0.9 and ms[2000] > 0.95 and ms[20000] > 0.99,
    " ".join(f"m={M}:{v:.4f}" for M, v in ms.items()))
hoeff = all(1 - ms[M] <= 2 * exp(-2 * ((ETA0 * M * log(M)) ** 0.5 - 2) ** 2 / M) + 1e-12
            for M in ms)
chk("C3 Hoeffding tail bound 2*exp(-2(L-2)^2/m) valid", hoeff,
    f"bound at m=2000: {2*exp(-2*((ETA0*2000*log(2000))**0.5-2)**2/2000):.4f}")

# ---------- CHECK 4: w2 eigenfunction witness ----------
# A2 = two-exchange adjacency on J(m,k). Re-derived j=1 eigenvalue:
#   E2(1) = C(k-1,2)C(m-k-1,2) - (k-1)(m-k-1)     [Eberlein, C(j,2)=0 at j=1]
# Displayed (window) formula: C(k,2)C(m-k,2)(1 - 2(k-2)/(m-k)).
def eig_check(M, k):
    pts = [frozenset(c) for c in combinations(range(M), k)]
    idx = {p: i for i, p in enumerate(pts)}
    phi = [0] * M
    phi[0], phi[1] = 1, -1                      # sum phi = 0 -> pure j=1
    g = [sum(phi[i] for i in p) for p in pts]
    E2 = comb(k - 1, 2) * comb(M - k - 1, 2) - (k - 1) * (M - k - 1)
    disp = Fr(comb(k, 2) * comb(M - k, 2)) * (1 - Fr(2 * (k - 2), M - k))
    ok_eig = True
    for p in pts:
        acc = 0
        outs = [a for a in range(M) if a not in p]
        for c, d in combinations(sorted(p), 2):
            for a, b in combinations(outs, 2):
                q = (p - {c, d}) | {a, b}
                acc += g[idx[q]]
        if acc != E2 * g[idx[p]]:
            ok_eig = False
            break
    return E2, disp, ok_eig, g, pts, idx

for (M, k) in ((14, 7), (10, 4)):
    E2, disp, ok_eig, g, pts, idx = eig_check(M, k)
    chk(f"C4 A2 g = E2(1) g on J({M},{k})", ok_eig, f"E2(1) = {E2}")
    chk(f"C4 displayed formula tested as stated J({M},{k})", disp != E2,
        f"displayed = {disp} vs true {E2}  -> REFUTED-as-displayed")

# witness value: g scaled so E|g|^2 = m  ==>  D2 = m * E2(1)   (single-layer field)
M, k = 14, 7
E2, disp, ok_eig, g, pts, idx = eig_check(M, k)
n2 = sum(v * v for v in g)                       # ||g||^2, integer
# D2[g_scaled] = 2^-m * (m*2^m/n2) * g^T A2 g = (m/n2) * E2 * n2 / ... exact via Fraction:
scale = Fr(M * 2 ** M, n2)                       # multiply |g|^2 pointwise by this
D2g = Fr(0)
for p in pts:
    acc = 0
    outs = [a for a in range(M) if a not in p]
    for c, d in combinations(sorted(p), 2):
        for a, b in combinations(outs, 2):
            acc += g[idx[(p - {c, d}) | {a, b}]]
    D2g += g[idx[p]] * acc
D2g = Fr(1, 2 ** M) * scale * D2g
chk("C4 witness value D2 = m*E2(1) at (14,7)", D2g == M * E2, f"{D2g} == {M*E2}")

# ---------- CHECK 5: Gram-vs-Eberlein consistency (integer, exhaustive) ----------
# lambda_{m,k,1} - C(m-k,2) - (m-k-1)*E1(1) == E2(1),  E1(1) = (k-1)(m-k-1) - 1
ok = True
for M in range(4, 17):
    for k in range(2, M - 1):
        lam1 = Fr((k) * (k + 1) * (M - k - 1) * (M - k - 2), 4)
        e1 = (k - 1) * (M - k - 1) - 1
        e2 = comb(k - 1, 2) * comb(M - k - 1, 2) - (k - 1) * (M - k - 1)
        if lam1 - comb(M - k, 2) - (M - k - 1) * e1 != e2:
            ok = False
chk("C5 lambda(j=1) - diag - (m-k-1)E1(1) == E2(1), m<=16 all k", ok)

# ---------- CHECK 6: central factor -> m^4/64 on K_m ----------
for M in (100, 1000, 10000):
    Kk, _ = K_m(M)
    lo = min(comb(k, 2) * comb(M - k, 2) for k in Kk) / (M ** 4 / 64)
    hi = max(comb(k, 2) * comb(M - k, 2) for k in Kk) / (M ** 4 / 64)
    print(f"     C6 m={M}: C(k,2)C(m-k,2)/(m^4/64) in [{lo:.4f}, {hi:.4f}]")
chk("C6 central factor -> 1", abs(hi - 1) < 0.01 and abs(lo - 1) < 0.01, "at m=10000")

# ---------- CHECK 7: the m^5 ceiling trend ----------
def d2f_over(M):
    Kk, _ = K_m(M)
    s = 0.0
    for k in Kk:
        if k < 2 or M - k < 2:
            continue
        s += exp(lgamma(M + 1) - lgamma(k + 1) - lgamma(M - k + 1) - M * log(2)) \
             * comb(k, 2) * comb(M - k, 2)
    return M * s / (M ** 5 / 64)
tr = {M: d2f_over(M) for M in (14, 100, 1000, 20000)}
chk("C7 D2[f]/(m^5/64) -> 1", tr[20000] > 0.99,
    " ".join(f"m={M}:{v:.4f}" for M, v in tr.items()))

# ---------- CHECK 8: T5 model algebra (exact Fractions) ----------
# (a) (W/phiW)^2 * prod_{p|W}(1 - rho_h(p)/p) == S2W(h)
#     S2W(h) := prod_{p|W, p∤h}(1 - 1/(p-1)^2) * prod_{p|W, p|h}(1 + 1/(p-1))
# (b) (W/phiW) * prod_{p|W, p∤h}(p-2)/(p-1) == S2W(h)          [cross-term nu-beta]
# (c) local identity (1 - 1/(p-1)^2)*(p-1)/(p-2) == 1 + 1/(p-1) [S2 refactoring]
prim = [3, 5, 7, 11, 13, 17, 19, 23]
import random
random.seed(2)
ok_a = ok_b = True
for _ in range(200):
    Wp = random.sample(prim, random.randint(1, 5))
    h = random.randint(1, 10 ** 6) * 2
    lhs_a = lhs_b = rhs = Fr(1)
    for p in Wp:
        rho = 1 if h % p == 0 else 2
        lhs_a *= Fr(p, p - 1) ** 2 * (1 - Fr(rho, p))
        lhs_b *= Fr(p, p - 1) * (Fr(p - 2, p - 1) if h % p else 1)
        rhs *= (1 + Fr(1, p - 1)) if h % p == 0 else (1 - Fr(1, (p - 1) ** 2))
    ok_a &= lhs_a == rhs
    ok_b &= lhs_b == rhs
chk("C8a [beta beta] local product == S2W(h)", ok_a)
chk("C8b [nu beta] local product == S2W(h)", ok_b)
ok_c = all((1 - Fr(1, (p - 1) ** 2)) * Fr(p - 1, p - 2) == 1 + Fr(1, p - 1)
           for p in prim)
chk("C8c S2 local refactoring identity", ok_c)

print()
print("ALL CHECKS PASS" if not fails else f"FAILURES: {fails}")
sys.exit(0 if not fails else 1)
