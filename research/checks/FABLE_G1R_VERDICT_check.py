# FABLE G1R COMPARATOR (fail-closed gate G1 retry). Exact Fractions throughout.
# Fresh instrument: no code shared with g1r_eta.py, g2_eta_strip.py, or any vault script.
#
# Sides:
#   CORRECTED (audit corpus, FABLE_CONVERSION_GATES_VERDICT.md SS3 / FABLE_G2_ETA_STRIP.md):
#     per-sigma b_A6(s,eta) = max(2, 3/(s+eta)) on cut eta >= 2(1-s);
#     baseline envelope b0(s) = max(2, min(3/(2-s), 15/(5s+3)));
#     record R_c(eta) = 30/13 (eta<=3/5); 6/(2+eta) (3/5<eta<1); 2 (eta=1), at s* = 1-eta/2.
#   BLIND (FABLE_G1R_ETA.md): staircase game with class-II charge FROZEN at slope 4/5
#     (its input I4 = B1-BANK-11's banked sigma=7/10 slice R_II << X^{1+eps} Y^{-4/5});
#     record R_b(eta) = min(30/13, B(eta)) = 30/13 (eta<=11/15); 4/(1+eta) (11/15<=eta<=1).
#
# Diagnosis instrument: the SAME game machinery with GENERAL class-II slope s_II.
#   B1-BANK-11's own 3-line derivation: R_II << (Y^2 + X) * Y^2 / V_II^2, V_II = (Y^2)^s,
#   Y <= X^{1/2}  =>  R_II << X^{1+eps} * Y^{2-4s}; exponent e_II(y) = 1 - 2y(2s-1).
#   Frozen slope 4/5 == true slope 2(2s-1) iff s = 7/10.

from fractions import Fraction as F

SL, SR = F(1, 2), F(25, 32)
BASE = F(30, 13)
FAILS = []


def check(label, ok):
    print(("PASS " if ok else "FAIL ") + label)
    if not ok:
        FAILS.append(label)


