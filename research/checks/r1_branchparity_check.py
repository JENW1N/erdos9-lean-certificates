"""R1 — BRANCH-PARITY RESIDUE LEMMA verification.

Claim (R1): for EVERY resonant germ (A, A' odd, d = A'-A = 2^rho*delta with delta odd,
v = 2^(rho+1)*eta with eta odd, rho >= 1) and EVERY center x0 with v2(x0) = 1:

    (i)  xi_loc(x0) := Phi'(x0) = 2^(rho+2) * k1(x0/2)   EXACTLY,  k1 = K3'
    (ii) v2(xi_loc) = rho + 2 (cusp hit), tau_loc = xi_loc / 2^(rho+2) = k1(x0/2)
    (iii) k1(theta) mod 4 is the same for all odd theta      (drift lemma)
    (iv) k1(theta_hat) + tau_loc == 2 (mod 4)  -> lambda odd -> T(xi_loc) = 0 exactly
    (v)  residues: k1(theta) == 2A'eta*theta - 2^rho A'eta^2 - delta (mod 8)
         tau_loc == -delta (mod 4) if rho = 1,  == 2 - delta (mod 4) if rho >= 2
    (vi) proximity corollary: v2(xi_loc - xi*) = rho + 3 exactly (xi* = Airy twist)

Verification is EXACT (Fraction arithmetic) for (i)-(v)-residues on symbolic side,
plus FULL-OBJECT dynamic zeros: T(xi) = sum_{x mod 2^N} e_{2^N}(A H(x) - A' H(x-v) + xi x)
via FFT, exhaustively over ALL v2(x0)=1 centers mod 2^N, N in {15,18,21}, 4 F3 germs
(+ the 480-sample replication + positive controls + Newton for theta*).
Independent implementation; no code shared with f3_cusp.py / t1twist_probe.py.
"""
from fractions import Fraction
import numpy as np
import random
import sys

random.seed(20260720)
rng = np.random.default_rng(20260720)
U = np.uint64
W64 = 1 << 64
np.seterr(over='ignore')

FAIL = []


def check(name, ok):
    tag = "PASS" if ok else "FAIL"
    if not ok:
        FAIL.append(name)
    print(f"  [{tag}] {name}", flush=True)


def v2i(n):
    n = int(n)
    if n == 0:
        return 10 ** 9
    return (n & -n).bit_length() - 1


def v2f(q):
    if q == 0:
        return 10 ** 9
    return v2i(q.numerator) - v2i(q.denominator)


def redmod(q, m):
    """Fraction (2-adic integer, odd reduced denominator after clearing) mod m (m = 2^k)."""
    num, den = q.numerator, q.denominator
    assert den % 2 == 1, "denominator must be odd"
    return (num * pow(den, -1, m)) % m


# closed forms (P1 section 0):  H_s'(X) = X^2/(1+2^s X)
def H2p(X):
    return Fraction(X * X, 1 + 4 * X)


def H3p(X):
    return Fraction(X * X, 1 + 8 * X)


def H3_2(X):  # H_3^[2](X) = (X + 4X^2)/(1+8X)^2
    return Fraction(X + 4 * X * X, (1 + 8 * X) ** 2)


def H3_3(X):  # H_3^[3](X) = 1/(3(1+8X)^3)
    return Fraction(1, 3 * (1 + 8 * X) ** 3)


class Germ:
    def __init__(self, A, Ap, v, label=""):
        assert A % 2 == 1 and Ap % 2 == 1
        d = Ap - A
        self.rho = v2i(d)
        self.delta = d >> self.rho
        assert self.rho >= 1 and self.delta % 2 == 1
        self.eta = v >> (self.rho + 1)
        assert v == (1 << (self.rho + 1)) * self.eta and self.eta % 2 == 1
        self.A, self.Ap, self.v, self.label = A, Ap, v, label
        self.w = (1 << self.rho) * self.eta  # = v/2

    def xi_loc(self, x0):
        return self.A * H2p(x0) - self.Ap * H2p(x0 - self.v)

    def k1(self, th):
        return Fraction(self.Ap * self.eta, 1) * (H3p(th) - H3p(th - self.w)) / self.w \
            - self.delta * H3p(th)

    def k2(self, th):
        return Fraction(self.Ap * self.eta, 1) * (H3_2(th) - H3_2(th - self.w)) / self.w \
            - self.delta * H3_2(th)

    def k3(self, th):
        return Fraction(self.Ap * self.eta, 1) * (H3_3(th) - H3_3(th - self.w)) / self.w \
            - self.delta * H3_3(th)


