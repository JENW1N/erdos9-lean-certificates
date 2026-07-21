#!/usr/bin/env python3
# u5_census_check.py — AUDIT A numerics for U5(b): cross/model closure of the TRUE masked D2.
# W = 15 (r_W = ord_15(2) = 4), m = 10..14, d = m+2, iota(x) = 2^(d-1)+1+sum x_a 2^a (a = 1..m).
# Q_m = ORDERED pairs (A,B) of disjoint 2-subsets of [1,m]; mask E_{A,B}(x): x_A = 1, x_B = 0;
# shift h_{A,B} = 2^{b1}+2^{b2}-2^{a1}-2^{a2} (always even).  beta(n) = (W/phi(W))*[gcd(n,W)=1].
# sigma_W(h) = prod_{p|W} [ p/(p-1) if p|h else p(p-2)/(p-1)^2 ]  ( = W rho_W(h)/phi(W)^2 ).
#
# CHECKS
#  (0) sigma identity + h-mod-W class-determination (the four-endpoint lemma's key point)
#  (1) reversal bijection: [beta nu] == [nu beta] exactly (brute force, m = 10)
#  (2) class-trick [nu beta] == brute-force [nu beta] (m = 10)  [code cross-validation]
#  (3) four-endpoint averaging: max_x |masked_T(x) - T(c_x)/16| vs m^{15/4} and m^4
#  (4) Route 3 per-shift cylinder census: max_{(A,B)} |16*cylBB/sigma_W(h) - 1| decays ~ kappa^m
#  (5) full sums [nu beta], [beta beta] vs D = (1/16) Sum_Q sigma_W(h_Q); factored ratios
#      A/B (averaging step), B/(nubar*D) (fixed-W AP equidistribution), A/D (all-in)
#  (6) M_W residue-quadruple formula vs (1/(16 m^4)) Sum_Q sigma_W at m = 10..14, 1e2, 1e3, 1e4
#  (7) [beta beta] two independent exact computations agree (per-x class trick vs per-shift DP)
from math import log, gcd
from fractions import Fraction
from itertools import combinations, product

W, PW, rW, PHI = 15, (3, 5), 4, 8
BW = Fraction(W, PHI)
R15 = [pow(2, c, W) for c in range(rW)]          # class c <-> 2^a mod 15 for a === c (mod 4)

def sigW(h):
    v = Fraction(1)
    for p in PW:
        v *= Fraction(p, p - 1) if h % p == 0 else Fraction(p * (p - 2), (p - 1) ** 2)
    return v

def rhoW(h):
    v = 1
    for p in PW:
        v *= (p - 1) if h % p == 0 else (p - 2)
    return v

# ---- (0) sigma identity
for h in range(-40, 41):
    assert sigW(h) == Fraction(W * rhoW(h), PHI ** 2)
print("(0a) sigma_W = W*rho_W/phi(W)^2 for h in [-40,40]: PASS")

SIEVE_N = 1 << 16
sieve = bytearray([1]) * (SIEVE_N + 1); sieve[0:2] = b"\x00\x00"
for i in range(2, int(SIEVE_N ** 0.5) + 1):
    if sieve[i]:
        sieve[i * i:: i] = b"\x00" * len(sieve[i * i:: i])

def Qm_pairs(m):
    for A in combinations(range(1, m + 1), 2):
        sa = set(A)
        for B in combinations(range(1, m + 1), 2):
            if not (sa & set(B)):
                yield A, B

# ---- (0b) h mod 15 determined by the residue quadruple (the lemma's key point)
m = 14
for A, B in Qm_pairs(m):
    h = (1 << B[0]) + (1 << B[1]) - (1 << A[0]) - (1 << A[1])
    hm = (R15[B[0] % 4] + R15[B[1] % 4] - R15[A[0] % 4] - R15[A[1] % 4]) % W
    assert h % W == hm and h % 2 == 0
print("(0b) h_{A,B} mod 15 class-determined + h always even, all Q_m at m=14: PASS")

def pair_count(cnt, r1, r2):
    return cnt[r1] * cnt[r2] if r1 < r2 else cnt[r1] * (cnt[r1] - 1) // 2

def masked_T(ones, zeros, c):
    """exact #{(A,B) in Q_m : E_{A,B}(x)=1, gcd(c+h_{A,B},15)=1} via class quadruples
    (disjointness A,B automatic: ones vs zeros of the same x)."""
    s = 0
    for r1 in range(4):
        for r2 in range(r1, 4):
            nA = pair_count(ones, r1, r2)
            if not nA: continue
            for r3 in range(4):
                for r4 in range(r3, 4):
                    nB = pair_count(zeros, r3, r4)
                    if not nB: continue
                    hm = R15[r3] + R15[r4] - R15[r1] - R15[r2]
                    if gcd((c + hm) % W, W) == 1:
                        s += nA * nB
    return s