def frac_ceil(x):
    return -((-x.numerator) // x.denominator)


# ---------- general-slope staircase game (my own implementation) ----------
def slope_c(s, eta):
    return min(1 - 2 * s, 3 - eta - 4 * s)          # branch-2 slope (negative)


def game_closed(s, eta, sII):
    """Closed form: crossing of L(y)=1-sII*y with worst-block staircase S(y)."""
    a = -slope_c(s, eta)
    assert a > 0 and sII > 0
    ms = 1 / (2 * (1 - s) + a)                       # m*
    Es = 2 * (1 - s) * ms                            # E*; note a*ms = 1-Es
    kappa = sII * ms / (1 - Es)                      # = sII/a
    k = max(1, frac_ceil(kappa))
    Ek = (k + 1) * Es / (k + Es)                     # plateau level
    mu_k = ms * (k + 1) / (k * (k + Es))             # plateau end
    if (1 - Ek) / sII <= mu_k:                       # line meets plateau in time
        return Ek, ("plateau", k)
    return 2 * k * (1 - s) / (2 * k * (1 - s) + sII), ("rising", k)


def game_brute(s, eta, sII, guard=48):
    """Independent optimum: exhaustive candidate set for min_y max(L, S)."""
    c = slope_c(s, eta)
    a = -c
    ms = 1 / (2 - 2 * s - c)
    Es = 2 * (1 - s) * ms
    Kmax = frac_ceil(sII / a) + 4
    corners = []
    cands = set()
    for k in range(1, Kmax + 1):
        Ek = (k + 1) * Es / (k + Es)
        nu_k = ms / (k + Es)
        corners.append((nu_k, Ek))
        cands.update({nu_k, (1 - Ek) / sII, 1 / (2 * k * (1 - s) + sII),
                      ms * (k + 1) / (k * (k + Es))})
    for i in range(1, guard + 1):
        cands.add(F(3, 2) * i / guard)

    def Ebest(nu):
        best, k = None, 1
        while True:
            m = k * nu
            v = max(2 * m * (1 - s), 1 + m * c)
            best = v if best is None else min(best, v)
            if m > 2:
                break
            k += 1
        return best

    def S(y):
        v = Ebest(y)
        for nu_k, Ek in corners:
            if nu_k <= y:
                v = max(v, Ek)
        return v

    return min(max(1 - sII * y, S(y)) for y in cands if y > 0)


def b_general(s, eta, sII):
    return game_closed(s, eta, sII)[0] / (1 - s)


TRUE = "true"


def b_game(s, eta, mode):
    sII = 2 * (2 * s - 1) if mode == TRUE else F(4, 5)
    return b_general(s, eta, sII)


# ---------- corrected-side objects ----------
def b0(s):
    return max(F(2), min(3 / (2 - s), 15 / (5 * s + 3)))


def bA6(s, eta):
    return max(F(2), 3 / (s + eta)) if eta >= 2 * (1 - s) else None


def p_corr(s, eta):
    v = b0(s)
    w = bA6(s, eta)
    return v if w is None else min(v, w)


def R_corr(eta):
    if eta <= F(3, 5):
        return BASE
    return 6 / (2 + eta)                              # -> 2 at eta = 1


def sstar_corr(eta):
    return 1 - eta / 2


# ---------- blind-side objects (published closed forms, re-implemented) ----------
def R_blind(eta):
    return BASE if eta <= F(11, 15) else 4 / (1 + eta)


def sstar_blind(eta):
    return F(7, 10) if eta < F(11, 15) else (19 - 5 * eta) / F(20)


ETAS = [F(1, 4), F(7, 16), F(1, 2), F(41, 80), F(3, 5), F(53, 65), F(2, 3),
        F(27, 40), F(7, 10), F(11, 15), F(3, 4), F(4, 5), F(13, 15), F(19, 20), F(1)]

print("=" * 78)
print("PART A: corrected record independently re-derived (sup_s of min(b0, bA6))")
print("=" * 78)
for eta in ETAS:
    claim = R_corr(eta)
    cands = {sstar_corr(eta), F(7, 10)}
    grid = [SL + (SR - SL) * j / F(400) for j in range(1, 400)]
    sup = max(p_corr(s, eta) for s in grid + [x for x in cands if SL < x < SR])
    check(f"A sup<=claim & witness attains  eta={eta}: R_c={claim}", sup == claim)
check("A knee tie 30/13 at eta0'=3/5", 6 / (2 + F(3, 5)) == BASE)
check("A b*=2 only at eta=1 (6/(2+eta)=2 => eta=1)", 6 / (2 + F(1)) == 2
      and all(6 / (2 + e) > 2 for e in [F(4, 5), F(13, 15), F(19, 20)]))
check("A milestones 9/4|15/7|90/43 at 2/3|4/5|13/15",
      (R_corr(F(2, 3)), R_corr(F(4, 5)), R_corr(F(13, 15))) == (F(9, 4), F(15, 7), F(90, 43)))
check("A c* = 1-2/b* reproduces 2/15|1/9|1/15|2/45|0",
      [1 - 2 / R_corr(e) for e in [F(3, 5), F(2, 3), F(4, 5), F(13, 15), F(1)]]
      == [F(2, 15), F(1, 9), F(1, 15), F(2, 45), F(0)])
check("A gamma-pair ties (restate): 30/13 at 5/18, 2 at 1/2",
      (5 - 6 * F(5, 18)) / (2 * (1 - F(5, 18))) == BASE
      and (5 - 6 * F(1, 2)) / (2 * (1 - F(1, 2))) == 2)

print()
print("=" * 78)
print("PART B: blind published objects reproduced from its game (frozen slope 4/5)")
print("=" * 78)
for eta in ETAS + [F(1, 1000)]:
    for j in range(1, 120):
        s = SL + (SR - SL) * j / F(120)
        cl = game_closed(s, eta, F(4, 5))[0]
        if cl != game_brute(s, eta, F(4, 5)):
            check(f"B closed==brute at ({s},{eta})", False)
            break
check("B closed form == brute game optimum (frozen 4/5), 16 etas x 119 sigmas", not FAILS)


def B_blind_claim(eta):
    if eta <= F(7, 16):
        return F(32, 13)
    if eta <= F(41, 80):
        return 6 / (2 + eta)
    if eta <= F(27, 40):
        return F(160, 67)
    return 4 / (1 + eta)


for eta in ETAS:
    grid = [SL + (SR - SL) * j / F(400) for j in range(1, 400)]
    sup = max(b_game(s, eta, "frozen") for s in grid + [sstar_blind(eta), 1 - eta / 2]
              if SL < s < SR)
    ok = sup <= B_blind_claim(eta)
    # attained in-strip (grid or witness candidates), or as sigma -> 25/32^- closure
    att = (any(b_game(s, eta, "frozen") == B_blind_claim(eta)
               for s in grid + [sstar_blind(eta), 1 - eta / 2] if SL < s < SR)
           or b_game(SR, eta, "frozen") == B_blind_claim(eta))
    check(f"B strip sup == published B(eta)  eta={eta}: {B_blind_claim(eta)}", ok and att)
check("B record knee 11/15 & milestones 30/13|20/9|15/7",
      4 / (1 + F(11, 15)) == BASE
      and (R_blind(F(2, 3)), R_blind(F(4, 5)), R_blind(F(13, 15)))
      == (BASE, F(20, 9), F(15, 7)))
check("B blind classical sigma=7/10 slice ties 30/13 (frozen slope exact there)",
      b_game(F(7, 10), F(1, 10**6), "frozen") == BASE)

print()
print("=" * 78)
print("PART C: RECORD-LEVEL COMPARISON (the gate) -- exact, threshold-by-threshold")
print("=" * 78)
DIV = []
for (label, corr, blind) in [
    ("closed form (3/5,1): 6/(2+eta) vs 4/(1+eta)", "6/(2+eta)", "4/(1+eta)"),
    ("knee (first): 3/5 vs 11/15", F(3, 5), F(11, 15)),
    ("tie-point of 30/13: 3/5 vs 11/15", F(3, 5), F(11, 15)),
]:
    same = corr == blind
    print(("AGREE " if same else "DIVERGE ") + label)
    if not same:
        DIV.append(label)
for eta in [F(53, 65), F(2, 3), F(7, 10), F(11, 15), F(3, 4), F(4, 5), F(13, 15), F(19, 20), F(1)]:
    rc, rb = R_corr(eta), R_blind(eta)
    sc, sb = sstar_corr(eta), sstar_blind(eta)
    tag = "AGREE" if (rc, sc) == (rb, sb) else ("VALUE-AGREE/locus-diff" if rc == rb else "DIVERGE")
    print(f"  eta={str(eta):7} R_c={str(rc):7} @ s*={str(sc):7} | R_b={str(rb):7} @ s*={str(sb):9} {tag}")
    if rc != rb:
        DIV.append(f"record value at eta={eta}: {rc} vs {rb}")
    elif sc != sb:
        DIV.append(f"binding s* at eta={eta}: {sc} vs {sb} (values tie at {rc})")
check("C agreement region eta<=3/5: both 30/13",
      all(R_corr(e) == R_blind(e) == BASE for e in [F(1, 4), F(1, 2), F(3, 5)]))
check("C b*=2 knee: both exactly at eta=1 (values)", R_corr(F(1)) == R_blind(F(1)) == 2)
check("C blind >= corrected everywhere, strict on (3/5,1)",
      all(R_blind(e) > R_corr(e) for e in [F(53, 65), F(2, 3), F(11, 15), F(4, 5), F(13, 15), F(19, 20)])
      and 4 * (2 + F(4, 5)) - 6 * (1 + F(4, 5)) == 2 * (1 - F(4, 5)))
print(f"\nRECORD-LEVEL DIVERGENCES: {len(DIV)}  => GATE (G1R-eta) " +
      ("CLEARS" if not DIV else "FAILS"))

print()
print("=" * 78)
print("PART D: DIAGNOSIS -- which side erred")
print("=" * 78)
# D1: the two class-II charges agree only at sigma = 7/10
check("D1 1-(4/5)y == 1-2y(2s-1) iff s=7/10", 2 * (2 * F(7, 10) - 1) == F(4, 5)
      and all(2 * (2 * s - 1) != F(4, 5) for s in [F(3, 5), F(2, 3), F(3, 4), F(25, 32)]))
# D2: BANK-11's own 3-line derivation is sigma-dependent: exponent 2-4s, slice -4/5
check("D2 BANK-11 slice: 2-4s = -4/5 at s=7/10; e_II(y)=1+y(2-4s)=1-2y(2s-1)",
      2 - 4 * F(7, 10) == F(-4, 5)
      and all(1 + y * (2 - 4 * s) == 1 - 2 * y * (2 * s - 1)
              for y in [F(1, 3), F(5, 13)] for s in [F(3, 5), F(7, 10), F(3, 4)]))
# D3: my general-slope closed form == brute optimum at the TRUE slope
ok = True
for eta in ETAS:
    for j in range(1, 120):
        s = SL + (SR - SL) * j / F(120)
        if game_closed(s, eta, 2 * (2 * s - 1))[0] != game_brute(s, eta, 2 * (2 * s - 1)):
            ok = False
check("D3 closed==brute at TRUE slope 2(2s-1), 15 etas x 119 sigmas", ok)
# D4: TRUE slope => classical game == Ingham 3/(2-s) for ALL s (kappa = 2 exactly)
check("D4 true slope: classical game == Ingham 3/(2-s) uniformly in-strip",
      all(b_game(s, F(1, 10**6), TRUE) == 3 / (2 - s)
          for s in [SL + (SR - SL) * j / F(97) for j in range(1, 97)]))
# D5: TRUE slope => premise game == 3/(s+eta) on the strict cut range, off the b=2
# floor region (G2-eta: on s+eta >= 3/2 the cap y <= 1/2 + diagonal floor give b = 2,
# a constraint outside the un-floored game; both sides agree the price floors at 2)
ok = True
for eta in [F(2, 3), F(7, 10), F(3, 4), F(4, 5), F(13, 15), F(19, 20)]:
    for j in range(1, 97):
        s = SL + (SR - SL) * j / F(97)
        if eta > 2 * (1 - s) and s > 1 - eta / 2 and s + eta < F(3, 2):
            if b_game(s, eta, TRUE) != 3 / (s + eta):
                ok = False
check("D5 true slope: game price == 3/(s+eta) == b_A6 on strict cut, s+eta<3/2", ok)
# D6: TRUE-slope game strip record == corrected record at every knee/milestone
ok = True
for eta in [F(53, 65), F(2, 3), F(7, 10), F(3, 4), F(4, 5), F(13, 15), F(19, 20)]:
    grid = [SL + (SR - SL) * j / F(400) for j in range(1, 400)] + [sstar_corr(eta)]
    sup = max(b_game(s, eta, TRUE) for s in grid if SL < s < SR)
    if min(BASE, sup) != R_corr(eta):
        ok = False
check("D6 blind MACHINERY + true slope reproduces corrected record 6/(2+eta) exactly", ok)
# D7: frozen-slope artifacts (blind record branch lives in a regime absent at true slope)
check("D7a frozen classical b(3/5) = 25/12 < 15/7 Ingham (super-envelope artifact)",
      b_game(F(3, 5), F(1, 10**6), "frozen") == F(25, 12) and F(25, 12) < F(15, 7))
check("D7b flat k=1 regime: frozen needs a>=4/5 (in-strip for eta>27/40); true slope"
      " needs a>=2(2s-1) <=> eta>=1 -- blind record branch nonexistent at true slope",
      (4 * F(3, 4) + F(4, 5) - 3 >= F(4, 5))
      and all(4 * s + eta - 3 < 2 * (2 * s - 1) for s in [F(7, 10), F(3, 4), F(25, 32)]
              for eta in [F(11, 15), F(4, 5), F(13, 15), F(19, 20)]))

print()
print("=" * 78)
print(f"SUMMARY: divergences={len(DIV)}, check failures={len(FAILS)}")
print("GATE (G1R): FAILS (eta record-level divergence; gamma deliverable ABSENT).")
print("DIAGNOSIS: blind side solved the (I4)-mis-specified game (class-II slope frozen")
print("at the sigma=7/10 slice 4/5); with BANK-11's true general-sigma slope 2(2s-1)")
print("the SAME blind machinery reproduces the corrected corpus exactly (D3-D6).")
print("=" * 78)
assert not FAILS, FAILS
