#!/usr/bin/env python3
# FABLE_CENSUS_R3 — Task R3: re-run Cor C residuals with the corrected (joint) Fermat factor.
# Exact rational arithmetic throughout (fractions.Fraction); floats only for display.
#
# Objects:
#   S = {odd primes p <= 3000} (429 primes), d_p = ord_p(2), nu_p(r) = #{(u,v) in <2>^2 : u+v = r mod p}
#   sigma_p(r) = (1 - nu_p(r)/d_p^2) * p/(p-1)          [banked, CONSTANTS §2.1]
#   s_S(N) = 2 * prod_p sigma_p(N mod p)                 [banked product census]
#   Fermat block F = {3,5,17,257}:
#     banked  B_F = prod_{p in F} sigma_p(0)             = 20643525/33554432  = 0.615224778...
#     joint   J_F = (1/16) * prod_{p in F} p/(p-1)       = 65535/524288      = 0.124998093...
#     ratio   B_F / J_F = 315/64 = 4.921875 exactly
#   Corrected first-order census at the fingerprint class (all 111 members):
#     s_tilde(m) = 2 * J_F * prod_{p in S\F} sigma_p(m mod p) = s_S(m) * (64/315)
#   Residual readings:
#     r_nonF(m)  = s_S(m) / (2*B_F)      (non-Fermat product factor; UNCHANGED by the repair)
#     r_def(m)   = s_S(m) / (2*J_F)      (banked observable vs TRUE class-mean factor; the x4.9219 exhibit)
#
# Cross-correlation battery (second-order check that J_F is the whole leading correction):
#   (u,w) uniform on (Z/D)^2  =>  t := u-w and w are INDEPENDENT uniforms mod D.
#   At the fingerprint class (65535 | m), Fermat kill events depend on t ONLY:
#     survival_F(t) <=> 16 | t   (v2-rungs t=2^{k-1} mod 2^k for p_k = 3,5,17,257), P = 1/16.
#   For p in S\F at class c = m mod p: kill(t,w) <=> p | c - 2^w(1+2^t):
#     if p | 1+2^t : kill <=> p | c ; else kill <=> 2^w = c(1+2^t)^{-1} in <2> (0 or 1 residues mod d_p).
#   E[surv_p | t] computable exactly; c_p := E[1_F * surv_p] / (E[1_F] E[surv_p]) over t mod lcm(16,d_p).
#   Second-order (pairwise-exact, cond.-indep. beyond pairs) census: s2(m) = s_tilde(m) * prod_p c_p(m).

import re, sys
from fractions import Fraction
from math import gcd, log10

WS = "/Users/john/Documents/Erdos Problems Attempt"

def primes_upto(n):
    sieve = bytearray([1])*(n+1); sieve[0:2] = b'\x00\x00'
    for i in range(2, int(n**0.5)+1):
        if sieve[i]: sieve[i*i::i] = b'\x00'*len(sieve[i*i::i])
    return [i for i in range(2, n+1) if sieve[i]]

def ord2(p):
    d, v = 1, 2 % p
    while v != 1:
        v = (v*2) % p; d += 1
    return d

# ---------- census members ----------
members = []
for line in open(f"{WS}/hunt_e9_second.log"):
    mo = re.match(r"\*\*\* E9 MEMBER: m = (\d+)", line)
    if mo: members.append(int(mo.group(1)))
members = sorted(set(members))
assert len(members) == 111, len(members)
assert all(m % 2 == 1 and m % 65535 == 0 and m % 65537 != 0 for m in members)
print(f"census: {len(members)} members, min {min(members)}, max {max(members)}")

# ---------- per-prime data ----------
S = [p for p in primes_upto(3000) if p > 2]
assert len(S) == 429
FERMAT = [3, 5, 17, 257]

