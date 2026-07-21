#!/usr/bin/env python3
# leg32_check.py -- LEG (3.2): order-{9,18,36} pair-cover impossibility, exact.
#
# Object (Def NC2^p, matching PAIR576_CLOSURE.md): a pure-pair cover by a pool
# of odd primes q with d_q = ord_q(2) is a choice of ONE target a_q (mod q) per
# prime such that every exponent pair cell (x,y) has 2^x + 2^y == a_q (mod q)
# for some q. Cells live on (Z/L)^2, L = lcm of the orders; values depend on
# exponents mod d_q only. Ordered grid with diagonal included; coverage sets
# are symmetric under (x,y)->(y,x), so ordered-cover <=> unordered-cover.
#
# Everything below is exact integer arithmetic; no floats.

import sys
from fractions import Fraction
from math import gcd
from itertools import combinations

def lcm(a, b):
    return a // gcd(a, b) * b

def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True

def factor(n):
    f = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f

def ord2(q):
    assert q % 2 == 1 and q > 1
    d, v = 1, 2 % q
    while v != 1:
        v = (v * 2) % q
        d += 1
    return d

# ---------------------------------------------------------------- Step 0: pool
print("== Step 0: exact-order pools for orders {9, 18, 36} ==")
M9, M18, M36 = 2**9 - 1, 2**18 - 1, 2**36 - 1
f9, f18, f36 = factor(M9), factor(M18), factor(M36)
print(f"2^9-1  = {M9} = {f9}")
print(f"2^18-1 = {M18} = {f18}")
print(f"2^36-1 = {M36} = {f36}")
assert f9  == {7: 1, 73: 1}
assert f18 == {3: 3, 7: 1, 19: 1, 73: 1}
assert f36 == {3: 3, 5: 1, 7: 1, 13: 1, 19: 1, 37: 1, 73: 1, 109: 1}

# exact orders of every prime dividing 2^36 - 1:
orders = {q: ord2(q) for q in f36}
print("orders:", orders)
assert orders == {3: 2, 5: 4, 7: 3, 13: 12, 19: 18, 37: 36, 73: 9, 109: 36}
POOL = [(73, 9), (19, 18), (37, 36), (109, 36)]   # exact order in {9,18,36}
for q, d in POOL:
    assert is_prime(q) and ord2(q) == d
# completeness: any prime with ord_q(2) = d divides 2^d - 1, so the order-9
# primes are exactly the ord-9 divisors of 2^9-1, etc. Verified above.
print("exact-order pools: ord 9 -> {73}; ord 18 -> {19}; ord 36 -> {37, 109}")
print("pool COMPLETE (all primes with ord in {9,18,36} are 73, 19, 37, 109)")

L = 1
for _, d in POOL:
    L = lcm(L, d)
assert L == 36
NCELLS = L * L
print(f"L = lcm(9,18,36) = {L}; ordered cells = {NCELLS} (unordered incl. diag = {L*(L+1)//2})")

# ------------------------------------------- Step 1: per-row coverage, exactly
# multiplicity lemma: #{(x,y) in (Z/d)^2 : 2^x + 2^y == a (mod q)} <= d,
# since x determines 2^y = a - 2^x, and discrete log in <2> is unique.
print("\n== Step 1: per-row exact coverage (and the multiplicity lemma) ==")
pow2 = {}
for q, d in POOL:
    pw = [pow(2, x, q) for x in range(d)]
    pow2[q] = pw
    assert len(set(pw)) == d

