"""U5 ADJUDICATOR personal re-verification (fresh code, no audit code reused).
Checks:
  0. sigma_W = W*rho_W/phi(W)^2   (W = 7, 15)
  1. FOUR-ENDPOINT KEY STEP: h_{A,B} mod W determined by the residue quadruple of
     the exponents mod L_W = ord_W(2); h always even.  (m = 14, W = 7 and 15, all Q_m)
  2. M_W IDENTITY AT W = 7 (r_W = 3), BOTH SIDES:
     side A: M_7 = (1/(64*3^4)) * sum over 3^4 residue quadruples of sigma_7  (exact)
     side B: (1/(16 m^4)) * Sum_{Q_m} sigma_7(h_Q) -> M_7  via an EXACT finite-m
             falling-factorial class formula, itself certified == brute force at m=20,30.
  3. 53/432 GENERATING-FUNCTION ARITHMETIC (exact, with finite closed-form remainder):
     Sum(r+1)^2 x^r = (1+x)/(1-x)^3;  at 1/4: 80/27;  Sum_{r>=1}(r+1)^2 2^{-2r-4} = 53/432;
     5/27 = 1/16 + 53/432;  53/1728 = (1/4)*53/432 = (53/27)*(1/64);  9/1024; 25/16.
  4. M_15 == 1065/65536 (cross-check of Audit A section 4).
  5. REVERSAL BIJECTION EXACT (weight-agnostic involution): N12 == N21 exactly,
     weights (1_prime, 1_coprime7), m = 10 and 12.
  6. FULL CLOSURE REPLICATION AT W = 7 (independent of Audit A's W = 15):
     [betabeta] / ((1/16) Sum sigma)  and  [nu'beta] / (nubar' * (1/16) Sum sigma)
     at m = 11, 12 (full cube, exact counts).
  7. Route-3 mechanism at W = 7: gamma_s = prod_rho |cos(pi s 2^rho/7)| = 1/8 for all s != 0.
"""
import math, time
from fractions import Fraction as Fr
from itertools import combinations, product
from collections import Counter

t0 = time.time()
FAIL = []
def chk(name, cond):
    print(("PASS " if cond else "FAIL ") + name)
    if not cond: FAIL.append(name)

def sieve(n):
    bs = bytearray([1]) * (n + 1); bs[0] = bs[1] = 0
    for i in range(2, int(n ** .5) + 1):
        if bs[i]:
            bs[i * i::i] = b'\x00' * len(bs[i * i::i])
    return bs

def primes_of(W):
    ps = []; w = W
    p = 2
    while p * p <= w:
        if w % p == 0:
            ps.append(p)
            while w % p == 0: w //= p
        p += 1
    if w > 1: ps.append(w)
    return ps

def phi(W):
    r = W
    for p in primes_of(W): r = r // p * (p - 1)
    return r

def ordW(W):
    r = 1; v = 2 % W
    while v != 1: v = v * 2 % W; r += 1
    return r

def sigma(h, W, ps):
    s = Fr(1)
    for p in ps:
        s *= Fr(p, p - 1) if h % p == 0 else Fr(p * (p - 2), (p - 1) ** 2)
    return s

# ---------- 0. sigma identity ----------
for W in (7, 15):
    ps = primes_of(W); ph = phi(W); ok = True
    for h in range(-40, 41):
        rho = sum(1 for c in range(W) if math.gcd(c, W) == 1 and math.gcd(c + h, W) == 1)
        if sigma(h, W, ps) != Fr(W * rho, ph * ph): ok = False
    chk(f"0. sigma_W = W*rho/phi^2 on h in [-40,40], W={W}", ok)

# ---------- 1. key step ----------
m = 14
for W in (7, 15):
    L = ordW(W); ok = True; okev = True
    for A in combinations(range(1, m + 1), 2):
        rest = [b for b in range(1, m + 1) if b not in A]
        for B in combinations(rest, 2):
            h = 2 ** B[0] + 2 ** B[1] - 2 ** A[0] - 2 ** A[1]
            if h % 2 != 0: okev = False
            # class-only reconstruction (representative exponent (a-1)%L+1):
            hm2 = (pow(2, (B[0] - 1) % L + 1, W) + pow(2, (B[1] - 1) % L + 1, W)
                   - pow(2, (A[0] - 1) % L + 1, W) - pow(2, (A[1] - 1) % L + 1, W)) % W
            if h % W != hm2: ok = False
    chk(f"1. key step (h mod W class-determined) all Q_m, m=14, W={W} (L_W={L})", ok)
    chk(f"1. h_A,B always even, m=14, W={W}", okev)

