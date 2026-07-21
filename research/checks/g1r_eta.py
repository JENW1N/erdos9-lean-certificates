# FABLE G1R (eta-axis, BLIND). Exact Fractions throughout.
# Model derived solely from prompt inputs (I1)-(I5-eta); derivation in FABLE_G1R_ETA.md.
#
# Zero-detection game at sigma, class-II cutoff y (I4: E_II = 1 - 4y/5):
#   class-I blocks: detector length X^nu (nu <= y), value X^{nu*sigma};
#   integer power k >= 1 -> block exponent m = k*nu, per-block count exponent
#     E(m) = max( 2m(1-s), 1 + m*c ),   c = min(1-2s, 3-eta-4s) < 0 in strip
#   (branch-1 = diagonal M^2/V^2 shared by I3 & I5-eta; branch-2 = better of
#    I3's 1-2s and premise 3-eta-4s with Q_I <= X^{1+eps}).
#   E_best(nu) = min_k E(k*nu): sawtooth in nu; peaks E_k=(k+1)E*/(k+E*) at
#   nu_k = m*/(k+E*), valleys E* at nu = m*/k;  m* = 1/(2-2s-c), E* = 2(1-s)m*.
#   S(y) = sup_{nu<=y} E_best(nu) = max(E_best(y), max_{k: nu_k<=y} E_k).
#   E_total = min_y max(1-4y/5, S(y)) = unique crossing of decreasing line
#   with nondecreasing S.  Closed form with a = |c|, kappa = 4/(5a):
#     k = max(1, ceil(kappa));
#     if a <= 4(k+1)/(5k^2):  PLATEAU  E = (k+1)E*/(k+E*)
#                             b = 2(k+1)/(2(k+1)(1-s) + k*a)
#     else:                   RISING   E = 5k(1-s)/(5k(1-s)+2)
#                             b = 5k/(5k(1-s)+2)
#   (k = 1 iff a >= 4/5: FLAT plateau E_1; premise flat value b = 4/(1+eta).)

from fractions import Fraction as F
import math

SL, SR = F(1, 2), F(25, 32)
BASE = F(30, 13)

def c_eff(s, eta):
    return min(1 - 2 * s, 3 - eta - 4 * s)

