#!/usr/bin/env python3
# b1_shift_check.py — numeric certificate for FABLE_B1_SHIFT_SLICE_AUDIT (digest A3+A4)
# Part 0: exact-Fraction bookkeeping (phi factors, deepest-slice arithmetic, composition exponents)
# Part 1: A3 common-shift polarization on a toy system (j=9, M=256, q1'=8)
# Part 2: rank-one projection identity B = DD*/||b||^2 + C, C PSD, and the coherent floor
# Part 3: A4/F4 resonance structure of the completed Postnikov correlation, j=9 full + j=11 sampled
import numpy as np
from fractions import Fraction as F

PASS = []; FAIL = []
def chk(name, cond):
    (PASS if cond else FAIL).append(name)
    print(("PASS " if cond else "FAIL ") + name)

print("=== Part 0: exact-fraction bookkeeping ===")
# phi(2^l) * (2M/2^l) = M exactly, l >= 1
for l in range(1, 13):
    chk(f"phi(2^{l})*(2M/2^{l})==M", F(2 ** (l - 1)) * F(2, 2 ** l) == 1)
# edge l=0 FAILS (phi(1)=1 gives 2M) — the theorem needs q1' >= 2
chk("l=0 edge gives 2M (theorem needs q1'>=2)", F(1) * F(2, 1) == 2)
# deepest slice fractions
chk("8/13 - 2/15 == 94/195", F(8, 13) - F(2, 15) == F(94, 195))
chk("A0 = 6/13 = 90/195 < 94/195 (B-term dominates deepest slice)", F(6, 13) < F(94, 195))
# 2^{-(m-4)} = 64/q with q = 2^{m+2} (Postnikov m = j-2)
for m in range(6, 14):
    chk(f"2^-(m-4)==64/2^(m+2), m={m}", F(1, 2 ** (m - 4)) == F(64, 2 ** (m + 2)))
# resonant magnitude constant: 2*2^{(m+s)/2} == 2^{(j+s)/2}, j=m+2 (the '2' is the j=m+2 conversion)
chk("2*2^((m+s)/2)==2^((j+s)/2)", all(2 * 2 ** (F(m + s, 2)) == 2 ** (F(m + 2 + s, 2)) for m in [7, 9] for s in [1, 3]))
# binding consistency: B0 = M*Q_I/V^2 = X^{8/13} forces Q_I = X^{12/13} (M=10/13, V=7/13)
chk("B0=8/13 <=> Q_I=12/13", F(10, 13) + F(12, 13) - 2 * F(7, 13) == F(8, 13))
# U-admissibility at the conductor floor q = X^{2/15}: U = Q_I/q = X^{154/195} <= V^2/q = X^{184/195}
chk("U=12/13-2/15==154/195", F(12, 13) - F(2, 15) == F(154, 195))
chk("cap V^2/q=14/13-2/15==184/195, U admissible", F(14, 13) - F(2, 15) == F(184, 195) and F(154, 195) <= F(184, 195))
# U-saturated corner: B0 can reach M = X^{10/13}; deepest slice there = 124/195 (saving ratio still 2/15)
chk("U-sat deepest slice 10/13-2/15==124/195", F(10, 13) - F(2, 15) == F(124, 195))
# A2 binding cross-check (feeds A4): R=9/13, Q=1, H=6/13, q1=V^2/M=4/13, theta=1/2
chk("A2: R*Q^.5*H^.5 == 37/26", F(9, 13) + F(1, 2) + F(1, 2) * F(6, 13) == F(37, 26))
chk("A2: R^2 == 36/26 and R*Q/q1 == 36/26", 2 * F(9, 13) == F(36, 26) and F(9, 13) + 1 - F(4, 13) == F(36, 26))
chk("A2: generic F6 = 1/2 + (3/2)R == 40/26; saving 3/26", F(1, 2) + F(3, 2) * F(9, 13) == F(40, 26))
# polarization scale: 2^l ~ V^2/M = X^{4/13}; slice-bound crossover B0/A0 = Q_I/M = X^{2/13} < 4/13
chk("2^l=V^2/M: 14/13-10/13==4/13", 2 * F(7, 13) - F(10, 13) == F(4, 13))
chk("crossover B0/A0=Q_I/M=2/13 < polarization 4/13", F(8, 13) - F(6, 13) == F(2, 13) and F(2, 13) < F(4, 13))
# A3 conditional partner: R*V^2/M << Q_I^{1/2} R^{1/2}  =>  R << Q_I M^2/V^4 (F7 capacity)
for (mm, vv, qq) in [(F(10, 13), F(7, 13), F(12, 13)), (F(1, 2), F(27, 100), F(1, 1))]:
    lhs = 2 * (F(1, 2) * qq + mm - vv * 2)  # square of (Q^.5 M / V^2)
    chk(f"F7 capacity algebra at M={mm}", lhs == qq + 2 * mm - 4 * vv)
