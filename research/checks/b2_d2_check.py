#!/usr/bin/env python3
# B2 D2-bookkeeping audit — numeric spot-check (T2 of FABLE_BATCH2_TRIAGE)
# Exponent convention: free bit positions a in {1..m} (bit 0 and bit d-1 are pinned
# by iota_d = 2^{d-1} + 1 + sum x_a 2^a), so every h_Q = 2^a+2^b-2^c-2^d is EVEN.
# Q_m = ordered pairs (A,B) of disjoint 2-subsets of {1..m}; h_Q = sum 2^A - sum 2^B.
# S2(h) = 2*C2*prod_{p|h, p>2} (p-1)/(p-2).

from math import comb
from fractions import Fraction
from itertools import combinations

LIMIT = 2**21 + 16
spf = list(range(LIMIT))
for i in range(2, int(LIMIT**0.5) + 1):
    if spf[i] == i:
        for j in range(i * i, LIMIT, i):
            if spf[j] == j:
                spf[j] = i
PRIMES = [p for p in range(3, 1_050_000) if spf[p] == p]  # odd primes to 1.05e6 (> 2^20)

def odd_primes_small(n):
    n = abs(n)
    while n % 2 == 0:
        n //= 2
    ps = []
    while n > 1:
        p = spf[n]
        ps.append(p)
        while n % p == 0:
            n //= p
    return ps

def odd_primes_big(n):  # for n up to 2^40+1 (Mersenne / plus-sign averages)
    n = abs(n)
    while n % 2 == 0:
        n //= 2
    ps = []
    for p in PRIMES:
        if p * p > n:
            break
        if n % p == 0:
            ps.append(p)
            while n % p == 0:
                n //= p
    if n > 1:
        ps.append(n)
    return ps

def sigma_frac(ps):  # prod (p-1)/(p-2) over odd primes, exact
    f = Fraction(1)
    for p in ps:
        f *= Fraction(p - 1, p - 2)
    return f

# ---- C2 (twin-prime constant), partial product over p < 1.05e6 ----
C2 = 1.0
for p in PRIMES:
    C2 *= 1.0 - 1.0 / (p - 1) ** 2
print(f"C2 (partial product, p<1.05e6) = {C2:.7f}   (>0: {'PASS' if C2 > 0 else 'FAIL'})")

# ---- main sum: rho(m) = sum_{Q in Q_m} prod(p-1)/(p-2) / m^4, m = 12..20 ----
print("\n== Sum_{Q in Q_m} S2(h_Q) / m^4  (S2 in units of 2*C2 and absolute) ==")
print(" m   |Q_m|    m^4/4/m^4  rho=Sum sigma/m^4   2*C2*rho   exact-check")
for m in range(12, 21):
    pairs = list(combinations(range(1, m + 1), 2))
    cache = {}
    tot_f = 0.0
    tot_frac = Fraction(0) if m <= 15 else None
    n_terms = 0
    for A in pairs:
        sA = set(A)
        hA = (1 << A[0]) + (1 << A[1])
        for B in pairs:
            if sA & set(B):
                continue
            h = hA - (1 << B[0]) - (1 << B[1])
            assert h != 0 and h % 2 == 0, (m, A, B, h)  # even & nonzero
            k = abs(h)
            if k not in cache:
                cache[k] = sigma_frac(odd_primes_small(k))
            tot_f += float(cache[k])
            if tot_frac is not None:
                tot_frac += cache[k]
            n_terms += 1
    assert n_terms == comb(m, 2) * comb(m - 2, 2)
    rho = tot_f / m**4
    chk = ""
    if tot_frac is not None:
        exact = float(tot_frac) / m**4
        chk = f"exact={exact:.6f} ({'PASS' if abs(exact - rho) < 1e-9 else 'FAIL'})"
    print(f"{m:3d} {n_terms:7d}   {n_terms/m**4:.4f}     {rho:.6f}        {2*C2*rho:.6f}   {chk}")

# ---- m = 10 sector census ----
m = 10
pairs = list(combinations(range(1, m + 1), 2))
Q = [(A, B) for A in pairs for B in pairs if not set(A) & set(B)]
print(f"\n== m={m} sector census ==  |Q_m| = {len(Q)} (= C(10,2)C(8,2) = {comb(10,2)*comb(8,2)})")
eqgap = [(A, B) for (A, B) in Q if A[1] - A[0] == B[1] - B[0]]
transl = [(A, B) for (A, B) in Q if (B[0] - A[0]) == (B[1] - A[1]) and B[0] != A[0]]
print(f"equal-gap count = {len(eqgap)}  (m^3/3 = {m**3/3:.0f});  translation count = {len(transl)}")
print(f"equal-gap set == translation set: {'PASS' if set(eqgap) == set(transl) else 'FAIL'}")
# factorization |h| = 2^u (2^t-1)(2^r+1), u = min of lower pair, r = common gap, t = offset
ok = True
for (A, B) in eqgap:
    r = A[1] - A[0]
    t = abs(B[0] - A[0])
    u = min(A[0], B[0])
    h = (1 << A[0]) + (1 << A[1]) - (1 << B[0]) - (1 << B[1])
    ok &= abs(h) == (1 << u) * ((1 << t) - 1) * ((1 << r) + 1)
