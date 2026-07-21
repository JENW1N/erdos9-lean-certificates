#!/usr/bin/env python3
"""u6_tm_check.py — numeric certificate for AUDIT W (FABLE_U6_WALLS_AUDIT).

PART A: Thue-Morse witness (W16-TM candidate):
  A1 normalization (2^{-m} sum t^2 = 1 exactly; mean zero);
  A2 autocorrelation recurrences C_m(2k) = 2C_{m-1}(k),
     C_m(2k+1) = -C_{m-1}(k) - C_{m-1}(k+1): EXACT integer match against the
     window definition C_m(h) = sum_{0<=y<2^m-h} t(y)t(y+h) for ALL h, m<=12;
     sampled match at m = 14, 16, 18 (recurrence-built arrays);
  A3 bound |C_m(h)| <= 2^{m-1} (0<h<2^m, m<=18); attainment at h = 2^{m-1};
     C_m(1) recurrence, interval [-2^{m-1}, -2^{m-2}], closed form -(2^m-(-1)^m)/3;
  A4 per-label discrepancy at m = 10, 12 by FULL enumeration:
     t*(t o T_Q) == +1 on every mask point, masked count == 2^{m-4},
     min_Q [2^{m-4} - (1/16)C_m(|k_Q|)] >= 2^{m-5} with strictness;
  A5 layer-restricted trend m = 10..16 (halfwidth sqrt(0.17 m log m)).

PART B: Riesz-product witness (W17-RIESZ candidate):
  B0 field normalization; B1 product identity N^{-1}|Q_S|^2 = prod(1+sigma_a cos);
  B2 base-4 dissociativity: height-1 and height-2 representation uniqueness
     (3^8 resp. 5^8 enumeration, all distinct) + base-2 contrast (collisions);
  B3 Fourier coefficients mu_hat(sum eps_a 4^{a-1}) = prod(sigma_a/2)^{|eps_a|},
     mass 1, nonnegativity, non-representable frequencies -> 0 (quadrature,
     Nyquist-exact grid);
  B4 exact moments E F4 = Delta/2, E|F4|^2 = m+(Delta^2-m)/4, Var = 3m/4,
     E G4 = (Delta^2-m)/8; Jensen E|G4|^2 >= |E G4|^2;
     identity G4 = (F4^2 - F4^{(2)})/2 and bound |G4| <= (|F4|^2+m)/2;
  B5 Chebyshev mechanism + concentration numbers at m = 10 (exact-grid moments,
     set integrals reported), m = 12 chunked; Lebesgue-vs-mu_S contrast;
  B6 threshold-regime arithmetic: smallest m with sqrt(m) log m <= rho*m/4 (rho=1/2).

Vault copy: FABLE_U6_WALLS_AUDIT_check.py. All integer checks exact (float64
dots on +-1 arrays are exact: all intermediates are integers < 2^53).
"""
import numpy as np, math, time
from itertools import combinations, product
from math import comb, log, sqrt, pi

T0 = time.time(); RES = []
def check(name, ok, detail=""):
    RES.append(bool(ok))
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f" — {detail}" if detail else ""), flush=True)

# ---------------------------------------------------------------- PART A: TM
MMAX = 18; N = 1 << MMAX
v = np.arange(N, dtype=np.int64)
pc = np.zeros(N, dtype=np.int64); tmp = v.copy()
for _ in range(MMAX):
    pc += tmp & 1; tmp >>= 1
t_int = (1 - 2*(pc & 1)).astype(np.int64)
t_f = t_int.astype(np.float64)   # exact dots (integer values < 2^53)

check("A1a 2^{-m} sum t^2 == 1 exactly (m=1..18)",
      all(int((t_int[:1 << m]**2).sum()) == (1 << m) for m in range(1, MMAX+1)))
check("A1b sum_x t(x) == 0 (m=1..18)",
      all(int(t_int[:1 << m].sum()) == 0 for m in range(1, MMAX+1)))

def C_def(m):
    n = 1 << m; t = t_f[:n]
    return np.array([int(round(float(np.dot(t[:n-h], t[h:n])))) for h in range(n)],
                    dtype=np.int64)

Crec = {1: np.array([2, -1], dtype=np.int64)}
for m in range(2, MMAX+1):
    p = Crec[m-1]; n1 = 1 << (m-1)
    c = np.empty(1 << m, dtype=np.int64); k = np.arange(n1)
    c[2*k] = 2*p
    pk1 = np.concatenate([p[1:], np.zeros(1, dtype=np.int64)])  # C_{m-1}(2^{m-1}) := 0
    c[2*k+1] = -p - pk1
    Crec[m] = c

