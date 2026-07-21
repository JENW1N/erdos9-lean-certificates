"""
Numeric sanity model for the weak-to-strong Gram bootstrap (FABLE_BOOTSTRAP_AUDIT).

Checks, in order:
  [C1] Layer-cake integral constants (exact closed forms vs quadrature):
         I2(A,R) := int_0^oo min(R, A/v^2) dv  = 2 (A R)^{1/2}
         I4(A,R) := int_0^oo min(R, A/v^4) dv  = (4/3) A^{1/4} R^{3/4}
  [C2] min-subadditivity: min(R, a+b) <= min(R,a) + min(R,b)  (random samples)
  [C3] Random-matrix end-to-end bootstrap:
         b = A* c,  B = ||b||^2 = c*(A A*) c <= sum_nu |(A b)_nu|   (exact)
         layer cake: sum_nu |y_nu| = int_0^oo N_y(v) dv             (quadrature)
         final chain: with empirical constants Mhat, Qhat chosen so that
           N_y(v) <= B*Mhat/v^2 + B^2*Qhat/v^4 for all v (fine grid),
         verify  B^{1/2} <= 2 (Mhat R)^{1/2} + (4/3) Qhat^{1/4} R^{3/4}
  [C4] Final squaring/AM-GM: (x+y)^2 <= 2x^2 + 2y^2 and the cross-term AM-GM
         M^{1/2} Q^{1/4} R^{5/4} <= (M R + Q^{1/2} R^{3/2}) / 2

All checks print PASS/FAIL; exit code 0 iff all pass.
"""

import numpy as np
from scipy.integrate import quad

rng = np.random.default_rng(20260720)
failures = []


def check(name, ok, detail=""):
    status = "PASS" if ok else "FAIL"
    print(f"[{status}] {name} {detail}")
    if not ok:
        failures.append(name)


# ---------------------------------------------------------------- [C1]
def I2_closed(A, R):
    return 2.0 * np.sqrt(A * R)

def I4_closed(A, R):
    return (4.0 / 3.0) * A ** 0.25 * R ** 0.75

for _ in range(20):
    A = float(np.exp(rng.uniform(-3, 8)))
    R = float(np.exp(rng.uniform(0, 6)))
    # crossover points
    v2 = np.sqrt(A / R)
    v4 = (A / R) ** 0.25
    # piecewise-exact integration (flat part exact, tail by quad)
    tail2, _ = quad(lambda v: A / v**2, v2, np.inf)
    tail4, _ = quad(lambda v: A / v**4, v4, np.inf)
    num2 = R * v2 + tail2
    num4 = R * v4 + tail4
    check("C1.I2", abs(num2 - I2_closed(A, R)) / I2_closed(A, R) < 1e-9,
          f"A={A:.3g} R={R:.3g} num={num2:.6g} closed={I2_closed(A,R):.6g}")
    check("C1.I4", abs(num4 - I4_closed(A, R)) / I4_closed(A, R) < 1e-9,
          f"A={A:.3g} R={R:.3g} num={num4:.6g} closed={I4_closed(A,R):.6g}")

# ---------------------------------------------------------------- [C2]
xs = np.exp(rng.uniform(-5, 5, size=(100000, 3)))
lhs = np.minimum(xs[:, 2], xs[:, 0] + xs[:, 1])
rhs = np.minimum(xs[:, 2], xs[:, 0]) + np.minimum(xs[:, 2], xs[:, 1])
check("C2.min-subadd", bool(np.all(lhs <= rhs + 1e-12)),
      f"max violation {np.max(lhs - rhs):.3g}")