def sum_sigma_direct(m):
    return sum(sigW((1 << B[0]) + (1 << B[1]) - (1 << A[0]) - (1 << A[1]))
               for A, B in Qm_pairs(m))

def sum_sigma_class(m):
    """exact Sum_{Q_m} sigma_W via labeled residue quadruples with falling-factorial counts."""
    M = [sum(1 for a in range(1, m + 1) if a % 4 == c) for c in range(4)]
    tot = Fraction(0)
    for vec in product(range(4), repeat=4):        # (a1,a2,b1,b2) classes
        used, cnt = {}, 1
        for c in vec:
            k = used.get(c, 0); cnt *= (M[c] - k); used[c] = k + 1
        if cnt <= 0: continue
        r1, r2, r3, r4 = vec
        tot += cnt * sigW(R15[r3] + R15[r4] - R15[r1] - R15[r2])
    return tot / 4                                  # labeled -> ordered (A,B)

def M_W_formula():
    tot = Fraction(0)
    for r1, r2, r3, r4 in product(range(4), repeat=4):
        tot += sigW(R15[r3] + R15[r4] - R15[r1] - R15[r2])
    return tot / (64 * rW ** 4)

MW = M_W_formula()
print(f"\nM_15 (residue-quadruple formula) = {MW} = {float(MW):.10f}")

# ---- (1)+(2) brute force at m = 10
def brute(m):
    d = m + 2; base = (1 << (d - 1)) + 1
    nb = bn = nb2 = 0.0
    for A, B in Qm_pairs(m):
        h = (1 << B[0]) + (1 << B[1]) - (1 << A[0]) - (1 << A[1])
        maskA = (1 << (A[0] - 1)) | (1 << (A[1] - 1))
        maskB = (1 << (B[0] - 1)) | (1 << (B[1] - 1))
        for x in range(1 << m):
            if (x & maskA) == maskA and (x & maskB) == 0:
                v = base + sum(1 << a for a in range(1, m + 1) if (x >> (a - 1)) & 1)
                bv, bs = v + h, float(BW)
                if sieve[v] and gcd(bv % W, W) == 1: nb += 0.5 * log(v) * bs
                if gcd(v % W, W) == 1 and sieve[bv]: bn += bs * 0.5 * log(bv)
    return nb / 2 ** m, bn / 2 ** m

nb10, bn10 = brute(10)
print(f"(1) m=10 brute: [nu beta] = {nb10:.6f}, [beta nu] = {bn10:.6f}, "
      f"rel.diff = {abs(nb10-bn10)/nb10:.2e}  {'PASS' if abs(nb10-bn10) < 1e-9*abs(nb10) else 'FAIL'}")

# ---- main per-m loop
print("\n m |  A=[nu beta]  |  BB=[beta beta] |  D=(1/16)Ssig |  A/D    BB/D    A/B     B/(nubar*D) | nubar")
results = {}
for m in range(10, 15):
    d = m + 2; base = (1 << (d - 1)) + 1
    cls = [a % 4 for a in range(m + 1)]
    Ssig = sum_sigma_direct(m)
    assert Ssig == sum_sigma_class(m)               # (6a) class formula exact
    D = Ssig / 16
    # T(c) table: unmasked Sum_{Q_m} 1_{gcd(c+h,15)=1}
    htally = [0] * W
    for A, B in Qm_pairs(m):
        htally[(R15[B[0] % 4] + R15[B[1] % 4] - R15[A[0] % 4] - R15[A[1] % 4]) % W] += 1
    Tc = [sum(htally[hm] for hm in range(W) if gcd((c + hm) % W, W) == 1) for c in range(W)]
    A_nb = 0.0; B_avg = 0.0; nubar = 0.0
    BBx = Fraction(0); BBK = Fraction(0)
    maxdev = 0.0
    Lm = (0.17 * m * log(m)) ** 0.5
    for x in range(1 << m):
        ones = [0, 0, 0, 0]; zeros = [0, 0, 0, 0]; val = base
        for a in range(1, m + 1):
            if (x >> (a - 1)) & 1: ones[cls[a]] += 1; val += 1 << a
            else: zeros[cls[a]] += 1
        c = val % W
        T = masked_T(ones, zeros, c)
        dev = abs(T - Tc[c] / 16)
        if dev > maxdev: maxdev = dev
        if sieve[val]:
            nuv = 0.5 * log(val)
            nubar += nuv
            A_nb += nuv * float(BW) * T
            B_avg += nuv * float(BW) * Tc[c] / 16
        if gcd(c, W) == 1:
            BBx += BW * BW * T
            if abs(sum(ones) - m / 2) <= Lm: BBK += BW * BW * T
    A_nb /= 2 ** m; B_avg /= 2 ** m; nubar /= 2 ** m
    BBx /= 1 << m; BBK /= 1 << m
    fD = float(D)
    print(f"{m:3d}| {A_nb:12.4f} | {float(BBx):14.4f} | {fD:12.4f} | {A_nb/fD:.4f}  {float(BBx)/fD:.4f}"
          f"  {A_nb/B_avg:.4f}  {B_avg/(nubar*fD):.4f} | {nubar:.4f}")
    results[m] = dict(A=A_nb, BB=BBx, BBK=BBK, D=fD, maxdev=maxdev, Ssig=Ssig)

