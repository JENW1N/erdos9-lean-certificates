# g2_eta_strip.py — GATE (G2-η): exact-fraction strip sweep for the candidate η-table
# b_A6(sigma, eta) = max(2, 3/(sigma+eta))  [validity: eta >= 2(1-sigma)]
# vs DD's b_direct(sigma, eta) vs the canon envelope b0(sigma).
# All arithmetic in exact Fractions; class-I sup computed breakpoint-exact
# (all pairwise line intersections + endpoints + availability boundaries).
# Session b3ba2db7, 2026-07-21. Fail-closed: every assert is a hard check.

from fractions import Fraction as F
from itertools import combinations

NCHECK = 0
def OK(cond, label):
    global NCHECK
    NCHECK += 1
    if not cond:
        raise AssertionError(f"CHECK FAILED [{label}]")

INF = F(10**9)

DELTA0 = F(1, 10)   # audits' standing delta_0
KMAX   = 30         # audits' standing power cap (k <= O(1/delta_0); 30 mirrors B1 scripts)

# ---------- closed forms ----------
def ingham(s):  return F(3, 1) / (2 - s)            # 3/(2-sigma)
def gm2(s):     return F(15, 1) / (5 * s + 3)       # 15/(5*sigma+3)
def b0(s):      # canon envelope incl. the b=2 tier at sigma >= 25/32
    if s >= F(25, 32):
        return F(2)
    return min(ingham(s), gm2(s))

def dd_raw(s, e):
    # DD b_direct before the max-with-2 floor: (1+sup_mu mu(3-e-4s))/(1-s)
    slope = 3 - e - 4 * s
    sup = max(F(1, 2) * slope, slope)  # mu in [1/2, 1]
    return (1 + sup) / (1 - s)

def dd(s, e):   return max(F(2), dd_raw(s, e))

def cand_raw(s, e):  return F(3, 1) / (s + e)       # candidate before floor
def cand(s, e):      return max(F(2), cand_raw(s, e))

def ybal(s, e):
    # class-II balance cutoff; capped at 1/2 on the floor region sigma+eta >= 3/2
    y = (4 * s + e - 3) / (2 * (2 * s - 1) * (s + e))
    return min(y, F(1, 2))

# ---------- Part A: breakpoint-exact joint class-I sup ----------
def classI_sup(s, e, y, use_premise=True, gloss_wrong=False):
    """sup over nu in [DELTA0, y] of min_k tool_k(nu).
    tool classical-k : max(2k(1-s) nu, 1 - k(2s-1) nu)            [always]
    tool premise-k   : max(2k(1-s) nu, 1 + k(3-e-4s) nu)          [k*nu in [1/2, 1]]
    gloss_wrong      : premise dec-branch (1-e) + k(3-4s) nu (the DD-E1 Q_I-gloss)."""
    lines = []  # (slope, intercept)
    for k in range(1, KMAX + 1):
        kk = F(k)
        lines.append((2 * kk * (1 - s), F(0)))            # inc_k
        lines.append((-kk * (2 * s - 1), F(1)))           # classical dec_k
        if use_premise:
            if gloss_wrong:
                lines.append((kk * (3 - 4 * s), 1 - e))   # wrong-gloss dec
            else:
                lines.append((kk * (3 - e - 4 * s), F(1)))  # H_k dec
    # candidate breakpoints
    pts = {DELTA0, y}
    for k in range(1, KMAX + 1):
        for bnd in (F(1, 2 * k), F(1, k)):                # availability edges of H_k
            if DELTA0 <= bnd <= y:
                pts.add(bnd)
    for (a1, b1), (a2, b2) in combinations(lines, 2):
        if a1 != a2:
            x = (b2 - b1) / (a1 - a2)
            if DELTA0 <= x <= y:
                pts.add(x)

    def f(nu):
        best = INF
        for k in range(1, KMAX + 1):
            kk = F(k)
            inc = 2 * kk * (1 - s) * nu
            cdec = 1 - kk * (2 * s - 1) * nu
            v = max(inc, cdec)                            # classical tool
            if use_premise and F(1, 2) <= kk * nu <= 1:   # scope k*nu in [1/2,1]
                if gloss_wrong:
                    hdec = (1 - e) + kk * (3 - 4 * s) * nu
                else:
                    hdec = 1 + kk * (3 - e - 4 * s) * nu
                v = min(v, max(inc, hdec))                # premise tool
            best = min(best, v)
        return best

    return max(f(x) for x in sorted(pts))

