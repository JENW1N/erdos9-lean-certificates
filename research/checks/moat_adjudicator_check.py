#!/usr/bin/env python3
"""
moat_adjudicator_check.py -- ADJUDICATOR's independent re-verification of the two
load-bearing displays of the moat-window chain (verdict layer, session b3ba2db7).

Deliberately independent of moat_check.py and FABLE_MOAT_STRATEGY_check.py:
  * fresh implementations (v2 via iterative division, not bit tricks; Gauss sums in
    EXACT integer cyclotomic arithmetic over Z[zeta_{2^j}] reduced mod Phi_{2^j}(x) =
    x^{2^{j-1}} + 1 -- no sympy, no floats in any load-bearing zero test);
  * different census configs: (4,2),(5,3),(6,2),(6,4),(7,3),(9,2)
    (prior instrument used (4,2),(5,2),(5,3),(6,3),(7,4),(8,2));
  * Gauss-sum exhaustion pushed to j = 2..9 (prior: 2..8), with the f = 2^{j-1}
    EDGE MECHANISM isolated: for every edge character, the inducer's Gauss sum is
    certified NONZERO (|tau(chi*)|^2 = f exactly) and mu(2) = -1, so the induced
    formula's only vanishing factor is chi*(q/f) = chi*(2) = 0.

CHECK A: the moat census (Lemma 2.2/2.3).
  A1 valuation laws + empty moat [L, L+K] + exact N_r + totals, brute force.
  A2 d = 0 only on the full tie (injectivity), negation symmetry of the multiset.
  A3 closed-form closure identities, symbolic (sympy Symbols).

CHECK B: primitive-only expansion at 2-power moduli ((11.1)-(11.2) core).
  B1 j = 2..9 exhaustive: tau_q(chi) = 0 for EVERY non-primitive chi (imprimitive
     nonprincipal AND principal); |tau|^2 = q EXACTLY for every primitive chi.
  B2 the f = 2^{j-1} edge mechanism (see above), j = 3..9.
  B3 Ramanujan sums c_{2^j}(d): 0 for v2(d) <= j-2; -2^{j-1} at v2(d) = j-1;
     +2^{j-1} (= phi) at v2(d) >= j. Exact, j = 2..9.
  B4 induced-Gauss formula validated where NONZERO (q = 12, f = 4: both sides 2i;
     q = 24, f = 8: both sides against direct sum) and on the mu-killed branch
     (q = 16, f = 4: t = 2, mu(4) = 0). Floats at 1e-9 (supporting check only).

Hard assertions throughout; exits nonzero on any failure.
"""

import cmath
import itertools
import sys
from collections import Counter

import sympy


def v2(n):
    """2-adic valuation by iterative division (independent of bit tricks)."""
    n = abs(n)
    assert n != 0
    r = 0
    while n % 2 == 0:
        n //= 2
        r += 1
    return r


# ===========================================================================
# CHECK A -- the moat census
# ===========================================================================

def check_A():
    print("CHECK A: moat census (Lemma 2.2/2.3)")
    configs = [(4, 2), (5, 3), (6, 2), (6, 4), (7, 3), (9, 2)]
    for (L, K) in configs:
        Bblk = list(range(1, L + 1))                       # long block, |B| = L
        Cblk = list(range(L + K + 1, L + 2 * K + 1))       # short block, |C| = K
        shifts = [(b, c) for b in Bblk for c in Cblk]
        assert len(shifts) == L * K

        # A2a: injectivity -- s = 2^b + 2^c determines (b, c)
        svals = [(1 << b) + (1 << c) for (b, c) in shifts]
        assert len(set(svals)) == L * K, (L, K, "injectivity FAIL")

        low = Counter()    # r -> count, low/tied shell
        high = Counter()   # r -> count, high/same-b shell
        diffmult = Counter()  # d -> multiplicity (nonzero d)
        n_zero = 0
        for (b, c), (bp, cp) in itertools.product(shifts, repeat=2):
            d = ((1 << b) + (1 << c)) - ((1 << bp) + (1 << cp))
            if d == 0:
                n_zero += 1
                assert (b, c) == (bp, cp), (L, K, "d=0 off full tie")
                continue
            diffmult[d] += 1
            r = v2(d)
            if b != bp:
                assert r == min(b, bp), (L, K, b, bp, "low-shell law FAIL")
                assert 1 <= r <= L - 1
                low[r] += 1
            else:
                assert c != cp
                assert r == min(c, cp), (L, K, c, cp, "high-shell law FAIL")
                assert L + K + 1 <= r <= L + 2 * K - 1
                high[r] += 1
            # empty moat
            assert not (L <= r <= L + K), (L, K, r, "MOAT VIOLATION")
        assert n_zero == L * K

        # exact per-r counts
        for r in range(1, L):
            assert low[r] == 2 * (L - r) * K * K, (L, K, r, low[r])
        for r in range(L + K + 1, L + 2 * K):
            assert high[r] == 2 * L * (L + 2 * K - r), (L, K, r, high[r])
        # nothing outside the two shells
        assert set(low) <= set(range(1, L)) and set(high) <= set(range(L + K + 1, L + 2 * K))

        # totals
        assert sum(low.values()) == K * K * L * (L - 1)
        assert sum(high.values()) == L * K * (K - 1)
        assert sum(low.values()) + sum(high.values()) == L * K * (L * K - 1)

        # A2b: negation symmetry of the nonzero difference multiset
        for d, m in diffmult.items():
            assert diffmult[-d] == m, (L, K, d, "negation symmetry FAIL")

        print(f"  (L,K)=({L},{K}): shells exact, moat [{L},{L+K}] empty, "
              f"totals {sum(low.values())}+{sum(high.values())}"
              f"={L*K*(L*K-1)}, negation-symmetric  OK")

    # A3: symbolic closure identities
    Ls, Ks, rs = sympy.symbols("L K r", positive=True, integer=True)
    low_tot = sympy.summation(2 * (Ls - rs) * Ks**2, (rs, 1, Ls - 1))
    high_tot = sympy.summation(2 * Ls * (Ls + 2 * Ks - rs), (rs, Ls + Ks + 1, Ls + 2 * Ks - 1))
    assert sympy.simplify(low_tot - Ks**2 * Ls * (Ls - 1)) == 0
    assert sympy.simplify(high_tot - Ls * Ks * (Ks - 1)) == 0
    assert sympy.simplify(low_tot + high_tot - Ls * Ks * (Ls * Ks - 1)) == 0
    print("  symbolic: sum N_r (low) = K^2 L(L-1); (high) = LK(K-1); total = LK(LK-1)  OK")
    print("CHECK A PASS\n")