# ---------------------------------------------------------------- [C3]
def endtoend(R, N, trials=200):
    worst_ratio = 0.0
    for _ in range(trials):
        # random complex row operator, rows roughly unit-normalized then scaled
        A = (rng.standard_normal((R, N)) + 1j * rng.standard_normal((R, N)))
        A /= np.sqrt(2 * N)
        # random unimodular c
        c = np.exp(2j * np.pi * rng.uniform(size=R))
        b = A.conj().T @ c                     # b = A* c
        B = float(np.vdot(b, b).real)          # ||b||^2
        y = A @ b                              # y = A b = A A* c
        s1 = float(np.sum(np.abs(y)))

        # exact step: B = c*(AA*)c = sum conj(c)_nu y_nu <= sum |y_nu|
        quad_form = float((np.conj(c) @ y).real)
        assert abs(quad_form - B) < 1e-9 * max(B, 1.0)
        if not (B <= s1 + 1e-9 * s1):
            return False, "B <= sum|y| violated"

        # layer cake identity, exact: N(v)=k on (y_(k+1), y_(k)] for the
        # descending order statistics, so int_0^oo N(v)dv = sum_k k*(y_k - y_{k+1})
        ys = np.sort(np.abs(y))[::-1]
        vmax = ys[0] * 1.0000001
        Nv = lambda v: float(np.sum(np.abs(y) >= v))
        steps = ys - np.append(ys[1:], 0.0)
        integral = float(np.sum(np.arange(1, len(ys) + 1) * steps))
        if abs(integral - s1) > 1e-9 * s1:
            return False, f"layer cake mismatch {integral} vs {s1}"

        # empirical weak-count constants on a fine v-grid:
        # split attribution at the empirical crossover v* = median |y|,
        # Mhat covers v >= v*, Qhat covers v < v*.
        vs = np.geomspace(ys[-1] * 0.5 if ys[-1] > 0 else 1e-8, vmax, 400)
        counts = np.array([Nv(v) for v in vs])
        vstar = float(np.median(np.abs(y))) or vmax / 2
        hi = vs >= vstar
        lo = ~hi
        Mhat = float(np.max(counts[hi] * vs[hi] ** 2 / B)) if hi.any() else 0.0
        Qhat = float(np.max(counts[lo] * vs[lo] ** 4 / B**2)) if lo.any() else 0.0
        # sanity: the two-term bound really covers the counts on the grid
        cover = counts <= B * Mhat / vs**2 + B**2 * Qhat / vs**4 + 1e-9
        if not np.all(cover):
            return False, "empirical count bound fails to cover"

        # final chain inequality
        lhs_ = np.sqrt(B)
        rhs_ = 2 * np.sqrt(Mhat * R) + (4 / 3) * Qhat ** 0.25 * R ** 0.75
        worst_ratio = max(worst_ratio, lhs_ / rhs_)
        if lhs_ > rhs_ * (1 + 1e-9):
            return False, f"final chain violated: {lhs_} > {rhs_}"
    return True, f"worst B^(1/2)/RHS ratio = {worst_ratio:.4f} (must be <= 1)"

for (R, N) in [(20, 50), (50, 20), (100, 100), (8, 300)]:
    ok, detail = endtoend(R, N, trials=100)
    check(f"C3.end-to-end R={R} N={N}", ok, detail)

# ---------------------------------------------------------------- [C4]
xy = np.exp(rng.uniform(-5, 5, size=(100000, 2)))
check("C4.square", bool(np.all((xy[:, 0] + xy[:, 1]) ** 2 <= 2 * xy[:, 0] ** 2 + 2 * xy[:, 1] ** 2 + 1e-9)))
MQR = np.exp(rng.uniform(-4, 4, size=(100000, 3)))
M_, Q_, R_ = MQR[:, 0], MQR[:, 1], MQR[:, 2]
cross = np.sqrt(M_) * Q_ ** 0.25 * R_ ** 1.25
amgm = 0.5 * (M_ * R_ + np.sqrt(Q_) * R_ ** 1.5)
check("C4.amgm-cross", bool(np.all(cross <= amgm + 1e-9)),
      f"max cross/amgm = {np.max(cross / amgm):.6f}")

