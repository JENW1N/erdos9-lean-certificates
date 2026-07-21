#!/usr/bin/env python3
# gs_convergence_deep.py — deep convergence diagnostic for the elementary excess majorant
#   ELEM = sum_{r odd sqfree >1} 1/(d_r psi(r)),   d_r=ord_r(2)=lcm ord_l,  psi(r)=prod(l-2).
# Question: does ELEM converge (=> UT-1 energy mechanism closes input (ii) UNCONDITIONALLY,
# no per-term Gauss sum), or diverge (log-log) so that (GS)'s power-saving is required?
# Also: GSb with trial eta, and the pure-equal-order 'bag' sum sum_d B(d) to large d.

import math
from sympy import primerange

def order2(n):
    d, x = 1, 2 % n
    while x != 1:
        x = (x*2) % n; d += 1
    return d

def lcm(a, b): return a//math.gcd(a, b)*b

PB = 6000
ODD = [p for p in primerange(3, PB)]
ORD = {p: order2(p) for p in ODD}

X = 100_000_000
h = 0.10
primes_for_r = [p for p in ODD if p <= X]

# enumerate squarefree odd r <= X (primes < PB), accumulate ELEM, GSb; also count terms
checkpoints = [10**k for k in range(2, 9)] + [3*10**k for k in range(2, 8)]
checkpoints = sorted(set([c for c in checkpoints if c <= X]))
# We accumulate on the fly but need per-checkpoint snapshots -> collect (r, term_elem, term_gsb)
# streaming without storing all: do DFS and record contributions bucketed by floor(log10 r).
buckets = {}   # decade index -> [elem_contrib, gsb_contrib, count]
def add(r, dr, psi):
    e = 1.0/(dr*psi)
    g = 1.0/((dr**(1+2*h))*psi)
    b = int(math.log10(r))
    if b not in buckets: buckets[b] = [0.0, 0.0, 0]
    buckets[b][0] += e; buckets[b][1] += g; buckets[b][2] += 1

import sys
sys.setrecursionlimit(100000)
def build(idx, cur, dr, psi):
    if cur > 1:
        add(cur, dr, psi)
    for j in range(idx, len(primes_for_r)):
        p = primes_for_r[j]
        if cur*p > X: break
        build(j+1, cur*p, lcm(dr, ORD[p]), psi*(p-2))

build(0, 1, 1, 1)

print("ELEM / GSb accumulation by decade (primes < %d, r <= %.0e):" % (PB, X))
print(f"  {'decade':>8} {'#r':>10} {'d_ELEM':>12} {'cumELEM':>12} {'cumGSb':>12}")
cumE = cumG = 0.0
for b in sorted(buckets):
    de, dg, ct = buckets[b]
    cumE += de; cumG += dg
    print(f"  1e{b:>2}-1e{b+1:<2} {ct:>10} {de:>12.6f} {cumE:>12.6f} {cumG:>12.6f}")
print(f"  TOTAL #r = {sum(v[2] for v in buckets.values())}")
print(f"  ELEM(<={X:.0e}) = {cumE:.6f}   GSb(<={X:.0e};h={h}) = {cumG:.6f}")
print("  READ: if per-decade d_ELEM -> 0 geometrically, ELEM CONVERGES (energy majorant summable).")

# pure equal-order bag total to large d, with primes up to a big bound
print()
print("Pure equal-order bag sum  B(d)=(1/d)[prod_{ord_l=d}(1+1/(l-2)) - 1], to large d:")
PB2 = 200000
ODD2 = list(primerange(3, PB2))
byord = {}
for p in ODD2:
    byord.setdefault(order2(p), []).append(p)
Bsum = 0.0; maxbag = 0; sig = []
for d in sorted(byord):
    ls = byord[d]
    prod = 1.0
    for l in ls: prod *= (1+1.0/(l-2))
    Bd = (prod-1.0)/d
    Bsum += Bd
    if len(ls) > maxbag: maxbag = len(ls)
    if len(ls) >= 4:
        sig.append((d, len(ls), Bd, Bsum))
for (d, n, Bd, bs) in sig[:15]:
    print(f"  d={d:5d} #primes_ord_d={n:2d} B(d)={Bd:.3e} cumB={bs:.6f}")
print(f"  max bag size (primes<{PB2}) = {maxbag};  cumulative sum_d B(d) = {Bsum:.6f}")
print("  sigma(d)=sum_{ord=d}1/(l-2) is provably < 2 (omega(2^d-1)<d, l>=d+1); with Romanoff")
print("  sum_d sigma(d)/d < inf  =>  sum_d B(d) <= e^2 * sum_d sigma(d)/d < inf  (bags PROVED).")
print()
print("DONE.")
