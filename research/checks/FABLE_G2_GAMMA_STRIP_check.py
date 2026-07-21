# G2-gamma STRIP: executed sigma-strip analysis of the A6-repaired conversion table
# b_A6(gamma) = 30/(8+18*gamma) at sigma = 7/10, generalized to sigma in (1/2, 25/32).
# Exact Fractions throughout; breakpoint-exact piecewise-linear sup; full sup/inf executed.
#
# Mission normalizations: X = 2^j*T, conductors 2^j >= X^{2/15}; detector length N = X^nu,
# V = N^sigma; premise (G_off^gamma): G_off << X^eps Q_I^{1/2} R^{2-gamma} on mission
# value-selected systems (M in [X^{1/2}, X^{1+eps}], U <= max(1, V^2/q), rows 1-separated).
#
# TOOLS at class-I length nu (effective powered length m = k*nu):
#   classical C_k : max(2m(1-s), 1 + m(1-2s))            [hybrid MVT, Q_I <= 2X, rho-free]
#   premise  G_k  : max(2m(1-s), Pdec(m))  legal iff m in [1/2, 1], where Pdec is the
#     CONDUCTOR-SUP of the premise-priced decreasing branch over rho = log_X q in [2/15, 1]:
#       unsplit (U = T legal iff 2*s*m >= 1 or rho = 1):  (1/2 + m(1-2s))/gamma
#       U-truncated at V^2/q (rho <= 2sm < 1): 1 - 2sm + m(1-s)/gamma   [J = X^{1-2sm} subs]
#       U-truncated at 1 (2sm < rho < 1):      1 - rho + (rho/2 + m(1-2s))/gamma
#     identities: naive - split = (1-2sm)(1/(2g)-1);  naive - rho-piece = (1-rho)(1/(2g)-1)
#     => for gamma <= 1/2 the rho-sup equals the naive value (attained legally at rho = 1);
#        for gamma > 1/2 the split piece dominates. Implemented exactly below.
# class-II (B1-BANK-11 at general sigma): e_II(y) = 1 + 2y(1-2s), needs y <= 1/2.
#
# Candidate closed forms (to be VERIFIED against the executed optimization):
#   p2(s) = 3(1-s)/(2-s)  (Ingham; classical k=2 peak, balanced)     [b = 3/(2-s)]
#   e_A6(s,g) = 3(1-s)/D, D = 2(2s-1) + 6g(1-s)                      [b_A6 = 3/D]
#   e_route = max(2(1-s), min(p2, e_A6));  y* = (1 - e_route)/(2(2s-1))
#   thresholds: g2(s) = (4-5s)/(6(1-s))  [cut of k=2 peak; tie with Ingham]
#               gH(s) = (13-15s)/(30(1-s)) [tie with two-power 15/(5s+3)]
#               gfloor(s) = (7-8s)/(12(1-s)) [b = 2]
#   record: b(s,g) = max(2, min(3/(2-s), 15/(5s+3), 1/g, 3/D))
#   STRIP PEAK: sigma_c(g) = (4-6g)/(5-6g);  bstar(g) = (5-6g)/(2(1-g)) on (5/18, 1/2)
#
# Run: python3 g2_gamma_strip.py

from fractions import Fraction as F
import itertools, sys

D0 = F(1, 10)          # delta_0 (audit convention)
KMAX = 10              # k <= O(1/delta_0); K = 10 covers m = k*nu in [1/2,1] for nu >= 1/10
HALF = F(1, 2)
CHECKS = [0, 0]        # pass, fail
FAILS = []

def chk(name, cond):
    CHECKS[0 if cond else 1] += 1
    if not cond:
        FAILS.append(name)

def pdec_rho_sup(m, s, g):
    """Conductor-sup of the premise decreasing branch at effective length m (exact)."""
    naive = (HALF + m * (1 - 2 * s)) / g
    if 2 * s * m >= 1:
        return naive                       # U = T legal at every rho; rho-free
    split = 1 - 2 * s * m + m * (1 - s) / g
    return max(naive, split)               # rho-sup over both U-truncated regimes