# ---------- 2. M_7 both sides ----------
W = 7; ps7 = [7]; L7 = ordW(7)
assert L7 == 3
quadS = Fr(0); n0 = 0
for q in product(range(L7), repeat=4):
    h = pow(2, q[2] + 1) + pow(2, q[3] + 1) - pow(2, q[0] + 1) - pow(2, q[1] + 1)
    quadS += sigma(h, 7, ps7)
    if h % 7 == 0: n0 += 1
M7 = quadS / (64 * L7 ** 4)
print(f"   side A: quadruple sum = {quadS} = {float(quadS):.6f}; n0(h=0 mod 7) = {n0}")
chk("2A. M_7 (residue-quadruple formula) == 245/15552", M7 == Fr(245, 15552))
chk("2A. #quadruples with h=0 mod 7 == 15  (hand count)", n0 == 15)

def bruteQ(m, W, ps):
    S = Fr(0)
    for A in combinations(range(1, m + 1), 2):
        for B in combinations([b for b in range(1, m + 1) if b not in A], 2):
            S += sigma(2 ** B[0] + 2 ** B[1] - 2 ** A[0] - 2 ** A[1], W, ps)
    return S

def labeledExact(m, W, ps):
    """(1/4) * sum over ORDERED DISTINCT 4-tuples via exact class falling factorials."""
    Lw = ordW(W)
    Mc = [len([a for a in range(1, m + 1) if (a - 1) % Lw == c]) for c in range(Lw)]
    tot = Fr(0)
    for q in product(range(Lw), repeat=4):
        cnt = Counter(q); ways = 1
        for c, k in cnt.items():
            for t in range(k): ways *= Mc[c] - t
        h = pow(2, q[2] + 1, W) + pow(2, q[3] + 1, W) - pow(2, q[0] + 1, W) - pow(2, q[1] + 1, W)
        tot += ways * sigma(h, W, ps)
    return tot / 4

for mm in (20, 30):
    chk(f"2B. exact falling-factorial class formula == brute Q_m sum, m={mm}, W=7",
        bruteQ(mm, 7, ps7) == labeledExact(mm, 7, ps7))
print("   side B ratio table (exact formula, exact rationals):")
for mm in (100, 1000, 10000):
    val = labeledExact(mm, 7, ps7) / (16 * Fr(mm) ** 4)
    r = val / M7
    print(f"     m={mm:>6}: [(1/16m^4)Sum sigma]/M_7 = {float(r):.8f}   (1-r)*m = {float((1 - r) * mm):.4f}")
r1000 = labeledExact(1000, 7, ps7) / (16 * Fr(1000) ** 4) / M7
r10000 = labeledExact(10000, 7, ps7) / (16 * Fr(10000) ** 4) / M7
chk("2B. O(1/m) approach: (1-r)*m stable within 5% between m=1000 and m=10000",
    abs(float((1 - r1000) * 1000) - float((1 - r10000) * 10000)) < 0.05 * abs(float((1 - r10000) * 10000)))

# ---------- 3. 53/432 arithmetic ----------
x = Fr(1, 4); N = 200
S_N = sum(Fr((r + 1) ** 2) * x ** r for r in range(N + 1))
rem = x ** (N + 1) * (Fr((N + 2) ** 2) - Fr(2 * N * N + 6 * N + 3) * x + Fr((N + 1) ** 2) * x * x)
chk("3. finite closed form (1-x)^3 S_N = (1+x) - x^{N+1}(...)  exact at x=1/4, N=200",
    (1 - x) ** 3 * S_N == (1 + x) - rem)
chk("3. Sum_{r>=0}(r+1)^2 4^{-r} = 80/27 (tail < 4^{-190})", abs(S_N - Fr(80, 27)) < Fr(1, 4 ** 190))
chk("3. 53/432 = (1/16)(80/27 - 1)", Fr(1, 16) * (Fr(80, 27) - 1) == Fr(53, 432))
S2 = sum(Fr((r + 1) ** 2, 2 ** (2 * r + 4)) for r in range(1, N + 1))
chk("3. Sum_{r>=1}(r+1)^2 2^{-2r-4} = 53/432 (partial, tail-tiny)", abs(S2 - Fr(53, 432)) < Fr(1, 4 ** 190))
chk("3. 5/27 = 1/16 + 53/432  (equal-layer census consistency)", Fr(1, 16) + Fr(53, 432) == Fr(5, 27))
chk("3. 80/27 = 16 * (5/27)", 16 * Fr(5, 27) == Fr(80, 27))
chk("3. labelled (53/432)(1/4) = 53/1728 and (53/1728)/(1/64) = 53/27",
    Fr(53, 432) / 4 == Fr(53, 1728) and Fr(53, 1728) / Fr(1, 64) == Fr(53, 27))
chk("3. rung-1 complete: 4 configs x 2^{-6} = 1/16 per label = genuine per-label mass",
    4 * Fr(1, 2 ** 6) == Fr(1, 16))