F3_GERMS = [Germ(243, 245, 4, "witness rho=1"),
            Germ(7, 9, 12, "generic rho=1 eta=3"),
            Germ(3, 7, 8, "rho=2"),
            Germ(5, 29, 80, "rho=3 delta=3 eta=5")]
P2_GERM = Germ(6829, 6887, 28, "P2-cert rho=1 delta=29 eta=7")


def random_germ():
    rho = random.randint(1, 5)
    delta = 2 * random.randint(0, 1 << 20) + 1
    eta = 2 * random.randint(0, 1 << 20) + 1
    A = 2 * random.randint(0, 1 << 24) + 1
    if random.random() < 0.3:
        A = -A + 2  # negative odd A too
    Ap = A + (delta << rho)
    v = eta << (rho + 1)
    return Germ(A, Ap, v, f"random rho={rho}")


print("=" * 78)
print("PART 1: exact identity xi_loc(2*x1) = 2^(rho+2) * k1(x1)  [Fraction-exact]")
print("=" * 78)
germs = F3_GERMS + [P2_GERM] + [random_germ() for _ in range(30)]
n_id = n_v2 = n_tau = n_k18 = n_sum = 0
N_CENTERS = 20
for g in germs:
    for _ in range(N_CENTERS):
        x1 = 2 * random.randint(0, 1 << 40) + 1
        if random.random() < 0.3:
            x1 = -x1 + 2
        x0 = 2 * x1
        xl = g.xi_loc(x0)
        k1x = g.k1(x1)
        n_id += (xl == (1 << (g.rho + 2)) * k1x)
        n_v2 += (v2f(xl) == g.rho + 2)
        tau = xl / (1 << (g.rho + 2))
        pred_tau = (-g.delta) % 4 if g.rho == 1 else (2 - g.delta) % 4
        n_tau += (redmod(tau, 4) == pred_tau)
        # k1 mod 8 residue formula at theta = x1
        pred8 = (2 * g.Ap * g.eta * x1 - (1 << g.rho) * g.Ap * g.eta ** 2 - g.delta) % 8
        n_k18 += (redmod(k1x, 8) == pred8)
        n_sum += ((redmod(g.k1(1), 4) + redmod(tau, 4)) % 4 == 2)
tot = len(germs) * N_CENTERS
check(f"identity xi_loc = 2^(rho+2)*k1  ({n_id}/{tot})", n_id == tot)
check(f"v2(xi_loc) = rho+2 exactly       ({n_v2}/{tot})", n_v2 == tot)
check(f"tau_loc mod 4 = -delta / 2-delta ({n_tau}/{tot})", n_tau == tot)
check(f"k1 mod 8 residue formula         ({n_k18}/{tot})", n_k18 == tot)
check(f"k1(1) + tau_loc == 2 (mod 4)     ({n_sum}/{tot})", n_sum == tot)

print("=" * 78)
print("PART 2: drift lemma — k1(theta) mod 4 constant over odd centers")
print("=" * 78)
n_dr = n_tot = 0
for g in germs[:15]:
    base = redmod(g.k1(1), 4)
    thetas = list(range(1, 40, 2)) + [2 * random.randint(0, 1 << 30) + 1 for _ in range(10)]
    for th in thetas:
        n_tot += 1
        n_dr += (redmod(g.k1(th), 4) == base)
