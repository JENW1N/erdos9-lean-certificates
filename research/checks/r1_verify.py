#!/usr/bin/env python3
"""Numerical fail-closed verification of the R1 plain-dyadic-Postnikov pair-correlation theorem.

F(X) = (log(1+4X) - 4X)/8 in Z2[[X]],  F_s(X) = (log(1+2^s X) - 2^s X)/2^(2s-1)  (F_2 = F).
C_{A,A'}(v) = sum_{x odd mod Q} e_Q(A F(x) - A' F(x-v)),  Q = 2^m, d = A'-A = 2^r delta.
"""
import sys, math, cmath, random
from fractions import Fraction
import numpy as np

random.seed(20260718)

def v2(x):
    if x == 0: return 10**9
    x = int(x); k = 0
    while x % 2 == 0: x //= 2; k += 1
    return k

# ---------- F_s series coefficients as exact rationals (odd denominators) ----------
def Fs_coeffs(s, K):
    # F_s(X) = sum_{k>=2} (-1)^(k-1) 2^(s k) / (k 2^(2s-1)) X^k
    return [Fraction((-1)**(k-1) * 2**(s*k), k * 2**(2*s-1)) for k in range(2, K+1)]

def Fs_val(s, x, M, _cache={}):
    """F_s(x) mod 2^M, exact via rational series."""
    key = (s, M)
    if key not in _cache:
        K = M + 8
        _cache[key] = Fs_coeffs(s, K)
    cs = _cache[key]
    tot = Fraction(0)
    xk = Fraction(x)**2
    for c in cs:
        tot += c * xk
        xk *= x
    # tot has odd denominator; reduce mod 2^M
    mod = 1 << M
    den = tot.denominator
    assert den % 2 == 1
    return (tot.numerator * pow(den, -1, mod)) % mod

def Fs_table(s, M):
    mod = 1 << M
    return np.array([Fs_val(s, x, M) for x in range(mod)], dtype=np.int64)

# ---------- Test A: rung-climbing identity ----------
def test_rung():
    print("== (a) rung identity F_s(1+2 u_s Z) = c_s - 4Z + 4F_{s+1}(Z), u_s=1+2^s ==")
    ok = True
    M = 24
    for s in (2, 3, 4):
        u = 1 + 2**s
        c_s = Fs_val(s, 1, M)
        for _ in range(12):
            Z = random.randrange(0, 1 << M)
            lhs = Fs_val(s, (1 + 2*u*Z) % (1 << M), M)
            # careful: F_s(x) mod 2^M depends only on x mod 2^M (integral divided differences)
            rhs = (c_s - 4*Z + 4*Fs_val(s+1, Z % (1 << (M)), M)) % (1 << M)
            if lhs != rhs:
                ok = False
                print(f"  FAIL s={s} Z={Z}: lhs={lhs} rhs={rhs}")
    print("  PASS" if ok else "  ***FAIL***")
    return ok

# ---------- exact correlation sums ----------
class Cor:
    def __init__(self, m):
        self.m = m; self.Q = 1 << m
        self.F = Fs_table(2, m)              # F = F_2 mod 2^m on all residues
        self.roots = np.exp(2j*np.pi*np.arange(self.Q)/self.Q)
        self.xs = np.arange(1, self.Q, 2)

    def phases(self, A, Ap, v):
        return (A*self.F[self.xs] - Ap*self.F[(self.xs - v) % self.Q]) % self.Q

    def C(self, A, Ap, v):
        return self.roots[self.phases(A, Ap, v)].sum()

    def exact_zero(self, A, Ap, v):
        """Exact-zero certificate: histogram of 2^m-th roots pairs t <-> t+Q/2."""
        h = np.bincount(self.phases(A, Ap, v), minlength=self.Q)
        half = self.Q // 2
        return bool(np.all(h[:half] == h[half:]))