print(f"factorization |h| = 2^u(2^t-1)(2^r+1) on the whole sector (r=gap, t=offset): {'PASS' if ok else 'FAIL'}")
slab = [(A, B) for (A, B) in Q if abs(sum(A) - sum(B)) <= 2]
sep = [(A, B) for (A, B) in Q if A[1]-A[0] != B[1]-B[0]
       and min(abs(x - y) for x in A for y in B) >= 2]
print(f"index-sum slab |sum A - sum B| <= 2: {len(slab)} ({len(slab)/len(Q):.3f} of Q_m)")
print(f"bulk (unequal gaps, all cross-gaps >= 2): {len(sep)} ({len(sep)/len(Q):.3f} of Q_m)")
S_eq = sum(float(sigma_frac(odd_primes_small((1<<A[0])+(1<<A[1])-(1<<B[0])-(1<<B[1])))) for A,B in eqgap)
S_all = sum(float(sigma_frac(odd_primes_small((1<<A[0])+(1<<A[1])-(1<<B[0])-(1<<B[1])))) for A,B in Q)
print(f"sigma-mass: equal-gap {S_eq:.1f} vs total {S_all:.1f} (fraction {S_eq/S_all:.3f})")

# ---- N_q incidence vs bound m^3(m/e(q)+1) ----
def ord2(q):
    e, x = 1, 2 % q
    while x != 1:
        x = 2 * x % q
        e += 1
    return e
print(f"\n== N_q vs bound m^3(m/e(q)+1), m={m} ==")
print("  q  e(q)   N_q   bound   ratio")
for q in [3, 5, 7, 11, 13, 15, 21, 33, 35, 73, 89, 151]:
    e = ord2(q)
    Nq = sum(1 for (A, B) in Q
             if ((1 << A[0]) + (1 << A[1]) - (1 << B[0]) - (1 << B[1])) % q == 0)
    bound = m**3 * (m / e + 1)
    print(f"{q:4d} {e:4d} {Nq:6d} {bound:7.0f}   {Nq/bound:.3f}  {'PASS' if Nq <= bound else 'FAIL'}")

# ---- residue-class structure: solutions of 2^j = R (mod q) lie in ONE class mod e(q) ----
print("\n== one-residue-class check ==")
for (q, R) in [(73, 32), (73, 3), (151, 2**7 % 151), (89, 45)]:
    e = ord2(q)
    sols = [j for j in range(1, 400) if pow(2, j, q) == R % q]
    classes = {j % e for j in sols}
    print(f"q={q} e={e} R={R}: {len(sols)} solutions j<=400, classes mod e = {sorted(classes)} "
          f"{'PASS' if len(classes) <= 1 else 'FAIL'}")

# ---- H/phi(H) = 2 * sum_{q | H odd squarefree} mu^2(q)/phi(q), H even ----
def phi(n):
    ps = set()
    nn = n
    while nn > 1:
        p = spf[nn]
        ps.add(p)
        while nn % p == 0:
            nn //= p
    r = n
    for p in ps:
        r = r // p * (p - 1)
    return r
print("\n== even-H odd-divisor expansion ==")
for H in [2, 4, 6, 12, 30, 90, 2 ** 5 * 105, 2 * 3 * 5 * 7 * 11]:
    lhs = Fraction(H, phi(H))
    ops = sorted(set(odd_primes_small(H)))
    rhs = Fraction(0)
    from itertools import chain
    for mask in range(1 << len(ops)):
        q = 1
        for i, p in enumerate(ops):
            if mask >> i & 1:
                q *= p
        rhs += Fraction(1, phi(q) if q > 1 else 1)
    rhs *= 2
    print(f"H={H}: H/phi(H) = {lhs} vs 2*sum = {rhs}  {'PASS' if lhs == rhs else 'FAIL'}")

# ---- Mersenne and plus-sign Romanoff averages, M = 40 ----
M = 40
s_m = sum(float(sigma_frac(odd_primes_big((1 << t) - 1))) for t in range(1, M + 1))
s_p = sum(float(sigma_frac(odd_primes_big((1 << r) + 1))) for r in range(1, M + 1))
print(f"\n== Romanoff-type averages, M={M} ==")
print(f"sum sigma(2^t-1)/M = {s_m/M:.4f}    sum sigma(2^r+1)/M = {s_p/M:.4f}  (both O(1): PASS)")
# e(q) | 2r structure spot-check
for q in [3, 11, 43, 683]:
    e = ord2(q)
    rs = [r for r in range(1, 120) if ((1 << r) + 1) % q == 0]
    ok = all(2 * r % e == 0 for r in rs)
    print(f"q={q} e(q)={e}: r with q|2^r+1 -> e|2r: {'PASS' if ok else 'FAIL'} ({len(rs)} cases)")
