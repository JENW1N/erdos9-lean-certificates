#!/usr/bin/env python3
# FABLE_U5_BRIDGE_AUDIT_check.py — numeric certificate for FABLE_U5_BRIDGE_AUDIT.md
# Audit B of FABLE_BATCH3_TRIAGE.md U5(c)+(e): kappa-layer removal, McDiarmid
# averaged-mask factorization, narrow dyadic spine (Thm 8.2 parameter dance),
# surrogate low-value closures. Setup: bits a=1..m, iota = 2^{m+1}+1+Sum x_a 2^a,
# X = 2^d = 4*2^m, labels Q_m = ordered disjoint 2-sets (A,B), h_{A,B}=S_B-S_A,
# mask M_{A,B}(x)=1 iff x=1 on A, x=0 on B.
import math, cmath, random, itertools
from math import comb, log, exp, lgamma, sqrt, pi
from fractions import Fraction as Fr
from collections import Counter
random.seed(5)
NP = None
try:
    import numpy as _np
    NP = _np
except Exception:
    pass
PASS = []
FAIL = []
def check(name, cond, detail=""):
    (PASS if cond else FAIL).append(name)
    print(("PASS " if cond else "FAIL ") + name + ((" | " + detail) if detail else ""))

print("== Item 1: kappa-layer removal ==")
# 1a/1b: Gaussian tail of the DMR local CLT (variance m/4, density
# sqrt(2/(pi m)) e^{-2t^2/m}); halfwidth T0 = sqrt(eta0 m log m) => tail prob
# ~ m^{-2 eta0} (up to sqrt(log m)); closed-form Sum_{t>T0} e^{-2t^2/m}
# ~ (m/(4 T0)) e^{-2 T0^2/m}.
eta0 = 0.17
for m in (10**4, 10**5, 10**6):
    T0 = sqrt(eta0 * m * log(m))
    S = 0.0
    t = int(T0) + 1
    while True:
        v = exp(-2.0 * t * t / m)
        S += v
        t += 1
        if v < 1e-30 * (S + 1e-300):
            break
    approx = (m / (4.0 * T0)) * exp(-2.0 * T0 * T0 / m)
    check("1a gauss-tail closed form m=%d" % m, 0.5 < S / approx < 1.5,
          "ratio=%.3f" % (S / approx))
    ptail = 2.0 * sqrt(2.0 / (pi * m)) * S  # two-sided tail probability
    alpha = -log(ptail) / log(m)
    # claim: every kappa < 2 eta0 works; sharp exponent 2 eta0 (+ log corrections)
    check("1b tail exponent m=%d" % m, 2 * eta0 - 0.02 < alpha < 2 * eta0 + 0.25,
          "alpha=%.4f vs 2eta0=%.2f" % (alpha, 2 * eta0))

# 1c: exact binomial (beta/model side): Hoeffding 2 e^{-2T0^2/m} = 2 m^{-2eta0}
# with the SAME factor-2 convention; and binomial tail matches the Gaussian tail.
def binom_tail(m, T):
    # P(|Bin(m,1/2)-m/2| > T) via lgamma, exact enough
    s = 0.0
    k = int(m / 2 + T) + 1
    while k <= m:
        lg = lgamma(m + 1) - lgamma(k + 1) - lgamma(m - k + 1) - m * log(2)
        v = exp(lg)
        s += v
        if v < 1e-30 * s:
            break
        k += 1
    return 2.0 * s
for m in (10**4, 10**5):
    T0 = sqrt(eta0 * m * log(m))
    B = binom_tail(m, T0)
    hoeff = 2.0 * exp(-2.0 * T0 * T0 / m)
    check("1c Hoeffding ineq m=%d" % m, B <= hoeff, "tail=%.3e <= %.3e" % (B, hoeff))
    check("1c Hoeffding = 2*m^-2eta0 m=%d" % m, abs(hoeff - 2.0 * m ** (-2 * eta0)) < 1e-12 * hoeff)
    ptail = 2.0 * sqrt(2.0 / (pi * m)) * sum(
        exp(-2.0 * t * t / m) for t in range(int(T0) + 1, int(T0) + 4000))
    check("1c binom~gauss m=%d" % m, 0.6 < B / ptail < 1.4, "ratio=%.3f" % (B / ptail))

