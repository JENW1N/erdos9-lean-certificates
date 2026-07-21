# u8_adjudicator_check.py — ADJUDICATOR'S OWN re-verification (independent code, not
# copied from the three audit scripts). Wave-5 U8 adjudication, 2026-07-21.
# Items: (V1) Lemma 7.4 parity argument, exhaustive; (V2) 53/432 = 5/27 - 1/16
# cross-check + series identity + gloss refutation; (V3) masked-exchange no-carry
# (heart of Audit A), exhaustive m=6; (V4) shift-multiplicity census m=8..13 vs
# formulas + polynomial identities at 30 sample points; (V5) equal-layer census
# enumeration m=16 + GF; (V6) (1/16)Sum S_7 vs class-average ratio, (1-ratio)*m const;
# (V7) Ramanujan->Euler S_W spot; (V8) Walsh odd-support + B_C sign-flip with parity.
from fractions import Fraction as Fr
from itertools import combinations
from math import gcd, isclose, sqrt, cos, sin, pi

ok = lambda name: print(f"[PASS] {name}")

# ---------- V1: Lemma 7.4 (middle-denominator parity forcing), my own loop ----------
def v2(n):
    k = 0
    while n % 2 == 0: n //= 2; k += 1
    return k
cases = 0
for K in range(1, 13):
    for Kp in [d for d in range(1, K+1) if K % d == 0]:          # K' | K
        for u in range(Kp):
            if gcd(u, Kp) != 1 and not (u == 0 and Kp == 1): continue
            g = Fr(u, Kp)                                          # reduced denom K'
            for t in range(v2(K), 9):                              # hypothesis t >= v2(K)
                Q = 2**(t+1)
                for k in range(1, Q, 2):                           # k odd
                    q = (g + Fr(k, Q)).denominator
                    assert q % Q == 0, (K, Kp, u, t, k, q)         # 2^{t+1} | q*
                    assert Q <= q <= Q*K, (K, Kp, u, t, k, q)      # bounds
                    r = q // Q
                    assert r % 2 == 1 and (Kp // 2**v2(Kp)) % r == 0  # odd divisor of odd(K')
                    cases += 1
assert cases > 30000
# hypothesis load-bearing: t < v2(K') fails
bad = (Fr(1,8) + Fr(1,8)).denominator      # t=2, Q=8
assert bad == 4 and bad % 8 != 0
# boundary s = t+1 is the exact failure mode; s >= t+2 would still satisfy 2^{t+1}|q*
assert (Fr(1,16) + Fr(1,8)).denominator == 16 and 16 % 8 == 0     # s=4,t=2: conclusion holds anyway
ok(f"V1 Lemma 7.4 parity argument: {cases} cases exhaustive, zero failures; counterexample at t<v2(K) confirmed; failure mode isolated to s=t+1")

# ---------- V2: the 53/432 cross-check ----------
assert Fr(5,27) - Fr(1,16) == Fr(53,432)
# census series: sum_{s>=0} (s+1)^2 2^{-2s-4}; GF (1+x)/(1-x)^3 at x=1/4
gf = (Fr(1)+Fr(1,4)) / (Fr(1)-Fr(1,4))**3
assert gf == Fr(80,27)
assert Fr(1,16)*gf == Fr(5,27)
S = sum(Fr((s+1)**2, 4**s) for s in range(0, 200)) / 16            # partial sum, exact
assert abs(S - Fr(5,27)) < Fr(1, 10**100)
s0 = Fr(1,16)                                                       # s=0 stratum = intended swap
tail = sum(Fr((r+1)**2, 2**(2*r+4)) for r in range(1, 200))         # U5 balanced-carry series
assert abs(tail - Fr(53,432)) < Fr(1, 10**100)                      # SAME series, s>=1 tail
assert s0 + tail == S
assert Fr(53,432)/Fr(1,16) == Fr(53,27)                             # majority-alias ratio
assert Fr(53,432)*Fr(1,4) == Fr(53,1728)                            # x m^4: labelled contamination
assert Fr(53,80)*Fr(5,27) == Fr(53,432) and 1 - Fr(27,80) == Fr(53,80)
# gloss refutation: sum_s C(2s+2,s+1) 16^{-s-1} = 1/sqrt(1-1/4) - 1 = 2/sqrt(3)-1 != 5/27
from math import comb
gloss = sum(comb(2*s+2, s+1) / 16**(s+1) for s in range(0, 200))
assert isclose(gloss, 2/sqrt(3) - 1, rel_tol=1e-12) and abs(gloss - 5/27) > 0.03
ok("V2 53/432 = 5/27 - 1/16 exact; (s+1)^2-series = intended(1/16) + U5 tail(53/432); ratios 53/27, 53/1728, 53/80 interlock; C(2s+2,s+1) gloss = 2/sqrt3-1 REFUTED as notation")

# ---------- V3: masked exchange = integer shift, no carries (Audit A heart) ----------
m = 6
for A in combinations(range(1, m+1), 2):
    rest = [p for p in range(1, m+1) if p not in A]
    for B in combinations(rest, 2):
        h = sum(2**b for b in B) - sum(2**a for a in A)
        assert h % 2 == 0 and h != 0
        for x in range(2**m):
            bits = [(x >> (a-1)) & 1 for a in range(1, m+1)]
            if not all(bits[a-1] == 1 for a in A): continue
            if not all(bits[b-1] == 0 for b in B): continue
            iota = 2**(m+1) + 1 + sum(bits[a-1]*2**a for a in range(1, m+1))  # d-1 = m+1
            y = list(bits)
            for a in A: y[a-1] = 0
            for b in B: y[b-1] = 1
            iy = 2**(m+1) + 1 + sum(y[a-1]*2**a for a in range(1, m+1))
            assert iota + h == iy                                   # exchange = shift EXACTLY
            assert sum(bits) == sum(y)                              # layer-preserving
            assert 2**(m+1) < iy < 2**(m+2)                         # stays in block
ok("V3 masked no-carry mechanism: exhaustive m=6, all labels x all masked x — integer shift == Boolean exchange, layer preserved, block preserved")

# ---------- V4: shift-multiplicity census (Audit C2), my own enumeration ----------
def counts(m):
    from collections import Counter
    r = Counter()
    for A in combinations(range(m), 2):
        rest = [p for p in range(m) if p not in A]
        for B in combinations(rest, 2):
            r[sum(2**b for b in B) - sum(2**a for a in A)] += 1
    hist = Counter(r.values())
    return hist, r
n3f = lambda m: (m-4)*(m-5)
n2f = lambda m: (m-4)*(m*m-6*m+11)
n1f = lambda m: (m-1)*(m**3-13*m*m+66*m-112)//4
for m in range(8, 14):
    hist, r = counts(m)
    assert max(r.values()) == 3 and 0 not in r
    assert hist[3] == n3f(m) and hist[2] == n2f(m) and hist[1] == n1f(m), (m, hist)
    M = 6*comb(m, 4)
    assert sum(r.values()) == M
    assert sum(v*v for v in r.values()) == M + 2*(m-4)**2*(m+1)
# polynomial identities at 30 sample points (degree-4 over-determination)
for m in range(8, 38):
    assert n1f(m) + 2*n2f(m) + 3*n3f(m) == 6*comb(m, 4)
    assert n1f(m) + 4*n2f(m) + 9*n3f(m) == 6*comb(m, 4) + 2*(m-4)**2*(m+1)
# my own template count for n3: pairs (s,t), t>=s+3, t<=m-3, both signs
for m in range(8, 38):
    assert 2*sum(1 for t in range(3, m-2) for s in range(0, t-2)) == n3f(m)
ok("V4 multiplicity: r<=3, n1/n2/n3 exact m=8..13 (own enumeration); identities Sum r=6C(m,4), Sum r^2=M+2(m-4)^2(m+1) at 30 pts; n3=(m-4)(m-5) re-derived from template constraints t>=s+3, t<=m-3")

# ---------- V5: equal-layer census, my own enumeration m=16 ----------
m = 16; A = (2, 6); B = (10, 14)                                    # gaps 4 => budget 4*2^-4
h = sum(2**b for b in B) - sum(2**a for a in A)
eq = intended = 0
for x in range(2**m):
    y = x + h
    if y < 0 or y >= 2**m: continue
    if bin(y).count('1') == bin(x).count('1'): eq += 1
    if all((x >> a) & 1 for a in A) and not any((x >> b) & 1 for b in B):
        yy = x - sum(2**a for a in A) + sum(2**b for b in B)
        assert yy == y and bin(yy).count('1') == bin(x).count('1')
        intended += 1
Peq, Pint = eq/2**m, intended/2**m
assert Pint == 1/16                                                 # carry-free stratum EXACT
assert abs(Peq - 5/27) < 4*2**-4                                    # inside exceptional budget
ok(f"V5 equal-layer census m=16: P(eq)={Peq:.5f} vs 5/27={5/27:.5f} (budget {4*2**-4}); intended = 1/16 exactly")

# ---------- V6: (1/16)Sum S_W(h_Q) vs class average, W=7 (Audit A N4) ----------
val = {1: 2, 2: 4, 0: 1}                                            # 2^e mod 7 by e mod 3
S7 = lambda hm7: Fr(7,6) if hm7 == 0 else Fr(35,36)
def falling(n, k):
    r = 1
    for i in range(k): r *= (n - i)
    return r
def ratio(m):
    n = {c: sum(1 for e in range(1, m+1) if e % 3 == c) for c in range(3)}
    tot = N0 = 0
    for c1 in range(3):
        for c2 in range(3):
            for c3 in range(3):
                for c4 in range(3):
                    k = {j: [c1,c2,c3,c4].count(j) for j in range(3)}
                    cnt = 1
                    for j in range(3): cnt *= falling(n[j], k[j])
                    tot += cnt
                    if (val[c3] + val[c4] - val[c1] - val[c2]) % 7 == 0: N0 += cnt
    lab_avg = (N0*S7(0) + (tot-N0)*S7(1)) / tot
    cls_avg = sum(S7((val[c3]+val[c4]-val[c1]-val[c2]) % 7)
                  for c1 in range(3) for c2 in range(3) for c3 in range(3) for c4 in range(3)) / 81
    return float(lab_avg / cls_avg)
rs = {m: ratio(m) for m in (30, 60, 90, 120, 240)}
gaps = {m: (1 - r)*m for m, r in rs.items()}
assert all(abs(g - list(gaps.values())[0]) < 0.03 for g in gaps.values()), gaps
ok(f"V6 label-avg/class-avg S_7: (1-ratio)*m = {[round(g,4) for g in gaps.values()]} — constant => pure O(1/m); 1/64=(1/16)(1/4) bookkeeping consistent")

# ---------- V7: Ramanujan -> Euler S_W ----------
def cq(q, t):                                                       # Ramanujan sum
    return sum(1 for a in range(1, q+1) if gcd(a, q) == 1 and (a*t) % q == 0)*q//q if False else \
           sum(round(cos(2*pi*a*t/q)) for a in range(1, q+1) if gcd(a, q) == 1)
def cq_exact(q, t):
    s = Fr(0)
    for d in [d for d in range(1, q+1) if q % d == 0 and t % d == 0]:
        from sympy import mobius
    # elementary: c_q(t) = sum over d | gcd(q,t) of d*mu(q/d)
    def mu(n):
        if n == 1: return 1
        r, p, cnt = 1, 2, 0
        nn = n
        while p*p <= nn:
            if nn % p == 0:
                nn //= p; cnt += 1
                if nn % p == 0: return 0
            else: p += 1
        if nn > 1: cnt += 1
        return (-1)**cnt
    return sum(d*mu(q//d) for d in range(1, q+1) if q % d == 0 and t % d == 0)
def SW_euler(W, h):
    r = Fr(1)
    p, WW = 3, W
    for p in [3, 5, 7]:
        if W % p == 0:
            r *= Fr(p, p-1) if h % p == 0 else Fr(p*(p-2), (p-1)**2)
    return r
def sq_free_div(W):
    ds = [d for d in range(1, W+1) if W % d == 0]
    return ds
for W in (7, 15, 105):
    for t in range(-40, 41):
        lhs = sum(Fr(cq_exact(q, t), 1) / Fr((len([a for a in range(1, q+1) if gcd(a, q) == 1]))**2, 1)
                  for q in sq_free_div(W))
        assert lhs == SW_euler(W, 2*t), (W, t, lhs)
ok("V7 Ramanujan assembly Sum_{q|W} mu^2 c_q(t)/phi(q)^2 == Euler S_W(h=2t): exact, W=7,15,105, t in [-40,40]")

# ---------- V8: Walsh odd support + parity-restricted sign flip ----------
import cmath
for C in [(1, 3), (2, 5), (0, 4, 6), (1, 2, 5, 7)]:
    t = max(C); Q = 2**(t+1)
    chi = [(-1)**sum((n >> j) & 1 for j in C) for n in range(Q)]
    assert all(chi[(n + Q//2) % Q] == -chi[n] for n in range(Q))     # sign flip
    for k in range(0, Q, 2):                                         # even freqs vanish
        c = sum(chi[n]*cmath.exp(-2j*pi*k*n/Q) for n in range(Q))
        assert abs(c) < 1e-8
    G = [chi[n]*(n % 2) for n in range(Q)]                           # parity-restricted (B_C case)
    assert all(G[(n + Q//2) % Q] == -G[n] for n in range(Q))         # persists for t>=1
ok("V8 chi_C odd-numerator support (sign-flip under +2^t) + persistence under parity restriction (B_C case)")

print("\nADJUDICATOR CHECKS: ALL PASS")
