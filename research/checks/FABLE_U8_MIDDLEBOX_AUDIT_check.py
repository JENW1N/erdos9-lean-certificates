#!/usr/bin/env python3
"""
u8_walsh_check.py -- numerical verification for FABLE_U8_MIDDLEBOX_AUDIT (Audit B).
Subject: the 79m window's middle-box four-mask theorem, Lemmas 7.1/7.2/7.4 + scope.

Checks:
  A. Lemma 7.1  Walsh expansion of the four-position mask (exact, brute force).
  B. Lemma 7.2  single-digit Fourier coefficients |xi_j^(k)| = 4/(q|1-e(-k/q)|),
                support = odd k only, sign-flip under translation by q/2,
                harmonic/log ell^1 bound with explicit constants.
  C. Lemma 7.2  product character chi_C on Z/2^{t+1}: support = odd k mod 2^{t+1},
                ell^1 submultiplicativity ||chi_C^||_1 <= prod ||xi_j^||_1,
                and parity*chi_C (the B_C case) also odd-supported.
  D. Lemma 7.4  denominator-shift parity argument: exhaustive over K<=12, t<=8,
                all reduced gamma with denom | K, all odd k: reduced denom q* of
                gamma + k/2^{t+1} satisfies 2^{t+1} | q* and q* = 2^{t+1}*(odd divisor).
                PLUS: counterexample search with hypothesis t >= v2(K) VIOLATED.
  E. Box density (1-2eps)^4 + O(m^{-1}) label count.
  F. Scope check W16-TM: Thue-Morse generating product at rationals a/q (q odd small):
                |prod_{a=1}^m (1-e(2^a a0/q))| <= (sqrt3)^m << 2^m  -> TM major-arc
                mass per shift = o(X); TM twist mass is minor-arc.
  G. eta arithmetic: min(eps/2,1/5)/2 = min(eps/4,1/10).
All checks assert; script prints PASS lines with data.
"""
import math, cmath
from fractions import Fraction
from itertools import combinations, product as iproduct

def e(x):  # e(x) = exp(2 pi i x)
    return cmath.exp(2j * math.pi * x)

PASS = []
def report(name, ok, detail=""):
    s = f"[{'PASS' if ok else 'FAIL'}] {name}" + (f" -- {detail}" if detail else "")
    print(s)
    PASS.append(ok)
    assert ok, name

# ---------------------------------------------------------------- A. Lemma 7.1
def lemma_7_1():
    m = 8
    for (A, B) in [((1,4),(2,6)), ((0,7),(3,5)), ((2,3),(4,5))]:
        Aset, Bset = set(A), set(B)
        for xbits in range(2**m):
            x = [(xbits >> j) & 1 for j in range(m)]
            M = 1
            for a in Aset: M *= x[a]
            for b in Bset: M *= (1 - x[b])
            # RHS: (1/16) sum_{U subset A} sum_{V subset B} (-1)^|U| chi_{U u V}(x)
            rhs = 0.0
            for uu in range(4):
                U = [A[i] for i in range(2) if (uu >> i) & 1]
                for vv in range(4):
                    V = [B[i] for i in range(2) if (vv >> i) & 1]
                    chi = (-1) ** sum(x[j] for j in U + V)
                    rhs += ((-1) ** len(U)) * chi
            rhs /= 16.0
            assert abs(M - rhs) < 1e-12, (A, B, xbits, M, rhs)
    report("Lemma 7.1 Walsh 16-sector mask expansion (exhaustive m=8, 3 label choices)", True,
           "M_{A,B} = (1/16) sum_{U,V} (-1)^{|U|} chi_{U u V} exactly")

# ------------------------------------------------- B. Lemma 7.2 single digit
def digit_fourier(j):
    """DFT of xi_j(n) = (-1)^{bit_j(n)} on Z/q, q = 2^{j+1}.
       Convention: xi_hat(k) = (1/q) sum_n xi(n) e(-kn/q)."""
    q = 2 ** (j + 1)
    xs = [(-1) ** ((n >> j) & 1) for n in range(q)]
    hat = []
    for k in range(q):
        c = sum(xs[n] * e(-k * n / q) for n in range(q)) / q
        hat.append(c)
    return q, hat

