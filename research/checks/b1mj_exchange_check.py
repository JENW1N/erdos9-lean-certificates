#!/usr/bin/env python3
"""AUDIT B4 numeric certificate: the exact exchange equivalence (FABLE_BATCH1_TRIAGE B4).

Certifies, exhaustively at m = 10 and m = 12 (every layer block, every Gram entry,
random integer fields):

 (A) Gram-census identity: (M_k^T M_k)_{x,x'} = #{y in V_{k+2} : y contains x and x'}
     equals  C(m-k,2)          if x = x'            (D0 multiplicity)
             m-k-1             if |x u x'| = k+1    (one-coordinate exchange, D1)
             1                 if |x u x'| = k+2    (two-coordinate exchange, D2)
             0                 otherwise.
 (B) Spectral expansion: eigenvalue multiset of M_k^T M_k equals
     { lam(m,k,j) = (1/4)(k+1-j)(k+2-j)(m-k-j)(m-k-1-j) with mult C(m,j)-C(m,j-1),
       j = 0..min(k,m-k) };  kernel handling: lam = 0 exactly at j = m-k-1, m-k
     (present only when k > m-k-2), so the sum over 0 <= j <= j*(k) = min(k,m-k-2)
     is COMPLETE (annihilated modes contribute 0).
 (C) Three-way energy identity on random integer g:
     ||M_k g||^2  =  sum_j lam ||P_j g||^2  =  D0 + D1 + D2  (independent code paths).
 (D) Shift identification via iota(x) = sum x_i 2^i:
     one-exchange  => iota-difference 2^a - 2^c;
     two-exchange  => 2^a + 2^b - 2^c - 2^d.
 (E) Ordered pair-of-pairs bookkeeping total:
     C(m,k+2)C(k+2,2)^2 = C(m,k)[C(m-k,2) + k(m-k)(m-k-1) + C(k,2)C(m-k,2)].
 (F) Trace identity: tr(M_k^T M_k) = C(m,k)C(m-k,2) = sum_j lam_j mult_j
     (the flat-field/diagonal consistency: D0 currency).
"""
import itertools, sys
from math import comb
import numpy as np

rng = np.random.default_rng(20260721)
FAIL = 0

def popcount(x): return bin(x).count("1")

def lam(m, k, j):
    return (k + 1 - j) * (k + 2 - j) * (m - k - j) * (m - k - 1 - j) / 4.0

def check(label, ok):
    global FAIL
    print(("PASS " if ok else "FAIL ") + label)
    if not ok: FAIL += 1

