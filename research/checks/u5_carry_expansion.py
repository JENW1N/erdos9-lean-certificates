#!/usr/bin/env python3
"""U5 AUDIT C numerics: balanced carry expansion (aliases of the scalar
surrogate at two-exchange labels), m = 10..13.

Objects:
  labels (A,B): ordered pairs of disjoint 2-subsets of {0..m-1}; |Q_m| = m(m-1)(m-2)(m-3)/4.
  shift h = 2^{b1}+2^{b2}-2^{a1}-2^{a2}.
  scalar-surrogate pairs at label: (x, y=x+h), x,y in [0,2^m)  (constant field, unrestricted).
  genuine exchange: x has 1s on A, 0s on B (2^{m-4} of them, y = bit-swap, same layer).
  balanced alias: y-x = h, same Hamming weight, NOT genuine. rung r := (Hamming(x,y)-4)/2.

Chain model (balanced carry expansion, per label):
  minus-chain length r_i >= 0 at each a in A, plus-chain length s_j >= 0 at each b in B,
  sum r_i = sum s_j = r (balance), each chain occupies (e, e+len] avoiding mask elems and < m.
  Each config fixes 2r+4 bits  =>  predicted count = A_r * B_r * 2^{m-2r-4},
  A_r = #admissible (r1,r2), B_r = #admissible (s1,s2); roomy label => (r+1)^2 * 2^{m-2r-4}.
  Per-label mass (m -> inf): sum_{r>=1} (r+1)^2 2^{-2r-4} = (1/16)(80/27 - 1) = 53/432.

Also: carry-automaton check (t_j = P_j/2^{j+1}, |t| <= 2), and the all-moment
bound int|F|^{2k} <= 8^k k! m^k <= (8km)^k by direct convolution.
"""
import numpy as np
from itertools import combinations
from math import comb, factorial

def popcounts(N):
    return np.array([int(i).bit_count() for i in range(N)], dtype=np.int64)

def chain_room(e, elems, m):
    nxt = min([f for f in elems if f > e], default=m)
    return nxt - e - 1

