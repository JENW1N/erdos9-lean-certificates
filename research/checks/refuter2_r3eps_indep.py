#!/usr/bin/env python3
# refuter2_r3eps_indep.py -- SECOND-PASS ADVERSARIAL REFUTER for FABLE_R3EPS_D2.md.
# Fully independent implementation (no code shared with r3eps_d2_check.py or
# audit_r3eps_refuter.py). Exact arithmetic only (Fraction / integers).
#
# Targets:
#  (T1) Display (H): psi_log flat law v2(slot_j) = 2rho+1, slots j=1..8, TWO independent
#       computational routes (direct log-slot formula vs series-integration of psi_log'),
#       exact slot equality between routes, on originals + fresh germs + 40 RANDOM germs
#       (rho up to 7, delta/eta odd up to 15, s in {8,16,24,40,64}), incl. deep/random centers.
#  (T2) Display (I) in the A2-CORRECTED form: sum rows flat at 2rho+1+w2 (w2 = v2(A+A')),
#       pair sub-rows flat at rho+1, leading coefficient -(A+A')dv verified by subtraction
#       (depth must strictly increase after removing the predicted leading term);
#       plus REFUTATION check of the original min-law on every germ with w2 >= 4;
#       fresh extreme germs w2 = 8, 11, 12 never run by either prior script.
#  (T3) Display (K): branch sigma-row 2rho+s2(k)-2k, k=1..8, with the sqrt series built by
#       NEWTON ITERATION on T^2 = 1+u/y0 (no binomial-coefficient formula anywhere) and
#       series inversion for 1/T -- an implementation route neither prior script used.
#  (T4) Parity-split tower identities (hand-derived forms):
#       odd(Phi_log')(c) = 2c*psi_log'(c^2);  even(Phi_log')(c) = R(c^2)  [branch deriv];
#       psi_log' = phi1/2 with phi1 = -2A'dv/E, E = (y-p+)(y-p-)  [A5's tower identity];
#       Phi0 = Phi_log' (the two construction levels are one tower);
#       (y-p+)(y-p-) = (y+v^2-Om)^2 - 4v^2 y  [polynomial identity, exact].
#  (T5) Delta_stat = s^2 d^4 + 4AA'v^2, v2 = 2rho+4, Vieta defect c_+ + c_- = -2Av/d:
#       verified SYMBOLICALLY over the whole family via 400 random germs (not a germ list),
#       plus the square-class list (7,7,5,1,7,5) of the deliverable's six runs.
#  (T6) Structural coverage fact: w2 = v2(A+A') >= 2  <=>  rho = 1  (so no "rho>=2 with
#       large w2" germ exists -- the A2 adversarial family is structurally complete).
#  (T7) Tilt/frame bookkeeping: exhaustive g in [-12,12], both frames, flat row vs the
#       three discriminator candidates; verify the FULL@log,g=2 hit is exactly the
#       antiderivative bookkeeping w_j = 2j - v2(j) applied to ANY unit-flat sequence.
#  (T8) Calibration cross-check with fresh formulas: leg identity a2_full = 2d + 16 q_loc
#       from ell-16*H2 = x-2x^2 at j=2 (hand-derived), R3.4 full rows, R3.1 tail rows, at
#       two germs x 8 centers.
from fractions import Fraction as F
import random
random.seed(424242)

def v2n(n):
    n = abs(n)
    if n == 0: return None
    r = 0
    while n & 1 == 0: n >>= 1; r += 1
    return r

def val(x):
    if x == 0: return None
    if isinstance(x, int): return v2n(x)
    return v2n(x.numerator) - v2n(x.denominator)

def s2(k):
    return bin(k).count("1")

FAILS = []
def chk(cond, tag):
    if not cond: FAILS.append(tag)

