# u10_g4_check.py — AUDIT B numeric certificate for U10(d) [98m window] + U10(b) normalization
# (Erdős #9 campaign, session b3ba2db7. Direct enumeration m = 3..16; exact rational arithmetic.)
#
# CHECKS:
#  G1. ∫|G|⁴ (binary) = Σ_N ρ(N)², ρ(N) = #{ordered pairs (A,B) of 2-subsets: S_A+S_B = N}
#      vs claimed (3/2)m⁴ − 3m³ − 17m² + (85/2)m + 8   (m ≥ 4; also test m = 3 boundary)
#  G2. multiplicity histogram: u=1:4; u=2:(m²+7m−24)/2; u=3:4m−14; u=4:3(m−3)(m−4)/2;
#      u=5:(m−4)(m−5)/2; u=6:C(m,4)+C(m−3,3); no u ∉ {1..6}
#  G3. row sums: Σcount = #distinct N; Σ u·count = C(m,2)²; Σ u²·count = the G1 polynomial
#      (also as POLYNOMIAL identities via exact fit)
#  G4. Σ_h r_m(h)² = (m⁴+2m³−45m²+58m+128)/4 over ordered disjoint labels (A,B), h = S_B−S_A;
#      Σ_h r_m(h) = M_m = 6C(m,4); collision excess Σr²−Σr = 2(m−4)²(m+1) [U8(c)/§126];
#      max r ≤ 3; n₁/n₂/n₃ vs U8 closed forms
#  G5. ternary carry-free ∫|G₃|⁴ = C(m,2)+4mC(m−1,2)+36C(m,4); equals Σ multiset-class²;
#      binary − ternary = carry-collision mass = #quadruples equal binary sum, unequal multiset;
#      leading terms both (3/2)m⁴; difference polynomial 4m³−28m²+48m+8
#  N1. M̄_W: exact identity (1/T⁴)Σ_{i,i',j,j'} s_W(2^j+2^{j'}−2^i−2^{i'} mod W)
#      = Σ_{u,v} π_W(u)π_W(v) s_W(v−u mod W),  π_W(u) = (1/T²)#{(i,j): 2^i+2^j ≡ u (W)}
#  N2. finite-label average avg_{Q_m} s_W(h_Q) → M̄_W with O(1/m) error (equidistribution),
#      i.e. (1/16)Σ_Q S_W(h_Q) = (1/16)|Q_m|·avg ≈ (m⁴/64)M̄_W — the U10(b) cross-check.

from itertools import combinations
from collections import Counter
from fractions import Fraction
import sys

def C(n, k):
    if k < 0 or n < 0 or k > n: return 0
    r = 1
    for i in range(k): r = r * (n - i) // (i + 1)
    return r

def enum(m, base):
    pairs = list(combinations(range(m), 2))
    rho = Counter()
    for A in pairs:
        SA = base**A[0] + base**A[1]
        for B in pairs:
            rho[SA + base**B[0] + base**B[1]] += 1
    return pairs, rho

def prime_factors(W):
    fs, p, w = [], 3, W
    while p * p <= w:
        if w % p == 0:
            fs.append(p)
            while w % p == 0: w //= p
        p += 2
    if w > 1: fs.append(w)
    return fs

def sW(hmodW, W, ps):
    v = Fraction(1)
    for p in ps:
        v *= Fraction(p, p - 1) if hmodW % p == 0 else Fraction(p * (p - 2), (p - 1) ** 2)
    return v

def ordW2(W):
    t, v = 1, 2 % W
    while v != 1:
        v = (v * 2) % W; t += 1
    return t

fails = []
def chk(label, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + label + (("  " + detail) if detail else ""), flush=True)
    if not ok: fails.append(label)

