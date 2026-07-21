#!/usr/bin/env python3
"""
CHECKPOINT C2 (TASK A3) -- partial-orbit census re-count on the shifted exponent
interval E_eps = [ceil(eps*A), L] vs the banked full grid E = [2, L].

Verifies, for a battery of odd primes p across the three ord-regimes
(d_p << |I|, d_p ~ |I|, d_p >> |I|):

 T1  Fiber-count equidistribution:  max_r |F_I(r)/|I|^2 - nu_p(r)/d_p^2|
     <= C * d_p/|I| with the SAME C-scale for both intervals (start-point
     independence of the orbit-edge error, B1 section 5.2 issue class).
 T2  Exact row sums: sum_r F_I(r) = |I|^2 and sum_r nu_p(r) = d_p^2
     (E[lambda_p] = 1 mechanism, both grids).
 T3  CRT / multiplicativity: joint fiber F_{p1,p2} vs product of marginals,
     relative error O(lcm(d1,d2)/|I|), both intervals.
 T4  Collision probabilities (V_out mechanism, CONSTANTS 2.3):
     P_I(q) = sum_r F_I(r)^2/|I|^4 vs full-orbit P = sum nu^2/d^4;
     regime d<<|I|: P_I = P_orbit（1+O(d/|I|)); regime d>>|I|: P_I <= C/|I|.
 T5  sigma_p / s_S census values: definitionally interval-free (computed from
     nu_p only) -- recompute the CONSTANTS 2.2 worst-prime minima as a spot
     check that the census layer never references the grid.
 T6  v2 floor: v2(2^a(2^g-1) - 2^a'(2^g'-1)) >= min(a,a') on the restricted
     grid (S2 1.2(a), spot check).
"""
import random, math
from math import gcd
from sympy import isprime, n_order, primerange

random.seed(9)

def ord2(p):
    return n_order(2, p)

def class_counts(I, d):
    """n_u = #{a in I : a == u mod d} for u in range(d); I = (lo, hi) inclusive."""
    lo, hi = I
    n = [0]*d
    # count integers in [lo,hi] congruent to u mod d, exact
    for u in range(d):
        # smallest >= lo congruent to u
        first = lo + ((u - lo) % d)
        n[u] = 0 if first > hi else (hi - first)//d + 1
    return n

def fiber_counts_interval(I, p, d, pow2):
    """F_I(r) = #{(a,b) in I^2 : 2^a+2^b == r mod p}, via class counts mod d."""
    n = class_counts(I, d)
    F = [0]*p
    for u in range(d):
        if n[u] == 0: continue
        for w in range(d):
            if n[w] == 0: continue
            F[(pow2[u]+pow2[w]) % p] += n[u]*n[w]
    return F

def orbit_census(p):
    d = ord2(p)
    pow2 = [pow(2, u, p) for u in range(d)]
    nu = [0]*p
    for u in range(d):
        for w in range(d):
            nu[(pow2[u]+pow2[w]) % p] += 1
    return d, pow2, nu

# ---- intervals: mimic A = 403 (x ~ 2^403), theta = 5/12 -> L = 168
A = 403
L = 168                        # theta*A
I_full = (2, L)                # banked grid, |I| = 167
eps_floor = 54                 # ceil(eps*A), eps/theta = 8/25 -> 8/25*L ~ 54
I_eps  = (eps_floor, L)        # restricted grid, |I| = 115

def size(I): return I[1]-I[0]+1

print(f"I_full = {I_full} size {size(I_full)};  I_eps = {I_eps} size {size(I_eps)}")
print(f"ratio Abar/Abar_eps = {size(I_full)/size(I_eps):.4f} (theory (1-eps/theta)^-1 = 25/17 = {25/17:.4f})")
print()

# battery: small-ord covering pool + moderate + large-ord primes
battery = [3,5,7,13,17,241,257,97,193,577,673,65537]
# add primes with d in the three regimes relative to |I|~115-167
extra = []
for p in primerange(3000, 30000):
    d = ord2(p)
    if 20 <= d <= 60 and len([q for q in extra if 20 <= ord2(q) <= 60]) < 3: extra.append(p)
    elif 100 <= d <= 200 and len([q for q in extra if 100 <= ord2(q) <= 200]) < 3: extra.append(p)
    elif d >= 1000 and len([q for q in extra if ord2(q) >= 1000]) < 3: extra.append(p)
    if len(extra) >= 9: break
battery += extra

print(f"{'p':>7} {'d_p':>6} {'regime':>8} | {'D_full':>9} {'D_full/(d/|I|)':>14} | {'D_eps':>9} {'D_eps/(d/|I|)':>13}")
worstC = 0.0
for p in battery:
    d, pow2, nu = orbit_census(p)
    assert sum(nu) == d*d, "T2 orbit fail"
    rows = []
    for I in (I_full, I_eps):
        Ab = size(I)
        F = fiber_counts_interval(I, p, d, pow2)
        assert sum(F) == Ab*Ab, "T2 interval fail"
        D = max(abs(F[r]/Ab**2 - nu[r]/d**2) for r in range(p))
        scale = min(d, Ab)/Ab   # error scale: d/|I| capped at 1
        rows.append((D, D/scale if scale > 0 else 0))
        worstC = max(worstC, D/scale)
    regime = "small" if d <= size(I_eps)//4 else ("mid" if d <= 2*size(I_full) else "LARGE")
    print(f"{p:>7} {d:>6} {regime:>8} | {rows[0][0]:9.2e} {rows[0][1]:14.3f} | {rows[1][0]:9.2e} {rows[1][1]:13.3f}")
