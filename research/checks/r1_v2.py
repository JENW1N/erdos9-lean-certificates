#!/usr/bin/env python3
"""
FABLE R1 V2 -- exact numerics for the claimed plain-phase correlation theorem.

F(X) = (log(1+4X) - 4X)/8 in Z_2[[X]],  coefficients c_k = (-1)^{k+1} 2^{2k-3}/k  (k>=2),
v_2(c_k) = 2k-3-v_2(k)  -> integral, truncatable.

C_{A,A'}(v) = sum_{x odd mod Q} e_Q( A F(x) - A' F(x-v) ),  Q = 2^m,
d = A'-A = 2^r delta (delta odd),  s = v_2(v)  (v=0 -> s = +inf).

CLAIMS UNDER TEST (fail-closed):
 (C1) |C| <= 2 * 2^{(m+r)/2} for ALL v.
 (C2) s != r  and  m - min(r,s) >= 4  ==>  C = 0 exactly.
 (C3) prior-window table on stratum s = r+1 (rho == r):
        m-r>=4: C=0;  m-r=1 (v=0): C=-2^r;  m-r=2: C=2^{r+1} e4(delta);
        m-r=3: C=-2^{r+2} e8(delta - 4 A' eta),  eta = v/2^{r+1}.
 (C4) DIAGONAL (A'=A, m>=4): |C| = Q/2 if 2^{m-2}|v else 0.
 (C5) SHARPNESS: v=0, A'=A+2^{m-2}  ==>  |C| = Q/2 = 2^{(m+r)/2} (r=m-2).
"""
import numpy as np
import random, math, sys, time

random.seed(20260718)
rng = np.random.default_rng(20260718)

BIG = 10**6   # stands for v_2(0) = +infinity
TOL = 1e-6

# ---------------------------------------------------------------- F series
def coeffs(M):
    """c_k mod 2^M for k>=2 (nonzero ones). Tail k with 2k-3-v2(k) >= M is 0 mod 2^M."""
    mask = (1 << M) - 1
    out = {}
    for k in range(2, 2*M + 10):
        v2 = (k & -k).bit_length() - 1
        val = 2*k - 3 - v2
        if val >= M:
            continue
        c = (pow(2, val, 1 << M) * pow(k >> v2, -1, 1 << M)) & mask
        if k % 2 == 0:          # (-1)^{k+1}: k even -> minus
            c = (-c) & mask
        out[k] = c
    return out

def F_scalar(x, M):
    """Reference big-int evaluation of F(x) mod 2^M."""
    mask = (1 << M) - 1
    cs = coeffs(M)
    acc, p = 0, (x*x) & mask
    for k in range(2, max(cs)+1):
        c = cs.get(k, 0)
        if c:
            acc = (acc + c*p) & mask
        p = (p*x) & mask
    return acc

def F_table(m, extra=6):
    """F(x) mod 2^m for all x mod 2^m (vectorized int64; M=m+extra guard)."""
    M = m + extra
    assert 2*M <= 62, "int64 overflow guard"
    Q = 1 << m
    mask = (1 << M) - 1
    cs = coeffs(M)
    x = np.arange(Q, dtype=np.int64)
    acc = np.zeros(Q, dtype=np.int64)
    p = (x*x) & mask
    for k in range(2, max(cs)+1):
        c = cs.get(k, 0)
        if c:
            acc = (acc + c*p) & mask
        p = (p*x) & mask
    return acc & (Q - 1)

def sanity_F():
    """(i) F == -x^2 mod 8; (ii) log addition law F(x+y+4xy) = F(x)+F(y)-2xy mod 2^M;
       (iii) numpy table matches big-int scalar."""
    M = 30
    mask = (1 << M) - 1
    for _ in range(200):
        x = random.getrandbits(M); y = random.getrandbits(M)
        z = (x + y + 4*x*y) & mask
        lhs = F_scalar(z, M)
        rhs = (F_scalar(x, M) + F_scalar(y, M) - 2*x*y) & mask
        assert lhs == rhs, ("addition law FAIL", x, y)
        assert F_scalar(x, M) % 8 == (-x*x) % 8
    for m in (4, 7, 10):
        T = F_table(m)
        for _ in range(50):
            x = random.randrange(1 << m)
            assert T[x] == F_scalar(x, m + 6) % (1 << m), ("table mismatch", m, x)
    print("[sanity] F series: addition law, mod-8 form, table vs scalar  -- OK")