# ===========================================================================
# CHECK B -- Gauss sums at 2-power moduli, exact integer cyclotomics
# ===========================================================================
# Representation: an element of Z[zeta_q], q = 2^j, is an integer vector a[0..q-1]
# meaning sum a_k zeta_q^k. Phi_q(x) = x^{q/2} + 1, so the reduction to the power
# basis {zeta^k : k < q/2} is c_k = a_k - a_{k + q/2}; the element is 0 iff all
# c_k = 0. This zero test is exact and complete.

def reduce_vec(a, q):
    h = q // 2
    return [a[k] - a[k + h] for k in range(h)]


def is_zero(a, q):
    return all(c == 0 for c in reduce_vec(a, q))


def norm_squared_vec(a, q):
    """tau * conj(tau) as a reduced integer vector (conj: zeta^k -> zeta^{-k})."""
    c = reduce_vec(a, q)
    h = q // 2
    d = [0] * q
    for k in range(h):
        if c[k] == 0:
            continue
        for l in range(h):
            if c[l] == 0:
                continue
            d[(k - l) % q] += c[k] * c[l]
    return reduce_vec(d, q)


def unit_data(j):
    q = 1 << j
    half = 1 << (j - 2) if j >= 3 else 1     # order of 5 mod 2^j
    dlog = {}
    for eps in (0, 1):
        for a in range(half):
            val = pow(5, a, q)
            if eps:
                val = (q - val) % q
            assert val not in dlog
            dlog[val] = (eps, a)
    assert len(dlog) == q // 2               # all odd residues covered
    return q, half, dlog


