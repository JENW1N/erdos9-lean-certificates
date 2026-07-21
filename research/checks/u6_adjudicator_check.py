#!/usr/bin/env python3
"""U6 ADJUDICATOR personal re-verification (fail-closed).
Items mandated by the adjudication task:
  (A) G4-moment polynomial arithmetic: M[1+4(m-2)+3(m-2)(m-3)] expansion + direct convolution.
  (B) HBP margin fractions: 2*263/308 - 1 = 109/154 exact; F(xi,16) recomputation; E(lambda) margins.
  (C) Thue-Morse per-label inequality + uniformity claim (full cube exact; layer version label-independence).
Supporting: Riesz-product moments spot check; exchange-shift-vs-2^{m-1} claim; one-threshold arithmetic.
"""
import itertools, math
from fractions import Fraction

PASS = 0
def ok(cond, msg):
    global PASS
    assert cond, "FAIL: " + msg
    PASS += 1
    print("  pass:", msg)

# ---------------- (A) G4 fourth moment ----------------
print("== (A) G4 fourth moment ==")
# Polynomial arithmetic in exact integers for m = 2..60:
for m in range(2, 61):
    M = m*(m-1)//2
    lhs = M*(1 + 4*(m-2) + 3*(m-2)*(m-3))
    rhs = M*(3*m*m - 11*m + 11)
    ok_ = (lhs == rhs)
    if not ok_:
        raise SystemExit(f"FAIL expansion at m={m}")
ok(True, "M[1+4(m-2)+3(m-2)(m-3)] == C(m,2)(3m^2-11m+11) for m=2..60 (exact)")
# expansion identity symbolically: 1+4(m-2)+3(m-2)(m-3) = 3m^2-11m+11
# 1 + 4m-8 + 3m^2-15m+18 = 3m^2 -11m +11  -- coefficient check:
ok(4-15 == -11 and 1-8+18 == 11, "coefficient arithmetic 1+4m-8+3m^2-15m+18 = 3m^2-11m+11")

