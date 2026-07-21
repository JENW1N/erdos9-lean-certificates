# FABLE_CRUX_SYNTHESIS_s96_check.py — numerics of record for FABLE_CRUX_SYNTHESIS.md §9
# (the §96 reconciliation: Lorentz master inequality W4, its two shadows, the separation
# witness, the theta-family, and the Hadamard gamma_2 separation). 2026-07-21, session
# b3ba2db7. Seed fixed. Every check prints PASS/FAIL; exit code 1 on any FAIL.
import math, random, sys
import numpy as np

random.seed(20260721)
np.random.seed(20260721)
FAILS = []

def check(name, ok, detail=""):
    tag = "PASS" if ok else "FAIL"
    print(f"[{tag}] {name}" + (f" — {detail}" if detail else ""))
    if not ok:
        FAILS.append(name)

def v2(n):
    n = abs(int(n))
    if n == 0:
        return 10**9
    c = 0
    while n % 2 == 0:
        n //= 2
        c += 1
    return c

def depth_kernel(A, theta, K):
    R = len(A)
    M = np.empty((R, R))
    t = 2.0 ** theta
    for i in range(R):
        for j in range(R):
            M[i, j] = t ** min(v2(A[i] - A[j]), K)
    return M

# ---------- vectors and sets ----------
def sets_battery():
    X = 10**6
    S = []
    S.append(("random200", sorted(random.sample(range(X), 200)), X))
    S.append(("tower", [2**i * 3 for i in range(19)], X))
    base = random.randrange(X // 2)
    S.append(("cluster", sorted(base + 1024 * random.randrange(0, 900) for _ in range(60)), X))
    mix = random.sample(range(X), 80) + [2**i * 5 + 7 for i in range(16)]
    S.append(("mixed", sorted(set(mix)), X))
    return S

def weights_battery(R):
    W = {}
    W["flat"] = np.ones(R)
    W["geom"] = np.array([2.0 ** (-k / 2) for k in range(R)])
    w = np.full(R, R ** (-0.75)); w[0] = 1.0
    W["spike+spread"] = w
    W["harmonic"] = np.array([1.0 / (k + 1) for k in range(R)])
    W["random"] = np.random.rand(R)
    return W

# ---------- Lorentz layer-cake functional ----------
def Lambda_p(x, p):
    """integral_0^inf n(s)^{1/p} ds, exact (piecewise constant)."""
    xs = np.sort(x[x > 0])[::-1]
    tot, prev = 0.0, 0.0
    # integral = sum_k k^{1/p} (x*_k - x*_{k+1}), x*_{R+1}=0
    R = len(xs)
    for k in range(1, R + 1):
        hi = xs[k - 1]
        lo = xs[k] if k < R else 0.0
        tot += (k ** (1.0 / p)) * (hi - lo)
    return tot

def Lambda_p_abel(x, p):
    xs = np.sort(x[x > 0])[::-1]
    return sum(xs[k - 1] * (k ** (1.0 / p) - (k - 1) ** (1.0 / p)) for k in range(1, len(xs) + 1))

# (1) the two computations of Lambda agree exactly
for _ in range(20):
    x = np.random.rand(50) * np.random.choice([1, 10], 50)
    a, b = Lambda_p(x, 4 / 3), Lambda_p_abel(x, 4 / 3)
    if abs(a - b) > 1e-9 * max(a, 1):
        check("Lambda integral == Abel sum", False, f"{a} vs {b}"); break
else:
    check("Lambda integral == Abel sum (20 random vectors)", True)

# (2) Embedding A (Holder shadow): Lambda_{4/3}(x) <= 6 ||x||_1^{1/2} ||x||_2^{1/2}
# (3) Embedding B (Lebesgue shadow): Lambda_{4/3}(x) <= (sum Delta_k^4)^{1/4} ||x||_{4/3},
#     with (sum_{k<=R} Delta_k^4)^{1/4} <= (1 + (81/256)(1+ln R))^{1/4}  [log^{1/4}]
okA = okB = True
worstA = worstB = 0.0
for name, x in list(weights_battery(400).items()) + [("randbig", np.random.rand(2000))]:
    lam = Lambda_p(x, 4 / 3)
    L1, L2 = x.sum(), math.sqrt((x ** 2).sum())
    rhsA = 6 * math.sqrt(L1) * math.sqrt(L2)
    ratioA = lam / rhsA
    worstA = max(worstA, ratioA)
    if lam > rhsA * (1 + 1e-12):
        okA = False
    R = len(x)
    Delta4 = sum((k ** 0.75 - (k - 1) ** 0.75) ** 4 for k in range(1, R + 1))
    l43 = (np.sum(x ** (4 / 3))) ** (3 / 4)
    rhsB = (Delta4 ** 0.25) * l43
    ratioB = lam / rhsB
    worstB = max(worstB, ratioB)
    if lam > rhsB * (1 + 1e-12):
        okB = False
    capB = (1 + (81 / 256) * (1 + math.log(R))) ** 0.25
    if Delta4 ** 0.25 > capB * (1 + 1e-12):
        okB = False
check("Embedding A: Lambda_{4/3} <= 6 L1^{1/2} L2^{1/2}", okA, f"worst ratio {worstA:.3f}")
check("Embedding B: Lambda_{4/3} <= (Sum Delta^4)^{1/4} ||x||_{4/3} <= C log^{1/4} ||x||_{4/3}", okB,
      f"worst ratio {worstB:.3f}")

# harmonic-type vector shows Embedding B's log^{1/4} is attained (ratio grows like log^{1/4})
rats = []
for R in [100, 1000, 10000]:
    x = np.array([k ** (-0.75) for k in range(1, R + 1)])
    rats.append(Lambda_p(x, 4 / 3) / (np.sum(x ** (4 / 3))) ** 0.75 / (math.log(R) ** 0.25))
check("log^{1/4} sharpness (x_k = k^{-3/4}): ratio/log^{1/4} bounded, nonvanishing",
      0.5 < rats[0] and abs(rats[2] - rats[1]) < 0.35, f"ratios/log^{{1/4}}: {[f'{r:.3f}' for r in rats]}")

# (4) MASTER CHAIN W4 on 2-adic sets:  Q(x,y) <= I_x I_y <= D* Lambda(x) Lambda(y)
#     I_x = int E(S_s)^{1/2} ds over superlevel sets, D* = max E(S)/|S|^{3/2} over those sets.
def superlevel_chain(A, K, x, kernel):
    xs = np.sort(np.unique(x[x > 0]))[::-1]
    I, Dstar = 0.0, 0.0
    R = len(x)
    for k, val in enumerate(xs):
        lo = xs[k + 1] if k + 1 < len(xs) else 0.0
        idx = np.where(x > lo)[0] if False else np.where(x >= val)[0]
        # S_s for s in [lo, val): {i : x_i > s} = {i : x_i >= val}
        E = float(np.sum(kernel[np.ix_(idx, idx)]))
        I += math.sqrt(E) * (val - lo)
        Dstar = max(Dstar, E / len(idx) ** 1.5)
    return I, Dstar

ok_psd = ok_chain = ok_master = True
for name, A, X in sets_battery():
    K = math.ceil(math.log2(2 * X))
    ker = depth_kernel(A, 0.5, K)
    ev = np.linalg.eigvalsh(ker)
    if ev[0] < -1e-8 * abs(ev[-1]):
        ok_psd = False
    R = len(A)
    W = weights_battery(R)
    for nx, x in W.items():
        for ny, y in [("flat", W["flat"]), (nx, x)]:
            Q = float(x @ ker @ y)
            Ix, Dx = superlevel_chain(A, K, x, ker)
            Iy, Dy = superlevel_chain(A, K, y, ker)
            Dstar = max(Dx, Dy)
            if Q > Ix * Iy * (1 + 1e-9):
                ok_chain = False
                print("   chain violation", name, nx, ny)
            lhs2 = Ix * Iy
            rhs2 = Dstar * Lambda_p(x, 4 / 3) * Lambda_p(y, 4 / 3)
            if lhs2 > rhs2 * (1 + 1e-9):
                ok_master = False
                print("   master violation", name, nx, ny, lhs2, rhs2)
check("W1 PSD of capped depth kernel (theta=1/2) on all sets", ok_psd)
check("bilinear PSD layer-cake chain Q <= I_x I_y (all sets x weights)", ok_chain)
check("master W4: I_x I_y <= D* Lambda_{4/3}(x) Lambda_{4/3}(y)", ok_master)

# (5) separation witness: on spike+spread the Holder-shadow RHS exceeds the Lebesgue-shadow
#     RHS by ~ R^{1/4} (squared forms) — W3@1/2 does NOT imply the ell^{4/3} display.
seps = []
for R in [64, 256, 1024, 4096]:
    x = np.full(R, R ** (-0.75)); x[0] = 1.0
    L1, L2 = x.sum(), math.sqrt((x ** 2).sum())
    holder_sq = L1 * L2                      # (L1^{1/2}L2^{1/2})^2
    lebesgue_sq = (np.sum(x ** (4 / 3))) ** 1.5   # ||x||_{4/3}^2
    seps.append((holder_sq / lebesgue_sq) / R ** 0.25)
check("separation witness: (L1 L2)/(||x||_{4/3}^2) ~ R^{1/4} on spike+spread",
      max(seps) / min(seps) < 3.0 and seps[-1] > 0.2,
      f"ratio/R^{{1/4}}: {[f'{s:.3f}' for s in seps]}")
# flat vectors: the two shadows coincide (ratio ~ 1)
x = np.ones(1024)
check("flat vectors: shadows coincide", abs((x.sum() * math.sqrt((x**2).sum())) /
      (np.sum(x ** (4/3)) ** 1.5) - 1) < 1e-9)

# (6) theta-family: Lambda_{p(theta)}(x) <= (2/theta + 1/(1-theta)) L1^{1-theta} L2^{theta}
ok_fam = True
for theta in [0.3, 0.5, 0.7, 0.9]:
    p = 2.0 / (2.0 - theta)
    C = 2 / theta + 1 / (1 - theta)
    for name, x in weights_battery(500).items():
        L1, L2 = x.sum(), math.sqrt((x ** 2).sum())
        if Lambda_p(x, p) > C * L1 ** (1 - theta) * L2 ** theta * (1 + 1e-12):
            ok_fam = False
            print("   family violation", theta, name)
check("theta-family Holder shadow, theta in {.3,.5,.7,.9}, all weights", ok_fam)

# (7) HADAMARD SEPARATION, re-derived: Sylvester H_R: nuclear = R^{3/2} exactly,
#     gamma_2(H) = R^{1/2} (upper: H = H·I; lower: nuclear/R); J = all-ones: gamma_2 = 1.
#     Same entrywise moduli => no modulus functional controls gamma_2 (factor R^{1/2}).
ok_h = True
H = np.array([[1.0]])
for k in range(1, 8):
    H = np.block([[H, H], [H, -H]])
    R = H.shape[0]
    sv = np.linalg.svd(H, compute_uv=False)
    nuc = sv.sum()
    if abs(nuc - R ** 1.5) > 1e-6 * R ** 1.5:
        ok_h = False
    g2_lower = nuc / R           # gamma_2 >= nuclear/R  (||UV*||_* <= R * maxrow(U)maxrow(V))
    g2_upper = math.sqrt(R)      # factorization U=H, V=I
    if abs(g2_lower - math.sqrt(R)) > 1e-6 * math.sqrt(R) or g2_upper < g2_lower - 1e-9:
        ok_h = False
    J = np.ones((R, R))
    nucJ = np.linalg.svd(J, compute_uv=False).sum()
    if abs(nucJ - R) > 1e-6 * R:      # gamma_2(J) = 1: lower nucJ/R = 1, upper u=v=1
        ok_h = False
    if not np.allclose(np.abs(H), np.abs(J)):
        ok_h = False
check("Hadamard: nuclear(H)=R^{3/2}, gamma_2(H)=R^{1/2} (upper=lower), gamma_2(J)=1, |H|=|J|",
      ok_h, "R up to 128, exact")

# (8) mode-Cauchy loss arithmetic: per-pair Cauchy over |Omega| modes with per-mode
#     majorant kappa gives (sum_w |T|^2)^{1/2} <= |Omega|^{1/2} kappa — the sqrt mode-count
#     loss the Minkowski route avoids. (Pure arithmetic identity; sanity only.)
Om = 4096
Tt = np.random.rand(Om)
kap = Tt.max()
check("mode-Cauchy loses |Omega|^{1/2} vs per-mode majorant",
      math.sqrt((Tt ** 2).sum()) <= math.sqrt(Om) * kap + 1e-12)

print()
if FAILS:
    print("FAILURES:", FAILS)
    sys.exit(1)
print("ALL CHECKS PASS")