def char_exponent(j, e0, t, eps, alpha):
    """chi(u) as an exponent of zeta_q: chi = (-1)^{e0 eps} zeta_half^{t alpha}."""
    q = 1 << j
    half = 1 << (j - 2) if j >= 3 else 1
    return ((q // 2) * e0 * eps + (q // half) * t * alpha) % q


def conductor(j, e0, t):
    """Smallest 2^s with chi trivial on {u = 1 mod 2^s}; computed from raw values."""
    q, half, dlog = unit_data(j)
    for s in range(0, j + 1):
        m = 1 << s
        ok = True
        for u in range(1, q, 2):
            if u % m == 1 % m:
                eps, alpha = dlog[u]
                if char_exponent(j, e0, t, eps, alpha) != 0:
                    ok = False
                    break
        if ok:
            return 1 << s
    raise AssertionError("no conductor found")


def gauss_vector(j, e0, t):
    """tau_q(chi) = sum_{u odd} chi(u) e(u/q) as an integer zeta_q-vector."""
    q, half, dlog = unit_data(j)
    a = [0] * q
    for u in range(1, q, 2):
        eps, alpha = dlog[u]
        a[(char_exponent(j, e0, t, eps, alpha) + u) % q] += 1
    return a


def check_B():
    print("CHECK B: Gauss sums at 2-power moduli (exact integer cyclotomics)")
    # ---- B1 + B2 ----
    for j in range(2, 10):
        q, half, dlog = unit_data(j)
        n_prim = n_imprim_nonprin = n_edge = 0
        seen_conds = set()
        for e0 in (0, 1):
            for t in range(half):
                f = conductor(j, e0, t)
                seen_conds.add(f)
                tau = gauss_vector(j, e0, t)
                if f == q:                                   # primitive
                    n_prim += 1
                    ns = norm_squared_vec(tau, q)
                    assert ns[0] == q and all(x == 0 for x in ns[1:]), (j, e0, t, "|tau|^2 != q")
                else:                                        # non-primitive: tau = 0
                    assert is_zero(tau, q), (j, e0, t, f, "nonzero tau on imprimitive")
                    if f > 1:
                        n_imprim_nonprin += 1
                    if 2 * f == q:                           # the f = 2^{j-1} edge
                        n_edge += 1
                        # EDGE MECHANISM: inducer chi* mod f has NONZERO Gauss sum.
                        # chi*(v) := chi(v) for odd v < f (well-defined, cond | f);
                        # as zeta_f-exponent: char_exponent/2 (always even here).
                        a_star = [0] * f
                        for vv in range(1, f, 2):
                            eps, alpha = dlog[vv]
                            E = char_exponent(j, e0, t, eps, alpha)
                            assert E % 2 == 0
                            a_star[((E // 2) + vv) % f] += 1
                        ns = norm_squared_vec(a_star, f)
                        assert ns[0] == f and all(x == 0 for x in ns[1:]), \
                            (j, e0, t, "edge inducer tau(chi*) not of norm f")
                        # mu(q/f) = mu(2) = -1 nonzero; chi*(2) = 0 by (2, f) > 1.
                        # => in mu(2) chi*(2) tau(chi*), the SOLE vanishing factor
                        #    is chi*(2). Direct tau = 0 asserted above: consistent.
        assert 1 in seen_conds and 2 not in seen_conds       # no nonprincipal char mod 2
        # primitive count: phi(2^j)/2 = 2^{j-2} for j >= 3; j = 2 has exactly 1
        assert n_prim == (1 << (j - 2) if j >= 3 else 1)
        edge_note = f", edge chars f=2^{j-1}: {n_edge} (mechanism certified)" if n_edge else ""
        print(f"  j={j} (q={q}): {2*half} chars, primitive {n_prim} all |tau|^2=q exact; "
              f"non-primitive {2*half - n_prim} all tau=0 exact{edge_note}")

    # ---- B3: Ramanujan sums ----
    for j in range(2, 10):
        q = 1 << j
        for r in range(0, j + 2):
            for dodd in (1, 3, 5):
                d = (dodd << r)
                a = [0] * q
                for u in range(1, q, 2):
                    a[(u * d) % q] += 1
                c = reduce_vec(a, q)
                # c_q(d) is rational => the reduced vector must be constant-only
                assert all(x == 0 for x in c[1:]), (j, d, "c_q(d) not rational?!")
                val = c[0]
                if r <= j - 2:
                    assert val == 0, (j, r, d, val)
                elif r == j - 1:
                    assert val == -(1 << (j - 1)), (j, r, d, val)
                else:
                    assert val == (1 << (j - 1)), (j, r, d, val)
    print("  Ramanujan c_{2^j}(d): 0 for v2<=j-2, -2^(j-1) at j-1, +2^(j-1) at >=j "
          "(j=2..9, exact)  OK")

    # ---- B4: induced formula where nonzero (floats, supporting only) ----
    def e(x):
        return cmath.exp(2j * cmath.pi * x)

    def mu(n):
        out, m = 1, n
        p = 2
        while p * p <= m:
            if m % p == 0:
                m //= p
                if m % p == 0:
                    return 0
                out = -out
            p += 1
        if m > 1:
            out = -out
        return out

    # q = 12 induced from primitive chi* mod 4 (chi*(3) = -1)
    chi4 = {1: 1, 3: -1}
    tau12 = sum(chi4[u % 4] * e(u / 12) for u in (1, 5, 7, 11))
    tau4 = sum(chi4[v] * e(v / 4) for v in (1, 3))
    rhs = mu(3) * chi4[3] * tau4
    assert abs(tau12 - rhs) < 1e-9 and abs(tau12 - 2j) < 1e-9
    # q = 24 induced from a primitive chi* mod 8 (chi*(5)=-1, chi*(-1)=1 -> chi*(3)=-1, chi*(7)=1)
    chi8 = {1: 1, 3: -1, 5: -1, 7: 1}
    tau24 = sum(chi8[u % 8] * e(u / 24) for u in range(1, 24) if u % 2 == 1 and u % 3 != 0)
    tau8 = sum(chi8[v] * e(v / 8) for v in (1, 3, 5, 7))
    rhs24 = mu(3) * chi8[3] * tau8
    assert abs(tau24 - rhs24) < 1e-9 and abs(tau8) > 1e-9
    # q = 16 induced from chi* mod 4: q/f = 4, mu(4) = 0 -> tau = 0 (t >= 2 branch)
    tau16 = sum(chi4[u % 4] * e(u / 16) for u in range(1, 16, 2))
    assert abs(tau16) < 1e-9
    print("  induced formula: q=12 both sides = 2i; q=24 matches direct; "
          "q=16 mu(4)=0 branch tau=0  OK (floats 1e-9, supporting)")
    print("CHECK B PASS\n")


if __name__ == "__main__":
    check_A()
    check_B()
    print("ALL ADJUDICATOR CHECKS PASS")
    sys.exit(0)