pdata = {}
for p in S:
    d = ord2(p)
    orbit = []
    v = 1
    for _ in range(d):
        orbit.append(v); v = (v*2) % p
    nu = [0]*p
    for x in orbit:
        for y in orbit:
            nu[(x+y) % p] += 1
    assert sum(nu) == d*d
    sig = [ (1 - Fraction(nu[r], d*d)) * Fraction(p, p-1) for r in range(p) ]
    # E_r[sigma_p] = 1 exactly
    assert sum(sig) == p, p
    pdata[p] = (d, orbit, nu, sig)

# ---------- exact block constants ----------
B_F = Fraction(1)
for p in FERMAT:
    B_F *= pdata[p][3][0]
J_F = Fraction(1, 16)
for p in FERMAT:
    J_F *= Fraction(p, p-1)
ratio = B_F / J_F
print(f"banked Fermat factor  B_F = {B_F} = {float(B_F):.9f}")
print(f"joint  Fermat factor  J_F = {J_F} = {float(J_F):.9f}")
print(f"ratio B_F/J_F = {ratio} = {float(ratio)}")
assert B_F == Fraction(20643525, 33554432)
assert J_F == Fraction(65535, 524288)
assert ratio == Fraction(315, 64)

# sanity: enumerate the joint Fermat orbit directly (D_F = 16), fingerprint class c=0 mod each p
surv = 0
for t in range(16):
    if all(( (1 + pow(2, t, p)) % p ) != 0 for p in FERMAT):
        # kill at class 0 <=> p | 2^u + 2^w = 2^w(1+2^t); since 2^w a unit: p | 1+2^t
        surv += 1
assert Fraction(surv, 16) == Fraction(1, 16), surv   # exactly one surviving t-class mod 16 (t=0)
print("Fermat joint-orbit enumeration (D_F=16): survival prob = 1/16 exactly  [OK]")

# ---------- per-member banked census + residual readings ----------
rows = []
for m in members:
    sS = Fraction(2)
    nonF = Fraction(1)
    for p in S:
        s = pdata[p][3][m % p]
        sS *= s
        if p not in FERMAT:
            nonF *= s
    r_nonF = sS / (2*B_F)          # == nonF exactly
    assert r_nonF == nonF
    r_def  = sS / (2*J_F)          # = r_nonF * 315/64... wait: sS/(2 J_F) = B_F/J_F * nonF
    assert r_def == nonF * ratio
    s_tilde = 2 * J_F * nonF       # corrected first-order census value = sS * 64/315
    assert s_tilde == sS * Fraction(64, 315)
    rows.append((m, sS, nonF, r_def, s_tilde))

