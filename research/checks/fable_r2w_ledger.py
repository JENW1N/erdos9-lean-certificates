#!/usr/bin/env python3
"""Third-generation independent re-derivation of the MATH_NOTES §34 ledger
(NC2sp(div 1536)) -- written from the §34 statement alone, exact integers.

Checks:
  1. Pool assembly: every odd prime q <= 2e6 with ord_q(2) | 1536 (direct scan);
     large factors admitted ONLY after isprime + exact division of Phi_d(2)
     + ord_q(2) == d; residual composites located and dark-prime counts bounded.
  2. zMax per known prime (families f in {1,3,5,9,17,33,65,257}, weights
     (46,32,15,5,7,3,9,3), L = 1536; q|f -> target 0 covers L cells of f;
     q∤f -> L/d cells iff f and target share a <2>-coset).
  3. Ledger: sum_known zMax + dark capacity < W*L; margins.
  4. S_1536 = odd p <= 3000 with ord | 1536; D_S; sum zMax over S_1536.
All asserts fail-closed.
"""
import sys
from sympy import isprime, primerange, n_order
from math import gcd

L = 1536
FAM = [1, 3, 5, 9, 17, 33, 65, 257]
WT = dict(zip(FAM, [46, 32, 15, 5, 7, 3, 9, 3]))
W = sum(WT.values())
assert W == 120
DEMAND = W * L
assert DEMAND == 184320

def divisors(n):
    ds = [d for d in range(1, n + 1) if n % d == 0]
    return ds

DIVS = divisors(1536)
assert len(DIVS) == 20

def phi_d_2(d):
    # cyclotomic Phi_d(2) via Mobius product, exact
    from sympy import mobius
    num, den = 1, 1
    for e in divisors(d):
        m = mobius(d // e)
        if m == 1:
            num *= 2**e - 1
        elif m == -1:
            den *= 2**e - 1
    assert num % den == 0
    return num // den

# ---- 1. small-prime scan: all odd primes q <= 2e6 with ord_q(2) | 1536
small_pool = {}
for q in primerange(3, 2 * 10**6 + 1):
    if pow(2, 1536, q) == 1:
        d = n_order(2, q)
        assert 1536 % d == 0
        small_pool[q] = d
print("small pool (q<=2e6):", sorted(small_pool.items(), key=lambda t: (t[1], t[0])))

# ---- large known factors, admitted only after verification
KNOWN_LARGE = [
    6700417,                      # F5 cofactor, order 64
    22253377,                     # Phi_96 cofactor, order 96
    274177, 67280421310721,       # F6, order 128
    18446744069414584321,         # Phi_192(2) itself, order 192
    442499826945303593556473164314770689,  # Phi_384 cofactor, order 384
    59649589127497217, 5704689200685129054721,  # F7, order 256
    1238926361552897,             # F8 small factor, order 512
    93461639715357977769163558199606896584051237541638188580280321,  # F8 cofactor, order 512
]

pool = dict(small_pool)  # q -> order
dark = {}                # d -> (bits, max_count)
for d in DIVS:
    if d == 1:
        continue
    val = phi_d_2(d)
    # strip intrinsic prime (only possibility: largest odd prime factor of d, here 3 at d=6)
    if d == 6:
        assert val % 3 == 0
        val //= 3
        assert val % 3 != 0
    # divide out known small primes of exact order d
    for q, dq in small_pool.items():
        if dq == d:
            assert val % q == 0
            val //= q
            assert val % q != 0, f"multiplicity >1 at {q}"
    # divide out verified large primes
    for q in KNOWN_LARGE:
        if val % q == 0:
            assert isprime(q), q
            dq = n_order(2, q)
            assert dq == d, (q, dq, d)
            pool[q] = d
            val //= q
            assert val % q != 0
    if val == 1:
        continue
    if isprime(val):
        dq = n_order(2, val)
        assert dq == d
        pool[val] = d
        continue
    bits = val.bit_length()
    # every prime factor > 2e6 > 2^20 -> count <= floor(bits/21)? use log2(2e6)~20.93
    maxc = bits // 21
    dark[d] = (bits, maxc)
    print(f"d={d}: residual composite, {bits} bits, <= {maxc} dark primes")

known = sorted(pool.items(), key=lambda t: (t[1], t[0]))
print(f"known pool: {len(known)} primes")
for q, d in known:
    print(f"  ord {d:5d}: {q}")
assert set(dark.keys()) == {768, 1536}, dark

# ---- 2. zMax per known prime
def zmax(q, d):
    # target 0
    z0 = sum(WT[f] for f in FAM if f % q == 0) * L
    # nonzero targets: group families by <2>-coset of f mod q
    orbit = set()
    x = 1
    for _ in range(d):
        orbit.add(x)
        x = (x * 2) % q
    assert len(orbit) == d
    cosets = {}
    for f in FAM:
        if f % q == 0:
            continue
        fm = f % q
        # canonical coset rep: min of f*orbit
        rep = min((fm * o) % q for o in orbit)
        cosets[rep] = cosets.get(rep, 0) + WT[f]
    zn = max(cosets.values(), default=0) * (L // d)
    return max(z0, zn)

ztab = {q: zmax(q, d) for q, d in pool.items()}
tot_known = sum(ztab.values())
print("zMax table:", {q: ztab[q] for q, _ in known})
print("Sum_known zMax =", tot_known)

# ---- 3. dark capacity and ledger
dark_cap = sum(cnt * (DEMAND // d) for d, (_, cnt) in dark.items())
print("dark capacity =", dark_cap)
total = tot_known + dark_cap
print(f"ledger: {tot_known} + {dark_cap} = {total} vs demand {DEMAND}; margin {DEMAND-total}")
assert total < DEMAND

# ---- 4. S_1536
S1536 = sorted(q for q in pool if q <= 3000)
print("S_1536 =", S1536, "orders", [pool[q] for q in S1536])
from math import lcm
D_S = 1
for q in S1536:
    D_S = lcm(D_S, pool[q])
zS = sum(ztab[q] for q in S1536)
print(f"|S_1536| = {len(S1536)}, D_S = {D_S}, sum zMax(S_1536) = {zS}, margin vs demand = {DEMAND - zS}")
print(f"known-pool margin (no dark ledger) = {DEMAND - tot_known}")

# expected banked values
print("MATCH known 176380:", tot_known == 176380)
print("MATCH dark 5760:", dark_cap == 5760)
print("MATCH margin 2180:", DEMAND - total == 2180)
print("MATCH pool 23:", len(pool) == 23)
print("MATCH S1536 12 primes:", len(S1536) == 12)
print("MATCH D_S 384:", D_S == 384)
print("MATCH zS 169848:", zS == 169848)