# ---------------------------------------------------------------- helpers
def v2_of(t):
    return BIG if t == 0 else (t & -t).bit_length() - 1

def e_frac(num, den):
    return complex(np.exp(2j*np.pi*num/den))

def sval_array(Q):
    v = np.arange(Q)
    s = np.zeros(Q, dtype=np.int64)
    s[0] = BIG
    nz = v[1:]
    s[1:] = np.array([ (int(t) & -int(t)).bit_length() - 1 for t in nz ], dtype=np.int64)
    return s

# ---------------------------------------------------------------- checks (shared)
class Tracker:
    def __init__(self):
        self.max_ratio = -1.0; self.max_at = None
        self.res_max_ratio = -1.0; self.res_at = None
        self.violations = []          # (kind, tuple, detail)
        self.table_checked = 0
        self.zero_checked = 0
        self.res_checked = 0
        self.eta_alt_needed = False
        self.table_by_depth = {}
        self.zero_residual_max = 0.0
        self.by_m = {}   # m -> [max_ratio_all, max_ratio_resonant, n_checks]

    def check_one(self, m, A, Ap, r, delta, v, s, C):
        Q = 1 << m
        base = 2.0 ** ((m + r)/2)
        a = abs(C)
        ratio = a / base
        if ratio > self.max_ratio:
            self.max_ratio, self.max_at = ratio, (m, A, Ap, r, v, s if s != BIG else 'inf')
        # (C1) global bound
        if a > 2*base + TOL:
            self.violations.append(("C1-bound", (m, A, Ap, v), f"|C|={a:.6f} > 2*2^((m+r)/2)={2*base:.6f}, r={r}, s={s}"))
        # (C2) off-resonance exact vanishing
        rec = self.by_m.setdefault(m, [0.0, 0.0, 0])
        rec[2] += 1
        if ratio > rec[0]: rec[0] = ratio
        if s == r and ratio > rec[1]: rec[1] = ratio
        if s != r and m - min(r, s) >= 4:
            self.zero_checked += 1
            self.zero_residual_max = max(self.zero_residual_max, a)
            if a > TOL:
                self.violations.append(("C2-vanish", (m, A, Ap, v), f"|C|={a:.6f} != 0, r={r}, s={s}"))
        # (C3) prior-window table on s = r+1  (v=0 counts as the m-r=1 line when r=m-1)
        depth = m - r
        on_table = (s == r + 1) or (s == BIG and r == m - 1)
        if on_table and depth <= 3:
            self.table_checked += 1
            if depth == 1:
                pred = -2.0**r
            elif depth == 2:
                pred = (2.0**(r+1)) * e_frac(delta % 4, 4)
            else:
                # eta convention: v = 2^r * eta (R1 claim (c)); on s=r+1 eta is EVEN,
                # so 4*A'*eta = 0 mod 8 and the entry reduces to -2^{r+2} e8(delta),
                # which is exactly the short form of MATH_NOTES section 71.
                eta = (v >> r) % 8
                pred = -(2.0**(r+2)) * e_frac((delta - 4*Ap*eta) % 8, 8)
                # alternative reading eta_alt = v/2^{r+1} (odd) flips the sign; track it
                eta_alt = (v >> (r+1)) % 8
                pred_alt = -(2.0**(r+2)) * e_frac((delta - 4*Ap*eta_alt) % 8, 8)
                if abs(C - pred_alt) < 1e-5:
                    self.eta_alt_needed = True
            if abs(C - pred) > 1e-5:
                self.violations.append(("C3-table", (m, A, Ap, v),
                    f"C={C:.6f} vs predicted {pred:.6f} (depth m-r={depth}, delta={delta%8}, r={r})"))
            else:
                self.table_by_depth[depth] = self.table_by_depth.get(depth, 0) + 1
        # resonant stratum bookkeeping
        if s == r:
            self.res_checked += 1
            if ratio > self.res_max_ratio:
                self.res_max_ratio, self.res_at = ratio, (m, A, Ap, r, v)