check(f"k1 mod 4 center-independent ({n_dr}/{n_tot})", n_dr == n_tot)
# parity facts of P1 s.0 used by the lemma
n_par = n_tot2 = 0
for g in germs[:15]:
    for th in [1, 3, 17, 2 * random.randint(0, 1 << 20) + 1]:
        n_tot2 += 3
        n_par += (redmod(g.k1(th), 2) == 1)          # k1 odd
        n_par += (redmod(g.k2(th), 2) == 0)          # k2 even
        n_par += (redmod(g.k3(th), 2) == 1)          # k3 odd
check(f"P1 parities k1 odd / k2 even / k3 odd ({n_par}/{n_tot2})", n_par == n_tot2)

# ---------------------------------------------------------------------------
print("=" * 78)
print("PART 3: dynamic zeros — full-object T(xi_loc(x0)) = 0, ALL e=1 centers")
print("=" * 78)


def H2_series_frac(x, N):
    """H_2(x) mod 2^N by the defining series (Fraction partial sum, exact)."""
    s = Fraction(0)
    for k in range(3, N + 8):
        if 2 * (k - 3) - v2i(k) >= N + 2:
            continue
        s += Fraction((-1) ** (k + 1) * (1 << (2 * (k - 3))) * x ** k, k)
    return redmod(s, 1 << N)


def inv_odd_np(a):
    x = a.copy()
    for _ in range(6):
        x = x * (U(2) - a * x)
    return x


def H_array(N):
    """H_2(x) mod 2^N for all x mod 2^N — Horner over the integral series coeffs."""
    n = 1 << N
    x = np.arange(n, dtype=U)
    acc = np.zeros(n, dtype=U)
    for k in range(60, 2, -1):
        a = v2i(k)
        e = 2 * (k - 3) - a
        if e >= 64:
            c = 0
        else:
            c = (pow(2, e, W64) * pow(k >> a, -1, W64)) % W64
            if k % 2 == 0:
                c = (-c) % W64
        acc = acc * x + U(c)
    return (acc * x * x * x) & U((1 << N) - 1)


def xi_loc_np(g, x0, N):
    """xi_loc(x0) mod 2^N vectorized (closed form, exact mod 2^64 ring)."""
    x0 = x0.astype(U)
    va = U(g.v % W64)
    A = U(g.A % W64)
    Ap = U(g.Ap % W64)
    t1 = x0 * x0 * inv_odd_np(U(1) + U(4) * x0)
    xm = x0 - va
    t2 = xm * xm * inv_odd_np(U(1) + U(4) * xm)
    return (A * t1 - Ap * t2) & U((1 << N) - 1)


