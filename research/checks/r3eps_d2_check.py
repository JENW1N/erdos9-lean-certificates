#!/usr/bin/env python3
# r3eps_d2_check.py -- R3-epsilon strike, route D2 (model-independent exact numerics).
# Exact arithmetic only: Fraction + integer 2-adic valuations. No floats anywhere.
#
# CONSTRUCTION (literal to FABLE_R3_LEDGER section 5(1)):
#   Level-1 completed pair kernel on the odd a-line:
#       Phi(a) = A*F(a) - A'*F(a-v),   F(a) = m_s(a,d) = d/(a(a+sd))
#   (F is the chart function fixed by iota(a) = -sd-a; CROSS_D Thm 1 / AGENT2 (1.1)-(1.13)).
#   iota-orbit chart: c = a + sd/2 (odd), iota: c -> -c, y = c^2,
#       F = d/(y - Omega), Omega = (sd/2)^2   [exact identity, checked]
#   Exact even/odd split under iota (the quotient + pushforward to the y-torsor):
#       Phi(c) = psi(c^2) + c*phi1(c^2)      [exact identity, checked]
#       psi(y)  = A*d/(y-Omega) - A'*d*(y+v^2-Omega)/((y+v^2-Omega)^2 - 4v^2 y)
#       phi1(y) = -2*A'*d*v /((y+v^2-Omega)^2 - 4v^2 y)
#   psi = the phase that DESCENDS to the y-torsor (the surviving phase after the
#   iota-quotient); c*phi1 = the odd/branch part (sqrt(y)-leg; sigma-genre candidate).
#   Partial fractions (derived, checked):
#       psi(y) = A*d/(y-Omega) - R_p/(y-p_plus) + R_m/(y-p_minus),
#       p_pm = (v \pm sd/2)^2, R_p = A'(2v+sd)/(2s), R_m = A'(2v-sd)/(2s).
#   /2^{nu'} renormalization: implemented as content extraction; rows reported raw AND
#   cubic-(content-)normalized, so the verdict is nu'-independent (as the spec's
#   "content-normalized" discriminator requires).
#
# MEASUREMENT: v2 of Taylor slots k=1..6 of the surviving phase in the y-chart at ball
# centers y0 = 1+8t across v2(t) strata, per germ, per s; compared (with an explicit
# chart-tilt scan g and both direct/antiderivative "log-frame" presentations) against
# the three candidate rows of the discriminator:
#   FULL (legs alive, eps=1):  (-4,-3,0,0,+4,+5)   cubic-normalized
#   TAIL (legs consumed, eps=0): (xi_law, q_law, 0,0,+4,+5), q_law by stratum e:
#         e=0: 0, e=1: >=+2, e>=2: +1   (relative to cubic content)
#   SIGMA (L-62S s2-rows):     (-3,-2,0,0,+2,+3)
#
# Fail-closed: report what is measured; no forcing.

from fractions import Fraction as Fr
import sys, random

random.seed(20260720)

def v2int(n):
    n = abs(n)
    if n == 0: return None
    k = 0
    while n % 2 == 0:
        n //= 2; k += 1
    return k

def v2(x):
    if isinstance(x, int):
        return v2int(x)
    if x == 0: return None
    return v2int(x.numerator) - v2int(x.denominator)

def fmt(v):
    return "None" if v is None else ("%+d" % v if v < 0 else "%d" % v)

# ---------------- germs ----------------
# (A, A', v, s); d = A'-A = 2^rho*delta, v = 2^(rho+1)*eta (resonant stratum).
GERMS = [
    (243, 245, 4, 8),     # rho=1 delta=1 eta=1  (the certified witness germ)
    (243, 245, 4, 16),    # same germ, s-robustness
    (241, 245, 8, 8),     # rho=2 delta=1 eta=1
    (237, 245, 16, 8),    # rho=3 delta=1 eta=1
    (1017, 1023, 20, 8),  # rho=1 delta=3 eta=5  (random-ish odd germ)
    (101, 113, 24, 16),   # rho=2 delta=3 eta=3  (random-ish odd germ)
]

def germ_data(A, Ap, v, s):
    d = Ap - A
    rho = v2int(d); delta = d >> rho
    assert delta % 2 == 1
    assert v2int(v) == rho + 1, "not on resonant stratum"
    eta = v >> (rho + 1)
    assert eta % 2 == 1
    assert s % 8 == 0
    return d, rho, delta, eta