def price_nu(nu, s, g, premise=True):
    """Pointwise-in-length price at class-I length nu: min over tools (exact)."""
    best = None
    for k in range(1, KMAX + 1):
        m = k * nu
        A = 2 * m * (1 - s)
        dec = 1 + m * (1 - 2 * s)          # classical branch 2
        if premise and HALF <= m <= 1:
            dec = min(dec, pdec_rho_sup(m, s, g))
        v = max(A, dec)
        best = v if best is None else min(best, v)
    return best

def lines_for(s, g):
    """All (slope, intercept) lines in nu appearing in any branch, k <= KMAX."""
    L = set()
    for k in range(1, KMAX + 1):
        L.add((2 * k * (1 - s), F(0)))                                  # A_k
        L.add((k * (1 - 2 * s), F(1)))                                  # B_k classical dec
        L.add((k * (1 - 2 * s) / g, HALF / g))                          # premise naive
        L.add((k * ((1 - s) / g - 2 * s), F(1)))                        # premise split
    return sorted(L)

def sup_candidates(s, g, ymax):
    """Breakpoint-exact candidate nu set on [D0, ymax]."""
    cands = {D0, ymax}
    for k in range(1, KMAX + 1):
        for b in (F(1, 2 * k), F(1, k), F(1, 1) / (2 * s * k)):         # legality bnds
            if D0 <= b <= ymax:
                cands.add(b)
    L = lines_for(s, g)
    for (a1, b1), (a2, b2) in itertools.combinations(L, 2):
        if a1 != a2:
            x = (b2 - b1) / (a1 - a2)
            if D0 <= x <= ymax:
                cands.add(x)
    return cands

def supI(s, g, y, cands_half=None):
    """sup over nu in [D0, y] of price_nu — exact, breakpoint-exact."""
    if cands_half is None:
        cands_half = sup_candidates(s, g, HALF)
    return max(price_nu(nu, s, g) for nu in cands_half if nu <= y)

def eII(y, s):
    return 1 + 2 * y * (1 - 2 * s)

def closed_forms(s, g):
    p2 = 3 * (1 - s) / (2 - s)
    D = 2 * (2 * s - 1) + 6 * g * (1 - s)
    eA6 = 3 * (1 - s) / D
    er = max(2 * (1 - s), min(p2, eA6))
    ystar = (1 - er) / (2 * (2 * s - 1))
    return p2, eA6, er, ystar

def record_b(s, g):
    """Conditional per-sigma family record b(s,g) (candidate closed form)."""
    D = 2 * (2 * s - 1) + 6 * g * (1 - s)
    return max(F(2), min(F(3) / (2 - s), F(15) / (5 * s + 3), 1 / g, F(3) / D))

# ---------------------------------------------------------------- grids
SIG_BASE = [F(1, 2) + F(i, 64) for i in range(1, 18)]                   # (1/2, 49/64]
SIG_BASE += [F(3, 5), F(5, 8), F(2, 3), F(7, 10), F(101, 200), F(159, 320),
             F(23, 32), F(3, 4), F(49, 64)]
SIG_BASE = sorted(set(s for s in SIG_BASE if F(1, 2) < s < F(25, 32)))

GAMMAS = [F(1, 5), F(1, 4), F(5, 18), F(2, 7), F(3, 10), F(11, 36), F(1, 3),
          F(12, 35), F(13, 36), F(7, 18), F(2, 5), F(5, 12), F(13, 30),
          F(4, 9), F(9, 20), F(47, 96), F(1, 2), F(5, 9), F(3, 5)]

# ------------------------------------------------- PART 1: sigma=7/10 regression
s = F(7, 10)
for g in GAMMAS:
    _, _, er, ystar = closed_forms(s, g)
    if g <= F(5, 18):
        chk(f"reg 7/10 g={g} Ingham", er == F(9, 13))
    elif g < F(7, 18):
        chk(f"reg 7/10 g={g} table", er == F(9) / (8 + 18 * g))
    else:
        chk(f"reg 7/10 g={g} floor", er == F(3, 5))