# ---------------------------------------------------------------- exhaustive m<=8
def exhaustive(m, tr, table_rows):
    Q = 1 << m
    F = F_table(m)
    roots = np.exp(2j*np.pi*np.arange(Q)/Q)
    odd = np.arange(1, Q, 2)
    oddmask = np.zeros(Q, dtype=bool); oddmask[odd] = True
    sv = sval_array(Q)
    odds = list(range(1, Q, 2))
    Gf, Hf = {}, {}
    for A in odds:
        ph = (A*F) % Q
        h = roots[ph]
        g = np.where(oddmask, h, 0)
        Gf[A] = np.fft.fft(g)
        Hf[A] = np.conj(np.fft.fft(h))

    # validate FFT correlation vs direct sums on a few random tuples
    for _ in range(6):
        A = random.choice(odds); Ap = random.choice(odds); v = random.randrange(Q)
        Cd = sum(roots[(A*F[x] - Ap*F[(x-v) % Q]) % Q] for x in odds)
        Cf = np.fft.ifft(Gf[A]*Hf[Ap])[v]
        assert abs(Cd - Cf) < 1e-8, ("FFT vs direct mismatch", m, A, Ap, v)

    diag_bad = []
    strat_max = {}
    for A in odds:
        for Ap in odds:
            Cv = np.fft.ifft(Gf[A]*Hf[Ap])
            if Ap == A:
                # (C4) diagonal
                if m >= 4:
                    for v in range(Q):
                        a = abs(Cv[v])
                        want = Q/2 if v % (1 << (m-2)) == 0 else 0.0
                        if abs(a - want) > TOL:
                            diag_bad.append((m, A, v, a, want))
                continue
            d = (Ap - A) % Q
            r = v2_of(d); delta = d >> r
            for v in range(Q):
                s = int(sv[v])
                tr.check_one(m, A, Ap, r, delta, v, s, complex(Cv[v]))
                key = (r, s if s != BIG else 'inf')
                ratio = abs(Cv[v]) / 2.0**((m+r)/2)
                if ratio > strat_max.get(key, (-1,))[0]:
                    strat_max[key] = (ratio, A, Ap, v)
            # (C5) sharpness member
            if d == (1 << (m-2)):
                a0 = abs(Cv[0])
                if abs(a0 - Q/2) > TOL:
                    tr.violations.append(("C5-sharp", (m, A, Ap, 0), f"|C(0)|={a0:.6f} != Q/2={Q/2}"))
    if diag_bad:
        for t in diag_bad[:5]:
            tr.violations.append(("C4-diag", t[:3], f"|C|={t[3]:.6f} want {t[4]:.6f}"))
    table_rows.append((m, strat_max))
    print(f"[exhaustive m={m}] pairs={len(odds)*(len(odds)-1)}, all v: done. "
          f"max|C|/2^((m+r)/2) = {tr.max_ratio:.6f}")

# ---------------------------------------------------------------- stratified m>=10
def C_direct_many(m, F, roots, A, Ap, vlist):
    Q = 1 << m
    FA = (A*F) % Q
    FB = (Ap*F) % Q
    odd = np.arange(1, Q, 2)
    FA_odd = FA[odd]
    out = []
    for v in vlist:
        ph = (FA_odd - FB[(odd - v) % Q]) % Q
        out.append(complex(roots[ph].sum()))
    return out

