#!/usr/bin/env python3
# R3 — Monte Carlo estimate of the TRUE full-S joint census s_S^joint(m) for the 111 members.
# s_S^joint(m) = 2 * prod_{p in S} p/(p-1) * P_{(w,t) mod D}( no p in S divides m - 2^w - 2^{w+t} )
#             = 2 * Phi(m) * R_joint(m),  R_joint(m) = prod_{p not in B(m)} p/(p-1) * Q(m),
# Q(m) = P(no unforced kill | no forced rung kill)  -- estimated by MC (binary, early-exit).
# Exact objects (Phi, product residual R_prod) recomputed here independently.
import re, random, statistics, json
from fractions import Fraction
from math import gcd
from functools import reduce
from itertools import combinations

random.seed(20260718)
WS = "/Users/john/Documents/Erdos Problems Attempt"

def sieve(n):
    s = bytearray([1])*(n+1); s[0:2] = b'\x00\x00'
    for i in range(2, int(n**0.5)+1):
        if s[i]: s[i*i::i] = b'\x00'*len(s[i*i::i])
    return [i for i in range(2, n+1) if s[i]]
S = [p for p in sieve(3000) if p % 2 == 1]

def ord2(p):
    d = 1; v = 2 % p
    while v != 1: v = (v*2) % p; d += 1
    return d
D_ = {p: ord2(p) for p in S}
T2 = {}
for p in S:
    d = D_[p]; tbl = [0]*d; v = 1
    for k in range(d): tbl[k] = v; v = (v*2)%p
    T2[p] = tbl
ORB = {p: frozenset(T2[p]) for p in S}
DLCM = reduce(lambda a,b: a*b//gcd(a,b), (D_[p] for p in S))
print("bits of D =", DLCM.bit_length())

def nu(p, r):
    ob = ORB[p]; return sum(1 for u in T2[p] if (r-u) % p in ob)

def sigma(p, r):
    d = D_[p]; return Fraction((d*d - nu(p,r%p))*p, d*d*(p-1))

def rung_union_prob(ds):
    n = len(ds); total = Fraction(0)
    for k in range(1, n+1):
        for sub in combinations(ds, k):
            ok = True
            for i in range(len(sub)):
                for j in range(i+1, len(sub)):
                    g = gcd(sub[i], sub[j])
                    if (sub[i]//2 - sub[j]//2) % g != 0: ok = False; break
                if not ok: break
            if ok:
                l = reduce(lambda a,b: a*b//gcd(a,b), sub)
                total += Fraction((-1)**(k+1), l)
    return total

members = sorted(set(int(x) for x in re.findall(r"E9 MEMBER: m = (\d+)", open(f"{WS}/hunt_e9_second.log").read())))
assert len(members) == 111

NACC = 4000   # accepted samples per member
results = []
for mi, m in enumerate(members):
    B = [p for p in S if m % p == 0]
    Bset = set(B)
    ev = [D_[p] for p in B if D_[p] % 2 == 0]
    Pforce = 1 - rung_union_prob(ev)          # exact
    phi = Fraction(1)
    for p in B: phi *= Fraction(p, p-1)
    phi *= Pforce
    # unforced primes ordered by kill prob nu_p(m)/d^2 desc for early exit
    unf = [p for p in S if p not in Bset]
    mmod = {p: m % p for p in unf}
    kp = sorted(unf, key=lambda p: -nu(p, mmod[p])/ (D_[p]**2))
    kdat = [(p, D_[p], T2[p], mmod[p]) for p in kp]
    evhalf = [(d, d//2) for d in ev]
    # exact product residual over unforced primes
    Rprod = Fraction(1)
    for p in unf: Rprod *= sigma(p, mmod[p])
    ppb = Fraction(1)
    for p in unf: ppb *= Fraction(p, p-1)
    acc = 0; surv = 0
    while acc < NACC:
        t = random.randrange(DLCM)
        bad = False
        for d, h in evhalf:
            if t % d == h: bad = True; break
        if bad: continue
        acc += 1
        w = random.randrange(DLCM)
        ok = True
        for p, d, tbl, mm in kdat:
            if (tbl[w % d] + tbl[(w + t) % d]) % p == mm:
                ok = False; break
        if ok: surv += 1
    Q = surv / NACC
    se = (Q*(1-Q)/NACC)**0.5
    Rjoint = float(ppb) * Q
    Rjoint_se = float(ppb) * se
    sjoint = 2 * float(phi) * Rjoint
    results.append(dict(m=m, phi=float(phi), Q=Q, Q_se=se, Rjoint=Rjoint, Rjoint_se=Rjoint_se,
                        Rprod=float(Rprod), ratio=Rjoint/float(Rprod), sjoint=sjoint))
    if mi % 10 == 0:
        print(f"[{mi+1}/111] m={m} Q={Q:.4f}±{se:.4f} Rjoint={Rjoint:.4f} Rprod={float(Rprod):.4f} ratio={Rjoint/float(Rprod):.4f} sjoint={sjoint:.4f}", flush=True)

ratios = [r["ratio"] for r in results]
rj = [r["Rjoint"] for r in results]
sj = [r["sjoint"] for r in results]
print("\n=== SUMMARY (MC, N=%d accepted/member) ===" % NACC)
print(f"R_joint/R_prod ratio: min {min(ratios):.4f} median {statistics.median(ratios):.4f} mean {sum(ratios)/len(ratios):.4f} max {max(ratios):.4f}")
print(f"R_joint: min {min(rj):.4f} median {statistics.median(rj):.4f} max {max(rj):.4f}")
print(f"s_joint: min {min(sj):.4f} median {statistics.median(sj):.4f} mean {sum(sj)/len(sj):.4f} max {max(sj):.4f}")
pool_se = (sum(r["Q_se"]**2/ r["Q"]**2 for r in results)**0.5)/len(results)  # rough pooled rel SE of mean ratio
print(f"typical per-member rel SE ≈ {statistics.median(r['Q_se']/max(r['Q'],1e-9) for r in results):.4f}; pooled mean rel SE ≈ {pool_se:.5f}")
json.dump(results, open("/private/tmp/claude-501/-Users-john-arc/b3ba2db7-c59e-4af1-861e-81f8e4888f7c/scratchpad/r3_joint_mc.json","w"), indent=0)
print("wrote r3_joint_mc.json")
