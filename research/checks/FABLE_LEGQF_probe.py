#!/usr/bin/env python3
"""
LEG (QF) probe -- joint census quantile floors c_W(delta) vs Romanoff tails.

Conventions (S105 / FABLE_JOHNSON2_SPECTRAL / CB-27..29):
  * Local model at odd squarefree W: (a,b) iid uniform mod t = ord_W(2)
    (the S105 census convention: P(2^a+2^b mod 3) = (1/2,1/4,1/4) on (0,1,2)).
  * mu_W(c) = (W/phi(W)) * P_{a,b}( gcd(c - 2^a - 2^b, W) = 1 ),  c mod W.
    E_c[mu_W] = 1 exactly (CRT; CB-22 datum).  Gamma_W = mu_W / 8 (CB-27
    central-layer normalization; mean of Gamma_W = 1/8).
  * JOINT census only -- J2 no-tensorization: s = 2^a+2^b computed mod W,
    residues mod ell | W read off the SAME (a,b); never marginal products.
  * c_W(delta) = lower-(1-delta)-quantile of Gamma_W over uniform c mod W
    (S100 ledger: quantile, NOT the min):
        c_W(delta) = sup{ x : P_c(Gamma_W(c) < x) <= delta }.
  * tail(W) = sum over odd primes ell not dividing W of 1/(ell*ord_ell(2))
    (spectral S3.2: the un-modeled prime tail's variance = Romanoff tail).

Everything exact (Fractions / integer counts) except: MC quantiles for the
two largest W (exact per-sample, Monte Carlo over c -- flagged), and the
Romanoff tail (exact partial sum + worst-case remainder bound).
"""
import math
import random
import sys
from fractions import Fraction
from math import gcd

import numpy as np
from sympy import factorint, primerange

random.seed(20260721)