# ---- (3) four-endpoint deviation vs m^{15/4}
print("\n(3) four-endpoint averaging deviation (Phi = coprimality indicator, |Phi|<=1):")
for m in range(10, 15):
    md = results[m]['maxdev']
    print(f"    m={m:2d}: max_x |masked - unmasked/16| = {md:9.2f};  /m^(15/4) = {md/m**3.75:.4f};  /m^4 = {md/m**4:.5f}")

# ---- (4) Route 3: per-shift cylinder census via residue DP, + (7) exact [beta beta] cross-check
print("\n(4) per-shift TRUE-cylinder bb vs (1/16) sigma_W(h)  [+ (7) exact BB cross-check]:")
for m in range(10, 15):
    d = m + 2; base = (1 << (d - 1)) + 1
    worst = Fraction(0); BB2 = Fraction(0)
    for A, B in Qm_pairs(m):
        h = (1 << B[0]) + (1 << B[1]) - (1 << A[0]) - (1 << A[1])
        free = [a for a in range(1, m + 1) if a not in A and a not in B]
        dist = [0] * W; dist[0] = 1
        for a in free:
            nd = [0] * W; r = pow(2, a, W)
            for s, cnt in enumerate(dist):
                if cnt: nd[s] += cnt; nd[(s + r) % W] += cnt
            dist = nd
        c0 = (base + (1 << A[0]) + (1 << A[1])) % W
        good = sum(cnt for s, cnt in enumerate(dist)
                   if gcd((c0 + s) % W, W) == 1 and gcd((c0 + s + h) % W, W) == 1)
        cylBB = BW * BW * Fraction(good, 1 << m)     # = 2^-m sum_cyl beta*beta
        BB2 += cylBB
        dev = abs(16 * cylBB / sigW(h) - 1)
        if dev > worst: worst = dev
    assert BB2 == results[m]['BB']                   # (7) two exact routes agree
    print(f"    m={m:2d}: max_(A,B) |16 cylBB/sigma - 1| = {float(worst):.6f}   "
          f"[BB cross-check exact: PASS]   BB_K/BB = {float(results[m]['BBK']/results[m]['BB']):.4f}")

# ---- (2) class-trick vs brute at m = 10
assert abs(results[10]['A'] - nb10) < 1e-7 * nb10
print("\n(2) class-trick [nu beta] == brute-force [nu beta] at m=10: PASS")

# ---- (4b) census decay at larger m (DP only; diagnoses the toy-scale plateau: degenerate
#      free-class profiles. Asymptotically every class keeps ~m/4 free positions and the
#      error is kappa_W^m with kappa ~ 1/2 per position, i.e. ~1/16 per full period.)
from math import comb as _comb
print("\n(4b) per-shift census decay, larger m (exact DP):")
for m in [16, 18, 20, 24, 28]:
    d = m + 2; base = (1 << (d - 1)) + 1
    worst = Fraction(0); wprof = None
    for A, B in Qm_pairs(m):
        h = (1 << B[0]) + (1 << B[1]) - (1 << A[0]) - (1 << A[1])
        used = set(A) | set(B)
        nfree = [0] * 4
        for a in range(1, m + 1):
            if a not in used: nfree[a % 4] += 1
        dist = [0] * W; dist[0] = 1
        for c in range(4):
            r = R15[c]; stepd = [0] * W
            for k in range(nfree[c] + 1): stepd[(k * r) % W] += _comb(nfree[c], k)
            nd = [0] * W
            for s, cnt in enumerate(dist):
                if cnt:
                    for t, c2 in enumerate(stepd):
                        if c2: nd[(s + t) % W] += cnt * c2
            dist = nd
        c0 = (base + (1 << A[0]) + (1 << A[1])) % W
        good = sum(cnt for s, cnt in enumerate(dist)
                   if gcd((c0 + s) % W, W) == 1 and gcd((c0 + s + h) % W, W) == 1)
        dev = abs(16 * BW * BW * Fraction(good, 1 << m) / sigW(h) - 1)
        if dev > worst: worst, wprof = dev, tuple(nfree)
    print(f"    m={m:2d}: max|16 cylBB/sigma - 1| = {float(worst):.7f}  (worst free profile {wprof})")

# ---- (6) constant consistency
print("\n(6) (1/(16 m^4)) Sum_Q sigma_W  vs  M_W :")
for m in [10, 11, 12, 13, 14, 100, 1000, 10000]:
    S = sum_sigma_class(m)
    r = (S / 16) / (MW * m ** 4)
    print(f"    m={m:6d}:  ratio = {float(r):.6f}   (1-ratio)*m = {float((1-r)*m):.4f}")
print("\nAll asserts passed.")
