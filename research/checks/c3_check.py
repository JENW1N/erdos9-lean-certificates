#!/usr/bin/env python3
# C3 write-out verification: exact re-checks (Fractions/integers only where a constant is stated exact).
from fractions import Fraction as F
import random

fails = []
def chk(name, cond):
    print(("PASS " if cond else "FAIL ") + name)
    if not cond: fails.append(name)

# --- 1. The R2/VERDICT ledger arithmetic, exact ---
W_L = 120 * 1536
chk("W*L = 184320", W_L == 184320)
chk("176380 + 5760 = 182140", 176380 + 5760 == 182140)
chk("182140 < 184320", 182140 < 184320)
chk("margin full = 2180", 184320 - 182140 == 2180)
chk("margin known-pool = 7940", 184320 - 176380 == 7940)
chk("margin S1536 = 14472", 184320 - 169848 == 14472)
chk("dark capacity 12*(WL/768)+24*(WL/1536) = 5760",
    12*(184320//768) + 24*(184320//1536) == 5760 and 184320 % 768 == 0 and 184320 % 1536 == 0)

# --- 2. Fermat-block enumeration from scratch (65535 classes x 256 cells) ---
primes = [3, 5, 17, 257]
D = 16  # lcm of orders 2,4,8,16
pow2 = [pow(2, u, 3*5*17*257) for u in range(D)]
# per-class kill: for class c mod p, cell (u,w) killed iff p | c - 2^u - 2^w
# precompute for each p the set of (u,w) killed per residue class r mod p
cells = [(u, w) for u in range(D) for w in range(D)]
sums_mod = {p: [[(pow(2,u,p)+pow(2,w,p)) % p for w in range(D)] for u in range(D)] for p in primes}
M = 3*5*17*257
assert M == 65535
hist = {}
total_surv = 0
min_surv, argmin = 999, None
for c in range(M):
    rs = {p: c % p for p in primes}
    surv = 0
    for u in range(D):
        rowk = [sums_mod[p][u] for p in primes]
        for w in range(D):
            ok = True
            for i, p in enumerate(primes):
                if rs[p] == rowk[i][w]:
                    ok = False; break
            if ok: surv += 1
    total_surv += surv
    hist[surv] = hist.get(surv, 0) + 1
    if surv < min_surv: min_surv, argmin = surv, c
chk("min survivors = 16", min_surv == 16)
chk("unique argmin, at fingerprint class 65535|c (c=0)", hist[16] == 1 and argmin == 0)
chk("histogram head (16,1),(31,16),(32,240)",
    hist.get(16) == 1 and hist.get(31) == 16 and hist.get(32) == 240)
chk("E_c[J]=1 exact  <=>  total survivors = 256*32768 = 8388608", total_surv == 256*32768)
boost = F(1)
for p in primes: boost *= F(p, p-1)
chk("prod p/(p-1) (Fermat) = 65535/32768", boost == F(65535, 32768))
minJ = F(min_surv, 256) * boost
chk("min J = 65535/524288", minJ == F(65535, 524288))
chk("min J decimal = 0.1249980926513671875", float(minJ) == 0.1249980926513671875)
banked = F(1)
for p, d in [(3,2),(5,4),(17,8),(257,16)]:
    banked *= F(d-1, d) * F(p, p-1)
chk("banked product = 20643525/2^25", banked == F(20643525, 2**25))
chk("ratio banked/true = 315/64 = 4.921875", banked / minJ == F(315, 64) and float(F(315,64)) == 4.921875)

# --- 3. S1536 floors ---
S1536 = [3,5,7,13,17,97,193,241,257,641,673,769]
orders = {3:2,5:4,7:3,13:12,17:8,97:48,193:96,241:24,257:16,641:64,673:48,769:384}
for p in S1536:
    # verify ord_p(2)
    d = 1
    while pow(2, d, p) != 1: d += 1
    assert d == orders[p], (p, d)
print("PASS ord_p(2) recomputed for all 12 S1536 primes, matches R2 table")
import math
lcm = 1
for p in S1536: lcm = lcm * orders[p] // math.gcd(lcm, orders[p])
chk("D_S = lcm of orders = 384", lcm == 384)
boost1536 = F(1)
for p in S1536: boost1536 *= F(p, p-1)
bare = F(1, 384*384)
boosted = bare * boost1536
chk("bare floor 384^-2 = 6.78e-6", abs(float(bare) - 6.78e-6) < 5e-9)
chk("boosted floor = 1.756e-5", abs(float(boosted) - 1.756e-5) < 5e-9)
chk("Sum 1/d_p over S1536 = 563/384 > 1", sum(F(1, orders[p]) for p in S1536) == F(563, 384))

# --- 4. Restricted-grid identities ---
chk("(30/13)*(13/15) = 2 exact", F(30,13)*F(13,15) == 2)
chk("eps/theta at rho0,delta->0: (2/15)/(5/12) = 8/25", F(2,15)/F(5,12) == F(8,25))
chk("1 - eps/theta = 17/25", 1 - F(8,25) == F(17,25))
chk("theta - 2/15 = 17/60 (rho0 interval)", F(5,12) - F(2,15) == F(17,60))
# sum_{s>=1} s^2 2^-s = 6 ; tail from s=3 is 9/2
full = F(1,2)*F(3,2)/F(1,8)   # x(1+x)/(1-x)^3 at x=1/2
chk("sum s^2 2^-s (s>=1) = 6", full == 6)
chk("sum s^2 2^-s (s>=3) = 9/2", full - F(1,2) - 1 == F(9,2))
# level-mass identity at the A3 test scale: L=168, floor 54
L, f = 168, 54
lhs = sum((L-j)**3 for j in range(f, L+1))
rhs = ((L-f)*(L-f+1)//2)**2
chk("sum_{j=f}^{L}(L-j)^3 = ((L-f)(L-f+1)/2)^2 exact (L=168,f=54)", lhs == rhs == 6555**2 == 42968025)
# consumer break-even constant
chk("4/c_F^2 = 4/0.64^2 = 9.765625 (quoted 9.766)", abs(4/0.64**2 - 9.765625) < 1e-12)
chk("c_F = (1-0.2)*0.8 = 0.64", abs((1-0.2)*0.8 - 0.64) < 1e-15)
chk("mass form: 0.1261 - 0.0157 = 0.1104 (11.0%)", abs((0.1261-0.0157) - 0.1104) < 1e-12)
chk("fat/leak ratio 0.1261/0.0157 = 8.03 >= 8.0", 0.1261/0.0157 > 8.0)

# --- 5. v2-floor sampling (fresh re-run of the A3 T6 style check) ---
random.seed(20260721)
LL, floor_a = 168, 54
bad = 0; n = 20000; drawn = 0
while drawn < n:
    a  = random.randint(floor_a, LL-1); g  = random.randint(1, LL-a)
    a2 = random.randint(floor_a, LL-1); g2 = random.randint(1, LL-a2)
    k = (2**a)*(2**g - 1) - (2**a2)*(2**g2 - 1)
    if k == 0: continue
    drawn += 1
    v2 = (k & -k).bit_length() - 1
    if v2 < floor_a: bad += 1
chk("v2(k) >= 54 on 20000 random restricted frequencies (0 failures)", bad == 0)
# degenerate families
degbad = 0
for _ in range(2000):
    a = random.randint(floor_a, LL-1); g = random.randint(1, LL-a); g2 = random.randint(1, LL-a)
    if g == g2: continue
    k = (2**a)*(2**g - 2**g2)   # a = a' degeneration (carry-promoted)
    v2 = (k & -k).bit_length() - 1
    if v2 < floor_a: degbad += 1
chk("a=a' degenerations also have v2 >= 54", degbad == 0)

print()
print("ALL PASS" if not fails else ("FAILURES: " + str(fails)))