# ---------------------------------------------------------------- utilities
def ord2(p):
    """multiplicative order of 2 mod p (p odd prime)."""
    n = p - 1
    o = n
    for q in factorint(n):
        while o % q == 0 and pow(2, o // q, p) == 1:
            o //= q
    return o


def lcm(xs):
    out = 1
    for x in xs:
        out = out * x // gcd(out, x)
    return out


# ------------------------------------------------------- joint census per W
def joint_census(primes, exact_limit=2_500_000, n_mc=200_000):
    """Exact joint census for W = prod(primes).  Returns dict of results."""
    W = 1
    for p in primes:
        W *= p
    phi = 1
    for p in primes:
        phi *= p - 1
    ords = [ord2(p) for p in primes]
    t = lcm(ords)
    pows = [pow(2, a, W) for a in range(t)]
    # joint pair values s = 2^a + 2^b mod W, (a,b) iid uniform on [0,t)^2
    s_vals = {}
    for pa in pows:
        for pb in pows:
            s = (pa + pb) % W
            s_vals[s] = s_vals.get(s, 0) + 1
    n_pairs = t * t
    sv = np.array(sorted(s_vals), dtype=np.int64)
    mult = np.array([s_vals[int(s)] for s in sv], dtype=np.int64)
    s_mod = {p: (sv % p).astype(np.int64) for p in primes}

    # ---- exact Var(mu_W) via the pair-of-pairs formula (all W, exact) ----
    # E_c[mu^2] = (W/phi)^2 t^{-4} sum_{p,q pairs} prod_ell w_ell,
    #   w_ell = (ell-1)/ell if s_ell(p)==s_ell(q) else (ell-2)/ell.
    # Using distinct values with multiplicities: sum over (i,j) of
    #   mult_i*mult_j*prod_ell num_ell(i,j), denominator W.
    num = np.ones((len(sv), len(sv)), dtype=np.int64)
    for p in primes:
        eq = s_mod[p][:, None] == s_mod[p][None, :]
        num *= np.where(eq, p - 1, p - 2).astype(np.int64)
    weighted = (mult[:, None] * mult[None, :]).astype(object) * num.astype(object)
    S_int = int(weighted.sum())
    E2 = Fraction(W, phi) ** 2 * Fraction(S_int, W * n_pairs ** 2)
    var = E2 - 1

    res = dict(primes=list(primes), W=W, phi=phi, t=t, ords=ords,
               n_distinct=len(sv), E2=E2, var=var)

    # ---- histogram of F(c) = #{pairs avoiding c at every prime} ----------
    # mu(c) = (W/phi) F(c)/t^2.
    def F_of_chunk(c_chunk):
        killed = np.zeros((len(c_chunk), len(sv)), dtype=bool)
        for p in primes:
            killed |= (c_chunk % p)[:, None] == s_mod[p][None, :]
        return n_pairs - (killed * mult[None, :]).sum(axis=1)

    if W <= exact_limit:
        hist = {}
        for lo in range(0, W, 200_000):
            ch = np.arange(lo, min(lo + 200_000, W), dtype=np.int64)
            Fs = F_of_chunk(ch)
            for f, cnt in zip(*np.unique(Fs, return_counts=True)):
                hist[int(f)] = hist.get(int(f), 0) + int(cnt)
        res["exact"] = True
        res["hist"] = hist
        res["mass"] = W
    else:
        hist = {}
        for lo in range(0, n_mc, 50_000):
            n = min(50_000, n_mc - lo)
            ch = np.array([random.randrange(W) for _ in range(n)], dtype=np.int64)
            Fs = F_of_chunk(ch)
            for f, cnt in zip(*np.unique(Fs, return_counts=True)):
                hist[int(f)] = hist.get(int(f), 0) + int(cnt)
        res["exact"] = False
        res["hist"] = hist
        res["mass"] = n_mc
    return res


def mu_of_F(res, f):
    return Fraction(res["W"] * f, res["phi"] * res["t"] ** 2)


def quantile_mu(res, delta):
    """lower-(1-delta)-quantile of mu_W: sup{x: P(mu<x) <= delta}."""
    thresh = delta * res["mass"]
    below = 0
    q = None
    for f in sorted(res["hist"]):
        if below <= thresh:
            q = f
        else:
            break
        below += res["hist"][f]
    # q = largest F-value whose strictly-below mass is <= delta*mass
    return mu_of_F(res, q)


def min_mu(res):
    return mu_of_F(res, min(res["hist"]))


# ------------------------------------------------------------ single primes
def single_prime_stats(p):
    o = ord2(p)
    pows = [pow(2, a, p) for a in range(o)]
    cnt = {}
    for pa in pows:
        for pb in pows:
            s = (pa + pb) % p
            cnt[s] = cnt.get(s, 0) + 1
    n = o * o
    S = sum(Fraction(c, n) ** 2 for c in cnt.values())  # collision prob
    var_closed = (p * S - 1) / Fraction((p - 1) ** 2)
    # direct census variance
    mu = {}
    for c in range(p):
        good = sum(m for s, m in cnt.items() if (c - s) % p != 0)
        mu[c] = Fraction(p, p - 1) * Fraction(good, n)
    E2 = sum(v ** 2 for v in mu.values()) / p
    var_direct = E2 - 1
    return dict(p=p, ord=o, S=S, var_closed=var_closed, var_direct=var_direct,
                bound=Fraction(1, p * o), min_mu=min(mu.values()),
                max_mult=max(cnt.values()), n_hit=len(cnt))


# --------------------------------------------------------------- main run
def main():
    out = []

    def emit(s=""):
        print(s)
        out.append(s)

    emit("=" * 78)
    emit("PART A -- single-prime census anchors (CB-29/CB-33 checks)")
    emit("=" * 78)
    for p in [3, 5, 7, 13, 19, 37, 73, 109]:
        st = single_prime_stats(p)
        ok = st["var_closed"] == st["var_direct"]
        emit(f"ell={p:4d} ord={st['ord']:3d}  Var(mu)={st['var_direct']}"
             f" ={float(st['var_direct']):.6g}  closed-form match: {ok}"
             f"  bound 1/(l*ord)={float(st['bound']):.6g}"
             f"  min mu={float(st['min_mu']):.4f}"
             f"  hit classes={st['n_hit']}/{p} maxmult={st['max_mult']}")
    st3 = single_prime_stats(3)
    emit(f"ANCHOR: Var(mu_3) = {st3['var_direct']} (must be 1/32: "
         f"{st3['var_direct'] == Fraction(1, 32)}); E[mu_3^2] = "
         f"{st3['var_direct'] + 1} (must be 33/32)")

    emit()
    emit("=" * 78)
    emit("PART B -- JOINT census along the consumed W-sequence (no tensorization)")
    emit("  task sequence: 3 | 3*5 | 3*5*7 | 3*5*7*73 ; extended: *13 *19 *37 *109")
    emit("  (all primes with ord | 36, i.e. all ell | 2^36-1; t stays 36)")
    emit("=" * 78)
    seq = [3, 5, 7, 73, 13, 19, 37, 109]
    deltas = [Fraction(1, 2), Fraction(1, 4), Fraction(1, 10),
              Fraction(1, 20), Fraction(1, 50), Fraction(1, 100)]
    results = []
    for k in range(1, len(seq) + 1):
        primes = seq[:k]
        r = joint_census(primes)
        results.append(r)
        emit(f"\nW = {r['W']} = {'*'.join(map(str, primes))}   t = {r['t']}"
             f"   ({'EXACT enumeration' if r['exact'] else 'MC %d samples (exact per-sample)' % r['mass']})")
        emit(f"  distinct s-values: {r['n_distinct']} / {r['t'] ** 2} pairs")
        emit(f"  Var(mu_W) EXACT = {r['var']} = {float(r['var']):.8f}")
        mn = min_mu(r)
        emit(f"  min_c mu_W  = {mn} = {float(mn):.6f}   (3.2)-positivity: {mn > 0}")
        qs = []
        for d in deltas:
            q = quantile_mu(r, float(d))
            qs.append((d, q))
        emit("  quantiles c_W(delta) in mu-units (Gamma-units = /8):")
        emit("    " + "  ".join(f"d={float(d):g}: {float(q):.4f}" for d, q in qs))
        r["quantiles"] = qs
        # tensorization comparison
        prod_var = Fraction(1)
        for p in primes:
            prod_var *= 1 + single_prime_stats(p)["var_direct"]
        prod_var -= 1
        emit(f"  tensorized (product-model) Var = {float(prod_var):.8f}"
             f"   joint-minus-product = {float(r['var'] - prod_var):+.8f}")
        prod_min = Fraction(1)
        for p in primes:
            prod_min *= single_prime_stats(p)["min_mu"]
        emit(f"  product-of-minima = {float(prod_min):.6f}"
             f"   joint min = {float(mn):.6f}")

    emit()
    emit("=" * 78)
    emit("PART C -- Romanoff tail  tail(W) = sum_{ell odd prime, ell !| W} 1/(ell*ord_ell(2))")
    emit("=" * 78)
    L = 200_000
    partial = {}
    run = 0.0
    marks = [1000, 10_000, 100_000, 200_000]
    mi = 0
    contrib = {}
    for p in primerange(3, L + 1):
        c = 1.0 / (p * ord2(p))
        contrib[p] = c
        run += c
        while mi < len(marks) and p > marks[mi]:
            partial[marks[mi]] = run - c
            mi += 1
    for m in marks:
        if m not in partial:
            partial[m] = run
    emit(f"  partial sums R(L): " + "  ".join(f"R({m})={partial[m]:.6f}" for m in marks))
    remainder_bound = math.log(2) / math.log(L)  # sum_{p>L} 1/(p log2 p) <~ ln2/lnL (worst case ord ~ log2 p)
    emit(f"  worst-case remainder bound (ord >= log2 ell): <= ln2/ln L = {remainder_bound:.4f}")
    emit(f"  empirical increments R(2e5)-R(1e5) = {partial[200_000] - partial[100_000]:.2e}"
         f"  (true remainder is orders below the worst-case bound)")
    R = partial[200_000]
    emit()
    emit("  tail(W) along the sequence (lower = R(L)-sum_{l|W}; upper adds remainder bound):")
    tails = []
    for r in results:
        tw = R - sum(contrib[p] for p in r["primes"])
        tails.append(tw)
        emit(f"    W={r['W']:>12d}: tail_low = {tw:.6f}   tail_up <= {tw + remainder_bound:.4f}")

    emit()
    emit("=" * 78)
    emit("PART D -- the (QF) ratio  tail(W)/c_W(delta)^2  along the sequence")
    emit("  (Gamma-normalized: c in Gamma-units = mu/8;  mu-normalized also shown)")
    emit("=" * 78)
    hdr = "  W            " + "".join(f"  d={float(d):<6g}" for d in deltas)
    emit(hdr + "   [Gamma-units]")
    for r, tw in zip(results, tails):
        row = f"  {r['W']:<13d}"
        for d, q in r["quantiles"]:
            cg = float(q) / 8.0
            row += f"  {tw / cg ** 2:8.3f}"
        emit(row)
    emit(hdr + "   [mu-units]")
    for r, tw in zip(results, tails):
        row = f"  {r['W']:<13d}"
        for d, q in r["quantiles"]:
            row += f"  {tw / float(q) ** 2:8.4f}"
        emit(row)

    emit()
    emit("=" * 78)
    emit("PART E -- Chebyshev quantile floor: quantile_delta(mu) >= 1 - sqrt(Var/delta)")
    emit("  (provable floor vs actual quantile; floor positive iff Var(mu_W) < delta)")
    emit("=" * 78)
    for r in results:
        row = f"  W={r['W']:<13d} Var={float(r['var']):.5f}"
        for d, q in r["quantiles"]:
            v = float(r["var"]) / float(d)
            floor = 1 - math.sqrt(v) if v < 1 else float("nan")
            row += f"  [{float(d):g}] {floor:+.3f}/{float(q):.3f}"
        emit(row)

    with open(sys.argv[1] if len(sys.argv) > 1 else
              "/private/tmp/claude-501/-Users-john-arc/b3ba2db7-c59e-4af1-861e-81f8e4888f7c/scratchpad/legqf_probe_output.txt", "w") as fh:
        fh.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