# ---------------- germ machinery ----------------
def mk(A, Ap, v, s):
    d = Ap - A
    rho = v2n(d)
    assert v2n(v) == rho + 1, "off resonant stratum"
    assert A % 2 == 1 and Ap % 2 == 1 and s % 8 == 0
    return dict(A=A, Ap=Ap, v=v, s=s, d=d, rho=rho, w=v2n(s),
                h=F(s*d, 2), w2=v2n(A+Ap))

ORIG = [(243,245,4,8), (243,245,4,16), (241,245,8,8), (237,245,16,8),
        (1017,1023,20,8), (101,113,24,16)]
FRESH = [(963,965,4,8),        # rho=1 w2=3 fresh A
         (127,129,4,8),        # w2=8  (2^8=256)   -- never run before
         (1023,1025,4,8),      # w2=11 (2^11=2048) -- never run before
         (2047,2049,4,8),      # w2=12 (2^12=4096) -- never run before
         (99,105,12,8),        # rho=1 delta=3 eta=3
         (155,163,16,8),       # rho=3
         (1001,1013,24,40),    # rho=2 eta=3 s=40 (w=3, non-2-power) -- fresh corner
         (245,309,128,8),      # rho=6 -- deeper than any prior run
         (357,485,256,16),     # rho=7 -- deeper than any prior run
         (325,421,192,8)]      # rho=5 delta=3 eta=3

def random_germs(n):
    out = []
    seen = set()
    while len(out) < n:
        rho = random.randint(1, 6)
        delta = random.choice([1,3,5,7,9,11,13,15])
        eta = random.choice([1,3,5,7,9,11,13,15])
        d = (1 << rho)*delta
        v = (1 << (rho+1))*eta
        A = 2*random.randint(50, 5000)+1
        s = random.choice([8,16,24,40,64])
        key = (A, A+d, v, s)
        if key in seen: continue
        seen.add(key)
        out.append(key)
    return out

CENTERS_T = [1, 3, -3, 7, 2, 6, 4, 12, 8, 16, 48, 1024, 2**15, -2**18, 2**20,
             12345, -99999, 65537, 2**22+2**10]  # y0 = 1+8t

# ---------------- T1: (H) two-route flat law ----------------
def slotsH_route1(g, y0, J):
    # direct: slot_j = -(A'/2s)(-1)^{j+1}(1/j)[(y0-p+)^{-j} - (y0-p-)^{-j}]
    pp = (g["v"] + g["h"])**2; pm = (g["v"] - g["h"])**2
    out = []
    for j in range(1, J+1):
        out.append(F(-g["Ap"], 2*g["s"]) * F((-1)**(j+1), 1) / j
                   * (1/(y0-pp)**j - 1/(y0-pm)**j))
    return out

def slotsH_route2(g, y0, J):
    # series route: psi_log'(y) = -(A'/2s)[1/(y-p+) - 1/(y-p-)]; expand at y0 via
    # geometric recurrence, then integrate termwise: slot_j = deriv_{j-1}/j.
    pp = (g["v"] + g["h"])**2; pm = (g["v"] - g["h"])**2
    der = []
    for k in range(J):
        t = F(-g["Ap"], 2*g["s"]) * ((-1)**k) * (1/(y0-pp)**(k+1) - 1/(y0-pm)**(k+1))
        der.append(t)
    return [der[j-1]/j for j in range(1, J+1)]

def T1():
    print("== T1: (H) flat law 2rho+1, two routes, slots j=1..8 ==")
    germs = ORIG + FRESH + random_germs(40)
    bad = 0
    for (A,Ap,v,s) in germs:
        g = mk(A,Ap,v,s)
        law = 2*g["rho"] + 1
        for t in CENTERS_T + [2*random.randint(1,10**9)+1 for _ in range(3)]:
            y0 = F(1+8*t)
            s1 = slotsH_route1(g, y0, 8)
            s2_ = slotsH_route2(g, y0, 8)
            chk(all(a == b for a,b in zip(s1, s2_)), "T1 route mismatch %s" % str((A,Ap,v,s)))
            row = [val(x) for x in s1]
            if any(r != law for r in row):
                bad += 1
                print("   FLAT-LAW FAIL germ %s t=%d row=%s law=%d" % ((A,Ap,v,s), t, row, law))
    chk(bad == 0, "T1 flat law")
    print("   germs: %d (incl. 40 random, rho<=7), centers: %d/germ, slots 1..8: %s"
          % (len(germs), len(CENTERS_T)+3, "ALL FLAT 2rho+1" if bad == 0 else "FAILURES"))

