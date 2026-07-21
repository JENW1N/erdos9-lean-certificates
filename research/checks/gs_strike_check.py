#!/usr/bin/env python3
# gs_strike_check.py  — STRIKE (GS): subgroup Gauss-sum bound for the UT-2 shared-period excess.
#
# Decides: does UT-1's energy mechanism E^+(H) <= |H|^3 extend to the JOINT/diagonal
# subgroup H_r = <2> subset (Z/rZ)*, and is it SUFFICIENT for the uniform Var bound, or
# is (GS) (a subgroup exponential-sum power-saving) genuinely required, or does it fail?
#
# Objects (LEGQF / FABLE_UNIFORM_TAIL conventions):
#   ord_r(2) = d_r = lcm_{l|r} ord_l(2);  H_r = {2^a mod r : a<d_r};
#   Hhat_r(k) = sum_{a<d_r} e_r(k*2^a);  E+(H_r)=#{(x1,x2,x3,x4)in H_r^4: x1+x2=x3+x4};
#   S_r = E+(H_r)/d_r^4 = P(s=s' mod r) (joint collision);  T_r = S_r - 1/r >= 0;
#   psi(r)=prod_{l|r}(l-2).
#   UT-2 excess sum (must be uniformly bounded):  EXCESS = sum_{r|W,r>1} T_r/psi(r).
#
# Key exact identities used:
#   sum_k |Hhat_r(k)|^2 = r*d_r        (Parseval)
#   sum_k |Hhat_r(k)|^4 = r*E+(H_r)    => T_r = E+(H_r)/d_r^4 - 1/r
#   T_r <= max_{k!=0}|Hhat_r(k)|^2 / d_r^3   (GS -> summability)
#
# Fraction/integer where exactness matters; numpy for the exponential-sum magnitudes.

import math
import numpy as np
from fractions import Fraction
from itertools import combinations
from sympy import primerange

def order2(n):
    if n == 1: return 1
    d, x = 1, 2 % n
    while x != 1:
        x = (x*2) % n; d += 1
    return d

def lcm(a, b):
    return a//math.gcd(a, b)*b

ODD_PRIMES = [p for p in primerange(3, 6000)]
ORD = {p: order2(p) for p in ODD_PRIMES}

def orbit(r, dr):
    pw = np.empty(dr, dtype=np.int64)
    x = 1
    for a in range(dr):
        pw[a] = x; x = (x*2) % r
    return pw

def Eplus_diag(r, dr):
    """E+(H_r) exact integer, via f(c)=#{(a,b):2^a+2^b=c mod r} then sum f^2 (bincount)."""
    pw = orbit(r, dr)
    sums = (pw[:, None] + pw[None, :]).ravel() % r
    f = np.bincount(sums, minlength=r)
    return int(np.dot(f.astype(object), f.astype(object)))  # exact python int

def Hhat_absmax(r, dr):
    """max_{k!=0}|sum_a e_r(k 2^a)|. Accumulate S(k) over the orbit -> O(r) memory."""
    pw = orbit(r, dr)
    k = np.arange(1, r, dtype=np.int64)
    S = np.zeros(r-1, dtype=np.complex128)
    for a in pw:
        S += np.exp(2j*math.pi*((k*int(a)) % r)/r)
    idx = int(np.argmax(np.abs(S)))
    return float(np.abs(S[idx])), int(k[idx])

print("="*80)
print("PART A - single-prime subgroup Gauss sums: Weil sqrt(l) vs trivial d vs realized max")
print("  M=max_{k!=0}|Hhat_l(k)|; realized eta:=1-logM/logd (power-saving below trivial d)")
print("="*80)
print(f"  {'l':>5} {'d=ord':>6} {'sqrt(l)':>8} {'M':>8} {'eta':>7}  regime")
for p in ODD_PRIMES:
    if p > 1300: break
    d = ORD[p]
    if d <= 20 or p in (1009, 1013, 1019, 1279):
        M, _ = Hhat_absmax(p, d)
        eta = 1 - math.log(M)/math.log(d) if d > 1 and M > 1 else float('nan')
        reg = "d<=sqrt(l): Weil USELESS (trivial d < sqrt l)" if d <= math.isqrt(p) else "d>sqrt(l): Weil active"
        print(f"  {p:>5} {d:>6} {math.sqrt(p):>8.2f} {M:>8.3f} {eta:>7.3f}  {reg}")