# grid of exact (sigma, eta) with eta >= 2(1-sigma) (cut range), incl. boundary
sigmas = [F(29,50), F(3,5), F(5,8), F(13,20), F(2,3), F(27,40), F(7,10),
          F(29,40), F(3,4), F(39,50)]
for s in sigmas:
    cut = 2 * (1 - s)
    etas = sorted({e for e in
                   [cut, cut + F(1,25), F(3,5), F(2,3), F(7,10), F(3,4),
                    F(4,5), F(13,15), F(9,10), F(19,20), F(1)]
                   if cut <= e <= 1})
    for e in etas:
        y = ybal(s, e)
        sup = classI_sup(s, e, y)
        floor_reg = (s + e >= F(3, 2))
        eI = 3 * (1 - s) / (s + e)                        # predicted p-hat_2
        if not floor_reg:
            OK(sup == eI, f"classI sup == 3(1-s)/(s+eta) at ({s},{e})")
            eII = 1 - 2 * y * (2 * s - 1)
            OK(eII == eI, f"balance e_II == e_I at ({s},{e})")
            OK(max(sup, eII) / (1 - s) == cand_raw(s, e), f"b == 3/(s+eta) at ({s},{e})")
        else:
            eII = 1 - 2 * y * (2 * s - 1)                 # y = 1/2 -> 2(1-s)
            OK(y == F(1, 2), f"floor region caps y at 1/2 ({s},{e})")
            btot = max(sup, eII) / (1 - s)
            OK(btot == 2, f"floor region delivers b = 2 at ({s},{e})")
        # degeneracy at the cut boundary: candidate == classical Ingham value
        if e == cut:
            OK(cand_raw(s, e) == ingham(s), f"cut-boundary tie with Ingham at ({s},{e})")
            OK(ybal(s, e) == F(1, 2 * (2 - s)), f"y == classical nu_2 at cut ({s},{e})")

# below the cut the premise adds nothing: joint sup == classical sup
for s, e in [(F(7,10), F(1,2)), (F(7,10), F(11,20)), (F(3,4), F(2,5)),
             (F(13,20), F(3,5))]:
    OK(e < 2 * (1 - s), "below-cut config sanity")
    y2 = F(1, 2 * (2 - s))                                # classical balance nu_2
    OK(classI_sup(s, e, y2) == classI_sup(s, e, y2, use_premise=False),
       f"below cut: premise inert at ({s},{e})")
    OK(classI_sup(s, e, y2, use_premise=False) == 3 * (1 - s) / (2 - s),
       f"classical sup == Ingham numerator at ({s},{e})")

# sigma = 7/10 slice reproduces the registered point table 30/(10*eta+7)
for e in [F(5,8), F(2,3), F(7,10), F(3,4), F(31,40)]:
    OK(cand_raw(F(7,10), e) == F(30, 1) / (10 * e + 7), f"7/10 slice at eta={e}")
    OK(3 * (1 - F(7,10)) / (F(7,10) + e) == F(9,1) / (10 * e + 7), f"e(eta) 7/10 slice {e}")

# ---------- Part B: DD dominance (exact, certificate + grid) ----------
# cand_raw < dd_raw  <=>  D(s,e) = 4s^2 + e^2 + 5se - 11s - 5e + 6 < 0
def Dq(s, e): return 4*s*s + e*e + 5*s*e - 11*s - 5*e + 6
for s in sigmas:
    OK(Dq(s, 2 - 2*s) == s * (1 - 2*s), f"D at cut edge == s(1-2s), s={s}")
    OK(Dq(s, F(1)) == 2 * (2*s - 1) * (s - 1), f"D at eta=1 == 2(2s-1)(s-1), s={s}")
    OK(Dq(s, 2 - 2*s) < 0 and Dq(s, F(1)) < 0, f"D<0 at both eta-endpoints, s={s}")
    # convex in eta (d2/de2 = 2 > 0) => D < 0 on the whole [2-2s, 1]
    for e in [2 - 2*s + F(j,40) * (1 - (2 - 2*s)) for j in range(41)]:
        OK(Dq(s, e) < 0, f"D<0 grid s={s} e={e}")
        OK(cand(s, e) <= dd(s, e), f"cand <= DD s={s} e={e}")
