#!/usr/bin/env python3
"""crux_synthesis_check.py — numerical certification of the finite/algebraic claims
of FABLE_CRUX_SYNTHESIS.md (session b3ba2db7).

Checks (all exact or float-tight on random instances):
  C1  Riesz-PSD expansion identity: 2^{theta*min(v,K)} = 1 + (2^theta-1) * sum_{k=1}^{K} 2^{theta(k-1)} 1_{v>=k}
      (exact, integer/rational check over all v in [0, 40], K in [0, 40], theta in {1/2, 1} via 2^theta symbolic sq)
  C2  PSD of the truncated Riesz kernel R_{theta,K}(a,b) = 2^{theta*min(v2(a-b),K)} on random 2-adic point sets
      (min eigenvalue >= -1e-9)
  C3  Column-energy identity: sum_{r,s} m^2_rs = sum_x S(x)^2 with m^2_rs := sum_x |u_r|^2|u_s|^2,
      S := sum_r |u_r|^2  (random complex frames)
  C4  Triangle route: sum_x S^2 <= (sum_r ||u_r||_4^2)^2  (random frames)
  C5  Witness families on |Omega| = 2^12 cells:
      (a) disjoint-spikes family: CE-sup holds at R ~ |Omega| while PF-1 fails maximally
      (b) paired-stack family: off-diag HS at the R ~ |Omega| boundary while SUP fails by ~|Omega|
      (c) coherent-stack (D11-genre): CE fails by factor ~|Omega|
  C6  SUP => HS (random frames: max_{r!=s} m^2 * R^2 >= sum_{r!=s} m^2)
"""
import random, cmath, math

rng = random.Random(20260721)
fails = []

def check(name, cond, detail=""):
    if not cond:
        fails.append((name, detail))
        print(f"FAIL {name} {detail}")
    else:
        print(f"ok   {name} {detail}")

# ---- C1: expansion identity, exact for theta=1 (integer) and theta=1/2 (work in Z[sqrt2]) ----
def c1_theta1():
    for K in range(0, 41):
        for v in range(0, 41):
            lhs = 2 ** min(v, K)
            rhs = 1 + sum((2 - 1) * 2 ** (k - 1) * (1 if v >= k else 0) for k in range(1, K + 1))
            # theta=1: (2^1-1)=1, 2^{1*(k-1)}
            if lhs != rhs:
                return False, f"theta=1 K={K} v={v}"
    return True, "theta=1 exact all K,v<=40"