row_max_cells = {}
row_max_target = {}
for q, d in POOL:
    pw = pow2[q]
    mult = [0] * q                       # over (Z/d)^2
    for x in range(d):
        for y in range(d):
            mult[(pw[x] + pw[y]) % q] += 1
    assert max(mult) <= d                # multiplicity lemma, exhaustively
    assert sum(mult) == d * d
    lift = (L // d) ** 2
    cells = [m * lift for m in mult]
    a_star = max(range(q), key=lambda a: cells[a])
    row_max_cells[q] = cells[a_star]
    row_max_target[q] = a_star
    print(f"q={q:<4} d={d:<3} lift=(L/d)^2={lift:<3} "
          f"max mult={max(mult):<3} at a={a_star:<3} "
          f"-> max cells={cells[a_star]:<4}  (trivial bound L^2/d = {NCELLS // d})")
    assert cells[a_star] <= NCELLS // d  # coverage <= L^2 / d, always

# --------------------------------------- Step 2: union-bound certificate (proof)
print("\n== Step 2: union-bound certificate ==")
tot = sum(row_max_cells.values())
print(f"sum of per-row maxima = {' + '.join(str(row_max_cells[q]) for q,_ in POOL)} = {tot}")
print(f"target = {NCELLS}; margin = {NCELLS - tot}")
assert tot < NCELLS
S = sum(Fraction(1, d) for _, d in POOL)
print(f"reciprocal-sum: sum 1/d = {S} = {float(S):.6f} < 1  "
      f"(Theorem R bound: {NCELLS} * {S} = {NCELLS * S} cells max)")
assert S < 1
print("NO pure-pair cover with orders {9,18,36}: PROVED (union bound, exact).")

# --------------------------- Step 3: exhaustive exact maximum over ALL targets
print("\n== Step 3: exhaustive exact max coverage over all 73*19*37*109 target choices ==")
def masks_for(q, d):
    pw = pow2[q]
    ms = [0] * q
    for x in range(L):
        px = pw[x % d]
        for y in range(L):
            ms[(px + pw[y % d]) % q] |= 1 << (x * L + y)
    return ms

MK = {q: masks_for(q, d) for q, d in POOL}
for q, _ in POOL:                        # cross-check step 1
    assert max(m.bit_count() for m in MK[q]) == row_max_cells[q]

m73, m19, m37, m109 = MK[73], MK[19], MK[37], MK[109]
pair = [u | v for u in m37 for v in m109]          # 4033 precomputed unions
best, best_choice = -1, None
cap_in = row_max_cells[37] + row_max_cells[109]
for a in range(73):
    ua = m73[a]
    for b in range(19):
        u = ua | m19[b]
        if u.bit_count() + cap_in <= best:
            continue
        for i, p in enumerate(pair):
            c = (u | p).bit_count()
            if c > best:
                best = c
                best_choice = (a, b, i // 109, i % 109)
print(f"exact max |union| = {best} / {NCELLS} cells "
      f"(targets a_73={best_choice[0]}, a_19={best_choice[1]}, "
      f"a_37={best_choice[2]}, a_109={best_choice[3]})")
print(f"exact uncovered minimum = {NCELLS - best}")
assert best < NCELLS
# subpool monotonicity: any subpool cover extends to a full-pool cover, so the
# full-pool max bounds every subpool. All 15 subpools impossible a fortiori.

# ------------------------------- Step 4: per-difference-line criterion (Thm L)
print("\n== Step 4: per-difference-line criterion (Theorem L) ==")
# Line c = {(y+c, y)}: row q covers cell iff 2^y (2^c + 1) == a_q (mod q).
# If q | 2^c+1: covers the WHOLE line iff a_q = 0, else nothing ("band").
# Else: y mod d determined -> at most L/d cells of the line.
band_lines = {}
for q, d in POOL:
    for c in range(L):
        if (pow(2, c, q) + 1) % q == 0:
            band_lines.setdefault(c, []).append(q)
print(f"band-coverable lines (some q has 2^c == -1): "
      f"{{c: primes}} = {band_lines}")
worst = []
for c in range(L):
    if c in band_lines:
        continue
    cap = sum(L // d for _, d in POOL)   # <= even before target-compatibility
    worst.append((c, cap))
print(f"remaining {len(worst)} lines: per-line capacity <= "
      f"{' + '.join(str(L//d) for _, d in POOL)} = {worst[0][1]} < {L} cells each")
assert all(cap < L for _, cap in worst)
print("second proof: line c=0 (diagonal) has no band and capacity 8 < 36. QED")

# ---------------- Step 5: Theorem R demo beyond every certified divisor scope
print("\n== Step 5: Theorem R on a pool OUTSIDE all certified scopes ==")
DEMO = [(31, 5), (127, 7), (23, 11), (89, 11), (8191, 13),
        (73, 9), (19, 18), (37, 36), (109, 36)]
Ld = 1
for q, d in DEMO:
    assert is_prime(q) and ord2(q) == d
    Ld = lcm(Ld, d)
Sd = sum(Fraction(1, d) for _, d in DEMO)
print(f"pool {[q for q,_ in DEMO]} (omega = {len(DEMO)} > 6), orders "
      f"{[d for _,d in DEMO]}, period lcm = {Ld} (not | 576, not | 1536, > 588)")
print(f"sum 1/d = {Sd} = {float(Sd):.6f} < 1  -> NO pair cover (Theorem R)")
assert Sd < 1

# -------- Step 6: the critical pool div-64 (Fermat shape), sum 1/d = 1 EXACTLY
print("\n== Step 6: div-64 pool sits AT the Theorem-R boundary (sum 1/d = 1) and still fails ==")
F64 = [(3, 2), (5, 4), (17, 8), (257, 16), (65537, 32), (641, 64), (6700417, 64)]
prod = 1
for q, d in F64:
    assert is_prime(q) and ord2(q) == d
    prod *= q
assert prod == 2**64 - 1 // 1 and prod == (2**64 - 1)  # pool complete: prod of rows = 2^64-1
S64 = sum(Fraction(1, d) for _, d in F64)
print(f"complete div-64 pool {[q for q,_ in F64]}; sum 1/d = {S64} (EXACTLY 1: critical)")
assert S64 == 1
L64 = 64
# exact per-row maxima, split by target zero / nonzero:
zero_cov, nz_max = {}, {}
for q, d in F64:
    pw = [pow(2, x, q) for x in range(d)]
    mult = [0] * q
    for x in range(d):
        for y in range(d):
            mult[(pw[x] + pw[y]) % q] += 1
    lift = (L64 // d) ** 2
    zero_cov[q] = mult[0] * lift
    nz_max[q] = max(mult[1:]) * lift
    assert mult[0] == d                      # -1 in <2> for every Fermat-pool row
    print(f"q={q:<8} d={d:<3} a=0 cells={zero_cov[q]:<5} max nonzero-target cells={nz_max[q]}")
# Case A: all targets nonzero -> total grid coverage collapses:
caseA = sum(nz_max.values())
print(f"Case A (all a_q nonzero): total <= {' + '.join(str(nz_max[q]) for q,_ in F64)} = {caseA} < {L64*L64}")
assert caseA < L64 * L64
# Case B: some a_q = 0 -> that row covers 0 cells of the diagonal line c = 0
# (its band is x - y = d/2 mod d, never 0); each OTHER row covers <= L/d
# diagonal cells (2^(y+1) = a_q has <= 1 solution y mod d). Capacity:
for q0, d0 in F64:
    cap = sum(L64 // d for q, d in F64 if q != q0)
    assert cap == L64 - L64 // d0 < L64
print(f"Case B (some a_q = 0): diagonal capacity <= 64 - 64/d_q <= {L64 - 1} < {L64} cells of 64")
print("NC2^p(div 64): no pure-pair cover -- PROVED (two-case, exact; critical pool killed")
print("by overlap/diagonal structure, showing Theorem R's strict inequality is sharp).")

print("\nALL CHECKS PASS (exit 0)")
