"""Third-pass independent re-derivation of the S2-1/§77 corrected constant.
Exact Fractions; no reuse of any on-disk script. Fail-closed asserts."""
from fractions import Fraction as F

primes = [3, 5, 17, 257]
orders = {3: 2, 5: 4, 17: 8, 257: 16}

# sanity: orders correct
for p, d in orders.items():
    assert pow(2, d, p) == 1 and all(pow(2, k, p) != 1 for k in range(1, d)), p

# Enumerate all 256 cells (u,w) mod 16; class c = 0 mod each p (fingerprint class).
D = 16
surv = 0
kill_counts = {p: 0 for p in primes}
for u in range(D):
    for w in range(D):
        killed = False
        for p in primes:
            d = orders[p]
            if (pow(2, u, p) + pow(2, w, p)) % p == 0:
                kill_counts[p] += 1
                killed = True
        if not killed:
            surv += 1
assert surv == 16, surv  # survivors: u ≡ w mod 16 only

# rung disjointness via inclusion-exclusion: per-prime kill mass 1/d_p on t=u-w
union = sum(F(1, orders[p]) for p in primes)
assert union == F(15, 16)

boost = F(1, 1)
for p in primes:
    boost *= F(p, p - 1)
assert boost == F(65535, 32768)

J_F = F(surv, 256) * boost
assert J_F == F(65535, 524288), J_F

B_F = F(1, 1)
for p in primes:
    B_F *= F(p, p - 1) * (1 - F(1, orders[p]))
assert B_F == F(20643525, 33554432), B_F

ratio = B_F / J_F
assert ratio == F(315, 64)

print("J_F  =", J_F, "=", float(J_F))
print("B_F  =", B_F, "=", float(B_F))
print("ratio=", ratio, "=", float(ratio))
print("rung union =", union, "; survivors", surv, "/ 256")
print("ALL ASSERTS PASS")