for m in (10, 12):
    V = {k: [x for x in range(1 << m) if popcount(x) == k] for k in range(m + 1)}
    for k in range(0, m - 1):          # need k+2 <= m
        Vk, Vk2 = V[k], V[k + 2]
        idx = {x: i for i, x in enumerate(Vk)}
        # block matrix M_k : V_k -> V_{k+2}, entry 1 iff x subset y
        M = np.zeros((len(Vk2), len(Vk)), dtype=np.int64)
        for r, y in enumerate(Vk2):
            for c, x in enumerate(Vk):
                if x & y == x: M[r, c] = 1
        G = M.T @ M

        # (A) per-entry census check, exhaustive
        okA = True
        for i, x in enumerate(Vk):
            for jx, xp in enumerate(Vk):
                u = popcount(x | xp)
                if x == xp:      exp = comb(m - k, 2)
                elif u == k + 1: exp = m - k - 1
                elif u == k + 2: exp = 1
                else:            exp = 0
                if G[i, jx] != exp: okA = False
        check(f"(A) m={m} k={k} Gram-census identity (all {len(Vk)}^2 entries)", okA)

        # (B) eigenvalue multiset + kernel handling
        jmax = min(k, m - k)
        pred = []
        for j in range(jmax + 1):
            mult = comb(m, j) - (comb(m, j - 1) if j >= 1 else 0)
            pred += [lam(m, k, j)] * mult
        ev = np.linalg.eigvalsh(G.astype(float))
        okB = np.allclose(sorted(ev), sorted(pred), atol=1e-8)
        check(f"(B) m={m} k={k} eigen multiset = lam(m,k,j) x mult", okB)
        # kernel modes: j = m-k-1, m-k present iff k > m-k-2; lam must vanish there
        jstar = min(k, m - k - 2)
        kernel_j = [j for j in (m - k - 1, m - k) if 0 <= j <= jmax]
        okK = all(abs(lam(m, k, j)) < 1e-12 for j in kernel_j)
        okK &= (k <= m - k - 2) == (len(kernel_j) == 0) or k > m - k - 2
        nz_pred = sum((comb(m, j) - (comb(m, j - 1) if j else 0))
                      for j in range(jstar + 1) if lam(m, k, j) > 1e-12)
        okK &= abs(sum(1 for e in ev if e > 1e-6) - nz_pred) == 0
        check(f"(B') m={m} k={k} kernel above j*={jstar} annihilated (lam=0 at j in {kernel_j})", okK)

        # (C)+(D) three-way energy + shift identification, random integer field
        g = rng.integers(-9, 10, size=len(Vk)).astype(np.int64)
        q_direct = int(((M @ g) ** 2).sum())
        # spectral path
        w, U = np.linalg.eigh(G.astype(float))
        q_spec = float(((U.T @ g) ** 2 * w).sum())
        # census path: explicit exchange enumeration
        D0 = comb(m - k, 2) * int((g ** 2).sum())
        D1 = 0; D2 = 0; okD = True
        for x in Vk:
            supp = [i for i in range(m) if x >> i & 1]
            free = [i for i in range(m) if not x >> i & 1]
            gx = g[idx[x]]
            for c in supp:
                for a in free:
                    xp = (x ^ (1 << c)) | (1 << a)
                    D1 += gx * g[idx[xp]]
                    if xp - x != (1 << a) - (1 << c): okD = False
            for c, d in itertools.combinations(supp, 2):
                for a, b in itertools.combinations(free, 2):
                    xp = (x ^ (1 << c) ^ (1 << d)) | (1 << a) | (1 << b)
                    D2 += gx * g[idx[xp]]
                    if xp - x != (1 << a) + (1 << b) - (1 << c) - (1 << d): okD = False
        q_census = D0 + (m - k - 1) * int(D1) + int(D2)
        check(f"(C) m={m} k={k} ||Mg||^2 = spectral = D0+(m-k-1)*S1+S2  "
              f"({q_direct} = {q_spec:.4f} = {q_census})",
              q_direct == q_census and abs(q_spec - q_direct) < 1e-6 * max(1, q_direct))
        check(f"(D) m={m} k={k} shift ids: 1-exch -> 2^a-2^c, 2-exch -> 2^a+2^b-2^c-2^d", okD)

        # (E) ordered pair-of-pairs bookkeeping
        lhs = comb(m, k + 2) * comb(k + 2, 2) ** 2
        rhs = comb(m, k) * (comb(m - k, 2) + k * (m - k) * (m - k - 1)
                            + comb(k, 2) * comb(m - k, 2))
        check(f"(E) m={m} k={k} total bookkeeping {lhs} = {rhs}", lhs == rhs)

        # (F) trace identity
        tr = int(np.trace(G))
        tr_pred = comb(m, k) * comb(m - k, 2)
        tr_spec = sum(lam(m, k, j) * (comb(m, j) - (comb(m, j - 1) if j else 0))
                      for j in range(jmax + 1))
        check(f"(F) m={m} k={k} trace {tr} = C(m,k)C(m-k,2) = sum lam*mult ({tr_spec:.1f})",
              tr == tr_pred and abs(tr_spec - tr) < 1e-6)

print()
print("ALL CHECKS PASS" if FAIL == 0 else f"{FAIL} CHECKS FAILED")
sys.exit(0 if FAIL == 0 else 1)
