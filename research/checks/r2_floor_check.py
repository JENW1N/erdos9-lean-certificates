#!/usr/bin/env python3
"""R2 floor-positivity verification (exact integers throughout).

1. Reproduce the MATH_NOTES §34 dark-prime ledger: Sigma_known zMax = 176380,
   +5760 dark = 182140 < 184320 = W*L at L=1536 (NC2sp(div 1536)).
2. Verify the diagonal/singles family identity per row (zMax unchanged when the
   f=1 'singles' family is read as the s=0 diagonal pair family f=2) -- the
   one-line upgrade NC2sp -> NC2p (diagonal included).
3. Sub-pool certificate for the census pool S0 = {3,5,7,13,17,241,257,65537}
   at its joint period D=96: capacity < W*D, margin, survivor lower bound.
4. Exact floor tau_min = 2*prod(p/(p-1))/D^2 for S0 (rational + float).
5. Direct survivor enumeration on the (Z/96)^2 joint-orbit square for
   adversarial classes c: (a) fingerprint class 65535 | c, (b) the Erdos-1950
   singles-covering class (kills the whole diagonal), (c) random classes.
"""
import sys, random, itertools
from fractions import Fraction

sys.path.insert(0, "/Users/john/Documents/Erdos Problems Attempt")

W_FAM = {1: 46, 3: 32, 5: 15, 9: 5, 17: 7, 33: 3, 65: 9, 129: 0, 257: 3}
W = sum(W_FAM.values())
assert W == 120

def orbit(q):
    o, v = [], 1
    while True:
        o.append(v)
        v = (2 * v) % q
        if v == 1:
            break
    return o

def zmax(q, d, L, fams=None):
    """max over targets n of (L/d) * sum of w(f) over families f with n*f^-1 in <2>."""
    fams = fams or W_FAM
    orb = set(orbit(q))
    assert len(orb) == d, (q, d, len(orb))
    best = 0
    # candidate targets: f*g for f in fams, g in orbit; plus 0 (families with q|f)
    cands = set((f % q) * g % q for f in fams for g in orb) | {0}
    for n in cands:
        m = 0
        for f, w in fams.items():
            fq = f % q
            if fq == 0:
                m += w if n == 0 else 0
            else:
                m += w if (n * pow(fq, -1, q)) % q in orb else 0
        best = max(best, m)
    return (L // d) * best

# ---------- 1. full-pool ledger at L = 1536 ----------
from level2_search import pool_for_L
pool = pool_for_L(1536, verbose=False)   # [(q, d)] known pool
print(f"[1] pool_for_L(1536): {len(pool)} primes")
tot = 0
for q, d in sorted(pool):
    assert 1536 % d == 0
    tot += zmax(q, d, 1536)
print(f"[1] Sigma_known zMax = {tot}  (claimed 176380)")
assert tot == 176380, tot
dark = 12 * (120 * 1536 // 768) + 24 * (120 * 1536 // 1536)
print(f"[1] dark = {dark} (claimed 5760); total {tot+dark} < {120*1536} ? "
      f"{tot+dark < 120*1536}; margin {120*1536 - tot - dark} (claimed 2180)")
assert dark == 5760 and tot + dark == 182140 and 120 * 1536 - tot - dark == 2180

# ---------- 2. diagonal/singles identity ----------
DIAG_FAM = dict(W_FAM); DIAG_FAM[2] = DIAG_FAM.pop(1)  # read f=1 as s=0 family f=2
bad = []
for q, d in sorted(pool):
    a, b = zmax(q, d, 1536), zmax(q, d, 1536, DIAG_FAM)
    if a != b:
        bad.append((q, a, b))
print(f"[2] singles-vs-diagonal zMax identity on all {len(pool)} rows: "
      f"{'PASS' if not bad else bad}")
assert not bad

# ---------- 3. sub-pool certificate for S0 at D = 96 ----------
S0 = [(3, 2), (5, 4), (7, 3), (13, 12), (17, 8), (241, 24), (257, 16), (65537, 32)]
D = 96
for q, d in S0:
    assert 96 % d == 0 and 576 % d == 0 and 1536 % d == 0
cap = sum(zmax(q, d, D) for q, d in S0)
demand = W * D
margin = demand - cap
print(f"[3] S0 capacity at D=96: {cap} vs demand {demand}; margin {margin}")
assert cap < demand
print(f"[3] surviving weighted family mass >= {margin}; "
      f"surviving family cells >= ceil({margin}/46) = {-(-margin//46)}")

# ---------- 4. exact floor tau_min ----------
prod = Fraction(1)
for q, _ in S0:
    prod *= Fraction(q, q - 1)
tau = 2 * prod / (D * D)
print(f"[4] prod p/(p-1) = {prod} = {float(prod):.6f}")
print(f"[4] tau_min = 2*prod/D^2 = {tau} = {float(tau):.6e}")

# ---------- 5. direct survivor enumeration on (Z/96)^2 ----------
P2 = {q: [pow(2, i, q) for i in range(D)] for q, _ in S0}

def survivors(cres):
    cnt = 0
    for u in range(D):
        for w in range(D):
            if all((cres[q] - P2[q][u] - P2[q][w]) % q for q, _ in S0):
                cnt += 1
    return cnt

# (a) fingerprint class: 3*5*17*257 | c
fp = {3: 0, 5: 0, 17: 0, 257: 0, 7: 1, 13: 1, 241: 1, 65537: 1}
s = survivors(fp)
print(f"[5a] fingerprint class (65535|c): survivors {s}/{D*D} "
      f"(density {s/(D*D):.6f}; v2-heuristic 1/16*(6/7)*(12/13)*... )")
assert s > 0

# (b) Erdos-1950 singles-cover class: kills every diagonal cell
erd = {3: 1, 7: 1, 5: 2, 17: 8, 13: pow(2, 7, 13), 241: pow(2, 23, 241),
       257: 1, 65537: 1}
# verify it kills all singles/diagonal
assert all(any((erd[q] - pow(2, k, q)) % q == 0 for q, _ in S0) for k in range(D)), \
    "Erdos residues do not cover singles!?"
s = survivors(erd)
print(f"[5b] Erdos singles-cover class: diagonal fully killed, survivors {s}/{D*D}")
assert s > 0

# (c) random classes: minimum survivor count over trials
random.seed(9)
mins = 10**9
for _ in range(2000):
    c = {q: random.randrange(q) for q, _ in S0}
    if c[3] % 2 == 0 and c[5] == 0:  # bias a few toward fingerprint-ish
        pass
    mins = min(mins, survivors(c))
print(f"[5c] min survivors over 2000 random classes: {mins} (>0 required)")
assert mins > 0
# adversarial greedy: pick per-prime residue maximizing incremental kill
best_kill = None
cells = [(u, w) for u in range(D) for w in range(D)]
alive = set(cells)
choice = {}
for q, d in sorted(S0, key=lambda t: -len(alive)):
    fibers = {}
    for (u, w) in alive:
        v = (P2[q][u] + P2[q][w]) % q
        fibers.setdefault(v, []).append((u, w))
    v, killed = max(fibers.items(), key=lambda kv: len(kv[1]))
    choice[q] = v
    alive -= set(killed)
print(f"[5d] greedy adversary: survivors {len(alive)}/{D*D} with residues {choice}")
assert len(alive) > 0
print("ALL CHECKS PASS")
