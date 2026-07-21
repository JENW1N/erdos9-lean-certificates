#!/usr/bin/env python3
"""
weighted_energy_check.py -- full audit of the WEIGHTED DEPTH-ENERGY THEOREM (MATH_NOTES section 90(C)).

Kernel: R_{theta,K}(a,b) = 2^{theta * min(v2(a-b), K)}, v2(0) := +infinity, K = ceil(log2(2X)).

Checks:
 (A) EXACT (Fraction arithmetic, t = 2^theta treated as an exact rational t > 1):
     (A1) the telescoping expansion identity
          t^{min(v,K)} = 1 + (t-1) * sum_{k=1}^{K} t^{k-1} * 1_{a == b mod 2^k}
          entrywise, i.e. R = J + (t-1) sum_k t^{k-1} P_k  exactly;
     (A2) PSD of R via exact symmetric congruence diagonalization (Sylvester inertia:
          all pivots >= 0, zero-diagonal tail forces zero block) on random 30-point
          integer sets, adversarial 2-adic towers, and one-class clusters.
 (B) float eigenvalue corroboration at irrational theta (theta = 1/2): lambda_min >= -1e-8 * lambda_max.
 (C) layer-cake chain check: Q(x) <= (int_0^inf E(S_s)^{1/2} ds)^2 numerically (validates
     PSD-Cauchy + layer-cake independently of the final bound).
 (D) the WEIGHTED BOUND stress test (refutation attempt):
     ratio(x) = Q(x) / [ X^theta (sum x)^{2-2theta} (sum x^2)^theta ]
     maximized by multiplicative gradient ascent over adversarial sets (2-adic towers with
     geometric weights, B9-saturating one-class clusters, random sets), sizes n = 50..400.
     Theorem predicts ratio <= C_B * (2/theta + 1/(1-theta))^2 uniformly in n; refutation = growth in n.
 (E) theta = 1 endpoint: ratio should grow at most polylog(n) (survives with a log), not polynomially.
"""
import random, math
from fractions import Fraction
import numpy as np

random.seed(20260721)
rng = np.random.default_rng(20260721)

def v2(n):
    n = abs(n)
    if n == 0:
        return None  # +infinity
    return (n & -n).bit_length() - 1

def cap_v(a, b, K):
    v = v2(a - b)
    return K if (v is None or v > K) else v

# ---------------------------------------------------------------- exact kernel
def kernel_exact(A, t, K):
    n = len(A)
    return [[t ** cap_v(A[i], A[j], K) for j in range(n)] for i in range(n)]

def expansion_exact(A, t, K):
    n = len(A)
    M = [[Fraction(1) for _ in range(n)] for _ in range(n)]
    for k in range(1, K + 1):
        coef = (t - 1) * t ** (k - 1)
        mod = 1 << k
        for i in range(n):
            for j in range(n):
                if (A[i] - A[j]) % mod == 0:
                    M[i][j] += coef
    return M

def congruence_psd(Mat):
    """Exact PSD test via symmetric (congruence) elimination. Sylvester: inertia invariant.
       Returns (is_psd, pivots)."""
    M = [row[:] for row in Mat]
    n = len(M)
    pivots = []
    p = 0
    while p < n:
        # find nonzero diagonal pivot at or after p
        piv = None
        for r in range(p, n):
            if M[r][r] != 0:
                piv = r
                break
        if piv is None:
            # all remaining diagonal entries zero: PSD iff whole trailing block is zero
            for r in range(p, n):
                for c in range(p, n):
                    if M[r][c] != 0:
                        return False, pivots
            return True, pivots
        if piv != p:
            M[p], M[piv] = M[piv], M[p]
            for r in range(n):
                M[r][p], M[r][piv] = M[r][piv], M[r][p]
        d = M[p][p]
        if d < 0:
            return False, pivots
        pivots.append(d)
        for r in range(p + 1, n):
            if M[r][p] != 0:
                f = M[r][p] / d
                for c in range(p, n):
                    M[r][c] -= f * M[p][c]
        # matching column elimination (keeps symmetry): copy symmetric part
        for c in range(p + 1, n):
            M[p][c] = Fraction(0)
        for r in range(p + 1, n):
            M[r][p] = Fraction(0)
        p += 1
    return True, pivots

def K_of(A):
    X = max(A) - min(A) + 1
    return X, max(1, math.ceil(math.log2(2 * X)))