# worst realized single-prime power-saving in the hard regime d<=sqrt(l)
worst_eta, worst_at = 9.9, None
for p in ODD_PRIMES:
    if p > 4000: break
    d = ORD[p]
    if d >= 3 and d <= math.isqrt(p):
        M, _ = Hhat_absmax(p, d)
        eta = 1 - math.log(M)/math.log(d)
        if eta < worst_eta:
            worst_eta, worst_at = eta, (p, d, M)
print(f"\n  WORST realized power-saving, hard regime d<=sqrt(l), l<4000:")
print(f"    l={worst_at[0]} d={worst_at[1]} M={worst_at[2]:.3f}  ->  eta_min = {worst_eta:.4f}  (>0 = saving holds empirically)")

print()
print("="*80)
print("PART B - UT-1 mechanism EXTENDS to the diagonal subgroup? E+(H_r) <= d_r^3, S_r <= 1/d_r")
print("="*80)
def factor_sqfree(r):
    return [p for p in ODD_PRIMES if r % p == 0]
test_r = [15, 21, 35, 105, 7*73, 3*5*7*13, 5*31, 3*11, 23*89, 3*5*17]
print(f"  {'r':>7} {'ord(l)':>14} {'d_r':>5} {'E+':>10} {'d_r^3':>11} {'E+<=d^3':>8} {'S_r':>8} {'1/d_r':>7} {'T_r':>9}")
for r in test_r:
    fac = factor_sqfree(r)
    dr = 1
    for p in fac: dr = lcm(dr, ORD[p])
    Ep = Eplus_diag(r, dr)
    Sr = Fraction(Ep, dr**4); Tr = Sr - Fraction(1, r)
    ords = "+".join(str(ORD[p]) for p in fac)
    print(f"  {r:>7} {ords:>14} {dr:>5} {Ep:>10} {dr**3:>11} {str(Ep<=dr**3):>8} "
          f"{float(Sr):>8.5f} {1/dr:>7.5f} {float(Tr):>9.6f}")

print()
print("="*80)
print("PART C - excess lives ONLY on shared-period pairs: Cov(rho_l,rho_m)=S_{lm}-S_l S_m")
print("="*80)
def S_of(r):
    fac = factor_sqfree(r); dr = 1
    for p in fac: dr = lcm(dr, ORD[p])
    return Fraction(Eplus_diag(r, dr), dr**4)
for (l, m) in [(3,7),(5,7),(3,73),(5,31),(3,5),(7,73),(17,5),(3,17),(7,89)]:
    Sl = S_of(l); Sm = S_of(m); Slm = S_of(l*m)
    cov = Slm - Sl*Sm; g = math.gcd(ORD[l], ORD[m])
    print(f"  (l,m)=({l:2d},{m:2d}) ord=({ORD[l]},{ORD[m]}) gcd={g}  Cov={float(cov):+.5f}  "
          f"{'COUPLED' if g>1 else 'coprime -> independent (Cov=0 forced)'}")

print()
print("="*80)
print("PART D - THE CRUX: convergence of the excess bound over ALL odd squarefree r.")
print("   ELEM(X)  = sum_{1<r<=X} 1/(d_r psi(r))         [UT-1 energy bound: T_r<=1/d_r]")
print("   GSb(X;h) = sum_{1<r<=X} 1/(d_r^{1+2h} psi(r))  [(GS)-conditional: T_r<=d_r^{-1-2h}]")
print("   TRUE(X)  = sum_{1<r<=X} T_r/psi(r)             [actual excess (d_r<=Dcap computed)]")
print("="*80)
X = 300000
Dcap = 300
primes_for_r = [p for p in ODD_PRIMES if p <= X]
results = []
def build(idx, cur, dr, psi):
    if cur > 1:
        results.append((cur, dr, psi))
    for j in range(idx, len(primes_for_r)):
        p = primes_for_r[j]
        if cur*p > X: break
        build(j+1, cur*p, lcm(dr, ORD[p]), psi*(p-2))