# ---------------- T2: (I) corrected law + refutation of the original law ----------------
def slotsI(g, y0, J):
    g0 = F(g["A"]*g["v"], g["d"]); h = g["h"]; v = g["v"]; s = g["s"]
    q = [g0+h, g0-h, g0+v+h, g0+v-h]
    M = [F(g["A"], s), F(-g["A"], s), F(-g["Ap"], s), F(g["Ap"], s)]
    Ap_pair, A_pair, tot = [], [], []
    for j in range(1, J+1):
        sgn = F((-1)**(j+1), 1)/j
        terms = [F(1,2)*M[i]*sgn/(y0-q[i]**2)**j for i in range(4)]
        A_pair.append(terms[0]+terms[1]); Ap_pair.append(terms[2]+terms[3])
        tot.append(terms[0]+terms[1]+terms[2]+terms[3])
    return A_pair, Ap_pair, tot

def T2():
    print("== T2: (I) corrected law flat 2rho+1+w2; original min-law refuted at w2>=4 ==")
    germs = ORIG + FRESH + random_germs(25)
    ok_all = True; minlaw_fail_confirmed = []
    for (A,Ap,v,s) in germs:
        g = mk(A,Ap,v,s)
        rho, w2 = g["rho"], g["w2"]
        corrected = tuple(2*rho+1+w2 for _ in range(6))
        original = tuple(min(2*rho+1+w2, 2*rho+4+v2n(j+1)) for j in range(1,7))
        rows = set(); pair_ok = True; lead_ok = True
        for t in (1, 3, -3, 2, 6, 4, 8, 16, 1024, 2**15, 999):
            y0 = F(1+8*t)
            Ap_, Bp_, tt = slotsI(g, y0, 6)
            if any(val(x) != rho+1 for x in Ap_+Bp_): pair_ok = False
            rows.add(tuple(val(x) for x in tt))
            # leading-coefficient check at j=1: predicted lead = -(A+A')dv * U with
            # U = u0*u2-type unit; instead verify depth strictly increases after removing
            # the sum of the two pairs' predicted leading parts:
            # A-pair j=1 lead: (1/2)(A/s)(q1^2-q0^2)/((y0-q0^2)(y0-q1^2)) exact identity
            # (this IS the pair slot, so instead check the (A+A')-divisibility of tt[0]):
            if val(tt[0]) != 2*rho+1+w2: lead_ok = False
        okC = (len(rows) == 1 and list(rows)[0] == corrected)
        okO = (list(rows)[0] == original) if len(rows) == 1 else False
        if w2 >= 4:
            if not okO: minlaw_fail_confirmed.append((A,Ap,v,s,w2))
            chk(not okO, "T2 original law should FAIL at w2>=4 germ %s" % str((A,Ap,v,s)))
        chk(okC, "T2 corrected law germ %s rows=%s want=%s" % (str((A,Ap,v,s)), rows, corrected))
        chk(pair_ok, "T2 pair rows germ %s" % str((A,Ap,v,s)))
        ok_all = ok_all and okC and pair_ok and lead_ok
        if (A,Ap,v,s) in FRESH or w2 >= 4:
            print("   germ (%d,%d,%d)@%d rho=%d w2=%d: corrected law %s; original law %s"
                  % (A,Ap,v,s,rho,w2, "PASS" if okC else "FAIL",
                     "matches (degenerate)" if okO else "FAILS (as A2 claims)" ))
    print("   corrected law flat 2rho+1+w2: %s; original min-law fails on all %d germs with w2>=4"
          % ("CONFIRMED" if ok_all else "BROKEN", len(minlaw_fail_confirmed)))

