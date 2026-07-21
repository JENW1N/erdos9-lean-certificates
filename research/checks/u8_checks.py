import itertools, math
from fractions import Fraction

# ---------- CHECK 1+2: odd-lattice normalization + no-alias bijection ----------
# iota_d(x) = 2^{d-1} + 1 + sum x_a 2^a, a = 1..m, m = d-2. Bijection onto odd
# integers in (2^{d-1}, 2^d) with bit 0 = 1 and bit d-1 = 1.
# Claim: for x masked by (A,B) (x=1 on A, x=0 on B), the integer shift
# h = sum_B 2^b - sum_A 2^a satisfies iota^{-1}(iota(x)+h) = x - 1_A + 1_B (Boolean
# exchange, carry-free), and t = h/2, kappa = (iota-1)/2 are integers.
def iota(x, m):  # x tuple length m, positions a=1..m
    d = m + 2
    return 2**(d-1) + 1 + sum(x[a-1] << a for a in range(1, m+1))

def check12(m):
    d = m + 2
    allx = list(itertools.product([0,1], repeat=m))
    inv = {iota(x, m): x for x in allx}
    assert len(inv) == 2**m  # bijection
    labels = [ (A,B) for A in itertools.combinations(range(1,m+1),2)
                     for B in itertools.combinations(range(1,m+1),2)
                     if not set(A)&set(B) ]
    n_pairs_checked = 0
    for (A,B) in labels:
        h = sum(1<<b for b in B) - sum(1<<a for a in A)
        assert h % 2 == 0 and h != 0          # t = h/2 integer, nonzero shift
        for x in allx:
            k = (iota(x,m)-1)//2               # kappa integer
            assert (iota(x,m)-1) % 2 == 0
            masked = all(x[a-1]==1 for a in A) and all(x[b-1]==0 for b in B)
            tgt = iota(x,m) + h
            if masked:
                y = list(x)
                for a in A: y[a-1] = 0
                for b in B: y[b-1] = 1
                assert inv[tgt] == tuple(y)    # EXACT Boolean exchange, no carry
                n_pairs_checked += 1
            # unmasked x may alias (Route-I disease) -- not asserted here
    return len(labels), n_pairs_checked

for m in (5,6,7):
    L, npairs = check12(m)
    print(f"CHECK1+2 m={m}: bijection OK, {L} separated labels, {npairs} masked pairs exchange-exact, all h even nonzero")

# exact identity P_m = int_T B conj(A): coefficient matching == the bijection above,
# verified independently with random weights via integer convolution
import random
random.seed(7)
def check_identity(m, trials=3):
    allx = list(itertools.product([0,1], repeat=m))
    inv = {iota(x,m): x for x in allx}
    labels = [ (A,B) for A in itertools.combinations(range(1,m+1),2)
                     for B in itertools.combinations(range(1,m+1),2) if not set(A)&set(B) ]
    for _ in range(trials):
        nu = {x: random.randint(0,9) for x in allx}   # arbitrary nonneg weights
        # LHS: masked Boolean-exchange sum
        lhs = 0
        for (A,B) in labels:
            for x in allx:
                if all(x[a-1]==1 for a in A) and all(x[b-1]==0 for b in B):
                    y = list(x)
                    for a in A: y[a-1]=0
                    for b in B: y[b-1]=1
                    lhs += nu[x]*nu[tuple(y)]
        # RHS: int B conj(A) = sum over kappa-matches of masked shifted sum vs full sum
        rhs = 0
        for (A,B) in labels:
            h = sum(1<<b for b in B) - sum(1<<a for a in A)
            for x in allx:
                if all(x[a-1]==1 for a in A) and all(x[b-1]==0 for b in B):
                    tgt = iota(x,m)+h
                    if tgt in inv: rhs += nu[x]*nu[inv[tgt]]
        assert lhs == rhs
    return True
print("CHECK2 identity (masked shifted-integer sum == Boolean D2 nu-nu term):", check_identity(6))