# ------------------------------------------------- PART 2: executed sup/inf == closed form
GRID_FAILS = 0
for s in SIG_BASE:
    ch = None
    for g in GAMMAS:
        if g > HALF:
            continue                        # closed form claimed on gamma <= 1/2 only
        p2, eA6, er, ystar = closed_forms(s, g)
        ch = sup_candidates(s, g, HALF)
        # feasibility of the rebalanced cutoff
        chk(f"y in range s={s} g={g}", D0 < ystar <= HALF)
        gfloor = (7 - 8 * s) / (12 * (1 - s))
        chk(f"y=1/2 iff floor s={s} g={g}", (ystar == HALF) == (g >= gfloor))
        # balance: class-II at y* equals the target
        chk(f"balance s={s} g={g}", eII(ystar, s) == er)
        # EXECUTED sup equals the closed form at y*
        sI = supI(s, g, ystar, ch)
        chk(f"supI==er s={s} g={g}", sI == er)
        # optimality of y*: perturbing y in both directions cannot beat er
        for dy in (F(-1, 64), F(1, 64)):
            y2 = ystar + dy
            if D0 < y2 <= HALF:
                val = max(supI(s, g, y2, ch), eII(y2, s))
                chk(f"y-opt s={s} g={g} dy={dy}", val >= er)
        # threshold structure
        g2 = (4 - 5 * s) / (6 * (1 - s))
        chk(f"tie@g2 s={s} g={g}", (eA6 >= p2) == (g <= g2))

# ------------------------------------------------- PART 3: corner identities (exact)
for s in SIG_BASE:
    for m in [HALF + F(i, 20) for i in range(0, 11)]:                   # m in [1/2, 1]
        chk(f"m-scope 2sm>1/2 s={s} m={m}", 2 * s * m > HALF)           # rho0-consumer
        for g in GAMMAS:
            naive = (HALF + m * (1 - 2 * s)) / g
            split = 1 - 2 * s * m + m * (1 - s) / g
            chk(f"split-id s={s} m={m} g={g}",
                naive - split == (1 - 2 * s * m) * (1 / (2 * g) - 1))
            for rho in (F(2, 15), F(1, 3), F(2, 3), F(9, 10)):
                piece = 1 - rho + (rho / 2 + m * (1 - 2 * s)) / g
                chk(f"rho-id s={s} m={m} g={g} r={rho}",
                    naive - piece == (1 - rho) * (1 / (2 * g) - 1))
            if g <= HALF and 2 * s * m < 1:
                chk(f"corner nonbinding s={s} m={m} g={g}", split <= naive)
            if g > HALF and 2 * s * m < 1:
                chk(f"corner binds g>1/2 s={s} m={m} g={g}", split >= naive)

# display-corner activation locus at the binding configuration: 2*s*mhat >= 1 iff g <= 1/3
for s in SIG_BASE:
    for g in GAMMAS:
        Dk = 6 * g * (1 - s) + 2 * (2 * s - 1)
        if Dk <= 0:
            continue
        mhat = 1 / Dk                       # m at the k=2 cut-peak
        chk(f"activation s={s} g={g}", (2 * s * mhat >= 1) == (g <= F(1, 3)))
        g2 = (4 - 5 * s) / (6 * (1 - s))
        if g2 <= g <= F(2, 3):              # improving range: legality window of mhat
            chk(f"mhat window s={s} g={g}", HALF <= mhat <= 1)

# ------------------------------------------------- PART 4: THE STRIP PEAK (decisive)
def bstar_pred(g):
    if g <= F(5, 18):
        return F(30, 13)
    if g >= HALF:
        return F(2)
    return (5 - 6 * g) / (2 * (1 - g))