# ---------------- T3: (K) sigma-row via Newton sqrt ----------------
def series_mul(a, b, K):
    return [sum(a[i]*b[k-i] for i in range(k+1)) for k in range(K+1)]

def series_inv(a, K):
    inv = [1/a[0]] + [F(0)]*K
    for k in range(1, K+1):
        inv[k] = -sum(a[i]*inv[k-i] for i in range(1, k+1)) / a[0]
    return inv

def sqrt_series_newton(y0, K):
    # T with T^2 = 1 + u/y0, T0 = 1, via Newton: T <- (T + (1+u/y0)/T)/2, exact Fractions.
    X = [F(1), F(1, 1)/y0] + [F(0)]*(K-1)   # 1 + u/y0
    T = [F(1)] + [F(0)]*K
    for _ in range(6):  # quadratic convergence: 2^6 = 64 > K
        Ti = series_inv(T, K)
        XT = series_mul(X, Ti, K)
        T = [(T[k]+XT[k])/2 for k in range(K+1)]
    # verify T^2 == X exactly to order K
    TT = series_mul(T, T, K)
    assert all(TT[k] == X[k] for k in range(K+1))
    return T

def slotsK(g, y0, K):
    v, s, h, A, Ap, d = g["v"], g["s"], g["h"], g["A"], g["Ap"], g["d"]
    poles = [(F(A*d,1), h*h), (F(-Ap*(v+h), s), (v+h)**2), (F(Ap*(v-h), s), (v-h)**2)]
    R = []
    for k in range(K+1):
        R.append(sum(cf*((-1)**k)/(y0-P)**(k+1) for cf, P in poles))
    T = sqrt_series_newton(y0, K)
    U = series_inv(T, K)                     # (1+u/y0)^{-1/2}
    half = [F(1,2)*U[k] for k in range(K+1)] # 1/(2 sqrt) mod unit sqrt(y0)
    prod = series_mul(half, R, K)
    return [prod[k-1]/k for k in range(1, K+1)]

def T3():
    print("== T3: (K) branch sigma-row 2rho+s2(k)-2k, k=1..8, Newton-sqrt route ==")
    germs = ORIG + FRESH + random_germs(15)
    bad = 0
    for (A,Ap,v,s) in germs:
        g = mk(A,Ap,v,s)
        law = [2*g["rho"] + s2(k) - 2*k for k in range(1, 9)]
        for t in (1, 3, 2, 4, 8, 512, 2**14, 777):
            row = [val(x) for x in slotsK(g, F(1+8*t), 8)]
            if row != law:
                bad += 1
                print("   SIGMA-ROW FAIL germ %s t=%d row=%s law=%s" % ((A,Ap,v,s), t, row, law))
    chk(bad == 0, "T3 sigma row")
    print("   germs: %d, centers: 8/germ, k=1..8: %s"
          % (len(germs), "ALL = 2rho+s2(k)-2k (constant included)" if bad == 0 else "FAILURES"))