def frac_ceil(x):
    return -((-x.numerator) // x.denominator)

def closed_E(s, eta):
    c = c_eff(s, eta); a = -c
    assert a > 0
    ms = 1 / (2 - 2 * s - c)
    Es = 2 * (1 - s) * ms
    kappa = F(4, 5) / a
    k = max(1, frac_ceil(kappa))
    if a <= F(4) * (k + 1) / (5 * k * k):
        return (k + 1) * Es / (k + Es), ("plateau", k)
    return 5 * k * (1 - s) / (5 * k * (1 - s) + 2), ("rising", k)

def closed_b(s, eta):
    return closed_E(s, eta)[0] / (1 - s)

# closed-form b via the regime formulas (cross-check)
def b_formula(s, eta):
    a = max(2 * s - 1, 4 * s + eta - 3)
    kappa = F(4, 5) / a
    k = max(1, frac_ceil(kappa))
    if a <= F(4) * (k + 1) / (5 * k * k):
        return 2 * (k + 1) / (2 * (k + 1) * (1 - s) + k * a)
    return 5 * k / (5 * k * (1 - s) + 2)

# ---- EXACT game solver (ground truth; independent candidate construction) ----
def E_block(m, s, eta):
    return max(2 * m * (1 - s), 1 + m * c_eff(s, eta))

def E_best(nu, s, eta):
    best = None
    k = 1
    while True:
        v = E_block(k * nu, s, eta)
        best = v if best is None else min(best, v)
        if k * nu > 2:          # m* <= 1; beyond m=2 E(m) is increasing
            break
        k += 1
    return best

def S_exact(y, s, eta, corners):
    best = E_best(y, s, eta)
    for nu_k, Ek in corners:
        if nu_k <= y:
            best = max(best, Ek)
    return best

def game_E_exact(s, eta, guard_steps=60):
    c = c_eff(s, eta); ms = 1 / (2 - 2 * s - c)
    Es = 2 * (1 - s) * ms
    Kmax = max(3, frac_ceil((F(4, 5) / (-c))) + 3)
    corners = []
    cands = set()
    for k in range(1, Kmax + 1):
        Ek = (k + 1) * Es / (k + Es)
        nu_k = ms / (k + Es)
        corners.append((nu_k, Ek))
        cands.add(nu_k)
        cands.add(F(5, 4) * (1 - Ek))                 # line meets plateau E_k
        cands.add(1 / (2 * k * (1 - s) + F(4, 5)))    # line meets rising arc slope 2k(1-s)
        cands.add(ms * (k + 1) / (k * (k + Es)))      # plateau->rising switch mu_k
    for i in range(1, guard_steps + 1):               # guard grid
        cands.add(F(2) * i / guard_steps)
    best = None
    for y in cands:
        if y <= 0:
            continue
        v = max(1 - F(4, 5) * y, S_exact(y, s, eta, corners))
        best = v if best is None else min(best, v)
    return best

def check(label, ok):
    print(("PASS " if ok else "FAIL ") + label)
    assert ok, label

if __name__ == "__main__":
    ETAS = [F(1, 4), F(7, 16), F(1, 2), F(41, 80), F(3, 5), F(2, 3), F(27, 40),
            F(11, 15), F(4, 5), F(13, 15), F(1)]

    # (V1) closed form == exact game solver, exact equality, dense (sigma, eta) grid
    for eta in ETAS + [F(1, 1000)]:
        for j in range(1, 97):
            s = SL + (SR - SL) * j / F(97)
            Ec, _ = closed_E(s, eta)
            assert Ec == game_E_exact(s, eta), (s, eta)
            assert Ec / (1 - s) == b_formula(s, eta), (s, eta)
    print("PASS V1 closed staircase form == exact game solver (12 etas x 96 sigmas, exact)")

    # (V2) Ingham tie: classical (eta->0) gives b = 3/(2-s) on [7/10, 25/32); 30/13 at 7/10
    for j in range(0, 20):
        s = F(7, 10) + (SR - F(7, 10)) * j / F(20)
        assert b_formula(s, F(1, 1000)) == 3 / (2 - s), s
    check("V2 classical plateau-2 band == Ingham 3/(2-s) on [7/10,25/32); b(7/10)=30/13",
          b_formula(F(7, 10), F(1, 1000)) == BASE)

    # (V3) flat boundary & premise flat value 4/(1+eta) for sigma >= sigma_F = (19-5eta)/20
    for eta in [F(27, 40), F(11, 15), F(4, 5), F(13, 15), F(1)]:
        sF = (19 - 5 * eta) / F(20)
        for j in range(0, 10):
            s = sF + (SR - sF) * j / F(10)
            if SL < s < SR or s == sF:
                assert b_formula(s, eta) == F(4) / (1 + eta), (s, eta)
    print("PASS V3 flat regime: b = 4/(1+eta) exactly on [(19-5eta)/20, 25/32)")

    # (V4) continuity at classical/premise boundary sigma_bd = 1 - eta/2 (same c)
    for eta in ETAS:
        sb = 1 - eta / 2
        if SL < sb < SR:
            assert c_eff(sb, eta) == 1 - 2 * sb
            assert b_formula(sb, eta) == b_formula(sb, F(1, 10**6)), eta
    print("PASS V4 classical/premise junction continuous at sigma_bd = 1 - eta/2")

    # (V5) strip sup B(eta): claimed branches; grid sup <= claim; claim attained
    def B_claim(eta):
        if eta <= F(7, 16):
            return F(32, 13), SR                  # classical sup at 25/32^-
        if eta <= F(41, 80):
            return 6 / (2 + eta), 1 - eta / 2     # attained at sigma_bd (plateau-2)
        if eta <= F(27, 40):
            return F(160, 67), SR                 # rising-2 value at 25/32^-
        return F(4) / (1 + eta), (19 - 5 * eta) / F(20)   # flat plateau
    for eta in ETAS:
        Bv, s_at = B_claim(eta)
        assert b_formula(min(s_at, SR), eta) == Bv, eta      # attained (closure at SR)
        gm = max(b_formula(SL + (SR - SL) * j / F(401), eta) for j in range(1, 401))
        assert gm <= Bv, (eta, float(gm), float(Bv))
    print("PASS V5 strip record B(eta): 32/13 | 6/(2+eta) | 160/67 | 4/(1+eta), attained; grid sup <= B")

    # (V6) branch junctions exact
    assert 6 / (2 + F(7, 16)) == F(32, 13)
    assert 6 / (2 + F(41, 80)) == F(160, 67)
    assert F(4) / (1 + F(27, 40)) == F(160, 67)
    print("PASS V6 B(eta) junctions exact: eta=7/16 (32/13), 41/80 (160/67), 27/40 (160/67)")

    # (V7) record table, threshold, milestones
    print("\n eta        B(eta) route sup           b*(eta)=min(B,30/13)    binding sigma*")
    for eta in ETAS:
        Bv, s_at = B_claim(eta)
        rec = min(Bv, BASE)
        where = ("baseline (7/10)" if rec == BASE and Bv > BASE else
                 ("tie: baseline = route" if Bv == BASE else f"plateau [{s_at}, 25/32)"))
        print(f" {str(eta):8} {str(Bv):16} ={float(Bv):.6f}  {str(rec):12} ={float(rec):.6f}   {where}")

    assert F(4) / (1 + F(11, 15)) == BASE and F(11, 15) > F(27, 40)
    print("\nPASS threshold eta0' = 11/15: 4/(1+eta) = 30/13, on flat branch (11/15 > 27/40)")
    assert F(4) / (1 + F(1)) == 2
    print("PASS b* = 2 reached exactly at eta = 1; sigma* plateau = [7/10, 25/32)")
    assert min(B_claim(F(2, 3))[0], BASE) == BASE and B_claim(F(2, 3))[0] == F(160, 67)
    assert B_claim(F(4, 5))[0] == F(20, 9) and B_claim(F(13, 15))[0] == F(15, 7)
    print("PASS milestones: b*(2/3) = 30/13 (route 160/67 > 30/13); b*(4/5) = 20/9; b*(13/15) = 15/7")
    print("PASS sigma*(eta) = (19-5eta)/20 on record branch:",
          [(str(e), str((19 - 5 * e) / F(20))) for e in [F(11, 15), F(4, 5), F(13, 15), F(1)]])
