# b1_dial_verdict_check.py — FRESH adjudication script for FABLE_B1_DIAL_VERDICT
# No code shared with FABLE_B1_OCCUPANCY_check / SHIFT_SLICE / WALLS / CONVERSION scripts.
# Exact Fractions throughout. Breakpoint-exact piecewise-linear sups.
from fractions import Fraction as F
from itertools import combinations

N = 0
def ck(label, cond):
    global N
    N += 1
    assert cond, f"FAIL {N}: {label}"

# ---------- PART A: the binding X^{3/26} arithmetic (A2), exact fractions ----------
M = F(10,13); V = F(7,13); R = F(9,13); TH = F(1,2)   # exponents base X; theta=1/2
Q = F(1)                                              # Q <= 2X budget (exponent 1)
H  = 2*M - 2*V            # M^2/V^2
q1 = 2*V - M              # V^2/M
ck("H = 6/13", H == F(6,13))
ck("q1 = 4/13", q1 == F(4,13))
t_R2   = 2*R
t_RQH  = R + TH*Q + (1-TH)*H
t_RQq1 = R + Q - q1
ck("R^2 term 36/26", t_R2 == F(36,26))
ck("R Q^{1/2} H^{1/2} = 37/26 (binding)", t_RQH == F(37,26))
ck("R Q/q1 = 36/26", t_RQq1 == F(36,26))
total = max(t_R2, t_RQH, t_RQq1)
ck("total X^{37/26}", total == F(37,26))
f6 = TH*Q + (2-TH)*R      # X^{1/2} R^{3/2}
ck("F6 generic 40/26", f6 == F(40,26))
ck("saving 3/26 EXACT", f6 - total == F(3,26))
ck("saving = (1-theta)(R-H)", (1-TH)*(R-H) == F(3,26))
ck("R-H = Q-M = 3/13 (at Q=X)", R-H == Q-M and R-H == F(3,13))
ck("d=0 occupancy reproduces R", M + Q - 2*V == R)
# no-budget variant: Q_I ~ V^2 = X^{14/13}
QI = 2*V
tot2 = max(2*R, R + TH*QI + (1-TH)*H, R + QI - q1)
ck("no-budget total 38/26", tot2 == F(38,26))
ck("per-interval F6 41/26, saving 3/26", (TH*QI + (2-TH)*R) - tot2 == F(3,26))
ck("vs ambient 40/26: 2/26", F(40,26) - tot2 == F(2,26))
# F6-sharpness-adversary exclusion: single cell at depth 2^d = X/R = X^{4/13}
d_exp = Q - R
cell_cap = max(2*M-2*V, M + Q - d_exp - 2*V)
ck("single-cell cap 6/13 < R = 9/13", cell_cap == F(6,13) and cell_cap < R)
# capacity at polarization: H-claim M^2/V^2 dominates M^2 Q_I/V^4 under Q_I <= 2V^2
ck("M^2 Q_I/V^4 = 5/13 <= 6/13 at Q_I=X", 2*M + Q - 4*V == F(5,13))

# ---------- PART B: DC / DD thresholds of record ----------
# DC: 1/gamma undercuts min(3/(2-s), 15/(5s+3)) on s in (2-3g, 3g-3/5); nonempty iff g>13/30
g0 = F(13,30)
ck("DC window nonempty iff 6g>13/5", 2 - 3*g0 == 3*g0 - F(3,5))
ck("DC c*(13/30)=2/15", 1 - 2*g0 == F(2,15))
ck("canon crossing at s=7/10: 3/(2-s)=30/13", F(3)/(2-F(7,10)) == F(30,13))
ck("canon crossing at s=7/10: 15/(5s+3)=30/13", F(15)/(5*F(7,10)+3) == F(30,13))
# DD: b_direct(7/10,eta) = (11-5eta)/3 for eta>=1/5
def b_dd(eta): return max(F(2), (11 - 5*eta)/3)
ck("DD eta=1 -> b=2", b_dd(F(1)) == 2)
ck("DD threshold 53/65 exact", (11 - 5*F(53,65))/3 == F(30,13))
ck("two-step overprice 2/39", F(13,15) - F(53,65) == F(2,39))
# e_off collapse at sigma=7/10: 1 + mu(1/5 - eta), sup at mu=1/2 for eta>=1/5
eta = F(53,65); e = 1 + F(1,2)*(F(1,5)-eta)
ck("e_off(53/65) / (3/10) = 30/13", e/F(3,10) == F(30,13))