def analyze(m, carry_check=False):
    N = 1 << m
    pc = popcounts(N)
    xs = np.arange(N, dtype=np.int64)
    idx = list(range(m))
    n_labels = 0
    tot_valid = tot_gen = tot_bal_alias = tot_unbal_alias = 0
    rung_actual = {}   # r -> total count over labels (balanced aliases)
    rung_pred = {}
    collision_r0 = 0   # balanced aliases at Hamming 4 (genuine of a colliding label)
    odd_or_h2 = 0
    mismatch_mass = 0  # |actual - predicted| summed over labels, r>=1
    mismatch_labels = 0
    roomy1_ok = roomy1_tot = 0   # labels with all rooms >= 1: actual r=1 count == 4*2^{m-6}?
    roomy2_ok = roomy2_tot = 0   # all rooms >= 2: actual r=2 count == 9*2^{m-8}?
    maxt_global = 0
    for A in combinations(idx, 2):
        rest = [i for i in idx if i not in A]
        for B in combinations(rest, 2):
            n_labels += 1
            SA = (1 << A[0]) | (1 << A[1]); SB = (1 << B[0]) | (1 << B[1])
            h = SB - SA
            elems = set(A) | set(B)
            y = xs + h
            valid = (y >= 0) & (y < N)
            xv = xs[valid]; yv = y[valid]
            genuine = ((xv & SA) == SA) & ((xv & SB) == 0)
            bal = pc[yv] == pc[xv]
            alias_bal = bal & ~genuine
            tot_valid += len(xv); tot_gen += int(genuine.sum())
            tot_bal_alias += int(alias_bal.sum()); tot_unbal_alias += int((~bal).sum())
            ham = pc[xv ^ yv][alias_bal]
            actual = {}
            for hv, cnt in zip(*np.unique(ham, return_counts=True)):
                hv = int(hv); cnt = int(cnt)
                if hv % 2 or hv < 4:
                    odd_or_h2 += cnt
                elif hv == 4:
                    collision_r0 += cnt
                else:
                    actual[(hv - 4) // 2] = cnt
            roomA = [chain_room(e, elems, m) for e in A]
            roomB = [chain_room(e, elems, m) for e in B]
            pred = {}
            for r in range(1, min(roomA[0] + roomA[1], roomB[0] + roomB[1]) + 1):
                if 2 * r + 4 > m: break
                Ar = sum(1 for r1 in range(r + 1) if r1 <= roomA[0] and r - r1 <= roomA[1])
                Br = sum(1 for s1 in range(r + 1) if s1 <= roomB[0] and r - s1 <= roomB[1])
                if Ar * Br:
                    pred[r] = Ar * Br * (1 << (m - 2 * r - 4))
            bad = False
            for r in sorted(set(actual) | set(pred)):
                a, p = actual.get(r, 0), pred.get(r, 0)
                rung_actual[r] = rung_actual.get(r, 0) + a
                rung_pred[r] = rung_pred.get(r, 0) + p
                if a != p:
                    mismatch_mass += abs(a - p); bad = True
            if bad: mismatch_labels += 1
            if min(roomA + roomB) >= 1:
                roomy1_tot += 1
                if actual.get(1, 0) == 4 * (1 << (m - 6)): roomy1_ok += 1
            if min(roomA + roomB) >= 2 and m >= 8:
                roomy2_tot += 1
                if actual.get(2, 0) == 9 * (1 << (m - 8)): roomy2_ok += 1
            if carry_check:
                ax = xv[alias_bal]; ay = yv[alias_bal]
                if len(ax):
                    partial = np.zeros(len(ax), dtype=np.int64)
                    for j in range(m):
                        c = ((ax >> j) & 1) - ((ay >> j) & 1) \
                            - (1 if j in A else 0) + (1 if j in B else 0)
                        partial = partial + c * (1 << j)
                        assert (partial % (1 << (j + 1)) == 0).all()
                        t = partial // (1 << (j + 1))
                        maxt_global = max(maxt_global, int(np.abs(t).max()))
                    assert (partial == 0).all()
    m4 = float(m) ** 4
    print(f"\n===== m = {m} =====")
    print(f"labels |Q_m| = {n_labels} = m(m-1)(m-2)(m-3)/4 = {m*(m-1)*(m-2)*(m-3)//4}"
          f"   (|Q_m|/m^4 = {n_labels/m4:.4f}, ->1/4)")
    print(f"constant-field: surrogate/genuine (linear, y=x+h in range) = "
          f"{tot_valid/tot_gen:.4f}  (circular convention = 16 exactly: 2^m vs 2^(m-4))")
    print(f"per-label balanced-alias mass  = {tot_bal_alias/(n_labels*N):.6f}"
          f"   vs 53/432 = {53/432:.6f} (asymptote; finite-m room-truncated)")
    pred_mass = sum(v for v in rung_pred.values()) / (n_labels * N)
    print(f"chain-model predicted mass     = {pred_mass:.6f}")
    print(f"labelled alias total  2^-m*sum / m^4 = {tot_bal_alias/N/m4:.6f}   vs 53/1728 = {53/1728:.6f}")
    print(f"genuine  total        2^-m*sum / m^4 = {tot_gen/N/m4:.6f}   vs 1/64 = {1/64:.6f}")
    r1 = rung_actual.get(1, 0)
    print(f"RUNG r=1 total 2^-m/m^4 = {r1/N/m4:.6f}   [full-rung pred 1/64 = {0.015625:.6f};"
          f" single-config 1/256 = {1/256:.6f}]")
    print(f"rung table (r: actual, chain-pred, ratio actual/(labels*2^m*(r+1)^2 2^(-2r-4))):")
    for r in sorted(rung_actual):
        a = rung_actual[r]; p = rung_pred.get(r, 0)
        ideal = n_labels * N * (r + 1) ** 2 * 2.0 ** (-2 * r - 4)
        print(f"   r={r}: actual {a}, pred {p}, match={'YES' if a==p else 'NO'}, "
              f"actual/roomy-ideal = {a/ideal:.4f}")
    print(f"collision sector (balanced alias at Hamming 4 = other label's genuine): "
          f"{collision_r0}  fraction of alias mass = "
          f"{collision_r0/max(1,tot_bal_alias+collision_r0):.5f}")
    print(f"odd/small-Hamming balanced aliases: {odd_or_h2}")
    print(f"chain-model exact-match: labels with any r>=1 mismatch: {mismatch_labels}/{n_labels}, "
          f"mismatch mass {mismatch_mass}")
    print(f"roomy r=1 labels matching 4*2^(m-6) exactly: {roomy1_ok}/{roomy1_tot}")
    print(f"roomy r=2 labels matching 9*2^(m-8) exactly: {roomy2_ok}/{roomy2_tot}")
    print(f"unbalanced (layer-changing) aliases: {tot_unbal_alias} "
          f"(={tot_unbal_alias/(n_labels*N):.4f} per label; killed by layer restriction)")
    if carry_check:
        print(f"CARRY AUTOMATON: all partial sums divisible, total sum 0; max |t_j| = {maxt_global} (claim <= 2)")

def moments(m, kmax=5):
    print(f"\n===== moments, m = {m} =====")
    base = np.zeros(2 ** (m - 1) + 1); base[[2 ** a for a in range(m)]] = 1
    arr = np.array([1.0])
    for k in range(1, kmax + 1):
        arr = np.convolve(arr, base)
        Nk = float((arr ** 2).sum())
        b1 = 8.0 ** k * factorial(k) * float(m) ** k
        b2 = (8.0 * k * m) ** k
        ok = "OK" if Nk <= b1 <= b2 else "FAIL"
        extra = ""
        if k == 1: extra = f" [exact m = {m}]"
        if k == 2: extra = f" [exact 2m^2-m = {2*m*m-m}]"
        print(f" k={k}: int|F|^2k = {Nk:.0f} <= 8^k k! m^k = {b1:.3g} <= (8km)^k = {b2:.3g}  {ok}{extra}")

def dp_label(m, A, B):
    """Exact count of ALL pairs (x, y=x+h), x,y in [0,2^m), with wt(x)=wt(y),
    binned by Hamming(x,y), via the carry automaton:
       c_j = 2 t_j - t_{j-1},  t in {-1,0,1} (|t|<=1 forced: t=2 needs c=4-t_{j-1}>2),
       d_j = c_j + 1_A(j) - 1_B(j) = x_j - y_j  must lie in {-1,0,1};
       d_j = 0 => free bit (x2), d_j = +-1 => fixed; balance = sum d_j = 0.
    Complete by construction (t_j = P_j / 2^{j+1}). Returns {hamming: count}."""
    arr = np.zeros((3, 2 * m + 1, m + 1), dtype=np.int64)  # [t_prev+1, bal+m, bits]
    arr[1, m, 0] = 1
    for j in range(m):
        aj = 1 if j in A else 0
        bj = 1 if j in B else 0
        new = np.zeros_like(arr)
        for tp in (-1, 0, 1):
            src = arr[tp + 1]
            if not src.any():
                continue
            for tj in (-1, 0, 1):
                d = 2 * tj - tp + aj - bj
                if abs(d) > 1:
                    continue
                dst = new[tj + 1]
                if d == 0:
                    dst += 2 * src
                elif d == 1:
                    dst[1:, 1:] += src[:-1, :-1]
                else:
                    dst[:-1, 1:] += src[1:, :-1]
        arr = new
    final = arr[1]  # t_{m-1} = 0 required
    return {k: int(final[m, k]) for k in range(m + 1) if final[m, k]}

def dp_certify(m):
    """Compare DP (automaton) against brute force for every label."""
    N = 1 << m
    pc = popcounts(N)
    xs = np.arange(N, dtype=np.int64)
    idx = list(range(m))
    bad = 0; n = 0
    for A in combinations(idx, 2):
        rest = [i for i in idx if i not in A]
        for B in combinations(rest, 2):
            n += 1
            SA = (1 << A[0]) | (1 << A[1]); SB = (1 << B[0]) | (1 << B[1])
            h = SB - SA
            y = xs + h
            valid = (y >= 0) & (y < N)
            xv = xs[valid]; yv = y[valid]
            bal = pc[yv] == pc[xv]
            ham = pc[xv ^ yv][bal]
            brute = {int(k): int(c) for k, c in zip(*np.unique(ham, return_counts=True))}
            if brute != dp_label(m, A, B):
                bad += 1
                if bad <= 3:
                    print(f"  DP MISMATCH at m={m} A={A} B={B}: brute {brute} dp {dp_label(m,A,B)}")
    print(f"DP-vs-brute certification m={m}: {n-bad}/{n} labels EXACT"
          f" ({'automaton model COMPLETE' if bad==0 else 'INCOMPLETE'})")

if __name__ == "__main__":
    print("Balanced carry expansion enumeration (U5 audit C, item 4)")
    print(f"GF check: sum (r+1)^2 x^r |x=1/4 = (1+x)/(1-x)^3 = {(1+0.25)/(0.75**3):.6f} = 80/27 = {80/27:.6f}")
    print(f"sum_(r>=1) (r+1)^2 2^(-2r-4) = (1/16)(80/27-1) = 53/432 = {53/432:.6f}")
    for m in (10, 11, 12, 13):
        analyze(m, carry_check=(m <= 11))
    for m in (10, 11, 12):
        dp_certify(m)
    for m in (10, 13):
        moments(m)
    # extra-family diagnostic: one roomy label with r=1 excess at m=10
    m = 10; N = 1 << m
    pc = popcounts(N); xs = np.arange(N, dtype=np.int64)
    A, B = (0, 2), (4, 7)   # rooms: 0->1, 2->1, 4->2, 7->2
    SA = (1 << A[0]) | (1 << A[1]); SB = (1 << B[0]) | (1 << B[1])
    h = SB - SA
    y = xs + h; valid = (y >= 0) & (y < N)
    xv = xs[valid]; yv = y[valid]
    genuine = ((xv & SA) == SA) & ((xv & SB) == 0)
    sel = (pc[yv] == pc[xv]) & ~genuine & (pc[xv ^ yv] == 6)
    pats = {}
    for x, yy in zip(xv[sel], yv[sel]):
        pat = tuple(sorted((j, int((yy >> j) & 1) - int((x >> j) & 1))
                    for j in range(m) if ((x ^ yy) >> j) & 1))
        pats[pat] = pats.get(pat, 0) + 1
    print(f"\nDiagnostic m=10 A={A} B={B} (h={h}): Hamming-6 balanced alias patterns (y-x supports):")
    for p, c in sorted(pats.items(), key=lambda kv: -kv[1]):
        print(f"   {c:4d}  {p}")
