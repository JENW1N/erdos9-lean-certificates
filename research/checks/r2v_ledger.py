"""R2 re-verification, part 1: the NC2sp(div 1536) capacity ledger, from scratch.
Exact integer arithmetic only. Independent of the (deleted) r2_nc2sp_rederive.py."""
import sys
from sympy import isprime, primerange, totient
from math import gcd, log

L = 1536
FAMS = [1, 3, 5, 9, 17, 33, 65, 257]          # separations 0..6, 8 (129 = sep 7 weight 0)
WTS  = dict(zip(FAMS, [46, 32, 15, 5, 7, 3, 9, 3]))
W = sum(WTS.values())
assert W == 120

def cyclotomic_at_2(d):
    """Phi_d(2) via Moebius product, exact."""
    from sympy import mobius, divisors
    num, den = 1, 1
    for e in divisors(d):
        m = mobius(d // e)
        if m == 1:
            num *= 2**e - 1
        elif m == -1:
            den *= 2**e - 1
    assert num % den == 0
    return num // den

def order2(q, d_hint=None):
    """ord_q(2), assuming it divides d_hint (or q-1)."""
    from sympy import divisors
    n = d_hint if d_hint else q - 1
    for e in sorted(divisors(n)):
        if pow(2, e, q) == 1:
            return e
    return None

divs1536 = [d for d in range(1, 1537) if 1536 % d == 0]
print("divisors of 1536:", divs1536)

# KNOWN_LARGE (section 34's factor-table entries), each VERIFIED below by
# isprime + exact division + ord = d before being admitted:
KNOWN_LARGE = {
    256: [59649589127497217, 5704689200685129054721],                       # F_7 = 2^128+1
    512: [1238926361552897,
          93461639715357977769163558199606896584051237541638188580280321],  # F_8 = 2^256+1
}

known_pool = {}   # prime -> exact order
dark = []         # (d, composite cofactor, dark-prime bound)
TD = 2 * 10**6

for d in divs1536:
    if d == 1:
        continue
    v = cyclotomic_at_2(d)
    # strip intrinsic prime: the largest prime factor p of d with... intrinsic prime of Phi_d(2)
    # is p where d = p^k * ord_p(2); for base 2 the intrinsic prime divides Phi_d(2) at most once.
    # Standard: p | Phi_d(2) and p | d  =>  p intrinsic (only possible p = largest prime of d).
    for p in (2, 3):
        if v % p == 0 and d % (p if p != 2 else 1) == 0:
            # check it is intrinsic: ord_p(2)*p^k == d form
            if p != 1 and v % p == 0 and order2(p) is not None and d % order2(p) == 0:
                dd = d // order2(p)
                # intrinsic iff d/ord is a power of p
                x = dd
                while x % p == 0:
                    x //= p
                if x == 1 and d != order2(p):
                    v //= p
                    assert v % p != 0, f"intrinsic p={p} divides twice at d={d}"
                    print(f"  d={d}: stripped intrinsic prime {p}")
    if v == 1:
        continue
    # trial divide by q = 1 mod d up to 2e6
    q = d + 1
    while q <= TD:
        while v % q == 0:
            assert isprime(q)
            o = order2(q, d)
            assert o == d, (q, d, o)
            known_pool[q] = d
            v //= q
        q += d
    if v > 1 and d in KNOWN_LARGE:
        for q in KNOWN_LARGE[d]:
            assert isprime(q), q
            assert v % q == 0, (d, q)
            o = order2(q, d)
            assert o == d, (q, d, o)
            known_pool[q] = d
            v //= q
            print(f"  d={d}: KNOWN_LARGE prime {q} verified (isprime + division + ord)")
    if v > 1:
        if isprime(v):
            o = order2(v, d)
            assert o == d
            known_pool[v] = d
            print(f"  d={d}: large prime cofactor ({v.bit_length()} bits) -> known pool")
        else:
            bound = int(log(v) / log(TD))
            dark.append((d, v.bit_length(), bound))
            print(f"  d={d}: COMPOSITE cofactor, {v.bit_length()} bits, dark-prime bound {bound}")

print(f"\nknown pool: {len(known_pool)} primes")
for q in sorted(known_pool):
    print(f"  q={q}  ord={known_pool[q]}")
print("dark:", dark)
assert [x[0] for x in dark] == [768, 1536], "residual composites only at d=768,1536"
b768  = [x[2] for x in dark if x[0] == 768][0]
b1536 = [x[2] for x in dark if x[0] == 1536][0]
print(f"dark bounds: <= {b768} at 768, <= {b1536} at 1536")
assert b768 <= 12 and b1536 <= 24
dark_cap = 12 * (W * L // 768) + 24 * (W * L // 1536)
print("dark capacity (charged at 12/24 as in section 34):", dark_cap)

def zmax(q, d):
    """max over ONE target of coverable weighted mass for prime q, order d."""
    # target 0: covers all families with q | f, entirely (L cells each)
    cover0 = sum(WTS[f] * L for f in FAMS if f % q == 0)
    # nonzero targets: group families with q !| f by <2>-coset
    orb = set()
    x = 1
    for _ in range(d):
        orb.add(x)
        x = (x * 2) % q
    assert len(orb) == d
    cosets = {}
    for f in FAMS:
        if f % q == 0:
            continue
        # coset key: canonical representative = min of f*orb
        key = min((f * t) % q for t in orb)
        cosets.setdefault(key, 0)
        cosets[key] += WTS[f] * (L // d)
    best_coset = max(cosets.values()) if cosets else 0
    return max(cover0, best_coset)

total = 0
print("\nzMax per known-pool prime:")
for q in sorted(known_pool):
    z = zmax(q, known_pool[q])
    total += z
    print(f"  q={q:>65}  d={known_pool[q]:>5}  zMax={z}")
print("Sum_known zMax =", total)
print("ledger:", total, "+", dark_cap, "=", total + dark_cap, "  vs  W*L =", W * L)
print("margin (with dark):", W * L - total - dark_cap)
print("margin (known pool only):", W * L - total)
assert total == 176380, total
assert total + dark_cap == 182140
assert W * L == 184320

# ---- the census consumer's S_1536: banked pool p <= 3000 with ord | 1536 ----
S = []
for p in primerange(3, 3001):
    if pow(2, 1536, p) == 1:
        S.append((p, order2(p, 1536)))
print("\nS_1536 =", S)
Ds = 1
for p, o in S:
    Ds = Ds * o // gcd(Ds, o)
print("D_S = lcm of orders =", Ds)
zS = sum(zmax(p, o) for p, o in S)
print("Sum_{S_1536} zMax =", zS, " margin =", W * L - zS)
assert [p for p, _ in S] == [3, 5, 7, 13, 17, 97, 193, 241, 257, 641, 673, 769], S
assert [o for _, o in S] == [2, 4, 3, 12, 8, 48, 96, 24, 16, 64, 48, 384], S
assert Ds == 384
print("\nALL LEDGER ASSERTIONS PASS")
