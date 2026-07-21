# R2 — from-scratch re-derivation of MATH_NOTES §34's NC2^sp(div 1536)
# dark-prime capacity ledger. Exact integer arithmetic throughout.
# Banked claims to cross-check:
#   Sigma_known zMax = 176380 ; dark capacity = 5760 ;
#   176380 + 5760 = 182140 < 184320 = W*L ; margin 2180 ;
#   weights w(1,3,5,9,17,33,65,257) = (46,32,15,5,7,3,9,3), W = 120, L = 1536.
from sympy import isprime, primerange
from math import gcd, log

L = 1536
FAMS = {1: 46, 3: 32, 5: 15, 9: 5, 17: 7, 33: 3, 65: 9, 129: 0, 257: 3}
W = sum(FAMS.values())
assert W == 120
DEMAND = W * L
print(f"W = {W}, L = {L}, demand W*L = {DEMAND}")

def divisors(n):
    ds = [d for d in range(1, n + 1) if n % d == 0]
    return ds

def cyclo2(d):
    # Phi_d(2) via product formula Phi_d(2) = prod_{e|d} (2^e - 1)^{mu(d/e)}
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

def ord2(q):
    o, v = 1, 2 % q
    while v != 1:
        v = (v * 2) % q
        o += 1
    return o

# Known factorizations (entered from factor tables, VERIFIED below by exact
# multiplication + primality + order checks; discovery source irrelevant,
# verification is exact):
KNOWN_FACTORS = {
    96: [193, 22253377],
    128: [274177, 67280421310721],
    192: [18446744069414584321],
    256: [59649589127497217, 5704689200685129054721],
    384: [769, 442499826945303593556473164314770689],
    512: [1238926361552897,
          93461639715357977769163558199606896584051237541638188580280321],
}

pool = []          # (q, d) known primes with ord_q(2) | 1536
dark = {}          # d -> (cofactor, max_prime_count)
TRIAL_BOUND = 2 * 10**6

for d in divisors(1536):
    if d == 1:
        continue
    phi = cyclo2(d)
    rem = phi
    # strip intrinsic prime (a prime p | Phi_d(2) with ord_p(2) != d;
    # only p = 3 at d = 6 in this range) — it belongs to its true order's row
    for p in (2, 3):
        while rem % p == 0 and rem > 1 and ord2(p) != d:
            rem //= p
    # small-prime trial division (all primes up to 2e6 with q ≡ 1 mod d
    # is the honest sieve; q | Phi_d(2), q not intrinsic => q ≡ 1 mod d)
    found_small = []
    if rem > 1:
        for q in range(d + 1, TRIAL_BOUND + 1, d):
            if rem == 1:
                break
            while rem % q == 0:
                assert isprime(q)
                found_small.append(q)
                rem //= q
    for q in found_small:
        assert ord2(q) == d
        pool.append((q, d))
    # known large factors
    if rem > 1 and d in KNOWN_FACTORS:
        for q in KNOWN_FACTORS[d]:
            if rem % q == 0:
                assert isprime(q), f"{q} not prime"
                assert ord2(q) == d, f"ord({q}) != {d}"
                pool.append((q, d))
                rem //= q
    if rem > 1:
        if isprime(rem):
            assert ord2(rem) == d
            pool.append((rem, d))
        else:
            # dark cofactor: every prime factor > TRIAL_BOUND (verified by the
            # trial division above), count <= floor(log(rem)/log(TRIAL_BOUND))
            cnt = int(log(rem) / log(TRIAL_BOUND))
            dark[d] = (rem.bit_length(), cnt)
            print(f"  DARK residual at d={d}: {rem.bit_length()} bits, "
                  f"<= {cnt} primes > 2e6")

print(f"known pool: {len(pool)} primes")
for q, d in sorted(pool, key=lambda t: (t[1], t[0])):
    print(f"   d={d:5d}  q={q}")

# zMax per known prime: best single target n_q.
#   q | f (family value): target 0 covers ALL L cells of that family.
#   q ∤ f: target n covers L/d cells of family f iff n*f^{-1} in <2> mod q,
#          i.e. iff f and n lie in the same <2>-coset.
def zmax(q, d):
    fams_zero = [f for f in FAMS if f % q == 0]
    z0 = sum(FAMS[f] for f in fams_zero) * L               # target n = 0
    # cosets: group families by f * <2> ; representative via discrete-log-free
    # method: f1 ~ f2 iff f1 * f2^{-1} in <2>
    subgroup = set()
    v = 1
    for _ in range(d):
        subgroup.add(v)
        v = (v * 2) % q
    reps = []   # list of (coset_weight)
    used = set()
    best = 0
    fs = [f for f in FAMS if f % q != 0]
    for i, f in enumerate(fs):
        if f in used:
            continue
        wsum = 0
        for f2 in fs:
            if (f2 * pow(f, -1, q)) % q in subgroup:
                wsum += FAMS[f2]
                used.add(f2)
        best = max(best, wsum * (L // d))
    return max(z0, best)

total_known = 0
for q, d in sorted(pool, key=lambda t: (t[1], t[0])):
    z = zmax(q, d)
    total_known += z
    print(f"   zMax(q={q}, d={d}) = {z}")
print(f"Sigma_known zMax = {total_known}   (banked: 176380)")

dark_cap = 0
for d, (bits, cnt) in dark.items():
    cap = cnt * (W * L // d)
    dark_cap += cap
    print(f"dark capacity at d={d}: {cnt} * {W*L//d} = {cap}")
print(f"dark capacity total = {dark_cap}   (banked: 5760)")

tot = total_known + dark_cap
print(f"TOTAL = {tot}  vs demand {DEMAND}  margin = {DEMAND - tot}"
      f"   (banked: 182140 / 184320 / 2180)")
print(f"known-pool-only margin (consumer chooses S from known primes): "
      f"{DEMAND - total_known}")
assert tot < DEMAND
print("CERTIFICATE HOLDS (re-derived from scratch).")
