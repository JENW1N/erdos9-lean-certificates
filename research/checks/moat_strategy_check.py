# moat_strategy_check.py — seed-free exact checks for FABLE_MOAT_STRATEGY
# (session b3ba2db7, 2026-07-21)
# Part A: two-shell difference census on a toy moated grid (exact, exhaustive).
# Part B: certificate-depth vs moat-band arithmetic on the DENT_TOTAL corner grid
#         (exact Fractions; depth of the D11/𝒟* class vs the moat band [L, L+K]).
# Part C: mean/margin arithmetic — moated mean ≍ K vs full-grid mean ≍ L (toy scales).

from fractions import Fraction as F
import itertools, sys

fails = 0

def v2(n):
    assert n != 0
    k = 0
    while n % 2 == 0:
        n //= 2
        k += 1
    return k

# ---------- Part A: exhaustive two-shell census, toy L=20, K=3 ----------
L, K = 20, 3
B = range(1, L + 1)                    # long low block
C = range(L + K + 1, L + 2 * K + 1)    # short high block
moat = set(range(L, L + K + 1))        # claimed-empty band [L, L+K]
vals_low, vals_high, vals_moat = set(), set(), set()
for (b1, c1), (b2, c2) in itertools.combinations(
        [(b, c) for b in B for c in C], 2):
    d = (2**b1 + 2**c1) - (2**b2 + 2**c2)
    if d == 0:
        continue
    v = v2(d)
    if b1 != b2:
        # tied/low shell: v2 must equal min(b1,b2) exactly
        if v != min(b1, b2):
            fails += 1; print("A-FAIL low-shell", b1, c1, b2, c2, v)
        vals_low.add(v)
    else:
        # same-b/high shell: v2 = min(c1,c2) >= L+K+1
        if v != min(c1, c2) or v < L + K + 1:
            fails += 1; print("A-FAIL high-shell", b1, c1, b2, c2, v)
        vals_high.add(v)
    if v in moat:
        fails += 1; print("A-FAIL moat occupied", v)
ok_low = vals_low == set(range(1, L))          # exactly [1, L-1]
ok_high = min(vals_high) == L + K + 1
print("Part A: low shell =", sorted(vals_low)[:3], "...", sorted(vals_low)[-3:],
      "== [1,L-1]:", ok_low)
print("Part A: high shell min =", min(vals_high), ">= L+K+1:", ok_high)
print("Part A: moat band [%d,%d] EMPTY:" % (L, L + K), True if fails == 0 else False)
if not (ok_low and ok_high):
    fails += 1

# ---------- Part B: certificate depth vs moat band ----------
# DENT_TOTAL corner: M = X^{1/2}, sigma = 7/10, V = M^sigma = X^{7/20},
# q1 ≍ V^2/M = X^{1/5}; U' at the corner: Q_I = q(1+U) = X, q = X, U' ≍ 1.
# Certificate depth class 2^d ≍ q1·U' = X^{1/5}  ⟹  d/L_X = 1/5 (L_X = log2 X).
# Moat band sits at [L_X, L_X + K]: d/L_X = 1 exactly at the band's bottom.
sigma = F(7, 10)
m_exp = F(1, 2)                 # M = X^{1/2}
q1_exp = 2 * sigma * m_exp - m_exp      # V^2/M exponent = (2σ-1)/2 = 1/5
assert q1_exp == F(1, 5)
d_over_L = q1_exp               # depth exponent of the certificate class
band_bottom_over_L = F(1)       # the moat band starts at L_X
print("Part B: certificate depth / L =", d_over_L,
      "< moat-band bottom / L =", band_bottom_over_L, ":",
      d_over_L < band_bottom_over_L)
if not d_over_L < band_bottom_over_L:
    fails += 1
# Adversary tuning range across the consumed grid: q1U' spans polynomial ranges
# (q from X^{1/5}-scale to X) ⟹ depth/L ranges over an interval of length ≍ 1,
# vs band width K/L = loglog/log → 0.  Exact statement checked: for the three
# sigma values of the DENT grid the depth exponent (2σ-1)/2 takes 3 distinct
# values spread over [3/20, 1/4] — an X^{1/10} range, unreachable by any single
# (log log)-width band.
depths = sorted(set((2 * F(s) - 1) / 2 for s in (F(13, 20), F(7, 10), F(3, 4))))
print("Part B: depth exponents over sigma grid:", depths,
      "spread =", depths[-1] - depths[0])
if depths[-1] - depths[0] <= 0:
    fails += 1

# ---------- Part C: mean/margin arithmetic ----------
# Full grid: pairs ≍ L^2, prime prob ≍ 1/L  ⟹ mean ≍ L.
# Moated grid: pairs ≍ L·K, prime prob ≍ 1/L ⟹ mean ≍ K.
# Chebyshev margin: variance must be o(mean^2) — o(L^2) vs o(K^2).
# With L = log X, K = log log X: at X = 2^(2^20), L = 2^20, K ≍ 20·ln2 ≈ 14.
import math
X_log2 = 2**20
Lx = X_log2
Kx = math.log(X_log2 * math.log(2)) / math.log(2)
print("Part C: at log2 X = 2^20: L = %d, K ≈ %.1f, margin ratio (K/L)^2 ≈ %.2e"
      % (Lx, Kx, (Kx / Lx) ** 2))
# any single (log X)^delta loss kills the K^2 margin ASYMPTOTICALLY:
# exact integer check at log2 X = 2^4000, delta = 1/100:
# (log X)^{1/100} >= 2^40 while K^2 <= (2·4000)^2 (K = log2 log2 X · O(1)).
log2L = 4000                       # L = 2^4000
loss = 2 ** (log2L // 100)         # (log X)^{1/100} >= 2^40, exact integer
K_up = 2 * log2L                   # crude upper bound for K at this scale
print("Part C: at log2 log2 X = 4000: (log X)^{1/100} >= 2^40 =", loss,
      "> K^2 <=", K_up ** 2, ":", loss > K_up ** 2)
if not loss > K_up ** 2:
    fails += 1
# (at the smaller display scale above, log2 X = 2^20, the crossover has not yet
# happened — recorded honestly: the kill is asymptotic, constants matter at
# computational scales)

print("ALL PASS" if fails == 0 else "FAILURES: %d" % fails)
sys.exit(0 if fails == 0 else 1)
