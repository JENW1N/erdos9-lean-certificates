#!/usr/bin/env python3
# R3 — Cor C residual re-run, exact rational arithmetic (Fraction) + forced-block joint factors.
# Workspace read-only; outputs to stdout.
import re, sys, math
from fractions import Fraction
from math import gcd
from functools import reduce

WS = "/Users/john/Documents/Erdos Problems Attempt"

# ---------- primes S = odd p <= 3000 ----------
def sieve(n):
    s = bytearray([1])*(n+1); s[0:2] = b'\x00\x00'
    for i in range(2, int(n**0.5)+1):
        if s[i]: s[i*i::i] = b'\x00'*len(s[i*i::i])
    return [i for i in range(2, n+1) if s[i]]
S = [p for p in sieve(3000) if p % 2 == 1]
assert len(S) == 429, len(S)

def ord2(p):
    d = 1; v = 2 % p
    while v != 1:
        v = (v*2) % p; d += 1
    return d

D_ = {p: ord2(p) for p in S}
ORBIT = {}      # orbit set
T2 = {}         # power table 2^k mod p, k < d_p
for p in S:
    d = D_[p]; tbl = [0]*d; v = 1
    for k in range(d): tbl[k] = v; v = (v*2) % p
    T2[p] = tbl; ORBIT[p] = frozenset(tbl)

def nu(p, r):
    """#{(u,v) in orbit^2 : u+v == r mod p} = sum over orbit elem u of [r-u in orbit]"""
    ob = ORBIT[p]; c = 0
    for u in T2[p]:
        if (r - u) % p in ob: c += 1
    # each u in orbit corresponds to d_p/d_p... careful: (u,v) counted over ELEMENT pairs,
    # orbit elements are distinct, so count = #{u in orbit: r-u in orbit}. But nu counts
    # (u,v) pairs of elements -> exactly that count. Wait: for each element u there is at most
    # one v = r-u. So nu = #{u in orbit : r-u mod p in orbit}. correct.
    return c

def sigma(p, r):
    d = D_[p]
    return Fraction((d*d - nu(p, r % p)) * p, d*d*(p-1))

# sanity: E_r[sigma_p] = 1 for small p (full nu over all residues)
for p in [3,5,7,17,31,43]:
    tot = sum(nu(p, r) for r in range(p))
    assert tot == D_[p]**2, (p, tot)
    s = sum(Fraction((D_[p]**2 - nu(p,r))*p, D_[p]**2*(p-1)) for r in range(p))
    assert s == p, (p, s)

# sanity: worst-prime minima from CONSTANTS 2.2
for p, want in [(3,"0.7500"),(7,"0.9074"),(17,"0.9297"),(5,"0.9375"),(257,"0.9412"),(31,"0.9507"),(43,"0.9507"),(683,"0.9559")]:
    mn = min(sigma(p, r) for r in range(p))
    print(f"min sigma_{p} = {float(mn):.4f}  (banked {want})")

# ---------- census members ----------
txt = open(f"{WS}/hunt_e9_second.log").read()
members = sorted(set(int(x) for x in re.findall(r"E9 MEMBER: m = (\d+)", txt)))
print("census size:", len(members), "min", members[0], "max", members[-1])
assert len(members) == 111
assert all(m % 65535 == 0 and m % 2 == 1 for m in members)
assert all(m % 65537 != 0 for m in members)

FERMAT = [3,5,17,257]
B_F = Fraction(1)
for p in FERMAT: B_F *= sigma(p, 0)
print("banked four-Fermat product B_F =", B_F, "=", float(B_F))
assert B_F == Fraction(20643525, 33554432)

# corrected joint Fermat factor
J_F = Fraction(1,16)
for p in FERMAT: J_F *= Fraction(p, p-1)
print("joint four-Fermat factor J_F =", J_F, "=", float(J_F))
assert J_F == Fraction(65535, 524288)
RATIO = B_F / J_F
print("ratio B_F/J_F =", RATIO, "=", float(RATIO))
assert RATIO == Fraction(315, 64)