ok = all(np.array_equal(C_def(m), Crec[m]) for m in range(1, 13))
check("A2a recurrences EXACT vs window definition, ALL h in [0,2^m), m<=12", ok)

rng = np.random.default_rng(20260721)
ok = True
for m in (14, 16, 18):
    n = 1 << m; t = t_f[:n]
    hs = {1, 2, 3, (1 << (m-1))-1, 1 << (m-1), (1 << (m-1))+1, n-1}
    hs |= {int(x) for x in rng.integers(1, n, 120)}
    for h in sorted(hs):
        if int(round(float(np.dot(t[:n-h], t[h:n])))) != int(Crec[m][h]):
            ok = False
check("A2b recurrence-built C_m == definition on sampled h (m=14,16,18; ~127 shifts each)", ok)

check("A3a |C_m(h)| <= 2^{m-1} for all 0<h<2^m, m=1..18",
      all(int(np.abs(Crec[m][1:]).max()) <= (1 << (m-1)) for m in range(1, MMAX+1)))
check("A3b sharpness: C_m(2^{m-1}) == -2^{m-1} (m=2..18)",
      all(int(Crec[m][1 << (m-1)]) == -(1 << (m-1)) for m in range(2, MMAX+1)))
check("A3c C_m(1) == -2^{m-1} - C_{m-1}(1) (m=2..18)",
      all(int(Crec[m][1]) == -(1 << (m-1)) - int(Crec[m-1][1]) for m in range(2, MMAX+1)))
check("A3d -2^{m-1} <= C_m(1) <= -2^{m-2} (m=2..18)",
      all(-(1 << (m-1)) <= int(Crec[m][1]) <= -(1 << (m-2)) for m in range(2, MMAX+1)))
check("A3e closed form C_m(1) == -(2^m - (-1)^m)/3 (m=1..18)",
      all(3*int(Crec[m][1]) == -((1 << m) - (-1)**m) for m in range(1, MMAX+1)))
check("A3f assembly arithmetic 2^{m-4} - (1/16)2^{m-1} == 2^{m-5} (m=5..18)",
      all((1 << (m-4)) - (1 << (m-5)) == (1 << (m-5)) for m in range(5, MMAX+1)))

def labels(m):
    for A in combinations(range(m), 2):
        rest = [i for i in range(m) if i not in A]
        for B in combinations(rest, 2):
            yield A, B

for m in (10, 12):
    n = 1 << m; t = t_int[:n]; C = Crec[m]
    Ls = list(labels(m))
    check(f"A4a m={m}: #labels == C(m,2)C(m-2,2) == {comb(m,2)*comb(m-2,2)}",
          len(Ls) == comb(m, 2)*comb(m-2, 2))
    okp = okc = True; minD16 = None; maxC = None; ks = set()
    for A, B in Ls:
        SA = (1 << A[0]) | (1 << A[1]); SB = (1 << B[0]) | (1 << B[1])
        kq = SB - SA
        assert kq != 0 and abs(kq) < n
        ks.add(abs(kq))
        free = [i for i in range(m) if not ((SA >> i) & 1) and not ((SB >> i) & 1)]
        cnt = 0
        for u in range(1 << (m-4)):
            x = SA
            for j, posn in enumerate(free):
                if (u >> j) & 1:
                    x |= 1 << posn
            y = x - SA + SB
            if t[x]*t[y] != 1:
                okp = False
            cnt += 1
        if cnt != 1 << (m-4):
            okc = False
        d16 = (1 << m) - int(C[abs(kq)])        # 16*D_Q = 2^m - C_m(|k_Q|)
        minD16 = d16 if minD16 is None else min(minD16, d16)
        mc = int(C[abs(kq)]); maxC = mc if maxC is None else max(maxC, mc)
    check(f"A4b m={m}: t*(t o T_Q) == +1 on EVERY mask point, all labels (full enumeration)", okp)
    check(f"A4c m={m}: masked count == 2^{{m-4}} = {1 << (m-4)} for every label", okc)
    check(f"A4d m={m}: min_Q [E_Bool - (1/16)C_m(|k_Q|)] >= 2^{{m-5}}", minD16 >= (1 << (m-1)),
          f"min discrepancy/2^m = {minD16/16/(1 << m):.5f} vs 1/32 = 0.03125")
    check(f"A4e m={m}: STRICT (max_Q C_m(|k_Q|) = {maxC} < 2^{{m-1}} = {1 << (m-1)})",
          maxC < (1 << (m-1)), f"maxC/2^m = {maxC/(1 << m):.5f}; #distinct |k_Q| = {len(ks)}")