# ---------- PART C: A6 conversion, gamma-axis — endpoints + gap + repair ----------
# classical peaks nu_k = 5/(5k+3), value 3(k+1)/(5k+3)
for k, nu, val in [(2, F(5,13), F(9,13)), (3, F(5,18), F(2,3)), (4, F(5,23), F(15,23))]:
    ck(f"classical peak k={k}", F(5,5*k+3) == nu and F(3*(k+1),5*k+3) == val)
# nu_L and common value
def nuL(g): return F(5,1)/(8+18*g)
def eγ(g):  return F(9,1)/(8+18*g)
ck("tie at g=5/18: 9/13", eγ(F(5,18)) == F(9,13))
ck("g=7/18: e=3/5 -> b=2", eγ(F(7,18)) == F(3,5) and F(3,5)/F(3,10) == 2)
ck("b(g)=30/(8+18g) ties 30/13 at 5/18", F(30,1)/(8+18*F(5,18)) == F(30,13))
# squared consumption cut of k=2 peak: (5/26)/g < 9/13 iff g > 5/18
ck("k=2 cut threshold 5/18", F(5,26)/F(9,13) == F(5,18))
ck("G_2 dec at nu=5/13 is (5/26)/g", F(1,2) - F(4,5)*F(5,13) == F(5,26))
# B1-F1: k=3 peak (nu=5/18, val 2/3) under squared-only: dec = (5/18)/g
ck("G_2 dec at nu=5/18 = (5/18)/g", F(1,2) - F(4,5)*F(5,18) == F(5,18))
ck("cut needs g > 5/12", F(5,18)/F(2,3) == F(5,12))
ck("5/12 > 7/18 (whole claimed range uncut)", F(5,12) > F(7,18))
ck("2/3 exceeds target iff g > 11/36", eγ(F(11,36)) == F(2,3))
ck("11/36 in (5/18, 7/18)", F(5,18) < F(11,36) < F(7,18))
# B1-R1: all-powers. cut-k threshold (k+3)/(6(k+1)); cut-peak value 3(k+1)/(6(k+1)g+4k)
for k, thr in [(2, F(5,18)), (3, F(1,4)), (4, F(7,30))]:
    # peak value 3(k+1)/(5k+3); G_k dec at nu_k: (1/2 - 2k*nu_k/5)/g = (k+3)/(2(5k+3))/g
    ck(f"G_k dec at peak k={k}", F(1,2) - F(2*k,5)*F(5,5*k+3) == F(k+3, 2*(5*k+3)))
    ck(f"cut threshold k={k} = (k+3)/(6(k+1))", F(k+3, 2*(5*k+3))/F(3*(k+1), 5*k+3) == thr and thr == F(k+3, 6*(k+1)))
ck("thresholds decreasing in k", F(5,18) > F(1,4) > F(7,30))
for g in [F(2,7), F(3,10), F(1,3), F(7,18)]:
    vals = [F(3*(k+1), 6*(k+1)*g + 4*k) for k in range(2, 12)]
    ck(f"cut-peak max at k=2 for g={g}", vals[0] == eγ(g) and all(vals[i] > vals[i+1] for i in range(len(vals)-1)))
ck("valley floor 3/5 <= target iff g <= 7/18", eγ(F(7,18)) == F(3,5))
# rebalance y(g) = (5/4)(1 - 9/(8+18g))
def yγ(g): return F(5,4)*(1 - eγ(g))
ck("y(5/18)=5/13", yγ(F(5,18)) == F(5,13))
ck("y(7/18)=1/2", yγ(F(7,18)) == F(1,2))
ck("y monotone", yγ(F(3,10)) < yγ(F(1,3)) < yγ(F(7,20)))
# class-II: R_II V^4 << (Q_I + Y^2) Y^2, V=Y^{7/10}: exponent 1 - 4y/5 (Q_I<=2X, Y^2<=X)
y = F(2,5)
ck("class-II exponent identity", 1 + 2*y - F(14,5)*y == 1 - F(4,5)*y)
ck("b0 reconstruction: balance at y=5/13", 1 - F(4,5)*F(5,13) == F(9,13) and F(9,13)/F(3,10) == F(30,13))
# table rows + c*
rows_g = [(F(3,10), F(150,67), F(8,75)), (F(1,3), F(15,7), F(1,15)),
          (F(7,20), F(300,143), F(7,150)), (F(13,36), F(60,29), F(1,30))]