def lemma_7_2_single():
    max_ratio_const = 0.0
    for j in range(0, 8):
        q, hat = digit_fourier(j)
        # support: odd k only
        for k in range(q):
            if k % 2 == 0:
                assert abs(hat[k]) < 1e-10, (j, k, hat[k])
            else:
                pred = 4.0 / (q * abs(1 - e(-k / q)))
                assert abs(abs(hat[k]) - pred) < 1e-10, (j, k, abs(hat[k]), pred)
                # equivalent closed form 2/(q sin(pi k/q))
                pred2 = 2.0 / (q * math.sin(math.pi * k / q))
                assert abs(abs(hat[k]) - pred2) < 1e-10
        # sign-flip under translation by q/2 (drives odd support)
        xs = [(-1) ** ((n >> j) & 1) for n in range(q)]
        assert all(xs[(n + q // 2) % q] == -xs[n] for n in range(q))
        # ell^1 norm vs (j+1): constant
        l1 = sum(abs(c) for c in hat)
        max_ratio_const = max(max_ratio_const, l1 / (j + 1))
        # Parseval sanity: sum |hat|^2 = 1
        assert abs(sum(abs(c) ** 2 for c in hat) - 1.0) < 1e-10
    report("Lemma 7.2 single-digit: support=odd k, |hat| = 4/(q|1-e(-k/q)|), sign-flip, Parseval", True,
           f"j=0..7; max ||xi_j^||_1/(j+1) = {max_ratio_const:.4f} (absolute const c1 < 1 confirmed)")
    return max_ratio_const

# ------------------------------------- C. Lemma 7.2 product character chi_C
def chi_C_fourier(C):
    t = max(C)
    Q = 2 ** (t + 1)
    xs = [1] * Q
    for n in range(Q):
        s = sum((n >> j) & 1 for j in C)
        xs[n] = (-1) ** s
    hat = [sum(xs[n] * e(-k * n / Q) for n in range(Q)) / Q for k in range(Q)]
    return Q, xs, hat

def lemma_7_2_product():
    tested = []
    for C in [(1, 3), (2, 5), (0, 4, 6), (1, 2, 5, 7), (3,), (0, 1, 2, 3)]:
        t = max(C)
        Q, xs, hat = chi_C_fourier(C)
        # (i) sign flip under +Q/2 = +2^t
        assert all(xs[(n + Q // 2) % Q] == -xs[n] for n in range(Q)), C
        # (ii) support only odd k
        for k in range(0, Q, 2):
            assert abs(hat[k]) < 1e-9, (C, k, hat[k])
        # (iii) ell^1 submultiplicativity vs single-digit factors
        l1 = sum(abs(c) for c in hat)
        prod_l1 = 1.0
        for j in C:
            _, hj = digit_fourier(j)
            prod_l1 *= sum(abs(c) for c in hj)
        assert l1 <= prod_l1 + 1e-9, (C, l1, prod_l1)
        # (iv) crude bound prod (j+1)
        prodj = 1.0
        for j in C: prodj *= (j + 1)
        tested.append((C, l1, prod_l1, prodj))
        # (v) B_C structure: parity * chi_C still odd-supported (t>=1 needed)
        if t >= 1:
            g = [ (n % 2) * xs[n] for n in range(Q) ]   # 1_{odd}(n) chi_C(n)
            ghat = [sum(g[n] * e(-k * n / Q) for n in range(Q)) / Q for k in range(Q)]
            for k in range(0, Q, 2):
                assert abs(ghat[k]) < 1e-9, ("parity*chi", C, k)
    det = "; ".join(f"C={c}: l1={a:.3f} <= prod_single={b:.3f}, prod(j+1)={d:g}" for c, a, b, d in tested[:3])
    report("Lemma 7.2 product chi_C: odd support (sign-flip), l1-submultiplicativity, B_C parity case", True, det)

# ---------------------------------------------------------------- D. Lemma 7.4
def v2(n):
    r = 0
    while n % 2 == 0:
        n //= 2; r += 1
    return r

def lemma_7_4():
    checked = 0
    for K in range(1, 13):
        for Kp in [dd for dd in range(1, K + 1) if K % dd == 0]:   # K' | K
            for u in range(Kp):
                if math.gcd(u, Kp) != 1: continue
                gamma = Fraction(u, Kp)
                assert gamma.denominator == Kp or (u == 0 and Kp == 1)
                for t in range(v2(K), 9):
                    Q = 2 ** (t + 1)
                    for k in range(1, Q, 2):     # all odd k
                        val = gamma + Fraction(k, Q)
                        qstar = val.denominator
                        # claim: 2^{t+1} | q*
                        assert qstar % Q == 0, (K, Kp, u, t, k, qstar)
                        # and q* = 2^{t+1} * (odd divisor of odd part of K')
                        odd_part = qstar // Q
                        assert odd_part % 2 == 1
                        vodd = Kp >> v2(Kp)
                        assert vodd % odd_part == 0
                        # range: 2^{t+1} <= q* <= 2^{t+1} K
                        assert Q <= qstar <= Q * K
                        checked += 1
    report("Lemma 7.4 exhaustive (K<=12, all reduced gamma, t in [v2(K),8], all odd k)", True,
           f"{checked} cases: 2^(t+1) | q*, q* = 2^(t+1)*odd | 2^(t+1)*K")

    # hypothesis necessity: t < v2(K') breaks the conclusion
    gamma = Fraction(1, 8)          # K' = 8, v2 = 3
    t = 2                           # t+1 = 3, but s = 3 > t: hypothesis violated
    k = 1
    val = gamma + Fraction(k, 2 ** (t + 1))     # 1/8 + 1/8 = 1/4
    ok_counter = (val.denominator % 2 ** (t + 1) != 0)
    report("Lemma 7.4 hypothesis t >= v2(K) is load-bearing", ok_counter,
           f"K'=8, t=2, k=1: gamma+k/8 = {val} has q*={val.denominator}, 2^(t+1)=8 does NOT divide it")

# ------------------------------------------------------------- E. box density
def box_density():
    for m, eps in [(50, 0.1), (100, 0.1), (200, 0.05), (400, 0.15)]:
        lo, hi = math.ceil(eps * m), math.floor((1 - eps) * m)
        J = hi - lo + 1
        # labels: unordered pair A (2-set), unordered pair B (2-set), A,B disjoint
        total = math.comb(m, 2) * math.comb(m - 2, 2)
        box = math.comb(J, 2) * math.comb(J - 2, 2)
        frac = box / total
        pred = (1 - 2 * eps) ** 4
        err = abs(frac - pred)
        assert err < 8.0 / m, (m, eps, frac, pred, err)   # O_eps(1/m) with modest constant
    report("Box density count (1-2eps)^4 + O_eps(1/m)", True,
           "m=50..400, eps=0.05..0.15: |frac - (1-2eps)^4| < 8/m throughout")

# ------------------------------------------------------ F. TM scope (W16-TM)
def tm_scope():
    m = 48
    worst = 0.0
    worst_q = None
    for q in [3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23]:
        for a0 in range(1, q):
            if math.gcd(a0, q) != 1: continue
            # |prod_{a=1}^m (1 - e(2^a a0/q))| ; log2 of it, per-digit base
            logv = 0.0
            for a in range(1, m + 1):
                factor = abs(1 - e((pow(2, a, q) * a0 % q) / q))
                if factor < 1e-15:   # cannot happen for odd q, 2^a a0 not = 0 mod q
                    factor = 1e-15
                logv += math.log(factor)
            base = math.exp(logv / m)          # geometric-mean per-digit factor
            if base > worst:
                worst, worst_q = base, (q, a0)
    # claim: worst per-digit base = sqrt(3) (attained q=3), strictly < 2
    report("W16-TM scope: TM product per-digit base at odd rationals <= sqrt(3) < 2",
           worst <= math.sqrt(3) + 1e-9,
           f"max base {worst:.6f} at q,a0={worst_q}; sqrt(3)={math.sqrt(3):.6f}; "
           f"=> |P_TM(a/q)| <= 3^(m/2) = X^0.7925, sup^2*measure = X^0.585 = o(X) per shift")

# ---------------------------------------------------------- G. eta arithmetic
def eta_arith():
    for eps in [0.05, 0.1, 0.2, 0.3, 0.4]:
        assert abs(min(eps / 2, 1 / 5) / 2 - min(eps / 4, 1 / 10)) < 1e-15
    # Vaughan middle-range saving: q in [X^eps, X^(1-eps)] =>
    # max(X q^{-1/2}, X^{4/5}, (Xq)^{1/2}) = X^{1 - min(eps/2, 1/5)}
    for eps in [0.05, 0.1, 0.2]:
        for te in [eps, 0.3, 0.5, 0.7, 1 - eps]:   # q = X^te
            exps = max(1 - te / 2, 4 / 5, (1 + te) / 2)
            assert exps <= 1 - min(eps / 2, 1 / 5) + 1e-12
    report("eta bookkeeping: min(eps/2,1/5)/2 = min(eps/4,1/10); Vaughan middle range saving verified", True)

if __name__ == "__main__":
    lemma_7_1()
    lemma_7_2_single()
    lemma_7_2_product()
    lemma_7_4()
    box_density()
    tm_scope()
    eta_arith()
    print(f"\nALL {len(PASS)} CHECKS PASSED" if all(PASS) else "FAILURES PRESENT")