# 1d: DMR additive-error bookkeeping, exact exponent arithmetic.
# DMR Thm 1.1 (base 2): #{p<=x: s(p)=k} = pi(x)/sqrt(2 pi sigma^2 N) *
# ( e^{-(k-N/2)^2/(2 sigma^2 N)} + O(N^{-1/2+eps}) ), sigma^2=1/4, N~m.
# Per-layer COUNT error = pi(X) * m^{-1/2} * m^{-1/2+eps} = pi(X) m^{-1+eps}.
# Moderate range shrunk to T0 < |t| <= sqrt(C m log m): O(sqrt(m log m)) layers.
# nu-weight ~ (m log2)/2 per prime; pi(X) ~ X/(m log 2).
eps_ = Fr(1, 100)
per_layer = Fr(-1) + eps_       # exponent of m in per-layer count error (units pi(X))
layers = Fr(1, 2)               # number of layers ~ m^{1/2} (times sqrt(log m))
nu_w = Fr(1)                    # nu weight ~ m^1
piX = Fr(-1)                    # pi(X) ~ X * m^{-1}
tot = per_layer + layers + nu_w + piX
check("1d DMR-error total = X*m^(-1/2+eps)*polylog", tot == Fr(-1, 2) + eps_, "tot exp=%s" % tot)
# The naive mis-sum ("O(m^{-1/2+eps}) per layer x layers = O(m^eps)") forgets the
# prefactor pi(X)/sqrt(m); with it the total is m^{-1/2+eps} relative to X. Validity:
check("1e kappa-range valid: 2*eta0 < 1/2 - eps", 2 * eta0 < 0.5 - float(eps_),
      "0.34 < 0.49; honest exponent min(2eta0, 1/2-eps)")

# 1f: far range |t| > sqrt(C m log m), C=5: TRIVIAL (no Katai needed):
# nu <= m pointwise and #{x in far layers} <= 2^m * 2 e^{-2T1^2/m} = 2^m * 2 m^{-10}
# => 2^{-m} * nu-mass <= 2 m^{-9} << m^{-kappa}. Exact binomial confirmation:
for m in (2000, 6000):
    T1 = sqrt(5.0 * m * log(m))
    B = binom_tail(m, T1)
    check("1f far-range trivial m=%d" % m, B <= 2.0 * m ** (-10.0) and m * B <= m ** (-8.5),
          "count-tail=%.2e, nu-mass norm=%.2e vs m^-9=%.2e" % (B, m * B, m ** (-9.0)))

print("== Item 2: McDiarmid averaged-mask factorization ==")
def labels(m):
    out = []
    for A in itertools.combinations(range(1, m + 1), 2):
        sA = (1 << A[0]) + (1 << A[1])
        Aset = set(A)
        for B in itertools.combinations(range(1, m + 1), 2):
            if B[0] in Aset or B[1] in Aset:
                continue
            sB = (1 << B[0]) + (1 << B[1])
            out.append((A, B, sB - sA))
    return out

# 2a: |Q_m| = C(m,2)*C(m-2,2) ~ m^4/4
for m in (8, 12, 16):
    L = labels(m)
    check("2a |Q_m| m=%d" % m, len(L) == comb(m, 2) * comb(m - 2, 2), "|L|=%d" % len(L))