chk("3. rung-1 single construction: 2^{-6} x (1/4 label density) = 1/256", Fr(1, 2 ** 6) / 4 == Fr(1, 256))
chk("3. rung-2: one config 2^{-8} -> 1/1024; complete 9 x 2^{-8} -> 9/1024",
    Fr(1, 2 ** 8) / 4 == Fr(1, 1024) and Fr(9, 2 ** 8) / 4 == Fr(9, 1024))
chk("3. refined alias accounting 25/16 = 1 + 1/4 + 1/4 + 1/16",
    1 + Fr(1, 4) + Fr(1, 4) + Fr(1, 16) == Fr(25, 16))

# ---------- 4. M_15 ----------
L15 = ordW(15); qs = Fr(0)
for q in product(range(L15), repeat=4):
    h = pow(2, q[2] + 1) + pow(2, q[3] + 1) - pow(2, q[0] + 1) - pow(2, q[1] + 1)
    qs += sigma(h, 15, [3, 5])
M15 = qs / (64 * L15 ** 4)
chk("4. M_15 == 1065/65536  (Audit A cross-check)", M15 == Fr(1065, 65536))

# ---------- 5 + 6. exact involution + full W=7 replication ----------
def full_checks(m, W, ps):
    d = m + 2; base = 2 ** (d - 1) + 1
    bs = sieve(2 ** d + 4)
    BW = Fr(W, phi(W))
    N12 = 0; N21 = 0          # reversal: (prime, coprime) vs (coprime, prime)
    cnt_bb = 0                # both coprime to W
    cnt_nb = 0                # iota prime and iota+h coprime
    P_tot = sum(1 for v in range(2 ** m) if bs[base + (v << 1)])
    Ssig = Fr(0)
    idx = list(range(1, m + 1))
    for A in combinations(idx, 2):
        for B in combinations([b for b in idx if b not in A], 2):
            h = 2 ** B[0] + 2 ** B[1] - 2 ** A[0] - 2 ** A[1]
            Ssig += sigma(h, W, ps)
            maskA = (1 << (A[0] - 1)) | (1 << (A[1] - 1))
            maskB = (1 << (B[0] - 1)) | (1 << (B[1] - 1))
            free = [i for i in range(m) if not ((maskA >> i) & 1 or (maskB >> i) & 1)]
            nf = len(free)
            for s in range(1 << nf):
                v = maskA
                t = s; k = 0
                while t:
                    if t & 1: v |= 1 << free[k]
                    t >>= 1; k += 1
                io = base + (v << 1)
                pio = bs[io]; pio2 = bs[io + h]
                c1 = (io % W) != 0 if W == 7 else math.gcd(io, W) == 1
                c2 = ((io + h) % W) != 0 if W == 7 else math.gcd(io + h, W) == 1
                if pio and c2: N12 += 1
                if c1 and pio2: N21 += 1
                if c1 and c2: cnt_bb += 1
                if pio and c2: cnt_nb += 1
    bb = BW ** 2 * Fr(cnt_bb, 2 ** m)
    D = Ssig / 16
    nubar = Fr(P_tot, 2 ** m)
    nb = BW * Fr(cnt_nb, 2 ** m)
    return N12, N21, float(bb / D), float(nb / (nubar * D)), P_tot

for mm in (10, 12):
    N12, N21, rbb, rnb, P = full_checks(mm, 7, ps7)
    chk(f"5. reversal involution EXACT (N12 == N21 == {N12}), m={mm}, W=7", N12 == N21)
    print(f"   6. m={mm}, W=7: [bb]/((1/16)Sum sigma) = {rbb:.4f};  [n'b]/(nubar*(1/16)Sum sigma) = {rnb:.4f}  (P={P})")
mm = 11
N12, N21, rbb, rnb, P = full_checks(11, 7, ps7)
chk("5. reversal involution EXACT, m=11, W=7", N12 == N21)
print(f"   6. m=11, W=7: [bb]/D = {rbb:.4f};  [n'b]/(nubar*D) = {rnb:.4f}")
chk("6. model term [betabeta] within 3% of (1/16)Sum sigma at m=12, W=7", abs(full_checks(12, 7, ps7)[2] - 1) < 0.03)

# ---------- 7. Route-3 strict inequality at W=7 ----------
ok = True
for s in range(1, 7):
    g = 1.0
    for rho in range(3): g *= abs(math.cos(math.pi * s * (2 ** rho) / 7))
    if abs(g - 0.125) > 1e-12: ok = False
chk("7. gamma_s = 1/8 for every s != 0 mod 7  (kappa_7 = 1/2 per position)", ok)

print(f"\n{'ALL CHECKS PASS' if not FAIL else 'FAILURES: ' + str(FAIL)}   ({time.time() - t0:.1f}s)")
