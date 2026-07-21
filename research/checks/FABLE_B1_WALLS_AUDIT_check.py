# b1_walls_check.py — AUDIT A5 (new wall candidates), batch-1 triage
# Exact-Fraction + numeric checks. Fail-closed: any assert failure = audit failure.
# Items: (1) dyadic amplitude blindness squeeze; (2) terminal-template witnesses
# (coherent column J = R^2; Hadamard nuclear/rP = R^{1/2} separation; shallow floor);
# (3) reciprocal-amplitude HS identity (trace computation + V^-2 spend);
# (4) zero-slack literature endpoint differences, exact rationals.
from fractions import Fraction as F
import random, cmath, math

random.seed(20260721)
PASS = 0


def ok(cond, label):
    global PASS
    assert cond, "FAIL: " + label
    PASS += 1


# ---------- Item 4: zero-slack endpoint differences (exact) ----------
target = F(9, 13)
diffs = [
    (F(12, 17), F(3, 221), "Chen 12/17"),
    (F(7, 10), F(1, 130), "Chen 7/10"),
    (F(28, 39), F(1, 39), "Chen 28/39"),
    (F(251, 320), F(383, 4160), "Dickinson 251/320"),
    (F(7, 8), F(19, 104), "DKMS 7/8"),
]
for endpoint, claimed, name in diffs:
    ok(endpoint - target == claimed, f"{name} - 9/13 == {claimed}")
    ok(endpoint - target > 0, f"{name} strictly above 9/13 (zero slack)")

# Binding consistency (mission normalization M=X^{10/13}, V=X^{7/13}, R=X^{9/13}):
M, V, R, Q, q1 = F(10, 13), F(7, 13), F(9, 13), F(1), F(4, 13)
ok(2 * M - 2 * V == F(6, 13), "F7 compulsory capacity H = M^2/V^2 = X^{6/13} (A1 match)")
ok(V == M * F(7, 10), "V = M^{7/10}: binding sits at sigma = 7/10 exactly")
ok(2 * V - M == q1, "polarization scale q1 = V^2/M = X^{4/13}")
# A2 binding cross-check (digest internal consistency):
ok(max(2 * R, R + Q / 2 + (F(6, 13)) / 2, R + Q - q1) == F(37, 26),
   "A2 binding: max(R^2, R Q^{1/2} H^{1/2}, R Q/q1) = X^{37/26}")
ok(F(1, 2) + F(3, 2) * R == F(40, 26), "generic F6: X^{1/2} R^{3/2} = X^{40/26}")
ok(F(40, 26) - F(37, 26) == F(3, 26), "A2 saving exactly X^{3/26}")

# ---------- Item 1: dyadic amplitude blindness (termwise squeeze) ----------
def v2(n):
    n = abs(n)
    if n == 0:
        return None
    r = 0
    while n % 2 == 0:
        n //= 2
        r += 1
    return r


def E_theta(A, x, theta_num=1, theta_den=2, K=60):
    # E_theta(x) = sum_{i != j} (2^{theta*min(rho_ij,K)} - 1) x_i x_j, exact via Fractions
    # theta = 1/2: use sqrt2 in the field Q(sqrt2): represent 2^{rho/2} as
    # (a + b*sqrt2) with exact integers; here compare numerically at high precision
    # AND exactly for even rho. Simpler exact route: use theta = 1 (integer powers)
    # plus a float check at theta = 1/2. Both squeeze checks below.
    tot = F(0)
    Rn = len(A)
    for i in range(Rn):
        for j in range(Rn):
            if i == j:
                continue
            rho = min(v2(A[i] - A[j]), K)
            tot += (F(2) ** rho - 1) * x[i] * x[j]
    return tot


# random value-selected-style system: distinct odd integers with planted depth clusters
A = random.sample(range(1, 4000, 2), 24)
A += [A[0] + 2 ** 9, A[1] + 2 ** 11, A[2] + 2 ** 13]  # deep pairs
ones = [F(1)] * len(A)
# weights = bounded function of a fake dyadic-block amplitude, values in [c, C]
c, C = F(3, 5), F(7, 4)
x = [c + (C - c) * F(random.randrange(0, 101), 100) for _ in A]
E1, Ex = E_theta(A, ones), E_theta(A, x)
ok(c * c * E1 <= Ex <= C * C * E1, "termwise squeeze c^2 E(1) <= E(x) <= C^2 E(1) (theta=1, exact)")

# float check at theta = 1/2
def E_half(A, x):
    return sum((2 ** (min(v2(A[i] - A[j]), 60) / 2) - 1) * float(x[i]) * float(x[j])
               for i in range(len(A)) for j in range(len(A)) if i != j)


E1h, Exh = E_half(A, ones), E_half(A, x)
ok(float(c * c) * E1h <= Exh + 1e-9 and Exh <= float(C * C) * E1h + 1e-9,
   "termwise squeeze at theta = 1/2 (numeric)")