build(0, 1, 1, 1)
results.sort()
print(f"  [enumerated {len(results)} odd squarefree r in (1,{X}]]")
h = 0.10
checkpoints = [30, 100, 300, 1000, 3000, 10000, 30000, 100000, 300000]
elem = gsb = true = 0.0; nT = 0; skip = 0; ci = 0; rows = []
for (r, dr, psi) in results:
    elem += 1.0/(dr*psi)
    gsb += 1.0/((dr**(1+2*h))*psi)
    if dr <= Dcap and dr*dr <= 200_000:
        Ep = Eplus_diag(r, dr)
        true += (Ep/dr**4 - 1.0/r)/psi; nT += 1
    else:
        skip += 1
    while ci < len(checkpoints) and r >= checkpoints[ci]:
        rows.append((checkpoints[ci], elem, gsb, true, nT, skip)); ci += 1
while ci < len(checkpoints):
    rows.append((checkpoints[ci], elem, gsb, true, nT, skip)); ci += 1
print(f"  {'X':>8} {'ELEM(X)':>10} {'GSb(X;.1)':>10} {'TRUE(X)':>10} {'#Tterms':>8} {'#skip':>7}")
for (xc, e, g, t, nt, sk) in rows:
    print(f"  {xc:>8} {e:>10.5f} {g:>10.5f} {t:>10.5f} {nt:>8} {sk:>7}")
print("  READ: ELEM climbing while GSb/TRUE flatten => energy bound insufficient; (GS) secures it.")

print()
print("="*80)
print("PART E - divergence mechanism: pure equal-order 'bags'. B(d)=(1/d)[prod(1+1/(l-2))-1]")
print("="*80)
byord = {}
for p in ODD_PRIMES:
    byord.setdefault(ORD[p], []).append(p)
Bsum = 0.0; maxd = max(byord); shown = []
for d in range(2, maxd+1):
    ls = byord.get(d, [])
    prod = 1.0
    for l in ls: prod *= (1+1.0/(l-2))
    pm1 = prod-1.0; Bsum += pm1/d
    if len(ls) >= 3 or d in (10,30,100,300,1000,3000):
        shown.append((d, ls[:7], len(ls), pm1/d, Bsum))
for (d, ls, nl, bt, bs) in shown:
    tag = "  <== 3+ primes same order (BAG)" if nl >= 3 else ""
    print(f"  d={d:4d} #ord_d={nl:2d} {ls} B(d)={bt:.3e} cumB={bs:.5f}{tag}")
print(f"  cumulative sum_d B(d) to d={maxd}: {Bsum:.5f}   (creeps ~loglog => marginal divergence)")

print()
print("="*80)
print("PART F - (GS) in the HARD composite regime: bag r with tiny common order d_r=d.")
print("  realized eta:=1-logM/log d_r, M=max_{k!=0}|Hhat_r(k)|. (d_r fixed while r grows = BGK-hard)")
print("="*80)
gs_rows = []
for d in sorted(byord):
    ls = byord[d]
    if len(ls) < 2: continue
    for kk in range(2, min(len(ls), 3)+1):
        for combo in combinations(ls, kk):
            r = 1
            for p in combo: r *= p
            if r > 8000: continue
            M, _ = Hhat_absmax(r, d)
            eta = 1 - math.log(M)/math.log(d) if d > 1 and M > 1 else float('nan')
            gs_rows.append((r, combo, d, M, eta))
gs_rows.sort()
worst = min((e for (_, _, _, _, e) in gs_rows if not math.isnan(e)), default=float('nan'))
for (r, combo, d, M, eta) in gs_rows[:28]:
    print(f"  r={r:7d} primes={combo} d_r={d:3d}  M={M:7.3f}  eta={eta:6.3f}  (trivial={d})")
print(f"\n  WORST realized eta over composite bags r<=8000: {worst:.4f}")
print("  READ: eta>0 across bags => (GS) HOLDS numerically even in the hard regime;")
print("        a UNIFORM lower bound on eta as d_r ~ log r is the open BGK/Bourgain core.")
print()
print("DONE.")