def make_sets_exact():
    sets = []
    # 3 random 30-point sets
    for s in range(3):
        A = random.sample(range(10 ** 6), 30)
        sets.append(("random30-%d" % s, A))
    # 2-adic tower: A_i = 2^i (deep nested congruences, saturates the chain structure)
    sets.append(("tower30", [1 << i for i in range(30)]))
    # tower + odd shift (translation invariance check)
    sets.append(("tower30-shifted", [(1 << i) + 12345 for i in range(30)]))
    # one-class cluster: all congruent mod 2^12 (B9-saturating configuration)
    sets.append(("cluster30", sorted(random.sample(range(0, 1 << 22, 1 << 12), 30))))
    # mixed: half cluster, half random
    half = random.sample(range(0, 1 << 20, 1 << 10), 15) + random.sample(range(10 ** 6), 15)
    sets.append(("mixed30", half))
    return sets

def part_A():
    print("== (A) EXACT expansion identity + exact PSD (Fraction arithmetic) ==")
    ok_all = True
    for tname, t in [("t=3/2 (theta=log2(3/2)~.585)", Fraction(3, 2)),
                     ("t=2   (theta=1)", Fraction(2)),
                     ("t=9/8 (theta~.170)", Fraction(9, 8))]:
        for sname, A in make_sets_exact():
            X, K = K_of(A)
            R = kernel_exact(A, t, K)
            E = expansion_exact(A, t, K)
            ident = (R == E)
            psd, pivots = congruence_psd(R)
            ok = ident and psd
            ok_all = ok_all and ok
            print("  %-28s %-18s identity=%s  PSD=%s  (n=%d, K=%d, min-pivot>=0: %s)"
                  % (tname, sname, ident, psd, len(A), K, all(pv >= 0 for pv in pivots)))
    print("  (A) OVERALL:", "PASS" if ok_all else "FAIL")
    return ok_all

# ---------------------------------------------------------------- float kernel
def kernel_float(A, theta, K):
    A = np.asarray(A, dtype=object)
    n = len(A)
    V = np.empty((n, n), dtype=float)
    for i in range(n):
        for j in range(n):
            V[i, j] = cap_v(int(A[i]), int(A[j]), K)
    return np.power(2.0, theta * V)

def part_B():
    print("== (B) float eigenvalue corroboration at theta = 1/2 ==")
    ok_all = True
    for sname, A in make_sets_exact():
        X, K = K_of(A)
        R = kernel_float(A, 0.5, K)
        w = np.linalg.eigvalsh(R)
        ok = w[0] >= -1e-8 * max(1.0, w[-1])
        ok_all = ok_all and ok
        print("  %-18s lambda_min=%.3e lambda_max=%.3e  PSD(float)=%s" % (sname, w[0], w[-1], ok))
    print("  (B) OVERALL:", "PASS" if ok_all else "FAIL")
    return ok_all

# ------------------------------------------------- layer-cake chain validation
def part_C():
    print("== (C) layer-cake + PSD-Cauchy chain: Q(x) <= (int E(S_s)^{1/2} ds)^2 ==")
    ok_all = True
    for trial in range(4):
        n = 40
        A = random.sample(range(1 << 16), n)
        X, K = K_of(A)
        R = kernel_float(A, 0.5, K)
        x = np.abs(rng.standard_normal(n)) ** 2
        Q = float(x @ R @ x)
        # int_0^inf E(S_s)^{1/2} ds over the piecewise-constant n(s)
        vals = np.sort(np.unique(np.concatenate([[0.0], x])))
        integral = 0.0
        for a, b in zip(vals[:-1], vals[1:]):
            S = np.where(x > a)[0]  # S_s constant on (a, b]
            ind = np.zeros(n); ind[S] = 1.0
            E = float(ind @ R @ ind)
            integral += (b - a) * math.sqrt(E)
        ok = Q <= integral ** 2 * (1 + 1e-9)
        ok_all = ok_all and ok
        print("  trial %d: Q=%.6e  (int E^{1/2})^2=%.6e  chain-holds=%s" % (trial, Q, integral ** 2, ok))
    print("  (C) OVERALL:", "PASS" if ok_all else "FAIL")
    return ok_all

# ------------------------------------------------------- weighted bound stress
def ratio(R, X, theta, x):
    L1 = float(np.sum(x)); L2sq = float(np.sum(x * x))
    Q = float(x @ R @ x)
    return Q / (X ** theta * L1 ** (2 - 2 * theta) * L2sq ** theta)

def maximize_ratio(R, X, theta, x0, iters=400, eta=0.25):
    x = np.maximum(x0, 1e-12).astype(float)
    best = ratio(R, X, theta, x)
    for _ in range(iters):
        L1 = np.sum(x); L2sq = np.sum(x * x)
        Q = float(x @ R @ x)
        gQ = 2.0 * (R @ x)
        grad = gQ / Q - (2 - 2 * theta) / L1 - theta * 2.0 * x / L2sq  # d log ratio / dx
        x = x * np.exp(eta * grad * x / np.max(np.abs(grad * x) + 1e-300))
        x /= np.max(x)
        r = ratio(R, X, theta, x)
        if r > best:
            best = r
    return best