# floor => DD branch-2: R^2 V^4 / M^2 <= M^{1-eta} Q_I R  <=>  R <= M^{3-eta} Q_I / V^4
for (mm, vv, qq, eta) in [(F(10, 13), F(7, 13), F(12, 13), F(1, 3)), (F(1, 2), F(27, 100), F(1), F(53, 65))]:
    r = (3 - eta) * mm + qq - 4 * vv
    chk("floor rederives DD branch-2", 2 * r + 4 * vv - 2 * mm == (1 - eta) * mm + qq + r)
# composed-route landing at binding (flat-b, bridge granted): diagonal alone -> R << M^4/V^4 = H^2
chk("H^2 = M^4/V^4 == 12/13", 4 * F(10, 13) - 4 * F(7, 13) == F(12, 13))
chk("F7 capacity at A4 binding == 4/13", F(12, 13) + 2 * F(10, 13) - 4 * F(7, 13) == F(4, 13))
# pair term at forced depth 2^s = V^2/M: A0*(2^s/q)^{1/2} = X^{2/13}, B0*(2^s q)^{-1/2} = X^0
chk("pair A0-term exp == 2/13", F(6, 13) + (F(4, 13) - F(12, 13)) / 2 == F(2, 13))
chk("pair B0-term exp == 0", F(8, 13) - (F(4, 13) + F(12, 13)) / 2 == 0)
chk("composed landing 12/13+2/13==14/13; deficit vs capacity == 10/13",
    F(12, 13) + F(2, 13) == F(14, 13) and F(14, 13) - F(4, 13) == F(10, 13))
# forced-depth regime nonempty iff V > M^{3/4}: at binding V=7/13 < (3/4)M=7.5/13 -> EMPTY
chk("binding V=7/13 < M^{3/4}=15/26 (forced-depth vacuous)", F(7, 13) < F(3, 4) * F(10, 13))

print("=== Part 1: A3 toy (j=9, q=512, M=256, q1'=8) ===")
rng = np.random.default_rng(7)
j = 9; q = 2 ** j; M = 256
ord5 = 2 ** (j - 2)
e_arr = np.full(q, -1, dtype=int); x_arr = np.full(q, -1, dtype=int)
val = 1
for x in range(ord5):
    e_arr[val] = 0; x_arr[val] = x
    e_arr[q - val] = 1; x_arr[q - val] = x
    val = (val * 5) % q
def chi_eval(A, eta, narr):
    nm = np.asarray(narr) % q
    return ((-1.0) ** (eta * e_arr[nm])) * np.exp(2j * np.pi * A * x_arr[nm] / ord5)
ns = np.arange(M + 1, 2 * M + 1); ns = ns[ns % 2 == 1]          # 128 odd n in (M,2M]
A_row = 5
chin = chi_eval(A_row, 0, ns)
b = np.conj(chin)                                                # coherent coefficients, |b_n|=1
E = float(np.sum(np.abs(b) ** 2))
ts = np.array([0.0, 0.003, 0.006, 0.009]); R = len(ts)
Dv = np.array([np.sum(b * chin * ns ** (-1j * t)) for t in ts])
V = float(np.abs(Dv).min())
q1 = 8; phi1 = 4; ell = 3
chk("A3 hypothesis: phi(q1')*E <= V^2/8", phi1 * E <= V * V / 8)
psi_tab = np.array([[1, 1, 1, 1], [1, -1, -1, 1], [1, -1, 1, -1], [1, 1, -1, -1]], dtype=float)
res_idx = np.array([{1: 0, 3: 1, 5: 2, 7: 3}[int(n) % 8] for n in ns])
# orthogonality of the mod-8 table
chk("mod-8 character orthogonality", np.allclose(psi_tab.T @ psi_tab, 4 * np.eye(4)))
S = np.zeros(R); off = np.zeros(R)
identity_ok = True; principal_ok = True; offmass_ok = True
for i, t in enumerate(ts):
    base = b * chin * ns ** (-1j * t)
    S[i] = sum(abs(np.sum(base * psi_tab[k][res_idx])) ** 2 for k in range(4))
    rhs = phi1 * sum(abs(np.sum(base[res_idx == c])) ** 2 for c in range(4))  # phi * sum_{n=m mod 8}
    identity_ok &= abs(S[i] - rhs) < 1e-7 * S[i]
    principal_ok &= S[i] >= abs(Dv[i]) ** 2 - 1e-7 * S[i]
    off[i] = S[i] - phi1 * E
    offmass_ok &= off[i] >= 7 / 8 * V * V - 1e-7 * S[i]