# ---------- Test B: chart reduction C = 2 omega Sigma_z e_{2^{m-2}}(Psi(z)) ----------
def test_chart(ms=(5, 6, 7, 8)):
    print("== (a) chart reduction C = 2*omega*sum_{z mod 2^(m-2)} e(Psi(z)), v even ==")
    ok = True
    for m in ms:
        cor = Cor(m); Q = cor.Q
        F3 = Fs_table(3, m-2)
        c2 = Fs_val(2, 1, m)
        inv10odd = pow(5, -1, Q)  # v/10 = (v/2) * 5^{-1}
        r2 = np.exp(2j*np.pi*np.arange(1 << (m-2))/(1 << (m-2)))
        for _ in range(30):
            A = random.randrange(1, Q, 2); Ap = random.randrange(1, Q, 2)
            v = random.randrange(0, Q, 2)  # even v
            d = (Ap - A)
            w = ((v//2) * inv10odd) % (1 << (m-1))
            zs = np.arange(1 << (m-2))
            Psi = (A*F3[zs] - Ap*F3[(zs - w) % (1 << (m-2))] + d*zs) % (1 << (m-2))
            S = r2[Psi].sum()
            omega = cmath.exp(2j*np.pi*((-d*c2 - 4*Ap*w) % Q)/Q)
            lhs = cor.C(A, Ap, v); rhs = 2*omega*S
            if abs(lhs - rhs) > 1e-6 * max(1.0, abs(lhs)):
                ok = False; print(f"  FAIL m={m} A={A} Ap={Ap} v={v}: {lhs} vs {rhs}")
        print(f"  m={m} PASS" if ok else f"  m={m} ***FAIL***")
    return ok

# ---------- Test C: full scan of strata claims ----------
def scan(m, pairs=None, verbose=True):
    """Check for all (A,Ap) in pairs (default: all odd pairs) and ALL v:
       - global bound |C| <= 2*2^((m+r)/2) for A != Ap
       - off-resonance exact zero when m - min(r, v2(v)) >= 4
       - resonance bound (stratum v2(v)=r)
       - diagonal spectrum
       Returns (ok, stats)."""
    cor = Cor(m); Q = cor.Q
    odd = list(range(1, Q, 2))
    if pairs is None:
        pairs = [(A, Ap) for A in odd for Ap in odd]
    max_ratio_all = 0.0; max_ratio_res = 0.0; worst = None
    ok = True
    fails = []
    vs = np.arange(Q)
    F2all = cor.F[(cor.xs[None, :] - vs[:, None]) % Q]   # (Q, Q/2)
    F1 = cor.F[cor.xs]
    for (A, Ap) in pairs:
        d = Ap - A
        r = v2(d) if d != 0 else None
        Ph = (A*F1[None, :] - Ap*F2all) % Q
        Call = cor.roots[Ph].sum(axis=1)
        for v in range(Q):
            c = Call[v]
            ac = abs(c)
            s = v2(v) if v != 0 else 10**9
            def histzero():
                h = np.bincount(Ph[v], minlength=Q)
                return bool(np.all(h[:Q//2] == h[Q//2:]))
            if d == 0:
                # diagonal claim (m>=4): |C| = Q/2 if 2^(m-2)|v else 0
                if v % (Q//4) == 0:
                    if abs(ac - Q/2) > 1e-6:
                        ok = False; fails.append(("diag-nonzero", m, A, Ap, v, ac))
                else:
                    if ac > 1e-6 or (m <= 6 and not histzero()):
                        ok = False; fails.append(("diag-zero", m, A, Ap, v, ac))
                continue
            bound = 2 * 2**((m + r)/2)
            ratio = ac / 2**((m + r)/2)
            if ratio > max_ratio_all:
                max_ratio_all = ratio; worst = (m, A, Ap, v, ac)
            if ac > bound + 1e-6:
                ok = False; fails.append(("global-bound", m, A, Ap, v, ac, bound))
            t = min(r, s)
            if s != r:
                if m - t >= 4:
                    if ac > 1e-6 or (m <= 6 and not histzero()):
                        ok = False; fails.append(("offres-zero", m, A, Ap, v, ac))
            else:
                max_ratio_res = max(max_ratio_res, ratio)
    if verbose:
        print(f"  m={m}: pairs={len(pairs)}, max |C|/2^((m+r)/2) = {max_ratio_all:.6f} at {worst}; "
              f"resonant-stratum max ratio = {max_ratio_res:.6f}; {'PASS' if ok else 'FAIL'}")
        for f in fails[:10]: print("   ***", f)
    return ok, (max_ratio_all, max_ratio_res, fails)

# ---------- Test D: sharpness v=0, Ap=A+2^(m-2) ----------
def test_sharp(ms=(4, 5, 6, 7, 8, 9, 10)):
    print("== sharpness: v=0, A'=A+2^(m-2)  =>  |C| = Q/2 = 2^((m+r)/2) ==")
    ok = True
    for m in ms:
        cor = Cor(m); Q = cor.Q
        for _ in range(4):
            A = random.randrange(1, Q, 2)
            Ap = (A + (Q >> 2)) % Q
            if Ap % 2 == 0: continue
            c = cor.C(A, Ap, 0)
            if abs(abs(c) - Q/2) > 1e-6:
                ok = False; print(f"  FAIL m={m} A={A}: |C|={abs(c)} vs {Q/2}")
        print(f"  m={m}: PASS (|C|=Q/2={Q//2})" if ok else f"  m={m} FAIL")
    return ok

# ---------- Test E: prior-window exact table on stratum v2(v)=r+1 ----------
def e8(t): return cmath.exp(2j*np.pi*t/8)
def test_prior(ms=(4, 5, 6, 7, 8, 9)):
    print("== cross-check: exact values on stratum v2(v)=r+1 (prior 5-fold-verified window) ==")
    print("   claim: C=0 for m-r>=4; C = -2^r (m-r=1, v=0), 2^(r+1)e4(delta) (m-r=2), -2^(r+2)e8(delta-4A'eta) (m-r=3)")
    ok = True
    for m in ms:
        cor = Cor(m); Q = cor.Q
        for _ in range(8):
            A = random.randrange(1, Q, 2)
            # m-r = 1: r = m-1, v = 0 (v2 = infinity >= r+1... prior table's v2(v)=r+1=m means v=0)
            delta = random.choice([1, 3, 5, 7])
            Ap = (A + (1 << (m-1)) * delta) % Q
            if Ap % 2 == 1 and Ap != A:
                c = cor.C(A, Ap, 0)
                if abs(c - (-(1 << (m-1)))) > 1e-6:
                    ok = False; print(f"  FAIL m-r=1 m={m}: C={c} vs {-(1<<(m-1))}")
            # m-r = 2: r = m-2, v = 2^(m-1)*eta -> v2(v)=m-1=r+1
            r = m - 2
            Ap = (A + (1 << r) * delta) % Q
            v = (1 << (m-1))
            if Ap % 2 == 1 and v2(Ap - A) == r:
                c = cor.C(A, Ap, v)
                pred = (1 << (r+1)) * (1j)**delta
                if abs(c - pred) > 1e-6:
                    ok = False; print(f"  FAIL m-r=2 m={m} A={A} delta={delta}: C={c} vs {pred}")
            # m-r = 3: r = m-3, v = 2^(m-2)*eta
            if m >= 4:
                r = m - 3
                Ap = (A + (1 << r) * delta) % Q
                eta = random.choice([1, 3])
                v = ((1 << (m-2)) * eta) % Q
                if Ap % 2 == 1 and v2(Ap - A) == r and v2(v) == r + 1:
                    c = cor.C(A, Ap, v)
                    pred = -(1 << (r+2)) * e8((delta - 4*Ap*eta) % 8)
                    if abs(c - pred) > 1e-6:
                        ok = False; print(f"  FAIL m-r=3 m={m} A={A} delta={delta} eta={eta}: C={c} vs {pred}")
        print(f"  m={m}: PASS" if ok else f"  m={m}: FAIL")
    return ok

# ---------- Test F: terminal lemma ----------
def test_terminal():
    print("== (d) terminal lemma: |sum_{z mod 2^n} e(a z^2 + 2b z + 4R(z))| <= 2^((n+1)/2) ==")
    ok = True; maxr = 0.0
    for n in range(1, 10):
        N = 1 << n
        for trial in range(300):
            a = random.randrange(1, 64, 2)
            b = random.randrange(-32, 32)
            deg = random.randrange(0, 7)
            R = [random.randrange(-20, 21) for _ in range(deg+1)]
            S = 0
            for z in range(N):
                Rz = sum(cc * z**j for j, cc in enumerate(R))
                f = (a*z*z + 2*b*z + 4*Rz) % N
                S += cmath.exp(2j*np.pi*f/N)
            ratio = abs(S) / 2**((n+1)/2)
            maxr = max(maxr, ratio)
            if ratio > 1 + 1e-9:
                ok = False; print(f"  FAIL n={n} a={a} b={b} R={R}: |S|={abs(S)}")
    print(f"  max |S|/2^((n+1)/2) = {maxr:.6f}  ->  {'PASS' if ok else 'FAIL'}")
    return ok

# ---------- Test G: Taylor-coefficient valuation bound ----------
def test_taylor():
    print("== (b) Taylor bound v2(Phi_z^(k)/k!) >= t+3k-3-v2(k), t=min(r,v2(v)), off-resonance ==")
    # Phi_z^(k)/k! = 10^k (-1)^(k-1) (2^(2k-3)/k) [A(1+4x)^-k - A'(1+4(x-v))^-k]
    # bound holds iff v2(bracket) >= t - (extra) ... precisely: total = k + 2k-3-v2(k) + v2(bracket)
    M = 80; mod = 1 << M
    ok = True; min_slack = 99
    for trial in range(4000):
        A = random.randrange(1, 1 << 12, 2); Ap = random.randrange(1, 1 << 12, 2)
        if A == Ap: continue
        r = v2(Ap - A)
        v = random.randrange(1, 1 << 12)
        s = v2(v)
        if s == r: continue
        t = min(r, s)
        x = random.randrange(1, 1 << 12, 2)
        for k in range(2, 9):
            b1 = A * pow(pow(1 + 4*x, k, mod), -1, mod)
            b2 = Ap * pow(pow((1 + 4*(x - v)) % mod, k, mod), -1, mod)
            br = (b1 - b2) % mod
            vb = v2(br) if br != 0 else M
            total = k + (2*k - 3 - v2(k)) + vb
            need = t + 3*k - 3 - v2(k)
            slack = total - need
            min_slack = min(min_slack, slack)
            if slack < 0:
                ok = False
                print(f"  FAIL A={A} Ap={Ap} v={v} x={x} k={k}: total={total} need={need}")
    print(f"  min slack over 4000 random off-resonant cases, k=2..8: {min_slack}  ->  {'PASS' if ok else 'FAIL'}")
    # also verify k=1 exactness: v2(Phi_z') = t+2 exactly
    ok1 = True
    for trial in range(2000):
        A = random.randrange(1, 1 << 12, 2); Ap = random.randrange(1, 1 << 12, 2)
        if A == Ap: continue
        r = v2(Ap - A); v = random.randrange(1, 1 << 12); s = v2(v)
        if s == r: continue
        t = min(r, s); x = random.randrange(1, 1 << 12, 2)
        # P(x) = 4dx^2 + d(1-4v)x - A'v ; Phi_z' = 10 * 2P/((1+4x)(1+4(x-v)))
        d = Ap - A
        P = 4*d*x*x + d*(1 - 4*v)*x - Ap*v
        val = 1 + 1 + v2(P)
        if val != t + 2:
            ok1 = False; print(f"  FAIL exact-derivative A={A} Ap={Ap} v={v} x={x}: v2={val} vs {t+2}")
    print(f"  derivative exact valuation t+2: {'PASS' if ok1 else 'FAIL'}")
    return ok and ok1

# ---------- Test H: resonance residual structure (c) ----------
def test_resonance_residual(ms=(6, 7, 8)):
    print("== (c) resonance v2(v)=r: Psi(z)-Psi(0) = 2^r (delta z^2 + 2b z + 8R(z)) ==")
    ok = True
    for m in ms:
        F3 = Fs_table(3, m-2)
        Q = 1 << m
        inv10odd = pow(5, -1, Q)
        for _ in range(40):
            r = random.randrange(1, m-3)
            delta = random.randrange(1, 16, 2)
            A = random.randrange(1, Q, 2)
            Ap = (A + (delta << r)) % Q
            if Ap % 2 == 0 or v2((Ap - A) % Q or (Ap-A)) != r: continue
            d = Ap - A
            if v2(d) != r: continue
            eta = random.randrange(1, Q >> r, 2)
            v = (eta << r) % Q
            if v2(v) != r: continue
            w = ((v//2) * inv10odd) % (1 << (m-1))
            n2 = 1 << (m-2)
            zs = np.arange(n2)
            Psi = (A*F3[zs] - Ap*F3[(zs - w) % n2] + d*zs) % n2
            D = (Psi - Psi[0]) % n2
            # check: D(z) = 2^r * (delta z^2 + 2b z + 8R(z)) mod 2^(m-2), for some integral b, R
            # i.e. 2^r | D, and Dr(z) := D/2^r mod 2^(m-2-r) satisfies Dr(z) - delta z^2 even-linear + 8Z2
            nres = m - 2 - r
            if nres <= 0: continue
            if not np.all(D % (1 << r) == 0):
                ok = False; print(f"  FAIL 2^r divides: m={m} r={r}"); continue
            Dr = (D >> r) % (1 << nres)
            # residual minus delta z^2: must be of form 2b z + 8R(z) mod 2^nres:
            # check g(z) := Dr - delta z^2 satisfies g(z) mod 2: == 0 (2bz+8R even) and
            # the odd-part linear structure: g(z) - g(1)*z mod 8 == 0? Not quite (R arbitrary).
            g = (Dr - delta*zs*zs) % (1 << nres)
            if not np.all(g % 2 == 0):
                ok = False; print(f"  FAIL parity: m={m} r={r} delta={delta}")
            if nres >= 3:
                # g = 2bz + 8R(z): mod 8, g must be linear with slope g(1) mod 8 (8R contributes 0)
                gm8 = g % 8
                lin = (gm8[1] * zs) % 8
                if not np.all((gm8 - lin) % 8 == 0):
                    ok = False; print(f"  FAIL mod-8 linear structure: m={m} r={r} delta={delta} eta={eta}")
                # load-bearing double-difference: Delta_k Delta_l (Dr) = 2 delta k l + (2b-lin cancels) + 8*Delta_k Delta_l R
                # with Delta_k Delta_l R in k l Z2  =>  Delta_k Delta_l Dr == 2 delta k l  mod  8 k l
                for _ in range(6):
                    k = random.randrange(1, 1 << (nres-1)); l = random.randrange(1, 1 << (nres-1))
                    z0 = random.randrange(0, n2)
                    dd = int(Dr[(z0+k+l) % n2]) - int(Dr[(z0+k) % n2]) - int(Dr[(z0+l) % n2]) + int(Dr[z0])
                    mm_ = 1 << min(nres, 3 + v2(k) + v2(l))
                    if (dd - 2*delta*k*l) % mm_ != 0:
                        ok = False; print(f"  FAIL double-difference: m={m} r={r} k={k} l={l}")
        print(f"  m={m}: PASS" if ok else f"  m={m}: FAIL")
    return ok

# ---------- main ----------
if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    allok = True
    if which in ("all", "rung"):     allok &= test_rung()
    if which in ("all", "chart"):    allok &= test_chart()
    if which in ("all", "terminal"): allok &= test_terminal()
    if which in ("all", "taylor"):   allok &= test_taylor()
    if which in ("all", "res"):      allok &= test_resonance_residual()
    if which in ("all", "sharp"):    allok &= test_sharp()
    if which in ("all", "prior"):    allok &= test_prior()
    if which in ("all", "scan"):
        print("== full strata scan (all A,A' odd, all v) ==")
        for m in (4, 5, 6):
            ok, _ = scan(m); allok &= ok
        # m=7 full is ~4096 pairs; do it
        ok, _ = scan(7); allok &= ok
        # m=8,9: random pairs
        for m in (8, 9):
            Q = 1 << m
            odd = list(range(1, Q, 2))
            pairs = [(random.choice(odd), random.choice(odd)) for _ in range(40)]
            # add near-diagonal / high-r pairs deliberately
            for r in range(1, m):
                A = random.choice(odd)
                Ap = (A + (1 << r)) % Q
                if Ap % 2: pairs.append((A, Ap))
                Ap = (A + 3*(1 << r)) % Q
                if Ap % 2: pairs.append((A, Ap))
            pairs += [(A, A) for A in random.sample(odd, 5)]
            ok, _ = scan(m, pairs=pairs); allok &= ok
    print("\nOVERALL:", "ALL PASS" if allok else "FAILURES PRESENT")