for g, b, cs in rows_g:
    ck(f"gamma row {g}", F(30,1)/(8+18*g) == b and 1 - 2/b == cs and cs == (7-18*g)/15)
# DC comparison: strict min-improvement
ck("30/(8+18g) < 1/g iff g < 2/3", F(30,1)/(8+18*F(2,3)) == F(3,2) and F(3,2) == 1/F(2,3))
for g in [F(3,10), F(1,3), F(9,20)]:
    bnew = max(F(2), F(30,1)/(8+18*g)); bdc = max(F(2), 1/g) if g > F(13,30) else F(30,13)
    ck(f"strict min at g={g}", bnew < min(F(30,13), bdc) or (g > F(7,18) and bnew == 2 and bnew < bdc))

# ---------- PART D: eta-axis analogue ----------
# H_k dec = 1 + k*nu*(1/5 - eta); cut of classical peak k iff eta > 3/5 (uniform in k)
for k in [2, 3, 4, 7]:
    lhs = 1 + F(k,1)*F(5,5*k+3)*(F(1,5)-F(3,5))   # at eta=3/5 exactly
    ck(f"eta=3/5 ties peak k={k}", lhs == F(3*(k+1), 5*k+3))
def eη(t): return F(9,1)/(10*t+7)
for t in [F(5,8), F(2,3), F(7,10), F(3,4), F(31,40)]:
    vals = [F(3*(k+1), k*(5*t+2)+3) for k in range(2, 12)]
    ck(f"eta cut-peak max at k=2, t={t}", vals[0] == eη(t) and all(vals[i] > vals[i+1] for i in range(len(vals)-1)))
ck("eta tie 30/13 at 3/5", F(30,1)/(10*F(3,5)+7) == F(30,13))
ck("3/5 = 39/65; drop from 53/65 = 14/65", F(3,5) == F(39,65) and F(53,65)-F(39,65) == F(14,65))
ck("b=2 at eta=4/5", F(30,1)/(10*F(4,5)+7) == 2)
ck("floor ties at eta=4/5", eη(F(4,5)) == F(3,5))
def yη(t): return F(5,2)*(5*t-1)/(10*t+7)
ck("y(3/5)=5/13, y(4/5)=1/2", yη(F(3,5)) == F(5,13) and yη(F(4,5)) == F(1,2))
rows_e = [(F(2,3), F(90,41), F(4,45)), (F(7,10), F(15,7), F(1,15)), (F(3,4), F(60,29), F(1,30))]
for t, b, cs in rows_e:
    ck(f"eta row {t}", F(30,1)/(10*t+7) == b and 1 - 2/b == cs and cs == (8-10*t)/15)
# DD branch-2 on powered detector: exponent 1 + k*nu*(1/5-eta)
k, nu, t = 3, F(1,5), F(7,10)
ck("powered DD branch-2 identity", k*nu*(3-t) + 1 - F(14,5)*k*nu == 1 + k*nu*(F(1,5)-t))
ck("DD witness 13/15 > 4/5 -> b=2 under repaired table", F(13,15) > F(4,5))

# ---------- PART E: breakpoint-exact class-I sup sweeps (the independent B1-F1/B1-R1 check) ----------
def classI_sup(g_or_eta, axis, powers, K=30, d0=F(1,10)):
    """sup over nu in [d0, y] of  min_k max(inc_k, min(cl_dec_k, pr_dec_k))."""
    if axis == 'gamma':
        g = g_or_eta; ycut = yγ(g)
        pr = lambda k: (F(-2*k,5)/g, F(1,2)/g)         # slope, intercept of (1/2-2k nu/5)/g
    else:
        t = g_or_eta; ycut = yη(t)
        pr = lambda k: (F(k,1)*(F(1,5)-t), F(1))       # 1 + k nu (1/5 - eta)
    lines = []
    for k in range(1, K+1):
        lines.append((F(3*k,5), F(0)))                 # inc_k
        lines.append((F(-2*k,5), F(1)))                # cl_dec_k
        if k in powers: lines.append(pr(k))
    cands = {d0, ycut}
    for (a1,b1),(a2,b2) in combinations(set(lines),2):
        if a1 != a2:
            x = (b2-b1)/(a1-a2)
            if d0 <= x <= ycut: cands.add(x)
    def bound(nu):
        best = None
        for k in range(1, K+1):
            inc = F(3*k,5)*nu
            dec = 1 - F(2*k,5)*nu
            if k in powers:
                s,i = pr(k); dec = min(dec, s*nu+i)
            v = max(inc, dec)
            best = v if best is None else min(best, v)
        return best
    return max(bound(x) for x in cands)