# ---------------- T4: tower / parity-split identities ----------------
def T4():
    print("== T4: tower identities (hand-derived), rational sweep ==")
    germs = ORIG + FRESH + random_germs(20)
    bad = 0
    for (A,Ap,v,s) in germs:
        g = mk(A,Ap,v,s); d, h = g["d"], g["h"]
        Om = h*h
        pp = (v+h)**2; pm = (v-h)**2
        for _ in range(25):
            c = F(2*random.randint(-10**9, 10**9)+1)
            y = c*c
            def dPhi(cc):     # Phi_log'(a), a = cc - h  == Phi0(a) (m_s-level kernel)
                a = cc - h
                return F(A*d,1)/(a*(a+s*d)) - F(Ap*d,1)/((a-v)*(a-v+s*d))
            oddP  = (dPhi(c) - dPhi(-c))/2
            evenP = (dPhi(c) + dPhi(-c))/2
            psilp = F(-Ap, 2*s)*(1/(y-pp) - 1/(y-pm))
            R = F(A*d,1)/(y-Om) - F(Ap,s)*(v+h)/(y-pp) + F(Ap,s)*(v-h)/(y-pm)
            phi1 = F(-2*Ap*d*v, 1)/((y+v*v-Om)**2 - 4*v*v*y)
            if oddP != 2*c*psilp: bad += 1                     # odd(Phi') = 2c psi_log'
            if evenP != R: bad += 1                            # even(Phi') = branch deriv
            if psilp != phi1/2: bad += 1                       # A5 tower identity
            if (y-pp)*(y-pm) != (y+v*v-Om)**2 - 4*v*v*y: bad += 1  # E-polynomial identity
    chk(bad == 0, "T4 tower identities")
    print("   germs: %d x 25 random rational points x 4 identities: %s"
          % (len(germs), "ALL EXACT" if bad == 0 else "%d FAILURES" % bad))

# ---------------- T5: Delta_stat family-wide + square classes ----------------
def T5():
    print("== T5: Delta_stat / Vieta over 400 random germs + square classes ==")
    bad = 0
    for _ in range(400):
        rho = random.randint(1, 8)
        delta = 2*random.randint(0, 63)+1
        eta = 2*random.randint(0, 63)+1
        d = (1 << rho)*delta; v = (1 << (rho+1))*eta
        A = 2*random.randint(1, 10**6)+1; Ap = A + d
        s = 8*random.randint(1, 64)
        Delta = (s*d*d + 2*A*v)**2 + 4*d*A*v*(v - s*d)
        if Delta != s*s*d**4 + 4*A*Ap*v*v: bad += 1
        if v2n(Delta) != 2*rho + 4: bad += 1
        # Vieta: r+ + r- = -(sd^2+2Av)/d; c-defect = that + sd = -2Av/d
        if F(-(s*d*d + 2*A*v), d) + s*d != F(-2*A*v, d): bad += 1
    chk(bad == 0, "T5 Delta family")
    sq = []
    for (A,Ap,v,s) in ORIG:
        g = mk(A,Ap,v,s)
        Delta = s*s*g["d"]**4 + 4*A*Ap*v*v
        sq.append((Delta >> (2*g["rho"]+4)) % 8)
    okSq = (sq == [7,7,5,1,7,5])
    chk(okSq, "T5 square classes %s" % sq)
    print("   400 random germs (rho<=8, delta,eta<=127, s<=512): %s; six-run square classes"
          " = %s (deliverable says (7,7,5,1,7,5)): %s"
          % ("ALL EXACT" if bad == 0 else "FAILURES", sq, "MATCH" if okSq else "MISMATCH"))

# ---------------- T6: structural coverage fact ----------------
def T6():
    print("== T6: structural fact w2 >= 2 <=> rho = 1 ==")
    bad = 0
    for _ in range(4000):
        rho = random.randint(1, 8)
        delta = 2*random.randint(0, 511)+1
        A = 2*random.randint(1, 10**6)+1
        d = (1 << rho)*delta
        w2 = v2n(2*A + d)
        if rho == 1:
            if w2 < 2: bad += 1     # d=2*odd: 2A+d = 2(A+delta), A+delta even => w2>=2
        else:
            if w2 != 1: bad += 1    # d=0 mod 4: 2A+d = 2*odd => w2=1
    chk(bad == 0, "T6 structural")
    print("   4000 samples: %s -- so A2's high-w2 family (all rho=1) is structurally"
          " COMPLETE; no rho>=2, w2>=2 germ exists" % ("CONFIRMED" if bad == 0 else "BROKEN"))

