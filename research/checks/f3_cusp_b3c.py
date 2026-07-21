"""B3c: robustness of the exact vanishing at actual completion twists + numerator identity."""
import numpy as np
from fractions import Fraction as Fr
import random

np.seterr(over='ignore')
exec(open('/private/tmp/claude-501/-Users-john-arc/b3ba2db7-c59e-4af1-861e-81f8e4888f7c/'
          'scratchpad/f3_cusp.py').read().split('# ------')[0])  # defs only (module docstring+funcs)

# --- numerator identity check (Fractions, exact) ---
# xi_loc = [ -d x0^2 - 4d x0^3 + 2A' x0 v + (8A'-4A) x0^2 v - A' v^2 - 4A' x0 v^2 ] / D,
# D = (1+4x0)(1+4(x0-v))
random.seed(3)
ok = True
for _ in range(300):
    rho = random.randint(1, 6)
    delta = 2 * random.randint(0, 200) + 1
    A = 2 * random.randint(0, 500) + 1
    Ap = A + (2 ** rho) * delta
    eta = 2 * random.randint(-200, 200) + 1
    v = (2 ** (rho + 1)) * eta
    x0 = random.randint(-2000, 2000)
    if 1 + 4 * x0 == 0 or 1 + 4 * (x0 - v) == 0:
        continue
    lhs = Fr(A * x0 * x0, 1 + 4 * x0) - Fr(Ap * (x0 - v) ** 2, 1 + 4 * (x0 - v))
    d = Ap - A
    Nnum = (-d * x0 ** 2 - 4 * d * x0 ** 3 + 2 * Ap * x0 * v + (8 * Ap - 4 * A) * x0 ** 2 * v
            - Ap * v ** 2 - 4 * Ap * x0 * v ** 2)
    rhs = Fr(Nnum, (1 + 4 * x0) * (1 + 4 * (x0 - v)))
    if lhs != rhs:
        ok = False
        break
print("numerator identity (exact, 300 random tuples):", "PASS" if ok else "FAIL", flush=True)

# --- tau_loc mod 4 constancy per germ, exact ---
def v2q(q):
    q = Fr(q)
    if q == 0:
        return 10 ** 9
    def v2i(n):
        n = abs(n); t = 0
        while n % 2 == 0:
            n //= 2; t += 1
        return t
    return v2i(q.numerator) - v2i(q.denominator)


for (A, Ap, v, rho, lab) in [(243, 245, 4, 1, "witness"), (7, 9, 12, 1, "gen r1"),
                             (3, 7, 8, 2, "rho2"), (5, 29, 80, 3, "rho3")]:
    res = set()
    for x1 in range(-99, 100, 2):
        x0 = 2 * x1
        xl = Fr(A * x0 * x0, 1 + 4 * x0) - Fr(Ap * (x0 - v) ** 2, 1 + 4 * (x0 - v))
        assert v2q(xl) == rho + 2, (lab, x1, v2q(xl))
        tau = xl / 2 ** (rho + 2)          # 2-adic unit (odd)
        # tau mod 4: tau = a/b, b odd: a * b^{-1} mod 4
        a, b = tau.numerator, tau.denominator
        res.add((a * pow(b % 4, -1, 4)) % 4)
    print(f"  {lab}: v2(xi_loc)=rho+2 exact on ALL e=1 centers tested; tau_loc mod 4 = {sorted(res)}",
          flush=True)

# --- exact vanishing at many centers, several N ---
GER = [(243, 245, 4, 1), (7, 9, 12, 1), (3, 7, 8, 2), (5, 29, 80, 3)]
R = 20
x0 = np.arange(1 << R, dtype=U)
for (A, Ap, v, rho) in GER:
    x1a = x0 - U(v)
    xi = U(A) * H1_np(x0) - U(Ap) * H1_np(x1a)
    e = v2_np(x0, cap=40)
    idx1 = np.arange(1 << R, dtype=np.int64)[e == 1]
    for N in (15, 18, 21):
        Hv = H_vals(N)
        rng = np.random.default_rng(N * 7 + A)
        cen = idx1[rng.integers(0, idx1.size, 40)]
        worst = max(abs(Ssum(Hv, N, A, Ap, v, int(xi[int(c)]))) for c in cen)
        print(f"  germ A={A} A'={Ap} rho={rho} N={N}: max |T(xi_loc)| over 40 e=1 centers "
              f"= {worst:.2e}  (target scale {2**((N+rho)/2):.0f})", flush=True)
        del Hv
print("DONE")