for g in GAMMAS:
    # per-gamma sigma grid enriched with the predicted peak location
    sc = (4 - 6 * g) / (5 - 6 * g) if g < HALF else None
    sgrid = list(SIG_BASE)
    if sc is not None and F(1, 2) < sc < F(25, 32):
        sgrid += [sc, sc - F(1, 64), sc + F(1, 64)]
        sgrid = [x for x in sorted(set(sgrid)) if F(1, 2) < x < F(25, 32)]
    vals = {s: record_b(s, g) for s in sgrid}
    bs = max(vals.values())
    bp = bstar_pred(g)
    chk(f"strip sup <= pred g={g}", bs <= bp)
    if g <= F(5, 18):
        chk(f"peak@7/10 g={g}", vals[F(7, 10)] == F(30, 13) and bs == F(30, 13))
    elif g < HALF:
        chk(f"sigma_c in strip g={g}", F(1, 2) < sc <= F(7, 10))
        chk(f"peak value g={g}", vals[sc] == bp)
        for pert in (sc - F(1, 64), sc + F(1, 64)):
            if pert in vals:                # perturbation inside the open strip
                chk(f"interior peak g={g} p={pert}", vals[pert] < bp)
        # capped ABOVE the candidate table: exact factorization -2(18g-5)(3g-2)
        cand = F(30) / (8 + 18 * g)
        chk(f"cap>candidate g={g}", bp > cand)
        chk(f"factorization g={g}",
            (5 - 6 * g) * (8 + 18 * g) - 60 * (1 - g) == -2 * (18 * g - 5) * (3 * g - 2))
        # strict improvement over the operative DC record
        chk(f"beats DC g={g}", bp < min(F(30, 13), 1 / g))
    else:
        chk(f"floor g={g}", bs == 2)

# threshold survives strip-uniformly: bstar < 30/13 iff g > 5/18
for g in GAMMAS:
    chk(f"g0 survives g={g}", (bstar_pred(g) < F(30, 13)) == (g > F(5, 18)))

# dial constant of the corrected table: c*(g) = (1-2g)/(5-6g), tie 2/15 at 5/18
for g in [F(5, 18), F(3, 10), F(1, 3), F(13, 36), F(7, 18), F(2, 5), F(13, 30), F(9, 20), F(1, 2)]:
    b = bstar_pred(g)
    cstar = 1 - 2 / b
    chk(f"c* formula g={g}", cstar == (1 - 2 * g) / (5 - 6 * g) if g <= HALF else cstar == 0)
chk("c* tie at 5/18", (1 - F(2) / bstar_pred(F(5, 18))) == F(2, 15))

# comparison rows for the deliverable
print("g      | cand 30/(8+18g) | strip bstar (5-6g)/(2(1-g)) | DC min(30/13,1/g) | c*strip")
for g in [F(5, 18), F(3, 10), F(1, 3), F(13, 36), F(7, 18), F(2, 5), F(13, 30), F(9, 20), F(47, 96), F(1, 2)]:
    cand = max(F(2), F(30) / (8 + 18 * g))
    bp = bstar_pred(g)
    dc = min(F(30, 13), max(F(2), 1 / g))
    print(f"{str(g):6} | {str(cand):15} | {str(bp):27} | {str(dc):17} | {str(1-2/bp)}")

# ------------------------------------------------- PART 5: right shoulder + DC subsumption
for s in SIG_BASE:
    for g in GAMMAS:
        D = 2 * (2 * s - 1) + 6 * g * (1 - s)
        chk(f"DC subsumed s={s} g={g}", (F(3) / D < 1 / g) == (g < F(2, 3)))
    gH = (13 - 15 * s) / (30 * (1 - s))
    g2 = (4 - 5 * s) / (6 * (1 - s))
    chk(f"gH vs g2 order s={s}", (gH >= g2) == (s >= F(7, 10)))
chk("gH(7/10)=g2(7/10)=5/18", (13 - F(21, 2)) / (30 * F(3, 10)) == F(5, 18))
chk("g2(25/32)=1/14", (4 - 5 * F(25, 32)) / (6 * (1 - F(25, 32))) == F(1, 14))
chk("gfloor(7/10)=7/18", (7 - 8 * F(7, 10)) / (12 * F(3, 10)) == F(7, 18))
chk("sigma_c(1/2)=1/2", (4 - 3) / F(2) == HALF)
chk("sigma_c(5/18)=7/10", (4 - F(30, 18)) / (5 - F(30, 18)) == F(7, 10))

print(f"\nPASS {CHECKS[0]} / FAIL {CHECKS[1]}")
if FAILS:
    print("FAILED:", FAILS[:20])
    sys.exit(1)
print("ALL CHECKS PASS")