# SIGNED weights break the LOWER bound (phase-sensitive exit is real):
xs = [F((-1) ** k) for k in range(len(A))]
Es = E_theta(A, xs)
ok(Es < E1, "signed weights evade the lower squeeze (flag correct: phase exit open)")

# shallow floor (A2 limitation, positive-kernel form): sum_{i!=j} 2^{theta rho} >= R(R-1)
Rn = len(A)
S = sum(F(2) ** min(v2(A[i] - A[j]), 60) for i in range(Rn) for j in range(Rn) if i != j)
ok(S >= Rn * (Rn - 1), "positive-kernel pair mass >= R(R-1): shallow floor unreachable")

# ---------- Item 2: terminal-template witnesses ----------
# (a) coherent column J: entrywise-flat |J_rs| = 1, coherent z gives z*Jz = R^2 exactly
for Rw in (8, 16):
    ok(sum(1 for r in range(Rw) for s in range(Rw)) == Rw * Rw
       and Rw * Rw == sum(1 * 1 for r in range(Rw) for s in range(Rw)),
       f"all-ones J: coherent quadratic form = R^2 = {Rw*Rw} (entrywise-flat)")

# (b) Sylvester Hadamard: entrywise-flat, all singular values sqrt(R):
def sylvester(k):
    H = [[1]]
    for _ in range(k):
        H = [row + row for row in H] + [row + [-v for v in row] for row in H]
    return H


for k in (3, 4):
    H = sylvester(k)
    Rw = len(H)
    ok(all(abs(v) == 1 for row in H for v in row), f"Hadamard R={Rw}: fixed-pair flat entrywise")
    # H H^T = R I  => every singular value = sqrt(R), nuclear norm = R^{3/2}
    HHt = [[sum(H[i][n] * H[j][n] for n in range(Rw)) for j in range(Rw)] for i in range(Rw)]
    ok(all(HHt[i][j] == (Rw if i == j else 0) for i in range(Rw) for j in range(Rw)),
       f"Hadamard R={Rw}: H H^T = R I  (nuclear norm = R^{{3/2}}, op-form <= R^{{3/2}})")
    # coherent z on H stays far below R^2 (the analyst-friend side):
    zHz = abs(sum(H[i][j] for i in range(Rw) for j in range(Rw)))
    ok(zHz <= Rw ** 1.5 + 1e-9, f"Hadamard R={Rw}: |1*H1| <= R^{{3/2}} (vs J's R^2)")

# ---------- Item 3: reciprocal-amplitude HS identity ----------
def rand_c():
    return complex(random.uniform(-1, 1), random.uniform(-1, 1))


for (Rw, N) in ((6, 17), (9, 29)):
    T = [[rand_c() for _ in range(N)] for _ in range(Rw)]
    b = [rand_c() for _ in range(N)]
    D = [sum(T[i][n] * b[n] for n in range(N)) for i in range(Rw)]  # D = T b
    Aamp = [abs(d) for d in D]
    ok(min(Aamp) > 1e-6, "amplitudes nonzero")
    Bg = [[sum(T[i][n] * T[j][n].conjugate() for n in range(N)) for j in range(Rw)]
          for i in range(Rw)]  # B = T T*
    # S = T* A^{-1} T  (N x N); tr S^2 = sum |B_ij|^2/(|D_i||D_j|)
    Sm = [[sum(T[i][m].conjugate() * T[i][n] / Aamp[i] for i in range(Rw))
           for n in range(N)] for m in range(N)]
    trS2 = sum(Sm[m][n] * Sm[n][m] for m in range(N) for n in range(N))
    rhs = sum(abs(Bg[i][j]) ** 2 / (Aamp[i] * Aamp[j]) for i in range(Rw) for j in range(Rw))
    ok(abs(trS2.real - rhs) < 1e-8 and abs(trS2.imag) < 1e-8,
       f"tr S^2 = sum |B_ij|^2/(|D_i||D_j|)  (R={Rw}, N={N})")
    # w*Bw = ||S b||^2 with w = A^{-1} D (unimodular reciprocal-amplitude weights)
    w = [D[i] / Aamp[i] for i in range(Rw)]
    Sb = [sum(Sm[m][n] * b[n] for n in range(N)) for m in range(N)]
    lhs = sum(w[i].conjugate() * Bg[i][j] * w[j] for i in range(Rw) for j in range(Rw))
    ok(abs(lhs.real - sum(abs(v) ** 2 for v in Sb)) < 1e-8 and abs(lhs.imag) < 1e-8,
       f"w*Bw = ||Sb||^2  (R={Rw}, N={N})")
    # V^-2 spend: with Vfloor = min |D_i|, tr S^2 <= Vfloor^{-2} * sum |B_ij|^2
    Vfloor = min(Aamp)
    ok(rhs <= sum(abs(Bg[i][j]) ** 2 for i in range(Rw) for j in range(Rw)) / Vfloor ** 2 + 1e-9,
       f"tr S^2 <= V^-2 Sigma|B_ij|^2 (the V^-2 spend, R={Rw})")

print(f"ALL PASS ({PASS} checks)")