# Direct convolution: count ordered quadruples (A,B,C,D) of 2-subsets with tau(A)+tau(B)=tau(C)+tau(D),
# tau(A)=sum 4^{a-1}. Also verify the three-class decomposition counts.
for m in range(2, 10):
    subs = list(itertools.combinations(range(1, m+1), 2))
    tau = {A: sum(4**(a-1) for a in A) for A in subs}
    from collections import Counter
    sums = Counter()
    for A in subs:
        for B in subs:
            sums[tau[A]+tau[B]] += 1
    direct = sum(v*v for v in sums.values())
    M = m*(m-1)//2
    formula = M*(3*m*m - 11*m + 11)
    if direct != formula:
        raise SystemExit(f"FAIL direct convolution m={m}: {direct} vs {formula}")
    # class decomposition: pairs (A,B) by |A∩B|
    c2 = sum(1 for A in subs for B in subs if A == B)                       # A=B
    c1 = sum(1 for A in subs for B in subs if len(set(A)&set(B)) == 1)
    c0 = sum(1 for A in subs for B in subs if len(set(A)&set(B)) == 0)
    if not (c2 == M and c1 == m*(m-1)*(m-2) and c0 == M*((m-2)*(m-3)//2) and c2+c1+c0 == M*M):
        raise SystemExit(f"FAIL class sizes m={m}")
    # per-class N (number of (C,D) with same vector): verify via solving on the sum multiset
    # (A=B): the sum 2tau(A) must have multiplicity 1; (|cap|=1): mult 2; (disjoint): mult 6.
    for A in subs:
        if sums[2*tau[A]] < 1: raise SystemExit("FAIL")
    if m >= 4:
        A, B = subs[0], None
        for X in subs:
            if not set(X) & set(subs[0]): B = X; break
        if sums[tau[A]+tau[B]] != 6:  # disjoint class: exactly 6 ordered (C,D)
            raise SystemExit(f"FAIL disjoint multiplicity m={m}: {sums[tau[A]+tau[B]]}")
ok(True, "direct convolution == C(m,2)(3m^2-11m+11) for m=2..9; class sizes M/m(m-1)(m-2)/M*C(m-2,2); disjoint mult = 6")
# Markov constant: C(m,2)(3m^2-11m+11) <= 1.5 m^4  and 3m^2-11m+11 <= 3m^2 for m>=1
for m in [2, 5, 10, 100, 10**4]:
    M = m*(m-1)//2
    if not M*(3*m*m-11*m+11) <= Fraction(3, 2)*m**4:
        raise SystemExit(f"FAIL Markov constant m={m}")
ok(True, "int G4^4 <= 1.5 m^4 (exact rationals, spot m up to 1e4)  => meas{|G4|>m^{7/6}} <= 1.5 m^{-2/3}")
# low-cut arithmetic: T = m^{7/6}: T^2 * Q_g budget m -> m^{7/3+1} = m^{10/3} = o(m^4)
ok(Fraction(7,3)+1 == Fraction(10,3) and Fraction(10,3) < 4, "low-cut exponent 7/3+1 = 10/3 < 4")

# ---------------- (B) HBP margins ----------------
print("== (B) HBP margin fractions ==")
th = Fraction(263, 308)
ok(2*th - 1 == Fraction(109, 154), "2*(263/308) - 1 == 109/154 exact")
ok(Fraction(109,154) == Fraction(218,308) and math.gcd(109,154) == 1, "109/154 in lowest terms (109 prime)")
# Vaughan exponent bookkeeping: N*P^{-1/2} with P = N^{45/154-4w}: exponent 1 - 45/308 + 2w = 263/308 + 2w
ok(1 - Fraction(45, 308) == Fraction(263, 308), "1 - (1/2)(45/154) == 263/308 exact")
ok(Fraction(4,5) < Fraction(263,308), "N^{4/5} dominated: 4/5 < 263/308")

# Recompute F(xi,16) and E(lambda), their Section 7 formula (phi -> 0 limit):
# F(xi,h) = 2^-h sum_{r<2^h} exp(xi * Re T_h(r/2^h)), T_h(a) = sum_{0<=n<h} e(a 2^n)
def F(xi, h):
    tot = 0.0
    H = 1 << h
    for r in range(H):
        x = 0.0
        for n in range(h):
            x += math.cos(2*math.pi*((r*(1 << n)) % H)/H)
        tot += math.exp(xi*x)
    return tot/H

F1181 = F(1.181, 16)
print(f"  F(1.181,16) = {F1181:.5f}  (sector audit: 4770.13773)")
ok(abs(F1181 - 4770.13773) < 5e-4, "F(1.181,16) matches audit's 4770.13773")
log2 = math.log(2)
def E(lam, xi, h): return xi*lam/log2 - math.log(F(xi, h))/(h*log2)
E863 = E(0.863665, 1.181, 16)
target = 109/154
print(f"  E(0.863665) = {E863:.10f} vs 109/154 = {target:.10f}; excess = {E863-target:.4e}")
ok(E863 - target > 1e-8, "E(0.863665) > 109/154 + 1e-8 (recomputed; excess ~1.5e-6)")
ok(abs((E863-target) - 1.4977e-6) < 3e-8, "true excess ~= 1.4977e-6 (matches audit)")
E722 = E(0.722428, 0.905, 16)
print(f"  E(0.722428) = {E722:.10f}; excess over 1/2 = {E722-0.5:.4e}")
ok(E722 - 0.5 > 1e-8 and abs((E722-0.5) - 6.59e-7) < 3e-8, "E(0.722428) > 1/2 + 1e-8; excess ~6.59e-7 (GRH branch)")
# naive Chernoff comparison: E_naive = lam^2/(2 log 2) at lam = 0.863665
ok(abs(0.863665**2/(2*log2) - 0.538) < 1e-3, "naive Chernoff E = 0.538 < 109/154 (citation load-bearing)")
# one-threshold wall arithmetic (S5):
ok(abs(12*log2/5 - 1.6635532) < 1e-6 and 12*log2/5 > 1, "12 log2 / 5 = 1.66355... > 1 (impossible for rho<=1)")
ok(abs(math.sqrt(6*log2/5) - 0.9120) < 1e-4 and math.sqrt(6*log2/5) > 0.863665, "idealized threshold rho = 0.9120 > 0.863665 (inside HBP-closed sector)")

# ---------------- (C) Thue-Morse ----------------
print("== (C) Thue-Morse witness ==")
def tm_arr(m):
    t = [1]*(1 << m)
    for n in range(1, 1 << m):
        t[n] = -t[n >> 1] if (n & 1) else t[n >> 1]
    return t

def C_def(t, h):
    N = len(t)
    return sum(t[y]*t[y+h] for y in range(N-h)) if h else N

# (C1) recurrences boundary-exact, all h, m <= 11
for m in range(2, 12):
    t = tm_arr(m); tp = tm_arr(m-1)
    Np = 1 << (m-1)
    Cp = [C_def(tp, k) for k in range(Np)] + [0]   # C_{m-1}(2^{m-1}) := 0
    for h in range(1, 1 << m):
        if h % 2 == 0:
            want = 2*Cp[h//2]
        else:
            k = (h-1)//2
            want = -Cp[k] - Cp[k+1]
        if C_def(t, h) != want:
            raise SystemExit(f"FAIL recurrence m={m} h={h}")
ok(True, "recurrences C_m(2k)=2C_{m-1}(k), C_m(2k+1)=-C_{m-1}(k)-C_{m-1}(k+1) EXACT for all h, m=2..11")

# (C2) |C_m(h)| <= 2^{m-1}; C_m(1) closed form; sharpness at 2^{m-1}; C_m(1) in [-2^{m-1},-2^{m-2}]
for m in range(1, 15):
    t = tm_arr(m)
    N = 1 << m
    Cs = {h: C_def(t, h) for h in range(1, N)}
    if max(abs(v) for v in Cs.values()) > N//2:
        raise SystemExit(f"FAIL bound m={m}")
    if Cs[1] != -((2**m - (-1)**m)//3):
        raise SystemExit(f"FAIL C_m(1) closed form m={m}")
    if not (-(N//2) <= Cs[1] <= -(N//4) if m >= 2 else True):
        raise SystemExit(f"FAIL C_m(1) interval m={m}")
    if m >= 1 and Cs.get(N//2, None) is not None and Cs[N//2] != -(N//2):
        raise SystemExit(f"FAIL sharpness m={m}")
ok(True, "|C_m(h)| <= 2^{m-1} (m<=14); C_m(1) = -(2^m-(-1)^m)/3; interval [-2^{m-1},-2^{m-2}]; C_m(2^{m-1}) = -2^{m-1} attained")

# (C3) per-label: full-cube masked count, product +1, min discrepancy, max exchange corr; m=10
m = 10
t = tm_arr(m)
N = 1 << m
Cs = [0]+[C_def(t, h) for h in range(1, N)]
labels = []
idx = list(range(1, m+1))
for A in itertools.combinations(idx, 2):
    rest = [i for i in idx if i not in A]
    for B in itertools.combinations(rest, 2):
        labels.append((A, B))
ok(len(labels) == 1260, "|Q_10| = C(10,2)C(8,2) = 1260 ordered labels")
mind, maxC = None, None
half = 1 << (m-1)
for (A, B) in labels:
    kQ = sum(1 << (b-1) for b in B) - sum(1 << (a-1) for a in A)
    akQ = abs(kQ)
    if akQ == half:
        raise SystemExit("FAIL: exchange shift hits 2^{m-1}")
    # masked count + product identity (exhaustive over the mask cylinder)
    maskA = sum(1 << (a-1) for a in A); maskB = sum(1 << (b-1) for b in B)
    cnt = 0
    for x in range(N):
        if (x & maskA) == maskA and (x & maskB) == 0:
            y = x - maskA + maskB
            if t[x]*t[y] != 1:
                raise SystemExit("FAIL: product not +1 on mask")
            cnt += 1
    if cnt != 1 << (m-4):
        raise SystemExit(f"FAIL masked count {cnt}")
    disc = (1 << (m-4)) - Fraction(Cs[akQ], 16)
    mind = disc if mind is None else min(mind, disc)
    maxC = Cs[akQ] if maxC is None else max(maxC, Cs[akQ])
ok(mind == Fraction(21, 512)*N, "min_Q [2^{m-4} - (1/16)C_m(|k_Q|)] = (21/512)2^m at m=10 (exact, all 1260 labels)")
ok(maxC == Fraction(11, 32)*N, "max_Q C_m(|k_Q|) = (11/32)2^m at m=10")
ok(Fraction(21,512) > Fraction(1,32), "strict: 21/512 > 1/32  (per-label bound strictly interior)")
ok(Fraction(1,16)*half == 1 << (m-5) and (1 << (m-4)) - (1 << (m-5)) == 1 << (m-5),
   "2^{m-4} - (1/16)2^{m-1} = 2^{m-5} = (1/32)2^m  (the uniform per-label floor)")

# (C4) UNIFORMITY structure of the layer version (the adjudicated claim):
# masked layer count is LABEL-INDEPENDENT: pinning 4 bits => free weight ~ Bin(m-4,1/2), layer window
# |x|-m/2| <= sqrt(eta0 m log m). Verify label-independence exhaustively at m=12, eta0=0.17.
m2 = 12
N2 = 1 << m2
L = math.sqrt(0.17*m2*math.log(m2))
lo, hi = m2/2 - L, m2/2 + L
t2 = tm_arr(m2)
pc = [bin(x).count("1") for x in range(N2)]
counts = set()
some_labels = []
for A in [(1,2),(1,12),(5,8),(11,12),(3,9)]:
    rest = [i for i in range(1, m2+1) if i not in A]
    for B in [tuple(rest[:2]), tuple(rest[-2:]), (rest[1], rest[-2])]:
        some_labels.append((A,B))
for (A,B) in some_labels:
    maskA = sum(1 << (a-1) for a in A); maskB = sum(1 << (b-1) for b in B)
    cnt = sum(1 for x in range(N2)
              if (x & maskA) == maskA and (x & maskB) == 0 and lo <= pc[x] <= hi)
    counts.add(cnt)
ok(len(counts) == 1, f"masked LAYER count identical across 15 assorted labels at m=12 (label-independent; = {counts})")
# and the layer count fraction vs 2^{m-4}:
frac = list(counts)[0]/(1 << (m2-4))
print(f"  central-masked fraction at m=12, eta0=0.17: {frac:.3f} (audit envelope 0.78-0.93)")
ok(0.7 < frac <= 1.0, "layer masked-count fraction consistent with Hoeffding envelope")
# scalar-side layer defect bound: #dropped pairs <= 2 * #out-of-layer, uniform in shift (structural, verify numerically at one shift)
out = sum(1 for x in range(N2) if not (lo <= pc[x] <= hi))
h0 = 6
CK = sum(t2[y]*t2[y+h0] for y in range(N2-h0) if lo <= pc[y] <= hi and lo <= pc[y+h0] <= hi)
ok(abs(CK - C_def(t2, h0)) <= 2*out, "|C_K - C| <= 2*#out-of-layer verified at m=12 (uniform-in-shift mechanism)")

# ---------------- (D) Riesz product spot check (m=6, exact trig-poly quadrature) ----------------
print("== (D) Riesz moments spot check ==")
m3 = 6
# frequencies c4(x) up to (4^m-1)/3 ~ 1365*... max freq of integrand |Q|^2*|G4|^2 < 2*4^m; grid 2^14 suffices (max degree 8190 < 16384/2? need grid > 2*maxdeg? For trig poly of degree D, exact quadrature needs grid > 2D? No: grid K > D suffices for mean: sum over K-th roots kills e(k th) unless K | k, k <= D < K => exact.)
# max degree of |Q|^2 |F4|^2-type: c4 max = (4^6-1)/3 = 1365; |Q|^2 degree 1365; times |F4|^2 degree 1024+... let's bound 1365+1024+1365 -> use K = 2^13 = 8192 > 4096? compute max deg exactly: |Q_S|^2|G4|^2 max freq = 1365 + (4^4+4^5)=1280 => 2645 < 8192 OK.
K = 1 << 13
import cmath
def e(z): return cmath.exp(2j*math.pi*z)
for S in [(), (1,), (1, 4), (2, 3, 5)]:
    Delta = m3 - 2*len(S)
    EF = EG = EV = 0.0
    mass = 0.0
    for j in range(K):
        th_ = j/K
        Q = 1.0+0j
        for a in range(1, m3+1):
            sig = -1 if a in S else 1
            Q *= (1 + sig*e(4**(a-1)*th_))
        w = abs(Q)**2/(2**m3)
        F4 = sum(e(4**(a-1)*th_) for a in range(1, m3+1))
        G4 = sum(e((4**(a-1)+4**(b-1))*th_) for a in range(1, m3+1) for b in range(a+1, m3+1))
        mass += w; EF += w*F4.real; EG += w*G4.real; EV += w*abs(F4 - Delta/2)**2
    mass /= K; EF /= K; EG /= K; EV /= K
    if not (abs(mass-1) < 1e-9 and abs(EF - Delta/2) < 1e-8 and abs(EG - (Delta**2-m3)/8) < 1e-8 and abs(EV - 3*m3/4) < 1e-8):
        raise SystemExit(f"FAIL Riesz moments S={S}")
ok(True, "mu_S mass 1; E F4 = Delta/2; E|F4-Delta/2|^2 = 3m/4; E G4 = (Delta^2-m)/8 exact at m=6, four S")
# Jensen constant: (rho^2 m^2 - m)^2/64 >= rho^4 m^4/64 - 2 rho^2 m^3/64  and 256 = 4*64
ok(256 == 4*64, "digest rho^4/256 conservative by exactly factor 4 vs proved rho^4/64")

print(f"\nALL CHECKS PASS: {PASS} groups")