chk("A3 local-2nd-moment identity S_i = phi * sum_{n=m mod q1'}", identity_ok)
chk("A3 principal-char lower bound S_i >= |D_i|^2", principal_ok)
chk("A3 off-diagonal mass >= 7V^2/8 per row", offmass_ok)
pos = {int(n): k for k, n in enumerate(ns)}
hs = [h for h in range(-(M // q1) + 1, M // q1) if h != 0]
chk("A3 shift count <= 2M/q1'", len(hs) <= 2 * M // q1)
chk("A3 exact bookkeeping phi(q1')*(2M/q1') == M", phi1 * (2 * M // q1) == M)
def C_of_h(h, bvec):
    w = h * q1; tot = 0.0 + 0j
    for n in ns:
        m2 = int(n) + w
        if m2 in pos:
            k1, k2 = pos[m2], pos[int(n)]
            for i, t in enumerate(ts):
                tot += bvec[k1] * np.conj(bvec[k2]) * chin[k1] * np.conj(chin[k2]) * (m2 / n) ** (-1j * t)
    return tot
Ch = np.array([C_of_h(h, b) for h in hs])
chk("A3 bookkeeping: phi * sum_h Re C(h) == sum_i off_i", abs(phi1 * np.sum(Ch.real) - np.sum(off)) < 1e-6 * np.sum(off))
chk("A3 pigeonhole conclusion: max_h Re C(h) >= (7/8) R V^2 / M", np.max(Ch.real) >= (7 / 8) * R * V * V / M * (1 - 1e-9))
# random-b identity-only run (hypothesis may fail; identities must hold)
b2 = rng.normal(size=len(ns)) + 1j * rng.normal(size=len(ns))
ok2 = True
for i, t in enumerate(ts):
    base = b2 * chin * ns ** (-1j * t)
    lhs = sum(abs(np.sum(base * psi_tab[k][res_idx])) ** 2 for k in range(4))
    rhs = phi1 * sum(abs(np.sum(base[res_idx == c])) ** 2 for c in range(4))
    ok2 &= abs(lhs - rhs) < 1e-7 * max(lhs, 1)
chk("A3 identity holds for random b (structure, not tuning)", ok2)

print("=== Part 2: rank-one projection identity + coherent floor ===")
Rr = 5
As2 = rng.choice(np.arange(1, ord5, 2), size=Rr, replace=False)
etas = rng.integers(0, 2, size=Rr)
ts2 = np.sort(rng.uniform(0, 10, size=Rr))
U = np.array([chi_eval(int(As2[i]), int(etas[i]), ns) * ns ** (-1j * ts2[i]) for i in range(Rr)])
bb = rng.normal(size=len(ns)) + 1j * rng.normal(size=len(ns))
B = U @ np.conj(U.T)
Dvec = U @ bb
nb2 = float(np.vdot(bb, bb).real)
Cm = B - np.outer(Dvec, np.conj(Dvec)) / nb2
eig = np.linalg.eigvalsh((Cm + np.conj(Cm.T)) / 2)
chk("rank-one identity: C = B - DD*/||b||^2 is PSD", eig.min() > -1e-8 * abs(eig).max())
z = Dvec / np.abs(Dvec)
quad = float(np.real(np.conj(z) @ B @ z))
Vmin = float(np.abs(Dvec).min())
Gdiag = float(np.real(np.trace(B)))
chk("floor: z*Bz >= (sum|D_i|)^2/||b||^2 >= R^2 V^2/||b||^2",
    quad >= (np.abs(Dvec).sum() ** 2) / nb2 * (1 - 1e-9) and (np.abs(Dvec).sum() ** 2) >= (Rr * Vmin) ** 2 * (1 - 1e-12))
offmax = quad - Gdiag
sumoffsq = float(np.sum(np.abs(B - np.diag(np.diag(B))) ** 2))
chk("G_off >= (R^2V^2/||b||^2 - G_diag) chain consistent (Cauchy: sum|B_ij|^2 >= G_off^2/R^2)",
    sumoffsq >= max(offmax, 0) ** 2 / Rr ** 2 * (1 - 1e-9))

print("=== Part 3: A4/F4 resonance structure of completed Postnikov correlation ===")
def resonance_suite(jj, Asub, label):
    mm = jj - 2; qq = 2 ** jj; o5 = 2 ** mm
    e2 = np.full(qq, -1, dtype=int); x2 = np.full(qq, -1, dtype=int)
    v0 = 1
    for x in range(o5):
        e2[v0] = 0; x2[v0] = x
        e2[qq - v0] = 1; x2[qq - v0] = x
        v0 = (v0 * 5) % qq
    odd = np.arange(1, qq, 2)
    Xmat = np.exp(2j * np.pi * np.outer(Asub, x2[odd].astype(float)) / o5)  # eta=0
    Nterms = len(odd)
    tol0 = 1e-7 * Nterms
    viol_vanish = 0; viol_mag = 0; viol_diag = 0; maxratio = 0.0; n_res = 0; n_off = 0
    for s in range(1, mm):
        for u in (1, 3):
            v = (2 ** s * u) % qq
            if v == 0 or (v % 2) == 1: continue
            if ((v // (2 ** s)) % 2) == 0: continue  # ensure v2(v)==s exactly
            posv = (((odd + v) % qq) - 1) // 2
            Cmat = Xmat[:, posv] @ np.conj(Xmat.T)
            for ia in range(len(Asub)):
                for ib in range(len(Asub)):
                    Cval = Cmat[ia, ib]
                    if ia == ib:
                        if s <= mm - 4 and abs(Cval) > tol0: viol_diag += 1
                        continue
                    d = int(Asub[ia] - Asub[ib]); r = (d & -d).bit_length() - 1
                    if s <= mm - 4:
                        if r != s:
                            n_off += 1
                            if abs(Cval) > tol0: viol_vanish += 1
                        else:
                            n_res += 1
                            bound = 2 * 2 ** ((mm + s) / 2)
                            maxratio = max(maxratio, abs(Cval) / 2 ** ((mm + s) / 2))
                            if abs(Cval) > bound * (1 + 1e-9): viol_mag += 1
    chk(f"A4[{label}] off-resonance exact vanishing (r!=s, s<=m-4): {n_off} pairs, 0 violations", viol_vanish == 0 and n_off > 0)
    chk(f"A4[{label}] diagonal kill at s<=m-4", viol_diag == 0)
    chk(f"A4[{label}] resonant magnitude <= 2*2^((m+s)/2): {n_res} pairs, max ratio {maxratio:.4f}", viol_mag == 0 and n_res > 0)
    print(f"    [{label}] resonant |C|/2^((m+s)/2) max = {maxratio:.6f} (bound 2)")
resonance_suite(9, np.arange(1, 2 ** 7, 2), "j=9 full (m=7, s=1..3)")
resonance_suite(11, np.sort(rng.choice(np.arange(1, 2 ** 9, 2), size=36, replace=False)), "j=11 sampled (m=9, s=1..5)")
# eta=1 same-eta pairs: ratio character is eta-free only if e(n+v)=e(n); test empirically
def eta1_probe(jj):
    mm = jj - 2; qq = 2 ** jj; o5 = 2 ** mm
    e2 = np.full(qq, -1, dtype=int); x2 = np.full(qq, -1, dtype=int)
    v0 = 1
    for x in range(o5):
        e2[v0] = 0; x2[v0] = x; e2[qq - v0] = 1; x2[qq - v0] = x
        v0 = (v0 * 5) % qq
    odd = np.arange(1, qq, 2)
    sgn = (-1.0) ** e2[odd]
    Asub = np.arange(1, 2 ** mm, 2)[:32]
    Xmat = sgn * np.exp(2j * np.pi * np.outer(Asub, x2[odd].astype(float)) / o5)
    bad = 0; tested = 0
    for s in range(1, mm - 3):
        v = 2 ** s
        posv = (((odd + v) % qq) - 1) // 2
        Cmat = Xmat[:, posv] @ np.conj(Xmat.T)
        for ia in range(len(Asub)):
            for ib in range(len(Asub)):
                if ia == ib: continue
                d = int(Asub[ia] - Asub[ib]); r = (d & -d).bit_length() - 1
                if r != s:
                    tested += 1
                    if abs(Cmat[ia, ib]) > 1e-7 * len(odd): bad += 1
    return tested, bad
t1, b1 = eta1_probe(9)
chk(f"A4 eta=1 same-eta off-resonance vanishing ({t1} pairs)", b1 == 0 and t1 > 0)

print()
print(f"TOTAL: {len(PASS)} PASS, {len(FAIL)} FAIL")
if FAIL:
    print("FAILED:", *FAIL, sep="\n  ")