# ---------------- exact chart objects ----------------
def make_objs(A, Ap, v, s):
    d, rho, delta, eta = germ_data(A, Ap, v, s)
    Om = Fr(s * d, 2) ** 2                    # Omega = (sd/2)^2
    pp = (Fr(v) + Fr(s * d, 2)) ** 2          # p_plus
    pm = (Fr(v) - Fr(s * d, 2)) ** 2          # p_minus
    Rp = Fr(Ap * (2 * v + s * d), 2 * s)
    Rm = Fr(Ap * (2 * v - s * d), 2 * s)

    def F(a):  # m_s(a,d)
        return Fr(d, a * (a + s * d))

    def Phi(a):
        return A * F(a) - Ap * F(a - v)

    def psi(y):
        D = y + v * v - Om
        return Fr(A * d, 1) / (y - Om) - Fr(Ap * d, 1) * D / (D * D - 4 * v * v * y)

    def phi1(y):
        D = y + v * v - Om
        return Fr(-2 * Ap * d * v, 1) / (D * D - 4 * v * v * y)

    # Taylor coefficient (slot k>=0) of psi at y0, from partial fractions (exact):
    #   t_k = (-1)^k [ A d/(y0-Om)^{k+1} - Rp/(y0-pp)^{k+1} + Rm/(y0-pm)^{k+1} ]
    def psi_slot(y0, k, drop_trivial=False):
        u0 = Fr(1, 1) / (y0 - Om)
        up = Fr(1, 1) / (y0 - pp)
        um = Fr(1, 1) / (y0 - pm)
        lead = Fr((A - Ap) * d if drop_trivial else 0, 1)  # trivial pair-collapse -d^2 part
        val = Fr(A * d, 1) * u0 ** (k + 1) - Rp * up ** (k + 1) + Rm * um ** (k + 1)
        if drop_trivial:
            val = val - Fr(-d * d, 1) * u0 ** (k + 1)
        return (-1) ** k * val

    return dict(A=A, Ap=Ap, v=v, s=s, d=d, rho=rho, delta=delta, eta=eta,
                Om=Om, pp=pp, pm=pm, Rp=Rp, Rm=Rm,
                F=F, Phi=Phi, psi=psi, phi1=phi1, psi_slot=psi_slot)

# ---------------- Section B: exact identity checks ----------------
def section_B():
    print("== B. chart identities (exact, Fractions) ==")
    fails = 0; checks = 0
    for (A, Ap, v, s) in GERMS:
        ob = make_objs(A, Ap, v, s)
        F, Phi, psi, phi1 = ob["F"], ob["Phi"], ob["psi"], ob["phi1"]
        d, Om = ob["d"], ob["Om"]
        for _ in range(60):
            a = 2 * random.randrange(-10**6, 10**6) + 1
            c = a + s * d // 2
            y = Fr(c * c)
            checks += 1
            if F(a) != Fr(d, 1) / (y - Om): fails += 1                       # chart identity
            checks += 1
            if Phi(a) != psi(y) + c * phi1(y): fails += 1                    # even/odd split
            # partial fractions of psi:
            checks += 1
            pfrac = Fr(A * d, 1)/(y - Om) - ob["Rp"]/(y - ob["pp"]) + ob["Rm"]/(y - ob["pm"])
            if psi(y) != pfrac: fails += 1
            # Taylor slot k=0 equals value:
            checks += 1
            if ob["psi_slot"](y, 0) != psi(y): fails += 1
        # finite-difference check of slots k=1,2 at one center (exact, via interpolation-free
        # high-order differences with exact steps): use 8 sample points and solve nothing --
        # instead verify series: psi(y0+h) - sum_{k<=K} t_k h^k has v2 >= (K+1)*v2(h)+min-slot slack.
        y0 = Fr(9); K = 6
        ts = [ob["psi_slot"](y0, k) for k in range(K + 1)]
        for hpow in (12, 16):
            h = Fr(2 ** hpow)
            rem = psi(y0 + h) - sum(ts[k] * h ** k for k in range(K + 1))
            checks += 1
            if rem != 0 and v2(rem) < (K + 1) * hpow - 40: fails += 1
    print("   identity checks: %d, failures: %d" % (checks, fails))
    return fails == 0