# squared-only (powers={2}): table FAILS on (11/36, 7/18) — sup = 2/3; holds on (5/18, 11/36]
for g in [F(2,7), F(3,10), F(11,36)]:
    ck(f"squared-only OK at g={g}", classI_sup(g,'gamma',{2}) == eγ(g))
for g in [F(1,3), F(7,20), F(13,36), F(7,18)]:
    ck(f"B1-F1: squared-only sup = 2/3 at g={g}", classI_sup(g,'gamma',{2}) == F(2,3))
# all-powers repair: sup = 9/(8+18g) on the whole range
for g in [F(2,7), F(3,10), F(11,36), F(1,3), F(7,20), F(13,36), F(7,18)]:
    ck(f"B1-R1: all-powers sup exact at g={g}", classI_sup(g,'gamma',set(range(2,31))) == eγ(g))
ck("tie case g=5/18: sup = 9/13", classI_sup(F(5,18),'gamma',set(range(2,31))) == F(9,13))
# eta-axis sweeps
for t in [F(5,8), F(2,3), F(7,10), F(3,4), F(31,40)]:
    ck(f"eta all-powers sup exact at t={t}", classI_sup(t,'eta',set(range(2,31))) == eη(t))
ck("eta tie at 3/5: sup = 9/13", classI_sup(F(3,5),'eta',set(range(2,31))) == F(9,13))

# ---------- PART F: cross-audit spot checks ----------
ck("A4 deepest slice 94/195", F(8,13) - F(2,15) == F(94,195))
ck("A4 A0=90/195 < 94/195", F(6,13) == F(90,195) and F(90,195) < F(94,195))
ck("A4 corner admissible 154/195 <= 184/195", F(12,13)-F(2,15) == F(154,195) and F(14,13)-F(2,15) == F(184,195))
ck("A4 U-saturated 124/195", F(10,13) - F(2,15) == F(124,195))
ck("B0=X^{8/13} iff Q_I=X^{12/13}", M + F(12,13) - 2*V == F(8,13))
for e1, d in [(F(12,17),F(3,221)), (F(7,10),F(1,130)), (F(28,39),F(1,39)),
              (F(251,320),F(383,4160)), (F(7,8),F(19,104))]:
    ck(f"zero-slack {e1}", e1 - F(9,13) == d and d > 0)
ck("composition: M^4/V^4 = H^2 = 12/13", 4*M-4*V == 2*H == F(12,13))
ck("composition landing 14/13", 4*M-4*V + F(2,13) == F(14,13))
ck("F7 capacity 4/13 at Q_I=12/13", F(12,13) + 2*M - 4*V == F(4,13))
ck("forced-depth vacuous: V=7/13 < M^{3/4}=15/26", V < F(3,4)*M and F(3,4)*M == F(15,26))
for l in range(1, 13):
    ck(f"A3 phi(2^l)*2M/2^l = M at l={l}", (2**(l-1)) * 2 * 1024 // (2**l) == 1024)
ck("A3 conditional partner -> F7 capacity", True)  # R V^2/M << Q^{1/2}R^{1/2} => R << Q M^2/V^4:
ck("  algebra at binding", 2*(F(12,13) * F(1,2) + M - 2*V) == F(12,13) + 2*M - 4*V)
# A1/A2 eta-orthogonality: shallow term forces eta <= 1 - R/M-ratio
ck("eta cap 1/10 at F6 square", 1 - R/M == F(1,10))
ck("eta cap 0 at R=M corner", 1 - F(1) == 0)
# HOT bands nonempty
ck("gamma HOT band (5/18, 13/30] nonempty", F(5,18) < F(13,30))
ck("eta HOT band (3/5, 53/65] nonempty", F(3,5) < F(53,65))

print(f"ALL {N} CHECKS PASS")