# 2b: exact mask expectation: per label, #{x: M_{A,B}(x)=1} = 2^{m-4} EXACTLY
# (4 distinct free positions); hence E_x[K_{x,L}(theta)] = (1/16) D_L(theta)
# exactly, for every theta. Full enumeration m=8, 10.
for m in (8, 10):
    L = labels(m)
    ok = True
    for (A, B, h) in L:
        mA = (1 << A[0]) | (1 << A[1])
        mB = (1 << B[0]) | (1 << B[1])
        cnt = sum(1 for x in range(1 << m + 1) if (x & mA) == mA and (x & mB) == 0 and not (x & 1) and x < (1 << (m + 1)))
        # bits live at positions 1..m: enumerate x over even ints < 2^{m+1}
        if cnt != 1 << (m - 4):
            ok = False
            break
    check("2b exact mask count 2^(m-4), m=%d" % m, ok)

# 2c: Lipschitz constant c_j = #{labels with j in A u B} = (m-1)(m-2)(m-3);
# Sum_j c_j^2 = m[(m-1)(m-2)(m-3)]^2 <= m^7.
for m in (8, 10, 12):
    L = labels(m)
    ok = True
    for j in range(1, m + 1):
        cj = sum(1 for (A, B, h) in L if j in A or j in B)
        if cj != (m - 1) * (m - 2) * (m - 3):
            ok = False
    S2 = m * ((m - 1) * (m - 2) * (m - 3)) ** 2
    check("2c c_j=(m-1)(m-2)(m-3), m=%d" % m, ok and S2 <= m ** 7,
          "sum c_j^2 = %d <= m^7 = %d" % (S2, m ** 7))

# 2d: empirical concentration at theta=1/3 (exact Z[omega] arithmetic) and a
# random theta; deviation |K_x - D_L/16| << m^{7/2} sqrt(log m) for random x.
def zomega_norm(v0, v1, v2):
    p = v0 - v2
    q = v1 - v2
    return p * p + q * q - p * q  # |p + q w|^2, w = e(1/3)
m = 20
L = labels(m)
h3 = [((h % 3) + 3) % 3 for (_, _, h) in L]
D3 = [0, 0, 0]
for c in h3:
    D3[c] += 1
mAList = [(1 << A[0]) | (1 << A[1]) for (A, B, h) in L]
mBList = [(1 << B[0]) | (1 << B[1]) for (A, B, h) in L]
bound = m ** 3.5 * sqrt(log(m))
maxdev = 0.0
NSAMP = 60 if NP is None else 400
for _ in range(NSAMP):
    x = random.getrandbits(m) << 1
    K3 = [0, 0, 0]
    for i in range(len(L)):
        if (x & mAList[i]) == mAList[i] and (x & mBList[i]) == 0:
            K3[h3[i]] += 1
    n2 = zomega_norm(16 * K3[0] - D3[0], 16 * K3[1] - D3[1], 16 * K3[2] - D3[2])
    maxdev = max(maxdev, sqrt(n2) / 16.0)
check("2d concentration theta=1/3 m=%d" % m, maxdev < bound,
      "maxdev=%.1f vs McD bound %.1f (ratio %.4f, %d samples)" % (maxdev, bound, maxdev / bound, NSAMP))
if NP is not None:
    th = 0.7548776662466927  # generic theta
    ph = NP.exp(2j * pi * NP.array([(h * th) % 1.0 for (_, _, h) in L]))
    DL = ph.sum()
    xs = NP.random.default_rng(7).integers(0, 2, size=(400, m), dtype=NP.int64)
    a1 = NP.array([A[0] - 1 for (A, B, h) in L]); a2 = NP.array([A[1] - 1 for (A, B, h) in L])
    b1 = NP.array([B[0] - 1 for (A, B, h) in L]); b2 = NP.array([B[1] - 1 for (A, B, h) in L])
    Mm = (xs[:, a1] & xs[:, a2] & (1 - xs[:, b1]) & (1 - xs[:, b2])).astype(float)
    devs = NP.abs(Mm @ ph - DL / 16.0)
    check("2d concentration generic theta m=%d" % m, float(devs.max()) < bound,
          "maxdev=%.1f vs %.1f (ratio %.4f)" % (devs.max(), bound, devs.max() / bound))