def stats(vals):
    v = sorted(vals)
    n = len(v)
    med = v[n//2] if n % 2 == 1 else (v[n//2-1]+v[n//2])/2
    return float(v[0]), float(med), float(sum(v)/n), float(v[-1])

sS_v    = [r[1] for r in rows]
nonF_v  = [r[2] for r in rows]
rdef_v  = [r[3] for r in rows]
stld_v  = [r[4] for r in rows]

print("\n--- banked product census s_S (cross-check vs E9-CONC App. A) ---")
print("min %.6f  median %.6f  mean %.6f  max %.6f" % stats(sS_v))
print("--- non-Fermat residual r_nonF = s_S/(2*B_F)  [UNCHANGED by repair] ---")
print("min %.4f  median %.4f  mean %.4f  max %.4f" % stats(nonF_v))
print("--- defect-exhibit residual r_def = s_S/(2*J_F)  [banked observable vs TRUE factor] ---")
print("min %.4f  median %.4f  mean %.4f  max %.4f" % stats(rdef_v))
print("--- corrected first-order census s_tilde = (64/315)*s_S ---")
print("min %.6f  median %.6f  mean %.6f  max %.6f" % stats(stld_v))
am = max(rows, key=lambda r: r[1])
print(f"argmax member (banked): {am[0]}  s_S = {float(am[1]):.6f}  s_tilde = {float(am[4]):.6f}")

# ---------- pairwise Fermat x p cross-correlation, exact ----------
# c_p(m) = E[1_F * surv_p] / (E[1_F] * E[surv_p]); enumerate t mod lcm(16, d_p), w-average exact.
def lcm(a, b): return a*b // gcd(a, b)

print("\n--- pairwise cross-correlation battery (exact; per member aggregate) ---")
agg = []
worst_primes = {}
for (m, sS, nonF, rdef, stld) in rows:
    prod_cp = Fraction(1)
    for p in S:
        if p in FERMAT: continue
        d, orbit, nu, sig = pdata[p]
        c = m % p
        Dl = lcm(16, d)
        orbset = set(orbit)
        # E_w[surv | t] has denominator d; sum over t of exact fractions
        sum_all = Fraction(0)   # E[surv_p] * Dl
        sum_F   = Fraction(0)   # E[1_F * surv_p] * Dl
        for t in range(Dl):
            val = (1 + pow(2, t % d, p)) % p
            if val == 0:
                surv_t = Fraction(0) if c == 0 else Fraction(1)
            else:
                target = (c * pow(val, p-2, p)) % p
                surv_t = 1 - Fraction(1, d) if target in orbset else Fraction(1)
            sum_all += surv_t
            if t % 16 == 0:
                sum_F += surv_t
        E_all = sum_all / Dl
        E_F   = sum_F / Dl          # E[1_F * surv_p]
        # marginal cross-check vs nu_p: E[surv_p] must equal 1 - nu_p(c)/d^2
        assert E_all == 1 - Fraction(nu[c], d*d), (p, c)
        cp = E_F / (Fraction(1,16) * E_all)
        prod_cp *= cp
        if cp != 1:
            key = p
            worst_primes[key] = max(worst_primes.get(key, 0.0), abs(float(cp) - 1.0))
    agg.append((m, prod_cp))

pc = [float(a[1]) for a in agg]
print("prod_p c_p(m): min %.6f  median %.6f  max %.6f" % (min(pc), sorted(pc)[len(pc)//2], max(pc)))
dev = [abs(x-1) for x in pc]
print("max |prod c_p - 1| over census = %.6f" % max(dev))
wp = sorted(worst_primes.items(), key=lambda kv: -kv[1])[:12]
print("primes with largest pairwise coupling |c_p-1| (any member):")
for p, v in wp:
    print(f"  p={p:5d}  d_p={pdata[p][0]:5d}  max|c_p-1|={v:.6g}")

# second-order corrected census
s2_v = [float(rows[i][4] * agg[i][1]) for i in range(111)]
print("--- second-order census s2 = s_tilde * prod c_p ---")
print("min %.6f  median %.6f  mean %.6f  max %.6f" % (min(s2_v), sorted(s2_v)[55], sum(s2_v)/111, max(s2_v)))

# ---------- corrected Cor C(v) margins ----------
walls = {"PROVED 27.444": 27.444, "measured 7.927": 7.927, "parity-dream 2.933": 2.933}
mx = max(stld_v)
print("\n--- corrected Cor C(v) margins (max corrected census %.6f) ---" % mx)
for k, w in walls.items():
    print(f"  wall {k}: margin x{w/mx:.1f}  (banked margin was x{w/max(sS_v):.2f})")

# full per-member table to file
with open("census_r3_table.txt", "w") as f:
    f.write("m, s_S(banked), r_nonF, r_def(=s_S/2J_F), s_tilde(corrected), prod_c_p, s2\n")
    for i, (m, sS, nonF, rdef, stld) in enumerate(rows):
        f.write("%d, %.6f, %.4f, %.4f, %.6f, %.6f, %.6f\n" %
                (m, float(sS), float(nonF), float(rdef), float(stld), pc[i], s2_v[i]))
print("\nper-member table -> census_r3_table.txt")