# ---------------------------------------------------------------- [C5]
# CONVERSE direction (audit addition, 2026-07-21): uniform Gram over subsystems
# ==> weak count, via Chebyshev + Cauchy-Schwarz with the Halasz signs on the
# selected subsystem S(v) = {nu : |y_nu| >= v}:
#     N(v) * v <= sum_{nu in S} |y_nu| = <b, A_S* c_S> <= ||b|| * ||A_S* c_S||   (exact)
# This is the two-line proof that the arbitrary-b weak count and the uniform
# (arbitrary-c, subsystem-quantified) Gram bound are EQUIVALENT up to X^eps.
def converse(R, N, trials=100):
    for _ in range(trials):
        A = (rng.standard_normal((R, N)) + 1j * rng.standard_normal((R, N))) / np.sqrt(2 * N)
        b = rng.standard_normal(N) + 1j * rng.standard_normal(N)   # ARBITRARY b here
        y = A @ b
        ay = np.abs(y)
        order = np.argsort(ay)[::-1]
        for k in (1, R // 3 + 1, 2 * R // 3 + 1, R):
            idx = order[:k]
            v = ay[idx[-1]]                                  # threshold with N(v) >= k
            cS = y[idx] / np.maximum(ay[idx], 1e-300)        # Halasz signs, |c|=1
            lhs = k * v
            mid = float(np.sum(ay[idx]))                     # = Re <A_S* c_S, b>
            rhs = float(np.linalg.norm(b) * np.linalg.norm(A[idx].conj().T @ cS))
            if not (lhs <= mid * (1 + 1e-9) and mid <= rhs * (1 + 1e-9)):
                return False, f"k={k}: {lhs} / {mid} / {rhs}"
    return True, "N(v)v <= sum_S|y| <= ||b|| ||A_S* c_S|| at 4 thresholds, all trials"
for (R, N) in [(24, 60), (60, 24), (80, 80)]:
    ok, detail = converse(R, N)
    check(f"C5.converse R={R} N={N}", ok, detail)

# ---------------------------------------------------------------- [C6]
# Structured rows: Dirichlet-polynomial-like system with 1-SEPARATED t_nu
# (row_nu(n) = n^{-i t_nu} * unimodular character stand-in). End-to-end chain must
# hold identically (it is pure algebra); recorded to show nothing in the bootstrap
# uses Gaussian genericity.
def structured(R, N, trials=50):
    n = np.arange(2, N + 2).astype(float)
    for _ in range(trials):
        t = np.cumsum(1.0 + rng.uniform(0, 3, R))            # 1-separated
        chi = np.exp(2j * np.pi * rng.integers(0, 8, (R, 1)) * np.log2(n)[None, :] / 8)
        A = chi * np.exp(-1j * t[:, None] * np.log(n)[None, :])
        A /= np.sqrt(N)
        c = np.exp(2j * np.pi * rng.uniform(size=R))
        b = A.conj().T @ c
        B = float(np.vdot(b, b).real)
        y = A @ b
        s1 = float(np.sum(np.abs(y)))
        if not (B <= s1 * (1 + 1e-9)):
            return False, "B <= sum|y| violated (structured)"
        ys = np.sort(np.abs(y))[::-1]
        A1 = float(np.max(np.arange(1, R + 1) * ys ** 2))    # valid quadratic majorant
        if np.sqrt(B) > 2 * np.sqrt(A1 * R) / np.sqrt(max(B, 1e-300)) * np.sqrt(max(B, 1e-300)) * (1 + 1e-9):
            return False, "quadratic-only chain violated (structured)"
        if not (B <= 2 * np.sqrt(A1 * R) * (1 + 1e-9) or s1 <= 2 * np.sqrt(A1 * R) * (1 + 1e-9)):
            return False, "layer-cake chain violated (structured)"
    return True, "chain holds on 1-separated Dirichlet-like rows"
ok, detail = structured(40, 200)
check("C6.structured-separated", ok, detail)

# C6b: SEPARATION IS LOAD-BEARING. Fully coherent (identical) rows -- the degenerate
# limit of the D11/Gauss-column mechanism -- force the empirical quadratic count
# constant Mhat_needed := sup_v N(v) v^2 / (B * ||row||^2) up to ~R: the weak count
# CANNOT hold with system-independent constants once separation is dropped. (For the
# audit: b = A*c IS this coherent genre in the dual variable; only the value-
# conditioning, not flatness, protects the count.)
N = 100
row = np.exp(2j * np.pi * rng.uniform(size=N)) / np.sqrt(N)   # ||row||^2 = 1
ratios = []
for R in (10, 40, 160):
    A = np.tile(row, (R, 1))
    c = np.ones(R, dtype=complex)
    b = A.conj().T @ c            # ||b||^2 = R^2 * 1
    B = float(np.vdot(b, b).real)
    y = A @ b                     # |y_nu| = R for every nu
    ays = np.sort(np.abs(y))[::-1]
    Mhat_needed = float(np.max(np.arange(1, R + 1) * ays ** 2)) / B   # rownorm^2 = 1
    ratios.append(Mhat_needed)
check("C6b.coherent-rows break the count (Mhat_needed grows ~R)",
      ratios[1] / ratios[0] > 3.5 and ratios[2] / ratios[1] > 3.5,
      f"Mhat_needed at R=10,40,160: {ratios[0]:.3g}, {ratios[1]:.3g}, {ratios[2]:.3g}")

# ---------------------------------------------------------------- [C7]
# Diagonal-consistency: bootstrap applied to ONLY the quadratic/B12-genre count
# N(v) <= min(R, B*Mhat/v^2) yields B <= 2 (B Mhat R)^{1/2}  ==>  B <= 4 Mhat R:
# the mechanism reproduces exactly the banked (M+U)R_I diagonal half of (3.2),
# no better and no worse -- the entire novelty is confined to the quartic term.
Ms = np.exp(rng.uniform(0, 8, 1000)); Rs = np.exp(rng.uniform(0, 6, 1000))
Bs = 4 * Ms * Rs                        # the fixed point of B = 2 sqrt(B M R)
check("C7.diagonal-consistency", bool(np.all(np.abs(Bs - 2 * np.sqrt(Bs * Ms * Rs)) < 1e-6 * Bs)),
      "B = 4MR is the exact fixed point of B = 2(BMR)^{1/2}")

# ----------------------------------------------------------------
print()
if failures:
    print(f"OVERALL: FAIL ({len(failures)} failures): {sorted(set(failures))}")
    raise SystemExit(1)
print("OVERALL: ALL CHECKS PASS")