def stress_configs(n):
    cfgs = []
    # 2-adic tower (geometric weight families appended in driver)
    cfgs.append(("tower", [1 << i for i in range(n)]))
    # one-class cluster saturating B9: A_i = i * 2^{r0} inside window X = n * 2^{r0}
    r0 = 12
    cfgs.append(("cluster", [i << r0 for i in range(n)]))
    # random
    cfgs.append(("random", sorted(random.sample(range(1 << 24), n))))
    # nested dyadic blocks (tower of clusters)
    blocks = []
    for lev in range(int(math.log2(n)) + 1):
        step = 1 << (2 * lev + 4)
        blocks += [step * (2 * j + 1) for j in range(max(1, n // (2 * (lev + 1)) // 4))]
    cfgs.append(("nested", sorted(set(blocks))[:n]))
    return cfgs

def part_D():
    print("== (D) weighted-bound stress test (refutation attempt) ==")
    print("  predicted uniform constant at theta: C_B*(2/theta + 1/(1-theta))^2  [C_B = O(10)]")
    worst = {}
    for theta in (0.5, 0.75, 0.9):
        print("  -- theta = %.2f  (c_theta^2 = %.1f) --" % (theta, (2 / theta + 1 / (1 - theta)) ** 2))
        for n in (50, 100, 200, 400):
            row = []
            for cname, A in stress_configs(n):
                X, K = K_of(A)
                R = kernel_float(A, theta, K)
                m = len(A)
                cands = [np.ones(m)]
                for gamma in (0.5, 0.7, 0.9, 0.95, 1.0, 2 ** (-theta / 2), 2 ** (-theta)):
                    cands.append(gamma ** np.arange(m))
                    cands.append(gamma ** np.arange(m)[::-1])
                # top eigenvector (Perron, nonnegative)
                w, V = np.linalg.eigh(R)
                pv = np.abs(V[:, -1]); cands.append(pv)
                cands.append(np.abs(rng.standard_normal(m)))
                best = 0.0
                for x0 in cands:
                    best = max(best, maximize_ratio(R, X, theta, x0, iters=250))
                row.append((cname, best))
                key = (theta, cname)
                worst[key] = max(worst.get(key, 0.0), best)
            print("    n=%4d : " % n + "  ".join("%s=%.3f" % rc for rc in row))
    print("  (D) worst observed ratios per (theta, config):")
    for k in sorted(worst):
        print("    theta=%.2f %-8s max-ratio = %.3f" % (k[0], k[1], worst[k]))
    # refutation criterion: any ratio exceeding the proved constant, or clear growth in n
    return worst

def part_E():
    print("== (E) theta = 1 endpoint: log-survival test ==")
    print("  claim: Q(x) <= C * X * (sum x^2) * polylog(n); failure would be polynomial growth")
    for n in (50, 100, 200, 400, 800):
        # worst case: B9-saturating cluster + optimized weights, RHS = X * sum x^2
        r0 = 10
        A = [i << r0 for i in range(n)]
        X, K = K_of(A)
        R = kernel_float(A, 1.0, K)
        best = 0.0
        for x0 in [np.ones(n), 0.9 ** np.arange(n), np.abs(rng.standard_normal(n))]:
            x = np.maximum(x0, 1e-12)
            for _ in range(300):
                L2sq = np.sum(x * x)
                Q = float(x @ R @ x)
                grad = 2.0 * (R @ x) / Q - 2.0 * x / L2sq
                x = x * np.exp(0.25 * grad * x / np.max(np.abs(grad * x) + 1e-300))
                x /= np.max(x)
                L2sq = np.sum(x * x)
                best = max(best, float(x @ R @ x) / (X * L2sq))
        lg = math.log(n)
        print("    n=%4d : max Q/(X sum x^2) = %8.3f   /log(n) = %.3f   /log^2 = %.3f   /log^3 = %.4f"
              % (n, best, best / lg, best / lg ** 2, best / lg ** 3))

def part_F():
    print("== (F) sharpness: indicator on B9-saturating cluster attains the order ==")
    theta = 0.5
    for n in (50, 100, 200, 400):
        r0 = 12
        A = [i << r0 for i in range(n)]
        X, K = K_of(A)
        R = kernel_float(A, theta, K)
        x = np.ones(n)
        print("    n=%4d : indicator ratio = %.3f (lower-bounds the optimal constant)"
              % (n, ratio(R, X, theta, x)))

if __name__ == "__main__":
    okA = part_A()
    okB = part_B()
    okC = part_C()
    worst = part_D()
    part_E()
    part_F()
    print()
    print("SUMMARY: exact-identity+PSD:", "PASS" if okA else "FAIL",
          "| float-PSD:", "PASS" if okB else "FAIL",
          "| layer-cake chain:", "PASS" if okC else "FAIL")