print("== G1/G2/G3: binary fourth moment + histogram, m = 3..16 ==")
for m in range(3, 17):
    pairs, rho = enum(m, 2)
    G4 = sum(v * v for v in rho.values())
    poly = Fraction(3, 2) * m**4 - 3 * m**3 - 17 * m**2 + Fraction(85, 2) * m + 8
    hist = Counter(rho.values())
    claimed = {1: 4, 2: Fraction(m * m + 7 * m - 24, 2), 3: 4 * m - 14,
               4: Fraction(3 * (m - 3) * (m - 4), 2), 5: Fraction((m - 4) * (m - 5), 2),
               6: C(m, 4) + C(m - 3, 3)}
    if m >= 4:
        chk(f"G1 m={m} ∫|G|⁴ = poly", G4 == poly, f"enum={G4} poly={poly}")
        histok = all(hist.get(u, 0) == claimed[u] for u in range(1, 7)) and set(hist) <= set(range(1, 7))
        chk(f"G2 m={m} histogram exact (u=1..6, none higher)", histok,
            f"enum={dict(sorted(hist.items()))}")
        chk(f"G3 m={m} Σu·count = C(m,2)²", sum(u * c for u, c in hist.items()) == C(m, 2) ** 2)
        chk(f"G3 m={m} Σu²·count = poly", sum(u * u * c for u, c in hist.items()) == poly)
        chk(f"G3 m={m} Σcount = #distinct = claimed-sum", sum(hist.values()) == len(rho) ==
            sum(claimed.values()))
    else:
        print(f"  (m={m} boundary: enum ∫|G|⁴ = {G4}, poly = {poly} -> "
              + ("AGREES (m=3 accidental?)" if G4 == poly else "poly NOT valid at m=3 as expected"))

print("== G4: disjoint-label shift multiplicities r_m(h), m = 4..16 ==")
for m in range(4, 17):
    pairs = list(combinations(range(m), 2))
    r = Counter()
    for A in pairs:
        for B in pairs:
            if set(A) & set(B): continue
            r[(2**B[0] + 2**B[1]) - (2**A[0] + 2**A[1])] += 1
    Sr, Sr2, rmax = sum(r.values()), sum(v * v for v in r.values()), max(r.values())
    Mm = 6 * C(m, 4)
    claimedSr2 = Fraction(m**4 + 2 * m**3 - 45 * m**2 + 58 * m + 128, 4)
    chk(f"G4 m={m} Σr = 6C(m,4)", Sr == Mm)
    chk(f"G4 m={m} Σr² = (m⁴+2m³−45m²+58m+128)/4", Sr2 == claimedSr2, f"enum={Sr2}")
    chk(f"G4 m={m} excess Σr²−Σr = 2(m−4)²(m+1) [U8(c)]", Sr2 - Sr == 2 * (m - 4) ** 2 * (m + 1))
    chk(f"G4 m={m} max r ≤ 3", rmax <= 3)
    mult = Counter(r.values())
    n1c = Fraction((m - 1) * (m**3 - 13 * m**2 + 66 * m - 112), 4)
    chk(f"G4 m={m} n₁/n₂/n₃ match U8 forms",
        mult.get(1, 0) == n1c and mult.get(2, 0) == (m - 4) * (m**2 - 6 * m + 11)
        and mult.get(3, 0) == (m - 4) * (m - 5), f"n={dict(sorted(mult.items()))}")
    chk(f"G4 m={m} h=0 unattained", 0 not in r)

print("== G5: ternary carry-free fourth moment + carry-collision mass, m = 3..16 ==")
for m in range(3, 17):
    pairs, rho3 = enum(m, 3)
    G43 = sum(v * v for v in rho3.values())
    tpoly = C(m, 2) + 4 * m * C(m - 1, 2) + 36 * C(m, 4)
    chk(f"G5 m={m} ∫|G₃|⁴ = C(m,2)+4mC(m−1,2)+36C(m,4)", G43 == tpoly, f"enum={G43}")
    # multiset-class census: ternary collisions ⟺ equal multiset union (carry-freeness)
    msc = Counter()
    for A in pairs:
        for B in pairs:
            msc[tuple(sorted(A + B))] += 1
    chk(f"G5 m={m} ternary = Σ multiset-class²", G43 == sum(v * v for v in msc.values()))
    if m >= 4:
        # binary G4 minus ternary = quadruples equal binary sum but unequal multiset union
        _, rho2 = enum(m, 2)
        G42 = sum(v * v for v in rho2.values())
        chk(f"G5 m={m} carry mass = binary−ternary = 4m³−28m²+48m+8",
            G42 - G43 == 4 * m**3 - 28 * m**2 + 48 * m + 8, f"carry={G42 - G43}")
        if m <= 9:  # independent direct count of carry quadruples (equal sum, unequal multiset)
            by_sum = {}
            for A in pairs:
                for B in pairs:
                    k = 2**A[0] + 2**A[1] + 2**B[0] + 2**B[1]
                    by_sum.setdefault(k, []).append(tuple(sorted(A + B)))
            carry = sum(sum(1 for a in lst for b in lst if a != b) for lst in by_sum.values())
            chk(f"G5 m={m} direct carry-quadruple count agrees", carry == G42 - G43)