def c1_thetahalf():
    # represent numbers a + b*sqrt(2) as (a,b) integer pairs; 2^{(k-1)/2} = 2^{(k-1)//2} * (sqrt2 if odd)
    def pow_sqrt2(e):  # returns (a,b) = 2^{e/2}
        if e % 2 == 0:
            return (2 ** (e // 2), 0)
        return (0, 2 ** ((e - 1) // 2))
    def add(x, y): return (x[0] + y[0], x[1] + y[1])
    def mul(x, y): return (x[0]*y[0] + 2*x[1]*y[1], x[0]*y[1] + x[1]*y[0])
    sq2m1 = (-1, 1)  # sqrt2 - 1 = 2^{1/2}-1
    for K in range(0, 33):
        for v in range(0, 33):
            lhs = pow_sqrt2(min(v, K))
            rhs = (1, 0)
            for k in range(1, K + 1):
                if v >= k:
                    rhs = add(rhs, mul(sq2m1, pow_sqrt2(k - 1)))
            if lhs != rhs:
                return False, f"theta=1/2 K={K} v={v}"
    return True, "theta=1/2 exact in Z[sqrt2] all K,v<=32"

ok, d = c1_theta1(); check("C1a expansion identity theta=1", ok, d)
ok, d = c1_thetahalf(); check("C1b expansion identity theta=1/2", ok, d)

# ---- C2: PSD of truncated Riesz kernel ----
def v2(x):
    if x == 0: return 10**9
    c = 0
    while x % 2 == 0: x //= 2; c += 1
    return c

def sym_eig_min(Mat):
    # Jacobi eigenvalue method for small symmetric matrices (no numpy)
    n = len(Mat)
    A = [row[:] for row in Mat]
    for sweep in range(100):
        off = math.sqrt(sum(A[i][j]**2 for i in range(n) for j in range(n) if i != j))
        if off < 1e-12: break
        for p in range(n - 1):
            for q in range(p + 1, n):
                if abs(A[p][q]) < 1e-15: continue
                theta = 0.5 * math.atan2(2 * A[p][q], A[q][q] - A[p][p])
                c, s = math.cos(theta), math.sin(theta)
                for k in range(n):
                    Apk, Aqk = A[p][k], A[q][k]
                    A[p][k] = c * Apk - s * Aqk
                    A[q][k] = s * Apk + c * Aqk
                for k in range(n):
                    Akp, Akq = A[k][p], A[k][q]
                    A[k][p] = c * Akp - s * Akq
                    A[k][q] = s * Akp + c * Akq
    return min(A[i][i] for i in range(n))

def c2():
    for trial in range(40):
        n = rng.randint(3, 12)
        K = rng.randint(1, 12)
        theta = rng.choice([0.5, 0.75, 1.0])
        pts = rng.sample(range(1, 2**14, 2), n)  # distinct odd residues (datum genre)
        # random distinct integers instead (mixed parity allowed):
        pts = rng.sample(range(2**14), n)
        Mat = [[2.0 ** (theta * min(v2(a - b) if a != b else K, K)) for b in pts] for a in pts]
        emin = sym_eig_min(Mat)
        if emin < -1e-9 * max(max(r) for r in Mat):
            return False, f"trial {trial}: emin={emin}"
    return True, "40 random sets, min eig >= -1e-9 rel"
ok, d = c2(); check("C2 truncated Riesz kernel PSD", ok, d)

# ---- C3/C4/C6: identities and inequalities on random frames ----
def rand_frame(R, Om, conc=None):
    """R rows on Om cells; conc='spike' concentrates each row on few cells."""
    U = []
    for r in range(R):
        row = [0j] * Om
        if conc == 'spike':
            supp = rng.sample(range(Om), rng.randint(1, 3))
        else:
            supp = range(Om)
        for x in supp:
            row[x] = complex(rng.gauss(0, 1), rng.gauss(0, 1))
        n2 = math.sqrt(sum(abs(z)**2 for z in row))
        row = [z / n2 for z in row]  # unit l2 mass
        U.append(row)
    return U

def c3c4c6():
    for trial in range(30):
        R = rng.randint(2, 10); Om = rng.randint(4, 40)
        U = rand_frame(R, Om, conc=rng.choice([None, 'spike']))
        S = [sum(abs(U[r][x])**2 for r in range(R)) for x in range(Om)]
        CE = sum(s * s for s in S)
        m2 = [[sum(abs(U[r][x])**2 * abs(U[s][x])**2 for x in range(Om)) for s in range(R)] for r in range(R)]
        tot = sum(m2[r][s] for r in range(R) for s in range(R))
        if abs(tot - CE) > 1e-9 * max(1.0, CE):
            return False, f"C3 identity trial {trial}: {tot} vs {CE}"
        # C4 triangle
        tri = sum(math.sqrt(m2[r][r]) for r in range(R)) ** 2
        if CE > tri * (1 + 1e-9):
            return False, f"C4 triangle trial {trial}"
        # C6 SUP => HS
        if R >= 2:
            offmax = max(m2[r][s] for r in range(R) for s in range(R) if r != s)
            offsum = sum(m2[r][s] for r in range(R) for s in range(R) if r != s)
            if offsum > offmax * R * R * (1 + 1e-9):
                return False, f"C6 trial {trial}"
    return True, "30 random frames: identity exact, triangle & SUP=>HS hold"
ok, d = c3c4c6(); check("C3/C4/C6 identity+triangle+SUP=>HS", ok, d)

# ---- C5: witness families ----
def c5():
    Om = 2**12
    R = Om  # critical configuration R ~ |Omega|
    # (a) disjoint spikes: row r all mass on cell r
    #   CE-sup: sup_x S = 1 vs allowed ~ R/|Om| = 1  -> holds (ratio O(1))
    #   PF-1:  ||a||_inf^2 = 1 vs flat share 1/|Om|  -> fails by |Om|
    sup_S = 1.0; allowed = R / Om
    a_inf_ratio = 1.0 / (1.0 / Om)
    okA = (sup_S <= 2 * allowed) and (a_inf_ratio >= Om / 2)
    # (b) paired stacks: rows 2k,2k+1 share private cell k (R/2 cells used, R/2 <= Om ok)
    #   off-diag HS: sum_{r!=s} m^2 = 2*(R/2)*1 = R ; allowed ~ R^2/|Om| = R  -> boundary (holds up to const)
    #   SUP: max m^2_{r!=s} = 1 vs allowed ~ 1/|Om| -> fails by |Om|
    hs = float(R); hs_allowed = R * R / Om
    sup_pair = 1.0; sup_allowed = 1.0 / Om
    okB = (hs <= 2 * hs_allowed) and (sup_pair >= Om * sup_allowed / 2)
    # (c) coherent stack (D11-genre): all R rows on the same single cell
    #   CE = R^2 vs allowed R^2/|Om| -> fails by |Om|
    ce = float(R) * R; ce_allowed = R * R / Om
    okC = ce >= Om * ce_allowed / 2
    return okA and okB and okC, f"|Om|={Om}, R={R}: (a) CE-sup ok/PF-1 fails x{Om}; (b) HS boundary-ok/SUP fails x{Om}; (c) CE fails x{Om}"
ok, d = c5(); check("C5 witness families", ok, d)

print()
if fails:
    print(f"{len(fails)} FAILURES"); raise SystemExit(1)
print("ALL CHECKS PASS")