def stratified(m, tr, npairs=2):
    Q = 1 << m
    F = F_table(m)
    roots = np.exp(2j*np.pi*np.arange(Q)/Q)
    t0 = time.time()
    for r in range(1, m):
        for _ in range(npairs):
            A = random.randrange(1, Q, 2)
            dm = 1 << (m - r)
            delta = random.randrange(1, dm, 2) if dm > 2 else 1
            d = (delta << r) % Q
            Ap = (A + d) % Q
            assert Ap % 2 == 1 and v2_of((Ap - A) % Q) == r
            vset = {0}
            for s in range(0, m):
                nodd = 1 << (m - s - 1)
                if m - s <= 3:
                    vset.update((eta << s) % Q for eta in range(1, 1 << (m - s), 2))
                else:
                    extra = 8 if abs(s - r) <= 1 else 3
                    for _ in range(min(extra, nodd)):
                        eta = random.randrange(1, 1 << (m - s), 2)
                        vset.add((eta << s) % Q)
            vlist = sorted(vset)
            Cs = C_direct_many(m, F, roots, A, Ap, vlist)
            for v, C in zip(vlist, Cs):
                s = v2_of(v)
                tr.check_one(m, A, Ap, r, delta, v, s, C)
    # diagonal spot check
    A = random.randrange(1, Q, 2)
    vlist = [0, 1 << (m-2), 1 << (m-1), 3 << (m-2)] + \
            [random.randrange(1, Q) for _ in range(6)]
    Cs = C_direct_many(m, F, roots, A, A, vlist)
    for v, C in zip(vlist, Cs):
        want = Q/2 if v % (1 << (m-2)) == 0 else 0.0
        if abs(abs(C) - want) > TOL:
            tr.violations.append(("C4-diag", (m, A, v), f"|C|={abs(C):.6f} want {want}"))
    # sharpness
    A = random.randrange(1, Q, 2)
    Ap = (A + (1 << (m-2))) % Q
    C0 = C_direct_many(m, F, roots, A, Ap, [0])[0]
    ok = abs(abs(C0) - Q/2) < 1e-4
    if not ok:
        tr.violations.append(("C5-sharp", (m, A, Ap, 0), f"|C(0)|={abs(C0):.6f} != Q/2={Q/2}"))
    print(f"[stratified m={m}] done in {time.time()-t0:.1f}s; sharpness |C(0)|={abs(C0):.1f} (Q/2={Q//2}) {'OK' if ok else 'FAIL'}; "
          f"running max ratio={tr.max_ratio:.6f}")

# ---------------------------------------------------------------- main
def main():
    sanity_F()
    tr = Tracker()
    table_rows = []
    for m in range(3, 9):
        exhaustive(m, tr, table_rows)
    for m in range(10, 19):
        npairs = 3 if m <= 14 else 2
        stratified(m, tr, npairs=npairs)

    print("\n================ SUMMARY ================")
    print(f"off-resonance zero checks : {tr.zero_checked}")
    print(f"prior-table checks (m-r<=3, s=r+1): {tr.table_checked}  passed by depth: {tr.table_by_depth}")
    print(f"eta = v/2^(r+1) (odd) reading would ALSO fit some depth-3 value: {tr.eta_alt_needed}")
    print(f"resonant-stratum samples  : {tr.res_checked}")
    print(f"GLOBAL max |C|/2^((m+r)/2) = {tr.max_ratio:.6f} at (m,A,A',r,v,s)={tr.max_at}")
    print(f"RESONANT(s=r) max ratio    = {tr.res_max_ratio:.6f} at (m,A,A',r,v)={tr.res_at}")
    print(f"max numerical residual on claimed-zero strata: {tr.zero_residual_max:.3e}")
    print("per-m: m, #checks, max ratio (all v), max ratio (resonant s=r):")
    for m in sorted(tr.by_m):
        rec = tr.by_m[m]
        print(f"   m={m:>2}  n={rec[2]:>9}  all={rec[0]:.6f}  res={rec[1]:.6f}")
    print(f"violations: {len(tr.violations)}")
    for kind, tup, det in tr.violations[:40]:
        print("  ", kind, tup, det)

    # per-(r,s) stratum maxima for the largest exhaustive m, for the report
    print("\nper-stratum max ratio (m=8 exhaustive):")
    m, sm = table_rows[-1]
    for key in sorted(sm.keys(), key=lambda k: (k[0], BIG if k[1]=='inf' else k[1])):
        ratio, A, Ap, v = sm[key]
        print(f"  r={key[0]:>2} s={str(key[1]):>4}: max ratio {ratio:8.5f}  at A={A}, A'={Ap}, v={v}")
    return tr, table_rows

if __name__ == "__main__":
    main()