# on-branch sanity: mu=1/2 branch applies on validity (4s+e >= 3)
for s in sigmas:
    OK(4*s + (2 - 2*s) >= 3, f"mu=1/2 branch valid on cut range, s={s}")
# DD pointwise threshold vs cut threshold
for s in sigmas:
    eta0dd = (4*s*s - 7*s + 4) / (2 - s)
    OK(eta0dd > 2 - 2*s, f"DD threshold above cut threshold, s={s}")
OK((4*F(7,10)**2 - 7*F(7,10) + 4) / (2 - F(7,10)) == F(53,65), "DD eta0(7/10)=53/65")

# ---------- Part C: envelope comparisons (exact equivalences) ----------
for s in sigmas + [F(25,32), F(4,5)]:
    for e in [F(1,2), F(3,5), F(2,3), F(4,5), F(1)]:
        OK((cand_raw(s, e) < ingham(s)) == (e > 2 - 2*s), f"vs Ingham ({s},{e})")
        OK((cand_raw(s, e) < gm2(s)) == (e > F(3,5)), f"vs GM2 iff eta>3/5 ({s},{e})")

# ---------- Part D: strip-peak record b*(eta) = 6/(2+eta) at s* = 1 - eta/2 ----------
def joint_min(s, e):
    c = cand(s, e) if e >= 2 * (1 - s) else INF   # candidate valid only on cut range
    return min(b0(s), c, dd(s, e))

etas_rec = [F(3,5), F(53,65), F(2,3), F(7,10), F(3,4), F(4,5), F(13,15),
            F(1635,1768), F(9,10), F(19,20), F(1)]
for e in etas_rec:
    sstar = 1 - e / 2
    bstar = F(6,1) / (2 + e)
    OK(joint_min(sstar, e) == bstar, f"record value attained at s*={sstar}, eta={e}")
    # exact max over a fine rational grid (step 1/480) + special points
    grid = {F(1,2) + F(j,480) for j in range(0, 241)} | {sstar, F(7,10), F(25,32)}
    mx = max(joint_min(s, e) for s in grid if F(1,2) < s < 1)
    OK(mx == bstar, f"grid max == 6/(2+eta) at eta={e}")
    # threshold behaviour
    if e > F(3,5):
        OK(bstar < F(30,13), f"record moves for eta={e} > 3/5")
OK(F(6,1) / (2 + F(3,5)) == F(30,13), "tie at eta=3/5: record = 30/13")
OK(1 - F(3,5)/2 == F(7,10), "tie at eta=3/5 attained at sigma=7/10")
# record strictly below DD's record for eta in (53/65, 1); tie at 1
dd_records = {F(53,65): F(30,13), F(13,15): F(9,4), F(1635,1768): F(480,221),
              F(19,20): F(74,35), F(1): F(2)}
for e, bdd in dd_records.items():
    OK(F(6,1)/(2+e) <= bdd, f"cand record <= DD record at eta={e}")
    if e < 1:
        OK(F(6,1)/(2+e) < bdd, f"strict at eta={e}")
# DD-record grid cross-check at one eta: max_s min(b0, dd) == published 9/4 at 13/15
grid = {F(1,2) + F(j,480) for j in range(0, 241)} | {F(11,15), F(25,32)}
OK(max(min(b0(s), dd(s, F(13,15))) for s in grid if F(1,2) < s < 1) == F(9,4),
   "DD record 9/4 at eta=13/15 reproduced on grid")

# ---------- Part E: corrected milestone table (exact) ----------
mile = [  # eta, b* = 6/(2+eta), s* = 1-eta/2, c* = (1-eta)/3
    (F(3,5),   F(30,13), F(7,10),  F(2,15)),
    (F(53,65), F(130,61),F(77,130),F(4,65)),
    (F(2,3),   F(9,4),   F(2,3),   F(1,9)),
    (F(7,10),  F(20,9),  F(13,20), F(1,10)),
    (F(3,4),   F(24,11), F(5,8),   F(1,12)),
    (F(4,5),   F(15,7),  F(3,5),   F(1,15)),
    (F(13,15), F(90,43), F(17,30), F(2,45)),
    (F(1),     F(2),     F(1,2),   F(0)),
]
for e, b, sst, c in mile:
    OK(F(6,1)/(2+e) == b, f"milestone b*({e})")
    OK(1 - e/2 == sst, f"milestone s*({e})")
    OK(1 - 2/b == c and (1-e)/3 == c, f"milestone c*({e}) = (1-eta)/3")