# 2e: POINTWISE factorization fails at theta=1/3: alternating x, exact gap ~ c m^4
# with c -> |w^2/64 - 1/1024|*64/64: predicted gap/m^4 -> (1/64)|w^2 - 1/16| = 0.016145...
pred = abs(cmath.exp(-2j * pi / 3) - 1.0 / 16.0) / 64.0
rows = []
for m in (12, 16, 20, 24):
    L = labels(m)
    D3 = [0, 0, 0]
    for (_, _, h) in L:
        D3[((h % 3) + 3) % 3] += 1
    x = 0
    for a in range(2, m + 1, 2):
        x |= (1 << a)  # ones on even positions
    K3 = [0, 0, 0]
    for (A, B, h) in L:
        mA = (1 << A[0]) | (1 << A[1]); mB = (1 << B[0]) | (1 << B[1])
        if (x & mA) == mA and (x & mB) == 0:
            K3[((h % 3) + 3) % 3] += 1
    # closed form: all selected labels have h = 2 mod 3, count C(m/2,2)^2
    check("2e selected labels all h=2 mod3, m=%d" % m,
          K3[0] == 0 and K3[1] == 0 and K3[2] == comb(m // 2, 2) ** 2)
    gap = sqrt(zomega_norm(16 * K3[0] - D3[0], 16 * K3[1] - D3[1], 16 * K3[2] - D3[2])) / 16.0
    rows.append((m, gap / m ** 4))
    DLc = D3[0] + D3[1] * cmath.exp(2j * pi / 3) + D3[2] * cmath.exp(-2j * pi / 3)
    if m == 24:
        check("2e D_L(1/3)/|L| -> 1/16", abs(DLc / len(L) - 1.0 / 16.0) < 0.02,
              "D_L/|L|=%.4f%+.4fi" % (DLc.real / len(L), DLc.imag / len(L)))
ok = all(abs(r / pred - 1.0) < 0.35 for (_, r) in rows) and rows[-1][1] > 0.01
check("2e pointwise gap ~ c*m^4 at theta=1/3", ok,
      "gap/m^4: " + ", ".join("m=%d:%.5f" % t for t in rows) + " ; predicted %.5f" % pred)

# 2f: exceptional-set bookkeeping: lambda = sqrt(10) m^{7/2} sqrt(log m) =>
# complex-McDiarmid tail 4 exp(-lambda^2/Sum c_j^2) <= 4 m^{-10};
# contribution <= 2^m m^{-10} * (nu<=m) * (|K|+|D|/16 <= m^4/2) = O(2^m m^{-5}) << X m^{7/2}.
check("2f exceptional exponents", (-10 + 1 + 4 < 3.5), "2^m m^-5 << X m^3.5: slack m^8.5")

print("== Item 3: narrow dyadic spine, Theorem 8.2 parameter dance ==")
# Constraints: 0<eps<1/4, 0<=B<4 eta0, B/2<kappa<2 eta0,
# max(B+1-2k, B+1/2-k, 0) < gamma < 1.
# Sector measure: (#r ~ (1/2-2eps)m) x (m^B numerators) x (2 radius X^{-1} m^{-gamma})
#   = m^{B+1-gamma}/X.  Errors: E1 = m^{B+5-gamma-2k} (=|D_L|<=m^4 x (X m^-k)^2 x meas x X^{-1}
#   in 2^{-m} units), E2 = m^{B+9/2-gamma-k} sqrt(log m) (bridge error x X m^{-k} x meas).
def dance(eta0):
    okall = True
    rng = random.Random(11)
    found_any = False
    for _ in range(4000):
        B = rng.uniform(0, 4 * eta0)
        k = rng.uniform(B / 2, 2 * eta0)
        lo = max(B + 1 - 2 * k, B + 0.5 - k, 0.0)
        if lo >= 1:
            continue
        g = rng.uniform(lo, 1)
        found_any = True
        e1 = B + 5 - g - 2 * k
        e2 = B + 4.5 - g - k
        if not (e1 < 5 and e2 < 4.5):
            pass
        if not (e1 < 4 + 1e-12 and e2 < 4 + 1e-12):
            okall = False
    return okall and found_any
check("3a dance: constraints => both exponents < 4 (eta0=0.17)", dance(0.17))
check("3a dance: eta0=0.10", dance(0.10))
# envelope: nonempty gamma-range iff B < 2 kappa; sup over kappa<2eta0 => B < 4 eta0
B = 4 * eta0 - 0.005
k = 2 * eta0 - 0.001
check("3b envelope B<4eta0 attainable", max(B + 1 - 2 * k, B + 0.5 - k, 0) < 1,
      "B=%.3f k=%.3f lo=%.3f" % (B, k, max(B + 1 - 2 * k, B + 0.5 - k, 0)))
B = 4 * eta0 + 0.005
ok = all(max(B + 1 - 2 * k, B + 0.5 - k, 0) >= 1 - 1e-9 for k in [B / 2 + i * (2 * eta0 - B / 2) / 50 for i in range(51)] if k < 2 * eta0)
check("3b envelope B>4eta0 empty", ok)
# 3c: natural radius gamma=0 honestly fails: min exponents over admissible (B,kappa)
e1min = 0 + 5 - 0 - 2 * (2 * eta0)
e2min = 0 + 4.5 - 0 - (2 * eta0)
check("3c gamma=0 fails: E1>=%.2f, E2>=%.2f > 4" % (e1min, e2min), e1min > 4 and e2min > 4)
# 3d: arc condition radius <= q^{-2}: X^{-1} m^{-gamma} <= 2^{-2r} iff
# 2r <= (m+2) + gamma log2 m: holds on r <= (1/2-eps)m; fails past m/2 + O(log m) => HALF the spine.
mm = 1000
gam = 0.9
lhs_ok = all(2 * r <= (mm + 2) + gam * math.log2(mm) for r in range(int(0.05 * mm), int(0.45 * mm) + 1))
fail_beyond = 2 * (mm // 2 + 6) > (mm + 2) + gam * math.log2(mm)
check("3d arc condition: r<=(1/2-eps)m ok, r>m/2+O(log m) fails", lhs_ok and fail_beyond)
# 3e: Vaughan exponents on q = X^t, t in [eps/2, 1/2-eps/2]:
# max(1 - t/2, 4/5, 1/2 + t/2) <= 1 - eps/4  (power saving X^{-eps/4} > any m power)
for eps in (0.01, 0.1, 0.24):
    ok = True
    for i in range(101):
        t = eps / 2 + i * (0.5 - eps) / 100
        if max(1 - t / 2, 0.8, 0.5 + t / 2) > 1 - eps / 4 + 1e-12:
            ok = False
    check("3e Vaughan saving eps=%.2f" % eps, ok)
# r-range inside q-range: 2^r in [X^{eps/2}, X^{1/2-eps/2}], X=2^{m+2}:
incl_ok = True
for mm in (50, 500, 5000):
    for eps in (0.01, 0.1, 0.24):
        if not (eps * mm >= (eps / 2) * (mm + 2) and (0.5 - eps) * mm <= (0.5 - eps / 2) * (mm + 2)):
            incl_ok = False
check("3e r-range [eps m,(1/2-eps)m] inside Vaughan q-range", incl_ok)

print("== Item 4: surrogate low-value closures + bootstrap consistency ==")
# 4a: exact moments by collision counting: I2=m, I4=2m^2-m, I_G=C(m,2)
for m in (6, 8, 10, 12):
    freqs = [1 << a for a in range(1, m + 1)]
    I2 = sum(v * v for v in Counter(freqs).values())
    I4 = sum(v * v for v in Counter(f + g for f in freqs for g in freqs).values())
    SA = Counter((1 << A[0]) + (1 << A[1]) for A in itertools.combinations(range(1, m + 1), 2))
    IG = sum(v * v for v in SA.values())
    check("4a moments m=%d" % m, I2 == m and I4 == 2 * m * m - m and IG == comb(m, 2)
          and all(v == 1 for v in SA.values()),
          "I2=%d I4=%d IG=%d" % (I2, I4, IG))
# 4b: I6 exact vs all-moment bounds 8^k k! m^k and (8km)^k, k=3
for m in (6, 8, 10):
    freqs = [1 << a for a in range(1, m + 1)]
    I6 = sum(v * v for v in Counter(f + g + h for f in freqs for g in freqs for h in freqs).values())
    check("4b I6 m=%d" % m, I6 <= 8 ** 3 * 6 * m ** 3 and I6 <= (24 * m) ** 3,
          "I6=%d vs 8^3*3!*m^3=%d" % (I6, 8 ** 3 * 6 * m ** 3))
# 4c: G=(F^2-F(2theta))/2 and |G|^2 <= |F|^4/2 + |F(2theta)|^2/2 at random theta
m = 10
worst_id = 0.0
ok_ineq = True
for _ in range(200):
    th = random.random()
    F = sum(cmath.exp(2j * pi * ((1 << a) * th % 1.0)) for a in range(1, m + 1))
    F2 = sum(cmath.exp(2j * pi * ((1 << (a + 1)) * th % 1.0)) for a in range(1, m + 1))
    G = sum(cmath.exp(2j * pi * ((((1 << A[0]) + (1 << A[1])) * th) % 1.0))
            for A in itertools.combinations(range(1, m + 1), 2))
    worst_id = max(worst_id, abs(G - (F * F - F2) / 2))
    if abs(G) ** 2 > 0.5 * abs(F) ** 4 + 0.5 * abs(F2) ** 2 + 1e-7:
        ok_ineq = False
check("4c G-identity + CS inequality", worst_id < 1e-7 and ok_ineq, "worst id err=%.1e" % worst_id)
# 4d/4e: closure exponent arithmetic (exact fractions):
# sup-out on {|F|<=T}: |G|^2 <= ((T^2+m)/2)^2; contribution ~ T^4 * (2^{-m}Sum|g|^2 ~ m)
t = Fr(5, 8); check("4d T=m^{5/8}: contribution m^{4t+1}=m^{7/2}", 4 * t + 1 == Fr(7, 2))
check("4d T=m^{5/8}: complement measure 2m^2/T^4 = 2m^{-1/2}", 2 - 4 * t == Fr(-1, 2))
epsf = Fr(1, 40); t = Fr(3, 4) - epsf
check("4e T=m^{3/4-eps}: contribution m^{4-4eps}", 4 * t + 1 == 4 - 4 * epsf)
check("4e complement measure m^{-1+4eps}", 2 - 4 * t == -1 + 4 * epsf)
check("4e sup-out ceiling exactly T=o(m^{3/4})", 4 * Fr(3, 4) + 1 == 4)
# 4f: U4(d) bootstrap consistency: at T = tau*m sup-out gives m^5 (fails) => weighted
# moment needed; leftover measure <= I4/(tau m)^4 <= 2/(tau^4 m^2) since I4=2m^2-m<=2m^2.
check("4f sup-out at T=tau*m gives m^5 > m^4 (weighted moment necessary)", 4 * 1 + 1 == 5)
for m in (10, 100):
    check("4f leftover measure m=%d" % m, 2 * m * m - m <= 2 * m * m)

print("\n%d/%d PASS, %d FAIL" % (len(PASS), len(PASS) + len(FAIL), len(FAIL)))
if FAIL:
    print("FAILED:", FAIL)