zero_total = 0
zero_count = 0
for N in (15, 18, 21):
    n = 1 << N
    Hv = H_array(N)
    # instrument self-check vs Fraction series at random points
    pts = [int(t) for t in rng.integers(0, n, 5)]
    ok = all(int(Hv[p]) == H2_series_frac(p, N) for p in pts)
    check(f"N={N}: H-array vs exact Fraction series at 5 random points", ok)
    for g in F3_GERMS:
        A, Ap, v, rho = g.A, g.Ap, g.v, g.rho
        x = np.arange(n, dtype=U)
        ph = (U(A) * Hv - U(Ap) * np.roll(Hv, v % n)) & U(n - 1)
        z = np.exp((2j * np.pi / n) * ph.astype(np.float64))
        Fz = np.fft.fft(z)  # Fz[m] = sum_x z[x] e(-mx/2^N)  =>  T(xi) = Fz[(-xi) mod n]

        # exhaustive: every center x0 = 2*x1, x1 odd, x0 in [0, 2^N)
        x1 = np.arange(1, n // 2, 2, dtype=U)
        x0 = U(2) * x1
        xi = xi_loc_np(g, x0, N)
        # valuation law check (vectorized): v2(xi) == rho+2 for all
        low = xi & (U(0) - xi)
        ok_v2 = np.all(low == U(1 << (rho + 2)))
        Tvals = np.abs(Fz[((-xi.astype(np.int64)) % n).astype(np.int64)])
        mx = Tvals.max() / 2 ** ((N + rho) / 2)
        ncent = len(x0)
        check(f"N={N} germ[{g.label}]: v2(xi_loc)=rho+2 on ALL {ncent} e=1 centers", bool(ok_v2))
        check(f"N={N} germ[{g.label}]: max|T(xi_loc)|/2^((N+rho)/2) = {mx:.2e} over ALL centers",
              mx < 1e-6)

        # 480-sample replication (40 random big centers per germ per N)
        for _ in range(40):
            x1r = 2 * random.randint(0, 1 << 44) + 1
            xlf = g.xi_loc(2 * x1r)
            xiN = redmod(xlf, n)
            Tv = abs(Fz[(-xiN) % n])
            zero_total += 1
            zero_count += (Tv / 2 ** ((N + rho) / 2) < 1e-6)
check(f"480-sample replication: {zero_count}/{zero_total} exact zeros", zero_count == zero_total == 480)

# positive controls (witness germ, N=18): evaluator is not trivially zero
N = 18
n = 1 << N
Hv = H_array(N)
g = F3_GERMS[0]
ph = (U(g.A) * Hv - U(g.Ap) * np.roll(Hv, g.v % n)) & U(n - 1)
Fz = np.fft.fft(np.exp((2j * np.pi / n) * ph.astype(np.float64)))
T_airy = abs(Fz[(248) % n])       # T(-248): Airy twist
T_flip = abs(Fz[(-248) % n])      # T(+248): sign-flipped (zero branch)
check(f"control: |T(-248)| = {T_airy:.1f} = 4096 (Airy, NONZERO)", abs(T_airy - 4096) < 1e-4)
check(f"control: |T(+248)| = {T_flip:.2e} = 0 (zero branch)", T_flip < 1e-6)
# wrong-branch cusp twists are generically nonzero: tau == -k1 (mod 4)
k1m4 = redmod(g.k1(1), 4)
bad = [t for t in range(1, 2 ** (N - 3), 2) if (k1m4 + t) % 4 != 2]
sample = random.sample(bad, 300)
vals = [abs(Fz[(-(t << (g.rho + 2))) % n]) for t in sample]
nz = sum(1 for t in vals if t > 1e-6)
print(f"  control: wrong-branch cusp twists nonzero for {nz}/300 sampled "
      f"(expected: many nonzero; max ratio {max(vals)/2**((N+g.rho)/2):.3f})")

# ---------------------------------------------------------------------------
print("=" * 78)
print("PART 4: proximity corollary — v2(xi_loc - xi*) = rho+3 exactly")
print("=" * 78)
PREC = 48
M = 1 << PREC
for g in F3_GERMS + [P2_GERM, germs[7], germs[12]]:
    # Newton for theta*: k2(theta*) = 0, derivative 3*k3 (odd unit)
    th = 1
    for _ in range(10):
        f = redmod(g.k2(th), M)
        fp = redmod(3 * g.k3(th), M)
        th = (th - f * pow(fp, -1, M)) % M
    ok_root = redmod(g.k2(th), M >> 4) == 0  # residual vanishes to high depth
    xi_star = (-(1 << (g.rho + 2)) * redmod(g.k1(th), M)) % M
    oks = []
    for _ in range(25):
        x1 = 2 * random.randint(0, 1 << 44) + 1
        xl = redmod(g.xi_loc(2 * x1), M)
        oks.append(v2i((xl - xi_star) % M) == g.rho + 3)
    check(f"germ[{g.label}]: Newton root ok={ok_root}; v2(xi_loc - xi*) == rho+3 "
          f"({sum(oks)}/25)", ok_root and all(oks))
    if g.label.startswith("witness"):
        check(f"witness: xi* == -248 mod 2^{PREC}  (theta*=1, k1=31 exact)",
              xi_star == (-248) % M)

print("=" * 78)
if FAIL:
    print(f"RESULT: {len(FAIL)} FAILURES: {FAIL}")
    sys.exit(1)
print("RESULT: ALL CHECKS PASS")