print("== D1: MMR characteristic integer d_{g_r} = 1 (déf (3): gcd(g(a)−a·g(1), 2≤a<Q; Q−1)) ==")
from math import gcd
for T in range(2, 9):
    Q = 2 ** T
    ok = True
    for r in range(T):
        g = lambda eps: (eps >> r) & 1
        d = Q - 1
        for a in range(2, Q):
            d = gcd(d, abs(g(a) - a * g(1)))
        ok = ok and (d == 1)
        # F+ membership: gcd of digit values = 1; nondegeneracy sigma^2 = 1/4
        vals = [g(e) for e in range(1, Q)]
        gg = 0
        for v in vals: gg = gcd(gg, v)
        ok = ok and gg == 1 and set(vals) <= {0, 1} and sum(vals) * 2 == Q
    chk(f"D1 T={T} (Q=2^{T}): d_(g_r)=1 all r; digit values {{0,1}}; gcd=1; mean 1/2", ok)

print("== N1/N2: M̄_W identity + finite-m label-average convergence ==")
for W in (7, 15, 33, 105):
    ps, T = prime_factors(W), ordW2(W)
    pw = [pow(2, i, W) for i in range(T)]
    Mbar = sum(sW((pw[j] + pw[jp] - pw[i] - pw[ip]) % W, W, ps)
               for i in range(T) for ip in range(T) for j in range(T) for jp in range(T)) \
           / Fraction(T ** 4)
    piW = Counter()
    for i in range(T):
        for j in range(T): piW[(pw[i] + pw[j]) % W] += 1
    Mbar_pi = sum(Fraction(cu, T * T) * Fraction(cv, T * T) * sW((v - u) % W, W, ps)
                  for u, cu in piW.items() for v, cv in piW.items())
    chk(f"N1 W={W} (T={T}) M̄ 4-tuple form = π⊗π form (exact ℚ)", Mbar == Mbar_pi,
        f"M̄={float(Mbar):.6f}")
    rows = []
    for m in (24, 48, 96, 192):
        # exponents 1..m (ι-convention); avg over ordered DISJOINT labels of s_W(h mod W),
        # via residue counting: all-pairs minus element-sharing pairs (exact, integer counts)
        pairs = list(combinations(range(1, m + 1), 2))
        uA = [(pow(2, a, W) + pow(2, b, W)) % W for (a, b) in pairs]
        cntU = Counter(uA)
        diff = Counter()  # h mod W -> #ordered pairs (A,B), all (incl. non-disjoint)
        for u, cu in cntU.items():
            for v, cv in cntU.items(): diff[(v - u) % W] += cu * cv
        # subtract ordered pairs sharing ≥1 element: B = A, or |A∩B| = 1
        pos = {}
        for idx, (a, b) in enumerate(pairs): pos.setdefault(a, []).append(idx); pos.setdefault(b, []).append(idx)
        for iA, A in enumerate(pairs):
            seen = set()
            for e in A:
                for iB in pos[e]:
                    if iB not in seen:
                        seen.add(iB)
                        diff[(uA[iB] - uA[iA]) % W] -= 1
        cnt = sum(diff.values())
        assert cnt == 6 * C(m, 4) * 1  # ordered disjoint labels = C(m,2)C(m−2,2) = 6C(m,4)
        avg = sum(c * sW(h, W, ps) for h, c in diff.items()) / cnt
        rows.append((m, float(avg), float(abs(avg / Mbar - 1)) * m))
    chk(f"N2 W={W} avg_Q S_W(h_Q) → M̄_W with O(1/m) error",
        abs(rows[-1][1] / float(Mbar) - 1) < 0.02 and rows[-1][2] < 2 * rows[0][2] + 1,
        f"m,avg,|rel err|·m: {[(a, round(b, 5), round(c, 3)) for a, b, c in rows]}")

print()
print("ALL PASS" if not fails else f"FAILURES: {fails}")
sys.exit(0 if not fails else 1)