# ---------------- Section C: pushforward multiplicity bookkeeping ----------------
def section_C():
    print("== C. two-to-one square map bookkeeping mod 2^n (exhaustive, small n) ==")
    ok = True
    for n in (6, 8, 10):
        Q = 1 << n
        fib = {}
        for c in range(1, Q, 2):
            fib.setdefault((c * c) % Q, []).append(c)
        img = sorted(fib.keys())
        # image = 1 + 8Z mod 2^n; each fiber = {+-c, +-(c+Q/2)}, size 4; iota-orbits: 2,
        # lifts separated by exactly Q/2 (CROSS_D (6.17)).
        good_img = all(y % 8 == 1 for y in img) and len(img) == Q // 8
        good_fib = True
        for y, cs in fib.items():
            if len(cs) != 4: good_fib = False
            cset = set(cs)
            c0 = cs[0]
            expect = {c0 % Q, (-c0) % Q, (c0 + Q // 2) % Q, (-c0 - Q // 2) % Q}
            if cset != expect: good_fib = False
        print("   n=%2d: image=1+8Z:%s  fibers {+-c,+-(c+Q/2)} of size 4: %s" %
              (n, good_img, good_fib))
        ok = ok and good_img and good_fib
    return ok

# ---------------- Section D: kernel derivative content + pairing (measured, not asserted) ---
def section_D():
    print("== D. kernel derivative content m := v2(Phi') (measured) + exact pairing ==")
    # m_s-level control kernel Phi(a) = A m_s(a) - A' m_s(a-v):
    # measure v2(Phi'), check c-independence (constant), and verify the exact pairing
    # vanishing of the completed kernel at translation 2^{n-1-m}.
    allok = True
    for (A, Ap, v, s) in GERMS:
        ob = make_objs(A, Ap, v, s)
        d, Om, rho = ob["d"], ob["Om"], ob["rho"]
        vals = set()
        for _ in range(300):
            c = 2 * random.randrange(-10**7, 10**7) + 1
            y = Fr(c * c); ymv = Fr((c - v) * (c - v))
            dPhi = Fr(-2 * A * c * d, 1) / (y - Om) ** 2 \
                 + Fr(2 * Ap * (c - v) * d, 1) / (ymv - Om) ** 2
            vals.add(v2(dPhi))
        const = (len(vals) == 1)
        m = vals.pop() if const else None
        print("   germ (%d,%d,%d) s=%d rho=%d: v2(Phi') constant: %s, value m = %s"
              " (2rho+1 = %d)" % (A, Ap, v, s, rho, const, fmt(m) if m is not None
                                  else "VARIES", 2 * rho + 1))
        allok = allok and const
        if not const: continue
        # exact pairing vanishing at translation T = 2^{n-1-m}: residue of
        # Phi(a+T)-Phi(a) mod 2^n must be exactly 2^{n-1} for every odd a (then terms
        # cancel in exact antipodal pairs and the completed kernel mod 2^n is 0).
        n = 24; Q = 1 << n; T = 1 << (n - 1 - m); H = Q >> 1
        allpair = True
        for _ in range(300):
            a = 2 * random.randrange(-10**7, 10**7) + 1
            diff = ob["Phi"](a + T) - ob["Phi"](a)
            num, den = diff.numerator, diff.denominator
            if den % 2 == 0: allpair = False; break
            if (num * pow(den, -1, Q)) % Q != H: allpair = False; break
        print("      exact pairing at T=2^{n-1-m}, n=%d (complete kernel = 0): %s" %
              (n, "PASS" if allpair else "FAIL"))
        allok = allok and allpair
    return allok

# ---------------- Section E: THE MEASUREMENT ----------------
# centers y0 = 1+8t, strata by v2(t); slots k=1..6 of psi (and psi minus trivial part),
# plus log-frame (antiderivative) rows; plus odd-part sigma-genre rows.
CENTERS = [1, 3, -3, 2, 6, -6, 4, 12, 8, 24, 16, 48]

def binom_half(k):
    # C(1/2, k) as exact Fraction
    out = Fr(1)
    x = Fr(1, 2)
    for i in range(k):
        out *= (x - i)
        out /= (i + 1)
    return out

def oddpart_slots(ob, y0, K=6):
    # Taylor slots of  c(y)*phi1(y)  at y0 (c = sqrt branch), exact Fractions:
    # sqrt(y0+u) = sum_k C(1/2,k) y0^{1/2-k} u^k -- keep sqrt(y0) symbolic: slots of
    # (c*phi1) = sqrt(y0) * [ sum C(1/2,k) u^k / y0^k ] * [phi1 series].
    # v2 is well-defined up to the fixed unit sqrt(y0) (y0 = 1+8t: sqrt in 1+4Z2, a unit),
    # so v2 of the bracket product is the row.
    D0 = y0 + ob["v"] ** 2 - ob["Om"]
    # phi1(y) = -2A'dv / E(y),  E = y^2 - 2(v^2+Om) y + (v^2-Om)^2
    v_, Om = ob["v"], ob["Om"]
    e0 = y0 * y0 - 2 * (v_ * v_ + Om) * y0 + (v_ * v_ - Om) ** 2
    e1 = 2 * y0 - 2 * (v_ * v_ + Om)
    e2 = Fr(1)
    # 1/E as series: 1/(e0 + e1 u + e2 u^2) = (1/e0) * sum (-1)^m ((e1 u + e2 u^2)/e0)^m
    inv = [Fr(0)] * (K + 1)
    inv[0] = Fr(1) / e0
    # build by recurrence: sum_j E_j inv_{k-j} = delta_{k0}
    Es = [e0, e1, e2] + [Fr(0)] * (K - 2)
    for k in range(1, K + 1):
        acc = Fr(0)
        for j in range(1, min(k, 2) + 1):
            acc += Es[j] * inv[k - j]
        inv[k] = -acc / e0
    ph = [Fr(-2 * ob["Ap"] * ob["d"] * v_, 1) * inv[k] for k in range(K + 1)]
    sq = [binom_half(k) / (y0 ** k) for k in range(K + 1)]
    out = []
    for k in range(K + 1):
        out.append(sum(sq[j] * ph[k - j] for j in range(k + 1)))
    return out

def rows_for(ob, y0, K=6, drop_trivial=False):
    return [ob["psi_slot"](Fr(y0), k, drop_trivial) for k in range(K + 1)]

CAND = {
    "FULL(eps=1)": [-4, -3, 0, 0, 4, 5],
    "SIGMA":       [-3, -2, 0, 0, 2, 3],
}
def tail_match(normrow, stratum_e):
    # TAIL: slots 3..6 == (0,0,4,5); slot2 by q-law; slot1 free (xi-law, reported).
    if normrow[3 - 1 + 2] is None: return False   # guard
    if normrow[2] != 0 or normrow[3] != 0: return False
    if normrow[4] != 4 or (len(normrow) > 5 and normrow[5] != 5): return False
    q = normrow[1]
    if stratum_e == 0:  return q == 0
    if stratum_e == 1:  return q is None or q >= 2
    return q == 1

def classify(slots, K=6):
    """slots: list of Fractions t_0..t_K. Return dict of presentations ->
       list over tilt g of (rawrow, normrow)."""
    out = {}
    # direct frame: row_j = v2(t_j) + j*g, j=1..K
    # log frame (antiderivative Psi, Psi' = psi): slot_j = t_{j-1}/j -> v2 = v2(t_{j-1}) - v2(j) + j*g
    for frame in ("direct", "log"):
        rows = {}
        for g in (0, 1, 2, 3):
            row = []
            for j in range(1, K + 1):
                if frame == "direct":
                    base = v2(slots[j]) if slots[j] != 0 else None
                else:
                    base = (v2(slots[j - 1]) - v2int(j)) if slots[j - 1] != 0 else None
                row.append(None if base is None else base + j * g)
            # cubic-normalize
            if row[2] is None:
                norm = None
            else:
                norm = [None if r is None else r - row[2] for r in row]
            rows[g] = (row, norm)
        out[frame] = rows
    return out

def section_E():
    print("== E. MEASUREMENT: y-chart Taylor rows of the surviving phase ==")
    print("   centers y0 = 1+8t; stratum e := v2(t) (torsor-offset stratification);")
    print("   rows: v2 of slots k=1..6; presentations: direct & log-frame; tilt g=0..3;")
    print("   norm = cubic-normalized. Candidates: FULL(-4,-3,0,0,4,5) / SIGMA(-3,-2,0,0,2,3)")
    print("   / TAIL(xi,q_law,0,0,4,5).")
    for (A, Ap, v, s) in GERMS:
        ob = make_objs(A, Ap, v, s)
        print("---- germ (A,A',v)=(%d,%d,%d) s=%d  d=%d rho=%d delta=%d eta=%d" %
              (A, Ap, v, s, ob["d"], ob["rho"], ob["delta"], ob["eta"]))
        for tag, drop in (("psi (full surviving phase)", False),
                          ("psi_res (trivial -d^2 pole removed; diagnostic)", True)):
            print("  [%s]" % tag)
            for t in CENTERS:
                y0 = 1 + 8 * t
                e = v2int(t) if t != 0 else None
                slots = rows_for(ob, y0, 6, drop)
                cl = classify(slots)
                # print raw v2 of slots (direct, g=0) and both normalized rows at g=0..3 compactly
                raw = [v2(x) if x != 0 else None for x in slots]
                line = "    t=%4d e=%s  v2(t_0..t_6)=[%s]" % (
                    t, fmt(e) if e is not None else "-", ",".join(fmt(r) for r in raw))
                print(line)
                # landing check across frames/tilts
                hits = []
                for frame in ("direct", "log"):
                    for g in (0, 1, 2, 3):
                        row, norm = cl[frame][g]
                        if norm is None: continue
                        for name, cand in CAND.items():
                            if all(norm[j] == cand[j] for j in range(5)):  # slots 1..5
                                hits.append("%s@%s,g=%d" % (name, frame, g))
                        if tail_match(norm, e if e is not None else 9):
                            hits.append("TAIL(eps=0)@%s,g=%d" % (frame, g))
                if hits:
                    print("        LANDING: " + "; ".join(sorted(set(hits))))
        # odd-part sigma-genre check (branch leg):
        print("  [odd part c*phi1 (branch leg) -- sigma-genre check]")
        for t in (1, 2, 4):
            y0 = Fr(1 + 8 * t)
            osl = oddpart_slots(ob, y0, 6)
            raw = [v2(x) if x != 0 else None for x in osl]
            # sigma-genre reference: v2 relative pattern of s2(k)-2k lives in the sqrt
            # composition; report raw and first differences.
            print("    t=%4d  v2(odd t_0..t_6)=[%s]" % (t, ",".join(fmt(r) for r in raw)))

# ---------------- Section F: calibration against PROVED model rows ----------------
def section_F():
    print("== F. calibration: reproduce R3.1/R3.2/R3.4 rows with this extractor ==")
    def ell_j(c, j):   # full Postnikov log Taylor coeffs
        return Fr((-1) ** (j + 1) * 4 ** (j - 1), 1) / (j * (1 + 4 * c) ** j)
    def H2_j(c, j):    # tail germ H2
        if j == 1: return Fr(c * c, 1) / (1 + 4 * c)
        if j == 2: return Fr(c + 2 * c * c, 1) / (1 + 4 * c) ** 2
        return Fr((-4) ** (j - 3), 1) / (j * (1 + 4 * c) ** j)
    fails = 0; checks = 0
    for (A, Ap, v, s) in GERMS:
        ob = make_objs(A, Ap, v, s); rho = ob["rho"]; d = ob["d"]
        for x0 in (1, 3, 5, 2, 6, 4, 12, 8, 16, 0):
            e = v2int(x0) if x0 != 0 else 99
            # full chart rows (R3.4): v2(a_j^full) = rho + 2(j-1) - v2(j), all j>=1
            for j in range(1, 7):
                aj = A * ell_j(Fr(x0), j) - Ap * ell_j(Fr(x0 - v), j)
                checks += 1
                if aj == 0 or v2(aj) != rho + 2 * (j - 1) - v2int(j): fails += 1
            # tail rows (R3.1): j>=3: rho + 2(j-3) - v2(j)
            for j in range(3, 7):
                aj = A * H2_j(Fr(x0), j) - Ap * H2_j(Fr(x0 - v), j)
                checks += 1
                if aj == 0 or v2(aj) != rho + 2 * (j - 3) - v2int(j): fails += 1
            # q_loc law (R3.2) + leg identity (R3.4)
            q = A * H2_j(Fr(x0), 2) - Ap * H2_j(Fr(x0 - v), 2)
            a2f = A * ell_j(Fr(x0), 2) - Ap * ell_j(Fr(x0 - v), 2)
            checks += 1
            if a2f != 2 * d + 16 * q: fails += 1
            checks += 1
            vq = v2(q) if q != 0 else None
            if e == 0 and vq != rho: fails += 1
            elif e == 1 and not (vq is None or vq >= rho + 2): fails += 1
            elif e >= 2 and vq != rho + 1: fails += 1
    print("   calibration checks: %d, failures: %d" % (checks, fails))
    return fails == 0

# ================= LOG-LEVEL KERNEL (the certified level-1 pair kernel) =================
# F_log(a) = (1/s)[L(a) - L(a+sd)], L = 2-adic log; F_log' = m_s(a,d) EXACTLY.
# Pair kernel Phi(a) = A F_log(a) - A' F_log(a-v).  Certification: the stationary
# equation Phi'(r) = A m_s(r) - A' m_s(r-v) = 0 clears to the quadratic
#   quad(r) = -d r^2 - (s d^2 + 2Av) r + Av(v - sd),
# whose discriminant is s^2 d^4 + 4AA'v^2 = (d*lambda)^2 + 4AA'v^2 |_{lambda=sd}
# -- FABLE_NU section 2's anisotropic norm form, with v2 = 2 + 2 v2(v) exactly.
#
# iota-orbit chart c = a + sd/2, h := sd/2.  Exact parity split under iota (c -> -c):
#   A-term (1/s)[L(c-h) - L(c+h)]: ODD  (whole first character -> branch);
#   A'-term even part: psi_log(y) = -(A'/2s)[L(y - p_plus) - L(y - p_minus)],
#     p_pm = (v +- h)^2  -- equal-weight single-character log pair, NO d-term.
# Stationary-recentered chart: g0 = Av/d (c'_+ + c'_- = 0 exactly, since
# r_+ + r_- = -sd - 2Av/d);  descended phase there:
#   psi'(y') = (1/2) sum_i M_i L(y' - q_i^2),
#   q = (g0+h, g0-h, g0+v+h, g0+v-h), M = (A/s, -A/s, -A'/s, A'/s).

def log_slot(y0, P, j):
    # j-th Taylor coefficient of L(y-P) at y0 (j>=1): (-1)^{j+1} / (j (y0-P)^j)
    return Fr((-1) ** (j + 1), 1) / (j * (y0 - P) ** j)

def make_log_objs(A, Ap, v, s):
    ob = make_objs(A, Ap, v, s)
    d = ob["d"]
    h = Fr(s * d, 2)
    g0 = Fr(A * v, d)
    ob["h"] = h; ob["g0"] = g0
    ob["pp_log"] = (v + h) ** 2; ob["pm_log"] = (v - h) ** 2
    ob["q"] = [g0 + h, g0 - h, g0 + v + h, g0 + v - h]
    ob["M"] = [Fr(A, s), Fr(-A, s), Fr(-Ap, s), Fr(Ap, s)]
    return ob

def section_G():
    print("== G. certification: stationary quadratic + Delta_stat = s^2 d^4 + 4AA'v^2 ==")
    allok = True
    for (A, Ap, v, s) in GERMS:
        ob = make_log_objs(A, Ap, v, s)
        d, rho = ob["d"], ob["rho"]
        # identity: A m_s(r) - A' m_s(r-v) = d*quad(r) / [r(r+sd)(r-v)(r-v+sd)]
        ok = True
        for _ in range(80):
            r = 2 * random.randrange(-10**6, 10**6) + 1
            lhs = Fr(A * d, r * (r + s * d)) - Fr(Ap * d, (r - v) * (r - v + s * d))
            quad = Fr(-d * r * r - (s * d * d + 2 * A * v) * r + A * v * (v - s * d), 1)
            rhs = d * quad / Fr(r * (r + s * d) * (r - v) * (r - v + s * d), 1)
            if lhs != rhs: ok = False
        Delta = (s * d * d + 2 * A * v) ** 2 + 4 * d * A * v * (v - s * d)
        okD_ = (Delta == s * s * d ** 4 + 4 * A * Ap * v * v)
        okv = (v2int(Delta) == 2 + 2 * v2int(v) == 2 * rho + 4)
        # sum of stationary roots: r_+ + r_- = -(sd^2+2Av)/d = -sd - 2Av/d exactly
        # => c_+ + c_- = -2Av/d (iota-defect), killed by recentering g0 = Av/d.
        sumr = Fr(-(s * d * d + 2 * A * v), d)
        okc = (sumr + s * d == Fr(-2 * A * v, d))
        # square class of Delta's odd part (informational): 1 mod 8 -> stationary pair
        # in Q_2; else the pair lives in a ramified quadratic extension (anisotropy,
        # NU section 2).  Vieta's root-sum (hence the recentering g0) is rational
        # either way.
        sqclass = (Delta >> (2 * rho + 4)) % 8
        st = ok and okD_ and okv and okc
        print("   germ (%d,%d,%d) s=%d: quad-identity:%s Delta-form:%s v2(Delta)=2v2(v)+2:%s"
              " iota-defect=-2Av/d:%s Delta-odd-part mod 8 = %d (%s)" %
              (A, Ap, v, s, ok, okD_, okv, okc, sqclass,
               "split/Q2-pair" if sqclass == 1 else "ramified-pair"))
        allok = allok and st
    return allok

DEEP_CENTERS = [1, 3, -3, 5, 2, 6, -6, 4, 12, 8, 24, 16, 48, 32, 96, 128, 384,
                1024, 3072, 4096, 12288]

def section_H():
    print("== H. THE MEASUREMENT (spec chart): rows of the descended phase psi_log ==")
    print("   psi_log(y) = -(A'/2s)[L(y-p+) - L(y-p-)]; slots j=1..6 at y0 = 1+8t.")
    allok = True
    for (A, Ap, v, s) in GERMS:
        ob = make_log_objs(A, Ap, v, s)
        rho = ob["rho"]
        law = 2 * rho + 1
        rows = {}
        exact_law = True
        for t in DEEP_CENTERS:
            y0 = Fr(1 + 8 * t)
            slots = [Fr(-Ap, 2 * s) * (log_slot(y0, ob["pp_log"], j)
                                       - log_slot(y0, ob["pm_log"], j))
                     for j in range(1, 7)]
            row = tuple(v2(x) if x != 0 else None for x in slots)
            rows[t] = row
            if any(r != law for r in row): exact_law = False
        uniq = set(rows.values())
        print("   germ (%d,%d,%d) s=%d rho=%d: distinct rows over %d centers: %d;"
              " row=%s; flat law v2=2rho+1=%d: %s" %
              (A, Ap, v, s, rho, len(DEEP_CENTERS), len(uniq),
               list(uniq)[0] if len(uniq) == 1 else "VARIES", law,
               "PASS" if exact_law else "FAIL"))
        # landing probes (content-normalized, cubic=0):
        r0 = rows[1]
        norm = [r - r0[2] for r in r0]
        gap23 = norm[1] - norm[2]   # quadratic minus cubic: eps=1 requires -3
        print("      normalized row (j=1..6): %s ; slot2-slot3 = %d (eps=1 signature"
              " -3: %s); dips -v2(j): %s; s2-row: %s" %
              (norm, gap23, "PRESENT" if gap23 == -3 else "ABSENT",
               "PRESENT" if (norm[1] < norm[0] or norm[3] < norm[2]) else "ABSENT",
               "PRESENT" if norm == [-3, -2, 0, 0, 2, 3] else "ABSENT"))
        allok = allok and exact_law
    return allok

def section_I():
    print("== I. THE MEASUREMENT (stationary-recentered chart): rows of psi' ==")
    print("   psi'(y') = (1/2) sum_i M_i L(y'-q_i^2); plus the A-pair / A'-pair split")
    print("   (the exact one-digit cancellation = the leg consumption, displayed).")
    allok = True
    for (A, Ap, v, s) in GERMS:
        ob = make_log_objs(A, Ap, v, s)
        rho = ob["rho"]
        # leading pair multipliers are A^2 v and A'^2 v (squared characters):
        # pair rows flat at v2(A^2 v) = rho+1; sum's leading coefficient is
        # (A^2 - A'^2) v = -(A+A')dv, v2 = 2rho+1+v2(A+A'), against the cross-pole
        # correction scale 2rho+4+v2(j+1); predicted row_j = min of the two.
        law_pair = rho + 1
        w2sum = v2int(A + Ap)
        lead = 2 * rho + 1 + w2sum
        okP = okS = True
        rowvals = set()
        for t in DEEP_CENTERS:
            y0 = Fr(1 + 8 * t)
            Apair = [Fr(1, 2) * (ob["M"][0] * log_slot(y0, ob["q"][0] ** 2, j)
                                 + ob["M"][1] * log_slot(y0, ob["q"][1] ** 2, j))
                     for j in range(1, 7)]
            Bpair = [Fr(1, 2) * (ob["M"][2] * log_slot(y0, ob["q"][2] ** 2, j)
                                 + ob["M"][3] * log_slot(y0, ob["q"][3] ** 2, j))
                     for j in range(1, 7)]
            tot = [a + b for a, b in zip(Apair, Bpair)]
            rA = [v2(x) for x in Apair]; rB = [v2(x) for x in Bpair]
            rT = tuple(v2(x) if x != 0 else None for x in tot)
            rowvals.add(rT)
            if any(r != law_pair for r in rA + rB): okP = False
            pred = tuple(min(lead, 2 * rho + 4 + v2int(j + 1)) for j in range(1, 7))
            if rT != pred: okS = False
        rshow = list(rowvals)[0] if len(rowvals) == 1 else "VARIES"
        norm = None
        if len(rowvals) == 1 and None not in list(rowvals)[0]:
            r0 = list(rowvals)[0]
            norm = [x - r0[2] for x in r0]
        print("   germ (%d,%d,%d) s=%d rho=%d v2(A+A')=%d: pair rows flat rho+1=%d: %s;"
              " sum row=%s (distinct: %d) matches min(2rho+1+v2(A+A'), 2rho+4+v2(j+1)): %s;"
              " normalized=%s slot2-slot3=%s (eps=1 sig -3: %s)" %
              (A, Ap, v, s, rho, w2sum, law_pair, "PASS" if okP else "FAIL",
               rshow, len(rowvals), "PASS" if okS else "FAIL",
               norm, (norm[1] - norm[2]) if norm else "?",
               "ABSENT" if norm and norm[1] - norm[2] != -3 else
               ("PRESENT" if norm else "?")))
        allok = allok and okS and okP
    return allok

def section_J():
    print("== J. split verification at the derivative level (all-rational, exact) ==")
    # spec chart: even part of Phi'(c) must equal 2c * psi_log'(c^2); recentered chart:
    # [Phi'(c') - Phi'(-c')]/2 == 2c' * psi''(y') with psi''(y) = (1/2) sum M_i/(y-P_i).
    allok = True
    for (A, Ap, v, s) in GERMS:
        ob = make_log_objs(A, Ap, v, s)
        d = ob["d"]; h = ob["h"]; g0 = ob["g0"]
        ok1 = ok2 = ok3 = True
        for _ in range(60):
            c = Fr(2 * random.randrange(-10**6, 10**6) + 1)
            # Phi'(a) with a = c - h:  A m_s(a) - A' m_s(a-v), as function of c:
            def dPhi_of_c(cc):
                a = cc - h
                return Fr(A * d, 1) / (a * (a + s * d)) - Fr(Ap * d, 1) / ((a - v) * (a - v + s * d))
            y = c * c
            evn = (dPhi_of_c(c) - dPhi_of_c(-c)) / 2      # odd->even bookkeeping:
            # d/dc[psi_log(c^2)] = 2c psi_log'(y) is the ODD-in-c part of Phi'?  No:
            # psi_log(y(c)) is EVEN in c, its derivative is ODD in c.  The odd part of
            # Phi' equals 2c psi_log'(y):
            odd = (dPhi_of_c(c) + dPhi_of_c(-c)) / 2      # even part of Phi' (branch deriv)
            oddPhiprime = (dPhi_of_c(c) - dPhi_of_c(-c)) / 2
            psilogp = Fr(-Ap, 2 * s) * (Fr(1, 1) / (y - ob["pp_log"])
                                        - Fr(1, 1) / (y - ob["pm_log"]))
            if oddPhiprime != 2 * c * psilogp: ok1 = False
            # branch derivative o'(c) = even part of Phi' must equal
            # A d/(y-h^2) - (A'/s)(v+h)/(y-p+) + (A'/s)(v-h)/(y-p-)  [= m_s-level psi!]
            branch = Fr(A * d, 1) / (y - h * h) \
                   - Fr(Ap, s) * (v + h) / (y - ob["pp_log"]) \
                   + Fr(Ap, s) * (v - h) / (y - ob["pm_log"])
            if odd != branch: ok2 = False
            # recentered chart: c' = c + g0:
            cp = c + g0
            def dPhi_of_cp(ccp):
                return dPhi_of_c(ccp - g0)
            oddp = (dPhi_of_cp(cp) - dPhi_of_cp(-cp)) / 2
            yp = cp * cp
            psipp = Fr(1, 2) * sum(ob["M"][i] / (yp - ob["q"][i] ** 2) for i in range(4))
            if oddp != 2 * cp * psipp: ok3 = False
        # identity: m_s-level even part psi == o'(c) == branch  (cross-level consistency)
        print("   germ (%d,%d,%d) s=%d: odd(Phi')=2c psi_log':%s  even(Phi')=branch-3pole"
              " (== m_s-level psi):%s  recentered odd(Phi')=2c' psi'':%s" %
              (A, Ap, v, s, ok1, ok2, ok3))
        allok = allok and ok1 and ok2 and ok3
    return allok

def compose_sqrt_series(ob, y0, R_coeffs, K=6):
    # slots of  Int (1/(2 sqrt(y))) * R(y) dy  at y0, modulo the overall unit sqrt(y0):
    # (1/(2 sqrt(y0+u))) = (1/(2 sqrt(y0))) * sum_k C(-1/2,k) (u/y0)^k ; multiply by
    # R-series, then integrate termwise.  Returns slots 1..K (v2 well-defined up to the
    # global odd unit sqrt(y0) which is dropped).
    def binom_mhalf(k):
        out = Fr(1); x = Fr(-1, 2)
        for i in range(k):
            out *= (x - i); out /= (i + 1)
        return out
    inv2sq = [Fr(1, 2) * binom_mhalf(k) / (y0 ** k) for k in range(K + 1)]
    prod = []
    for k in range(K + 1):
        prod.append(sum(inv2sq[j] * R_coeffs[k - j] for j in range(k + 1)))
    return [prod[j - 1] / j for j in range(1, K + 1)]

def section_K():
    print("== K. branch phase o (odd part) in the y-chart: sigma-genre check ==")
    # o'(c) = branch-3pole (rational in y); do/dy = o'(c)/(2c) = (1/(2 sqrt y)) R(y),
    # R(y) = A d/(y-h^2) - (A'/s)(v+h)/(y-p+) + (A'/s)(v-h)/(y-p-).
    # Compare v2 rows against sigma-genre  const + s2(k) - 2k.
    def s2(k):
        return bin(k).count("1")
    allok = True
    for (A, Ap, v, s) in GERMS:
        ob = make_log_objs(A, Ap, v, s)
        rho = ob["rho"]; h = ob["h"]
        okrow = True; rows = set()
        for t in (1, 3, 2, 4, 8, 32, 128, 1024):
            y0 = Fr(1 + 8 * t)
            R = []
            for k in range(7):
                R.append(Fr(A * ob["d"], 1) * (-1) ** k / (y0 - h * h) ** (k + 1)
                         - Fr(Ap, s) * (v + h) * (-1) ** k / (y0 - ob["pp_log"]) ** (k + 1)
                         + Fr(Ap, s) * (v - h) * (-1) ** k / (y0 - ob["pm_log"]) ** (k + 1))
            slots = compose_sqrt_series(ob, y0, R, 6)
            row = tuple(v2(x) if x != 0 else None for x in slots)
            rows.add(row)
            base = row[0] - (s2(1) - 2)          # fit const at k=1
            for k in range(1, 7):
                if row[k - 1] != base + s2(k) - 2 * k: okrow = False
        print("   germ (%d,%d,%d) s=%d rho=%d: branch rows (k=1..6) %s; distinct over"
              " centers: %d; sigma-genre const+s2(k)-2k: %s (const = 2rho+2: %s)" %
              (A, Ap, v, s, rho, list(rows)[0] if len(rows) == 1 else "VARIES",
               len(rows), "PASS" if okrow else "FAIL",
               "PASS" if len(rows) == 1 and list(rows)[0][0] == 2 * rho + 1 - (-1)
               else "see row"))
        allok = allok and okrow
    return allok

if __name__ == "__main__":
    okB = section_B()
    okC = section_C()
    okD = section_D()
    section_E()
    okF = section_F()
    okG = section_G()
    okH = section_H()
    okI = section_I()
    okJ = section_J()
    okK = section_K()
    print("== SUMMARY: B:%s C:%s D:%s F:%s G:%s H:%s I:%s J:%s K:%s ==" %
          tuple("PASS" if o else "FAIL" for o in
                (okB, okC, okD, okF, okG, okH, okI, okJ, okK)))