ETA0 = 0.17
print("A5 layer-restricted trend (halfwidth sqrt(0.17 m log m)); target -> 1/32 = 0.03125:")
for m in (10, 12, 14, 16):
    n = 1 << m
    H = sqrt(ETA0*m*log(m)); lo = m/2 - H; hi = m/2 + H
    pcm = pc[:n]
    tK = (t_int[:n]*((pcm >= lo) & (pcm <= hi))).astype(np.float64)
    wlo = max(2, math.ceil(lo)); whi = min(m-2, math.floor(hi))
    cnt = sum(comb(m-4, w-2) for w in range(wlo, whi+1))   # label-independent
    if m <= 12:   # verify count by enumeration on 3 labels
        oke = True
        for A, B in list(labels(m))[::max(1, comb(m, 2)*comb(m-2, 2)//3)][:3]:
            SA = (1 << A[0]) | (1 << A[1]); SB = (1 << B[0]) | (1 << B[1])
            free = [i for i in range(m) if not ((SA >> i) & 1) and not ((SB >> i) & 1)]
            ce = 0
            for u in range(1 << (m-4)):
                x = SA
                for j, posn in enumerate(free):
                    if (u >> j) & 1:
                        x |= 1 << posn
                w = int(pc[x])
                if lo <= w <= hi:
                    ce += 1
            if ce != cnt:
                oke = False
        check(f"A5a m={m}: central-masked count formula == enumeration", oke, f"count = {cnt}")
    ksneed = set()
    for A, B in labels(m):
        ksneed.add(abs(((1 << B[0]) | (1 << B[1])) - ((1 << A[0]) | (1 << A[1]))))
    CK = {k: int(round(float(np.dot(tK[:n-k], tK[k:n])))) for k in ksneed}
    maxCK = max(CK.values())
    minDK = cnt - maxCK/16.0
    check(f"A5b m={m}: layer-restricted per-label discrepancy positive", minDK > 0,
          f"central/2^(m-4) = {cnt/(1 << (m-4)):.4f}; min D^K/2^m = {minDK/(1 << m):.5f}")

# ------------------------------------------------------------- PART B: RIESZ
def sig(m, S):
    return np.array([-1.0 if j in S else 1.0 for j in range(m)])

def fields(m, S):
    xs = np.arange(1 << m)
    f = np.ones(1 << m)
    for j in S:
        f *= 1 - 2.0*((xs >> j) & 1)
    return f

def c4vals(m):
    xs = np.arange(1 << m, dtype=np.int64)
    c = np.zeros(1 << m, dtype=np.int64)
    for j in range(m):
        c += ((xs >> j) & 1) << (2*j)
    return c

m8 = 8; c48 = c4vals(m8)
Ss8 = [frozenset(), frozenset({0}), frozenset({1, 5}), frozenset({0, 2, 4, 6})]
check("B0 2^{-m} sum f_S^2 == 1 and sum f_S == 0 (S nonempty), m=8",
      all(abs(np.mean(fields(m8, S)**2) - 1) < 1e-12 for S in Ss8)
      and all(abs(fields(m8, S).sum()) < 1e-9 for S in Ss8 if S))

ok = True
for S in Ss8:
    sg = sig(m8, S); fS = fields(m8, S)
    for theta in rng.random(20):
        Q = np.sum(fS*np.exp(2j*pi*c48*theta))
        prod_v = float(np.prod(1 + sg*np.cos(2*pi*(4.0**np.arange(m8))*theta)))
        if abs(abs(Q)**2/(1 << m8) - prod_v) > 1e-8*max(1.0, abs(prod_v)):
            ok = False
check("B1 product identity N^{-1}|Q_S|^2 == prod_a(1+sigma_a cos(2pi 4^{a-1}theta)) (m=8, 4 fields, 20 theta)", ok)

vals1 = [sum(e*4**j for j, e in enumerate(eps)) for eps in product((-1, 0, 1), repeat=8)]
check("B2a base-4 height-1 dissociativity: all 3^8 signed sums distinct", len(set(vals1)) == 3**8)
nker = sum(1 for eps in product((-2, -1, 0, 1, 2), repeat=8)
           if sum(e*4**j for j, e in enumerate(eps)) == 0)
check("B2b base-4 height-2 KERNEL-freeness: sum c_a 4^{a-1} = 0, |c_a|<=2 ==> c == 0 "
      "(5^8 enumeration, exactly one solution)", nker == 1,
      "this (not height-4 distinctness, which fails: 4*4^0 = 4^1) is what mu_hat bookkeeping needs")
vals2b = [sum(e*2**j for j, e in enumerate(eps)) for eps in product((-2, -1, 0, 1, 2), repeat=8)]
check("B2c base-2 CONTRAST: height-2 signed sums COLLIDE (carries)", len(set(vals2b)) < 5**8,
      f"{5**8 - len(set(vals2b))} collisions")
S1 = set(vals1)
check("B2d test frequencies 6, 9 NOT representable at height 1 (mu-spectrum gap)",
      6 not in S1 and 9 not in S1)

Ng = 1 << 17
th8 = np.arange(Ng)/Ng
F4_8 = sum(np.exp(2j*pi*(4**j)*th8) for j in range(m8))
F42_8 = sum(np.exp(2j*pi*(2*4**j)*th8) for j in range(m8))
G4_8 = sum(np.exp(2j*pi*(4**i + 4**j)*th8) for i in range(m8) for j in range(i+1, m8))
check("B4a identity G4 == (F4^2 - F4^{(2)})/2 (m=8, max grid error)",
      float(np.max(np.abs(G4_8 - (F4_8**2 - F42_8)/2))) < 1e-8)
check("B4b pointwise |G4| <= (|F4|^2 + m)/2 (m=8 grid)",
      float(np.max(np.abs(G4_8) - (np.abs(F4_8)**2 + m8)/2)) < 1e-9)

for S in Ss8:
    sg = sig(m8, S); D = np.ones(Ng)
    for j in range(m8):
        D *= 1 + sg[j]*np.cos(2*pi*(4**j)*th8)
    Delta = m8 - 2*len(S)
    ok_mass = abs(float(np.mean(D)) - 1) < 1e-10 and float(D.min()) > -1e-9
    tests = [(0, 1.0)]
    tests += [(4**j, sg[j]/2) for j in (0, 3, 7)]
    tests += [(4**1 + 4**4, sg[1]*sg[4]/4), (4**2 - 4**0, sg[2]*sg[0]/4),
              (4**0 + 4**3 - 4**6, sg[0]*sg[3]*sg[6]/8), (6, 0.0), (9, 0.0)]
    ok_co = all(abs(complex(np.mean(D*np.exp(-2j*pi*nf*th8))) - cf) < 1e-9 for nf, cf in tests)
    EF = complex(np.mean(D*F4_8)); E2 = float(np.mean(D*np.abs(F4_8)**2))
    Var = float(np.mean(D*np.abs(F4_8 - Delta/2)**2)); EG = complex(np.mean(D*G4_8))
    EG2 = float(np.mean(D*np.abs(G4_8)**2))
    ok_mom = (abs(EF - Delta/2) < 1e-9 and abs(E2 - (m8 + (Delta**2 - m8)/4)) < 1e-8
              and abs(Var - 3*m8/4) < 1e-8 and abs(EG - (Delta**2 - m8)/8) < 1e-8
              and EG2 >= abs(EG)**2 - 1e-9)
    check(f"B3/B4 S={sorted(S) if S else '{}'}: mass=1, nonneg, mu_hat bookkeeping, "
          f"EF4=Delta/2, E|F4|^2=m+(D^2-m)/4, Var=3m/4, EG4=(D^2-m)/8, Jensen",
          ok_mass and ok_co and ok_mom,
          f"Delta={Delta}, EG={EG.real:+.4f} vs {(Delta**2-m8)/8:+.4f}")

def riesz_conc(m, Ssizes, Ng, chunk):
    print(f"B5 concentration at m={m} (grid 2^{int(math.log2(Ng))}, chunked {Ng//chunk}):")
    fr4 = np.array([4**j for j in range(m)], dtype=np.float64)
    for ssz in Ssizes:
        S = frozenset(range(ssz)); sg = sig(m, S); Delta = m - 2*ssz
        sums = dict(mass=0.0, EF=0j, E2=0.0, Var=0.0, EG=0j, EG2=0.0)
        thr = {"sqrt(m)log(m)": sqrt(m)*log(m), "2sqrt(m)": 2*sqrt(m), "3sqrt(m)": 3*sqrt(m)}
        hi_mu = {k: 0.0 for k in thr}; hi_g = {k: 0.0 for k in thr}; hi_leb = {k: 0.0 for k in thr}
        cheb = {lam: 0.0 for lam in (2.0, 3.0, 4.0)}
        for c0 in range(0, Ng, chunk):
            th = (np.arange(c0, min(c0+chunk, Ng)))/Ng
            D = np.ones(len(th))
            for j in range(m):
                D *= 1 + sg[j]*np.cos(2*pi*fr4[j]*th)
            F = sum(np.exp(2j*pi*f*th) for f in fr4)
            F2 = sum(np.exp(2j*pi*2*f*th) for f in fr4)
            G = (F**2 - F2)/2
            aF = np.abs(F); aG2 = np.abs(G)**2
            sums["mass"] += float(D.sum()); sums["EF"] += complex((D*F).sum())
            sums["E2"] += float((D*aF**2).sum())
            sums["Var"] += float((D*np.abs(F - Delta/2)**2).sum())
            sums["EG"] += complex((D*G).sum()); sums["EG2"] += float((D*aG2).sum())
            for kk, tv in thr.items():
                hh = aF > tv
                hi_mu[kk] += float(D[hh].sum()); hi_g[kk] += float((D*aG2)[hh].sum())
                hi_leb[kk] += float(hh.sum())
            sd = sqrt(3*m/4)
            for lam in cheb:
                cheb[lam] += float(D[np.abs(F - Delta/2) >= lam*sd].sum())
        for k in sums:
            sums[k] /= Ng
        for kk in thr:
            hi_mu[kk] /= Ng; hi_g[kk] /= Ng; hi_leb[kk] /= Ng
        for lam in cheb:
            cheb[lam] /= Ng
        ok_ex = (abs(sums["mass"] - 1) < 1e-6 and abs(sums["EF"] - Delta/2) < 1e-6
                 and abs(sums["E2"] - (m + (Delta**2 - m)/4)) < 1e-5
                 and abs(sums["Var"] - 3*m/4) < 1e-5
                 and abs(sums["EG"] - (Delta**2 - m)/8) < 1e-5
                 and sums["EG2"] >= abs(sums["EG"])**2)
        check(f"B5a m={m}, |S|={ssz}: Nyquist-exact moments match formulas + Jensen", ok_ex,
              f"Delta={Delta}, EG4={sums['EG'].real:.3f}, E|G4|^2={sums['EG2']:.1f}, |EG4|^2={abs(sums['EG'])**2:.1f}")
        ok_ch = all(cheb[lam] <= (3*m/4)/((lam*sqrt(3*m/4))**2)*1.02 + 1e-3 for lam in cheb)
        check(f"B5b m={m}, |S|={ssz}: Chebyshev mu{{|F4-Delta/2|>=lam*sd}} <= 1/lam^2 on grid", ok_ch,
              "; ".join(f"lam={lam:.0f}: {cheb[lam]:.4f}<= {1/lam**2:.4f}" for lam in cheb))
        for kk, tv in thr.items():
            fr = hi_g[kk]/sums["EG2"] if sums["EG2"] > 0 else 0.0
            print(f"    thr {kk} = {tv:.2f}: mu_S(E) = {hi_mu[kk]:.4f}, Leb(E) = {hi_leb[kk]:.2e}, "
                  f"share of E|G4|^2 on E = {fr:.3f}")
        kk = "2sqrt(m)"
        ratio = hi_mu[kk]/max(hi_leb[kk], 1e-12)
        if ssz == 0:
            check(f"B5c m={m}, |S|=0: mu_S(high) >> Leb(high) at 2sqrt(m)",
                  ratio > 3 and hi_mu[kk] > 0.15 and hi_leb[kk] < 0.05,
                  f"ratio = {ratio:.1f}")
        else:
            print(f"    B5c report m={m}, |S|={ssz}: mu_S/Leb ratio at 2sqrt(m) = {ratio:.1f} "
                  f"(finite-m mechanism; asymptotic regime m >= m0(rho))")

riesz_conc(10, (0, 1, 2), 1 << 22, 1 << 20)
riesz_conc(12, (0, 1), 1 << 25, 1 << 20)

rho = 0.5
m0 = next(m for m in range(2, 10**6) if sqrt(m)*log(m) <= rho*m/4)
check("B6 threshold-regime arithmetic: sqrt(m)log m <= (rho/4)m holds from m0 on (rho=1/2)",
      all(sqrt(m)*log(m) <= rho*m/4 for m in (m0, 2*m0, 10*m0, 100*m0)), f"m0 = {m0}")

print(f"\nTALLY: {sum(RES)}/{len(RES)} PASS   ({time.time()-T0:.1f}s)")
assert all(RES), "FAILURES PRESENT"