# ---------- rung machinery (forced primes p | m) ----------
def rung_union_prob(ds):
    """P_t(exists p: t = d_p/2 mod d_p), events over t uniform mod lcm; exact inclusion-exclusion.
       ds: list of even orders d_p. Returns Fraction."""
    n = len(ds); total = Fraction(0)
    from itertools import combinations
    for k in range(1, n+1):
        for sub in combinations(ds, k):
            # compatibility: t = d/2 mod d for all d in sub
            ok = True
            # solve via CRT pairwise check
            for i in range(len(sub)):
                for j in range(i+1, len(sub)):
                    g = gcd(sub[i], sub[j])
                    if (sub[i]//2 - sub[j]//2) % g != 0: ok = False; break
                if not ok: break
            if ok:
                l = reduce(lambda a,b: a*b//gcd(a,b), sub)
                total += Fraction((-1)**(k+1), l)
    return total

# check Fermat rungs disjoint, union 15/16
assert rung_union_prob([2,4,8,16]) == Fraction(15,16)

def forced_block(m):
    return [p for p in S if m % p == 0]

def phi_joint(m):
    """exact joint forced factor over B(m)"""
    B = forced_block(m)
    f = Fraction(1)
    for p in B: f *= Fraction(p, p-1)
    ev = [D_[p] for p in B if D_[p] % 2 == 0]
    return f * (1 - rung_union_prob(ev)), B

# ---------- per-member exact product census + residuals ----------
rows = []
for m in members:
    sS = Fraction(2)
    for p in S: sS *= sigma(p, m % p)
    r_old = sS / (2*B_F)
    r_new = sS / (2*J_F)          # = r_old * 315/64
    phi, B = phi_joint(m)
    # banked forced product over the full block B(m)
    bank_forced = Fraction(1)
    for p in B: bank_forced *= sigma(p, 0)
    rows.append(dict(m=m, sS=sS, r_old=r_old, r_new=r_new, phi=phi, B=B, bank_forced=bank_forced))

import statistics
fs = [float(r["sS"]) for r in rows]
print(f"\ns_S over census: min {min(fs):.6f} median {statistics.median(fs):.6f} mean {sum(fs)/len(fs):.6f} max {max(fs):.6f}")
ro = [float(r["r_old"]) for r in rows]
print(f"OLD residuals s_S/(2*0.615225): min {min(ro):.4f} median {statistics.median(ro):.4f} max {max(ro):.4f}")
rn = [float(r["r_new"]) for r in rows]
print(f"NEW residuals s_S/(2*J_F):      min {min(rn):.4f} median {statistics.median(rn):.4f} max {max(rn):.4f}")
argmax = max(rows, key=lambda r: r["sS"])["m"]
print("argmax member:", argmax)

# extra forced primes beyond the Fermat four
print("\nmembers with extra in-S prime divisors (forced block beyond {3,5,17,257}):")
n_extra = 0
for r in rows:
    extra = [p for p in r["B"] if p not in FERMAT]
    if extra:
        n_extra += 1
        eo = [(p, D_[p], 'even' if D_[p]%2==0 else 'odd') for p in extra]
        print(f"  m={r['m']}: extra={eo}  Phi(m)={float(r['phi']):.9f}  Phi/J_F={float(r['phi']/J_F):.6f}  banked_forced={float(r['bank_forced']):.6f}")
print("count with extra forced primes:", n_extra, "/ 111")

# exact endpoints of new residual as rationals for the write-up
r_min = min(rows, key=lambda r: r["r_new"]); r_max = max(rows, key=lambda r: r["r_new"])
print("\nexact new-residual endpoints:")
print("  min at m=", r_min["m"], "value", float(r_min["r_new"]))
print("  max at m=", r_max["m"], "value", float(r_max["r_new"]))
print("315/64 =", 315/64)

# dump per-member table for the MC stage
import json
out = [{ "m": r["m"], "sS": float(r["sS"]), "r_old": float(r["r_old"]), "r_new": float(r["r_new"]),
         "phi": float(r["phi"]), "B": r["B"]} for r in rows]
json.dump(out, open("/private/tmp/claude-501/-Users-john-arc/b3ba2db7-c59e-4af1-861e-81f8e4888f7c/scratchpad/r3_members.json","w"), indent=0)
print("\nwrote r3_members.json")