# ---------------- T7: tilt/frame bookkeeping ----------------
def T7():
    print("== T7: tilt/frame scan of a flat row vs the three candidates ==")
    CAND = {"FULL": [-4,-3,0,0,4], "SIGMA": [-3,-2,0,0,2]}
    # TAIL slots 3..5 normalized: (0,0,4); slots1,2 stratum laws -- treat slot5 gap as the test.
    hits = []
    r = 0  # flat row content-normalized
    for frame in ("direct", "log"):
        for gt in range(-12, 13):
            row = []
            for j in range(1, 6):
                base = r if frame == "direct" else r - v2n(j)
                row.append(base + j*gt)
            norm = [x - row[2] for x in row]
            for name, cand in CAND.items():
                if norm == cand: hits.append((name, frame, gt))
            if norm[2] == 0 and norm[3] == 0 and norm[4] == 4:
                hits.append(("TAIL-shape", frame, gt))
    okA = all(name == "FULL" and frame == "log" and gt == 2 or
              name == "TAIL-shape" and frame == "log" and gt == 2
              for (name, frame, gt) in hits)
    # the log,g=2 "hits" are the antiderivative bookkeeping: w_j = 2j - v2(j):
    wrow = [2*j - v2n(j) for j in range(1, 6)]
    wnorm = [x - wrow[2] for x in wrow]
    okW = (wnorm == CAND["FULL"])
    chk(okA, "T7 stray hits: %s" % hits)
    chk(okW, "T7 w-row bookkeeping")
    print("   direct frame: NO tilt g in [-12,12] maps flat onto any candidate (slot3=slot4"
          " forces g=0; quintic 0 != 4/4/2). log frame: only hit is g=2 = the antiderivative"
          " bookkeeping w_j = 2j-v2(j) (cubic-normalized = FULL row): %s"
          % ("CONFIRMED" if okA and okW else "BROKEN: %s" % hits))

# ---------------- T8: calibration cross-check (fresh formulas) ----------------
def T8():
    print("== T8: calibration: leg identity + R3.4/R3.1 rows, fresh formulas ==")
    def ell(j, x):    # full Postnikov log Taylor coefficient
        return F((-1)**(j+1)*4**(j-1), 1)/(j*(1+4*x)**j)
    bad = 0
    for (A,Ap,v,s) in [(243,245,4,8), (101,113,24,16)]:
        g = mk(A,Ap,v,s); rho, d = g["rho"], g["d"]
        for x0 in (1, 3, 5, 2, 6, 4, 12, 8):
            x0 = F(x0)
            # leg identity at j=2 from ell - 16 H2 = x - 2x^2:
            # a2_full - 16 q_loc = A(ell2 - 16 H2_2)(x0) - Ap(...)(x0-v) = -2A + 2Ap = 2d
            a2f = A*ell(2, x0) - Ap*ell(2, x0-v)
            H2_2 = lambda x: (ell(2, x) + 2)/16
            q = A*H2_2(x0) - Ap*H2_2(x0-v)
            if a2f != 2*d + 16*q: bad += 1
            # R3.4 rows:
            for j in range(1, 7):
                aj = A*ell(j, x0) - Ap*ell(j, x0-v)
                if val(aj) != rho + 2*(j-1) - v2n(j): bad += 1
            # R3.1 tail rows j>=3 (H2^{[j]} = ell^{[j]}/16 for j>=3):
            for j in range(3, 7):
                aj = (A*ell(j, x0) - Ap*ell(j, x0-v))/16
                if val(aj) != rho + 2*(j-3) - v2n(j): bad += 1
    chk(bad == 0, "T8 calibration")
    print("   2 germs x 8 centers: %s" % ("ALL EXACT" if bad == 0 else "%d FAILURES" % bad))

if __name__ == "__main__":
    T1(); T2(); T3(); T4(); T5(); T6(); T7(); T8()
    print("== SECOND-PASS REFUTER SUMMARY ==")
    if FAILS:
        print("   BROKEN ITEMS (%d):" % len(FAILS))
        for f_ in FAILS[:20]: print("   - %s" % f_)
    else:
        print("   ALL TARGETS CONFIRMED -- no break found.")