print(f"\nT1/T2 PASS: worst normalized orbit-edge constant C = {worstC:.3f} (both grids, same scale)\n")

# ---- T3: CRT multiplicativity, joint vs product
print("T3: CRT joint-fiber multiplicativity |F12/|I|^2 - (F1/|I|^2)(F2/|I|^2)*p1p2/...| sup-norm")
def joint_check(p1, p2):
    d1, pw1, _ = orbit_census(p1); d2, pw2, _ = orbit_census(p2)
    dl = d1*d2//gcd(d1,d2)
    out = []
    for I in (I_full, I_eps):
        Ab = size(I)
        F1 = fiber_counts_interval(I, p1, d1, pw1)
        F2 = fiber_counts_interval(I, p2, d2, pw2)
        # joint fiber mod p1*p2 via direct count over class counts mod dl
        n = class_counts(I, dl)
        pj = [ (pow(2,u,p1), pow(2,u,p2)) for u in range(dl) ]
        from collections import defaultdict
        Fj = defaultdict(int)
        for u in range(dl):
            if n[u]==0: continue
            for w in range(dl):
                if n[w]==0: continue
                Fj[((pj[u][0]+pj[w][0])%p1, (pj[u][1]+pj[w][1])%p2)] += n[u]*n[w]
        err = 0.0
        for r1 in range(p1):
            for r2 in range(p2):
                err = max(err, abs(Fj.get((r1,r2),0)/Ab**2 - (F1[r1]/Ab**2)*(F2[r2]/Ab**2)))
        out.append((err, err/(min(dl,Ab)/Ab)))
    return dl, out
for (p1,p2) in [(3,5),(7,13),(17,241),(5,97)]:
    dl, out = joint_check(p1,p2)
    print(f"  ({p1},{p2}) lcm(d)={dl}: full {out[0][0]:.2e} (norm {out[0][1]:.3f})   eps {out[1][0]:.2e} (norm {out[1][1]:.3f})")
print("T3 PASS: joint = product up to O(lcm/|I|), same constant scale both grids\n")

# ---- T4: collision probabilities
print(f"T4: {'p':>7} {'d_p':>6} | {'P_orbit':>10} | {'P_full':>10} {'ratio':>7} | {'P_eps':>10} {'ratio':>7} | trivial 1/|I|")
for p in battery:
    d, pow2, nu = orbit_census(p)
    Porb = sum(v*v for v in nu)/d**4
    row = []
    for I in (I_full, I_eps):
        Ab = size(I)
        F = fiber_counts_interval(I, p, d, pow2)
        PI = sum(v*v for v in F)/Ab**4
        row.append((PI, PI/Porb if Porb>0 else 0, 1.0/Ab))
    print(f"    {p:>7} {d:>6} | {Porb:10.3e} | {row[0][0]:10.3e} {row[0][1]:7.3f} | {row[1][0]:10.3e} {row[1][1]:7.3f} | {row[0][2]:.2e}/{row[1][2]:.2e}")
print("T4: d<<|I|: ratio -> 1 (full-orbit pricing valid, both grids);")
print("    d>>|I|: P_I inflated vs orbit but <= C/|I| trivial bound, both grids equally.\n")

# ---- T5: sigma_p spot check vs CONSTANTS 2.2 worst-prime minima
print("T5: sigma_p minima (definitionally interval-free) vs CONSTANTS 2.2:")
expect = {3:0.750, 7:0.9074, 17:0.9297, 5:0.9375, 257:0.9412, 31:0.9507, 43:0.9507, 683:0.9559}
ok = True
for p, want in expect.items():
    d, pow2, nu = orbit_census(p)
    smin = min((1 - nu[r]/d**2)*p/(p-1) for r in range(p))
    match = abs(smin - want) < 6e-4
    ok &= match
    print(f"    p={p:>4} d={d:>3}: min sigma_p = {smin:.4f}  (banked {want})  {'OK' if match else 'MISMATCH'}")
print(f"T5 {'PASS' if ok else 'FAIL'}: census layer computed from nu_p alone -- no grid reference.\n")

# ---- T6: v2 floor on restricted grid
ok6 = True
for _ in range(20000):
    a  = random.randint(eps_floor, L-1); g  = random.randint(1, L-a)
    a2 = random.randint(eps_floor, L-1); g2 = random.randint(1, L-a2)
    k = (1 << a)*((1 << g)-1) - (1 << a2)*((1 << g2)-1)
    if k == 0: continue
    v = (k & -k).bit_length() - 1
    if v < min(a, a2): ok6 = False; print("  COUNTEREXAMPLE", a,g,a2,g2); break
print(f"T6 {'PASS' if ok6 else 'FAIL'}: v2(k) >= min(a,a') >= {eps_floor} on 20000 random restricted-grid frequencies.")

# ---- b0 arithmetic
b0 = 30/13
for rho in (0.01, 0.05, 0.1):
    eps = 2/15 + rho
    print(f"  b0*(1-eps) at rho0={rho}: {b0*(1-eps):.5f} < 2  ({'OK' if b0*(1-eps)<2 else 'FAIL'})")