# ---------- Part F: stakes check at eta = 13/15 ----------
e = F(13,15)
OK(F(9,1)/(10*e + 7) == F(27,47), "gate arithmetic: e(7/10,13/15) = 27/47")
OK(F(27,47)/F(3,10) == F(90,47), "point b before floor = 90/47")
OK(F(90,47) < 2 and cand(F(7,10), e) == 2, "point statement floors to b = 2 at 7/10")
OK(F(6,1)/(2+e) == F(90,43) and F(90,43) > 2, "record is 90/43 > 2 (NOT full target)")
OK(1 - 2/F(90,43) == F(2,45), "c* = 2/45 at eta = 13/15")
# full-target correction: b* = 2 iff eta = 1
OK(all(F(6,1)/(2+ee) > 2 for ee in [F(4,5), F(9,10), F(99,100)]), "b*>2 below eta=1")
OK(F(6,1)/(2+F(1)) == 2, "full target exactly at eta = 1")

# ---------- Part G: corner checklist arithmetic ----------
for s in sigmas:
    for e in [2-2*s, F(4,5), F(1)]:
        if not (2*(1-s) <= e <= 1):
            continue
        # effective lengths of ALL binding peaks in scope: k nu-hat_k in [1/2, 1]
        for k in range(2, KMAX+1):
            knu = F(k) / (2*(1-s) + k*(e + 2*s - 1))
            OK(F(1,2) <= knu <= 1, f"k*nu-hat in [1/2,1], k={k}, ({s},{e})")
        # k=1 new peak excluded: nu-hat_1 = 1/(1+eta) >= 1/2
        OK(F(1,1)/(1+e) >= F(1,2), f"k=1 peak outside class-I ({s},{e})")
        # y-window: nu-hat_2 <= y_bal (<=> cut) and y_bal <= 1/2 (<=> s+e <= 3/2)
        y = ybal(s, e)
        OK(y >= F(1, 2*(s+e)) or s + e > F(3,2), f"nu-hat_2 <= y ({s},{e})")
        # V^2-vs-q budget: original-detector V^2 = X^{2 s y} <= X
        OK(2*s*y <= 1, f"V^2 <= X budget ({s},{e})")
# sup_k k*nu-hat_k <= 1  <=>  eta >= 2(1-s)  (limit form)
for s in sigmas:
    OK(F(1,1)/((2-2*s) + 2*s - 1) == 1, f"limit effective length = 1 AT cut, s={s}")
# delta_0-interior: record witness strictly inside the strip for eta <= 1-2 delta_0
for e in [F(3,5), F(4,5), F(1) - 2*DELTA0]:
    OK((1 - e/2) - F(1,2) >= DELTA0 or e > 1 - 2*DELTA0, f"delta0-interior eta={e}")
# DD-E1 wrong-gloss (Q_I-dent): the gloss branch (1-eta)+k nu(3-4s) agrees with the
# M-dent branch 1+k nu(3-eta-4s) ONLY at effective length k nu = 1 and sits strictly
# BELOW it for k nu < 1 (the -eta credit is k-free, not k-amplified) — i.e. a literal
# re-derivation from the Q_I-gloss OVER-credits (fail-open) and fabricates a cheaper
# table. Direction check + divergence check:
s, e = F(7,10), F(4,5)
for k in range(2, 6):
    for nu in [F(1,2)/k + F(j,1)*(F(1,2)/(5*k)) for j in range(6)]:  # k nu in [1/2,1]
        gl = (1 - e) + k*nu*(3 - 4*s)
        md = 1 + k*nu*(3 - e - 4*s)
        OK(gl - md == -e*(1 - k*nu), f"gloss-vs-M-dent gap = -eta(1-k nu), k={k}")
        OK(gl <= md, f"gloss over-credits at k nu <= 1, k={k}")
sup_wrong = classI_sup(s, e, ybal(s, e), gloss_wrong=True)
OK(sup_wrong == F(6,11), "wrong-gloss sup at (7/10,4/5) is 6/11")
OK(sup_wrong < 3*(1-s)/(s+e), "Q_I-gloss OVER-credits: 6/11 < 3/5 (fail-open)")
OK(sup_wrong != F(9,1)/(10*e+7), "Q_I-gloss fails to reproduce e(eta)")

print(f"ALL {NCHECK} CHECKS PASS")
