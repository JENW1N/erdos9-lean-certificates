#!/usr/bin/env python3
"""Rigorous repaired audit of the triple-unit escape ladder.

For each legacy branch (base B, listed top rows L, first-G ranked generic
conditioned), the file stores V = J + U with
    J = max_v [ (1-S_B(v)) + sum_{q in L u G} K_{B,q}(v) ],
    U = sum c_{G..15} + t/83,  t = 28 - (3+|L|) - 16.
The file then uses V as a constant certificate for every mask selected by
the decision tree at every budget.  That is NOT sound in general.  A sound
corrected candidate for top-mask P (with P\\B <= L guaranteed by the tree)
and budget b is:

  V'(P,b) = J - sum_{q in L\\P} minK_q - sum_{q in G-ranks} minK_q
            + max over choices of m = b-3-|P\\B| row-weights drawn from
              { minK_q : q first-G ranks } u { c_q : ranks G..15 }
              u { 1/83 repeated }
  (pick the m largest weights; tail rows contribute at most 1/83 each,
   ranked rows at most their exact capacity / conditional maximum).

Proof of soundness: union <= max_v[(1-S) + sum_{q in R\\B} K_q(v)]
 <= max_v[(1-S) + sum_{q in (L u G) } K_q(v) - sum_{q in (L u G)\\R} K_q(v)]
    + sum_{q in R, rank G..15} c_q + (#other rows)/83
 <= J - sum_{(L u G)\\R} minK_q + ...   and maximizing over admissible R
 gives the weight-selection above.

This script computes V' for all 13 legacy branches and re-runs the
512-mask audit at budgets 17, 28, 31 with sound certificates + V'.
"""
import json, sys
from fractions import Fraction
from math import prod, lcm
from collections import Counter
from pathlib import Path
import numpy as np
import sympy as sp

ROOT = Path("/Users/john/Documents/Erdos Problems Attempt")
sys.path.insert(0, str(ROOT))

TOP = (3, 7, 5, 11, 13, 17, 19, 23, 31)
TOP_CAP = {3: Fraction(3, 8), 7: Fraction(2, 9), 5: Fraction(13, 64),
           11: Fraction(91, 1000), 13: Fraction(133, 1728),
           17: Fraction(33, 512), 19: Fraction(307, 5832),
           23: Fraction(66, 1331), 31: Fraction(6, 125)}
TAIL = Fraction(1, 83)
GEN_PRIMES = [29, 43, 37, 41, 73, 47, 53, 89, 127, 59, 61, 67, 71, 257, 79, 83]
GENERIC_CAPS = [Fraction(757, 28**3), Fraction(75, 14**3), Fraction(1261, 36**3),
                Fraction(201, 20**3), Fraction(18, 9**3), Fraction(276, 23**3),
                Fraction(2653, 52**3), Fraction(24, 11**3), Fraction(6, 7**3),
                Fraction(3307, 58**3), Fraction(3541, 60**3), Fraction(4291, 66**3),
                Fraction(630, 35**3), Fraction(57, 16**3), Fraction(780, 39**3),
                Fraction(6643, 82**3)]

def prefix(start, count):
    stop = min(start + count, 16)
    return sum(GENERIC_CAPS[start:stop], Fraction()) + max(0, count - (stop - start)) * TAIL

TAB_CACHE = {}
def my_table(base, q):
    key = (base, q)
    if key in TAB_CACHE:
        return TAB_CACHE[key]
    moduli = tuple(base) + (q,)
    period = lcm(*(int(sp.n_order(2, p)) for p in moduli))
    modulus = prod(moduli)
    A = np.array([pow(2, e, modulus) for e in range(period)], dtype=np.int64)
    dist2 = np.bincount(((A[:, None] + A[None, :]) % modulus).ravel(),
                        minlength=modulus).astype(np.int64)
    dist3 = np.zeros(modulus, dtype=np.int64)
    for a in A.tolist():
        dist3 += np.roll(dist2, a)
    x = np.arange(modulus)
    p0, p1, p2 = base
    cells = np.zeros((p0, p1, p2, q), dtype=np.int64)
    np.add.at(cells, (x % p0, x % p1, x % p2, x % q), dist3)
    cube = period ** 3
    res, mx = [], []
    for t0 in range(p0):
        m0 = np.arange(p0) != t0
        for t1 in range(p1):
            m1 = np.arange(p1) != t1
            for t2 in range(p2):
                m2 = np.arange(p2) != t2
                tail = cells[m0][:, m1][:, :, m2].sum(axis=(0, 1, 2))
                res.append(int(tail.sum()))
                mx.append(int(tail.max()))
    TAB_CACHE[key] = (cube, res, mx)
    return TAB_CACHE[key]

# ---- legacy branch data (CASE_CONFIG of twenty_eight.py) -------------------
CASES = {
 "A_357_11_13": ((3, 5, 7), (11, 13, 17, 19, 23, 31), 12),
 "B_357_11":    ((3, 5, 7), (11, 17, 19, 23, 31), 12),
 "C_357_13":    ((3, 5, 7), (13, 17, 19, 23, 31), 12),
 "D_357":       ((3, 5, 7), (17, 19, 23, 31), 12),
 "E_3711":      ((3, 7, 11), (13, 17, 19, 23, 31), 6),
 "F_3713":      ((3, 7, 13), (17, 19, 23, 31), 3),
 "G_3717":      ((3, 7, 17), (19, 23, 31), 2),
 "H_3719":      ((3, 7, 19), (23, 31), 0),
 "I_3511":      ((3, 5, 11), (13, 17, 19, 23, 31), 7),
 "J_3513":      ((3, 5, 13), (17, 19, 23, 31), 5),
 "K_3517":      ((3, 5, 17), (19, 23, 31), 3),
 "L_3519":      ((3, 5, 19), (23, 31), 1),
 "M_no3":       ((5, 7, 11), (13, 17, 19, 23, 31), 0),
}

import triple_unit_escape_twenty_eight as t28
LEGACY = {}
for name, (base, listed, gcond) in CASES.items():
    slots = tuple(listed) + tuple(GEN_PRIMES[:gcond])
    tabs = [my_table(base, q) for q in slots]
    cube0, res0, _ = tabs[0] if tabs else (None, None, None)
    if tabs:
        n = len(res0)
        J = Fraction()
        for i in range(n):
            v = Fraction(cube0 - res0[i], cube0)
            v += sum(Fraction(t[2][i], t[0]) for t in tabs)
            J = max(J, v)
    else:  # H-style branch with no slots at all would not occur; H has 2
        raise AssertionError
    # verify V = J + U equals the stored constant
    t_allow = 28 - (3 + len(listed)) - 16
    U = sum(GENERIC_CAPS[gcond:16], Fraction()) + t_allow * TAIL
    V = J + U
    assert V == t28.EXPECTED_BRANCH_BOUNDS[name], (name, float(V))
    minK = {q: min(Fraction(m, t[0]) for m in t[2])
            for q, t in zip(slots, tabs)}
    LEGACY[name] = dict(base=set(base), listed=set(listed), gcond=gcond,
                        J=J, minK=minK)
    print("legacy", name, "V matches stored:", float(V))

def selected_branch(present):
    if {3, 5, 7} <= present:
        if 11 in present and 13 in present: return "A_357_11_13"
        if 11 in present: return "B_357_11"
        if 13 in present: return "C_357_13"
        return "D_357"
    if {3, 7, 11} <= present: return "E_3711"
    if {3, 7, 13} <= present: return "F_3713"
    if {3, 7, 17} <= present: return "G_3717"
    if {3, 7, 19} <= present: return "H_3719"
    if {3, 5, 11} <= present: return "I_3511"
    if {3, 5, 13} <= present: return "J_3513"
    if {3, 5, 17} <= present: return "K_3517"
    if {3, 5, 19} <= present: return "L_3519"
    if 3 not in present and {5, 7, 11} <= present: return "M_no3"
    return None

def corrected_legacy(present, budget):
    name = selected_branch(present)
    if name is None:
        return None, None
    L = LEGACY[name]
    if not (present - L["base"] <= L["listed"]):
        return None, None      # accounting requires P\B inside listed
    J = L["J"]
    # subtract guaranteed-absent listed slots
    val = J - sum((L["minK"][q] for q in L["listed"] - present), Fraction())
    # weight multiset for non-top rows
    weights = [L["minK"][q] for q in GEN_PRIMES[:L["gcond"]]]
    weights += GENERIC_CAPS[L["gcond"]:16]
    weights.sort(reverse=True)
    m = budget - 3 - len(present - L["base"])
    assert m >= 0
    take = [w for w in weights[:m] if w > TAIL]
    val = val - sum(weights, Fraction()) + sum(take, Fraction()) \
          + (m - len(take)) * TAIL
    # NOTE: rows not taken from the ranked multiset default to tail weight
    # 1/83; taking a ranked weight only if it exceeds 1/83 maximizes.
    return val, name

# ---- sound certificates (identical to independent_audit.py) ----------------
def load(fname):
    return json.loads((ROOT / fname).read_text())

def subset_profile(payload, conditioned):
    tables = {t["prime"]: t for t in payload["tables"]}
    ref = payload["tables"][0]
    out = {}
    for bits in range(1 << len(conditioned)):
        sel = frozenset(q for j, q in enumerate(conditioned) if bits >> j & 1)
        best = Fraction()
        for i in range(len(ref["assignments"])):
            v = Fraction(ref["cube"] - ref["residual_sizes"][i], ref["cube"])
            v += sum(Fraction(tables[q]["maxima"][i], tables[q]["cube"]) for q in sel)
            best = max(best, v)
        out[sel] = best
    return out

def base_bad(payload):
    ref = payload["tables"][0]
    return max(Fraction(ref["cube"] - r, ref["cube"]) for r in ref["residual_sizes"])

BR = {}
for name, base, cond, fn in (
    ("N_31113", {3,11,13}, (17,19,23,31), "branch_capacity_31113_top.json"),
    ("O_3723", {3,7,23}, (31,), "branch_capacity_3723_top.json"),
    ("P_3523", {3,5,23}, (31,), "branch_capacity_3523_top.json"),
    ("Q_5713", {5,7,13}, (17,19,23,31), "branch_capacity_5713_top.json"),
    ("R_3731", {3,7,31}, (), "branch_capacity_3731_probe.json"),
    ("S_31117", {3,11,17}, (19,23,31), "branch_capacity_31117_top.json"),
    ("T_3531", {3,5,31}, (), "branch_capacity_3531_probe.json"),
    ("U_31317", {3,13,17}, (19,23,31), "branch_capacity_31317_top.json"),
    ("V_5717", {5,7,17}, (19,23,31), "branch_capacity_5717_top.json"),
    ("W_31119", {3,11,19}, (23,31), "branch_capacity_31119_top.json"),
    ("X_31319", {3,13,19}, (23,31), "branch_capacity_31319_top.json"),
    ("Y_31719", {3,17,19}, (23,31), "branch_capacity_31719_top.json"),
    ("Z_31123", {3,11,23}, (31,), "branch_capacity_31123_top.json"),
    ("AA_5719", {5,7,19}, (23,31), "branch_capacity_5719_top.json"),
    ("AB_71113", {7,11,13}, (17,19,23,31), "branch_capacity_71113_top.json")):
    BR[name] = (base, cond, subset_profile(load(fn), cond))

PROBE = {n: base_bad(load(f)) for n, f in (
    ("3729", "branch_capacity_3729_probe.json"),
    ("3743", "branch_capacity_3743_probe.json"),
    ("3529", "branch_capacity_3529_probe.json"),
    ("3737", "branch_capacity_3737_probe.json"),
    ("3543", "branch_capacity_3543_probe.json"),
    ("3741", "branch_capacity_3741_probe.json"),
    ("3537", "branch_capacity_3537_probe.json"),
    ("3773", "branch_capacity_3773_probe.json"))}
SPECIAL = {
    "3531_29": subset_profile(load("branch_capacity_3531_generic29.json"), (29,)),
    "3723_31_29": subset_profile(load("branch_capacity_3723_top_generic29.json"), (31, 29)),
    "3523_31_29": subset_profile(load("branch_capacity_3523_top_generic29.json"), (31, 29)),
    "3523_31_29_43": subset_profile(load("branch_capacity_3523_top_generic29_43.json"), (31, 29, 43)),
    "31113_top_29_43": subset_profile(load("branch_capacity_31113_top_generic29_43.json"), (17, 19, 23, 31, 29, 43)),
}

def sound_bound(present, budget):
    g = budget - len(present)
    cands = [(sum((TOP_CAP[q] for q in present), Fraction()) + prefix(0, g), "direct")]
    for name, (b, cond, prof) in BR.items():
        if b <= present:
            sel = frozenset(present & set(cond))
            other = sum((TOP_CAP[q] for q in present - b - set(cond)), Fraction())
            cands.append((prof[sel] + other + prefix(0, g), name))
    if {3, 7} <= present and g > 0:
        other = sum((TOP_CAP[q] for q in present - {3, 7}), Fraction())
        cands.append((max([
            PROBE["3729"] + other + prefix(1, g - 1),
            PROBE["3743"] + other + prefix(2, g - 1),
            PROBE["3737"] + other + prefix(3, g - 1),
            PROBE["3741"] + other + prefix(4, g - 1),
            PROBE["3773"] + other + prefix(5, g - 1),
            TOP_CAP[3] + TOP_CAP[7] + other + prefix(5, g)]), "s37"))
    if {3, 5} <= present and g > 0:
        other = sum((TOP_CAP[q] for q in present - {3, 5}), Fraction())
        cands.append((max([
            PROBE["3529"] + other + prefix(1, g - 1),
            PROBE["3543"] + other + prefix(2, g - 1),
            PROBE["3537"] + other + prefix(3, g - 1),
            TOP_CAP[3] + TOP_CAP[5] + other + prefix(3, g)]), "s35"))
    if {3, 5, 31} <= present and g > 0:
        p = SPECIAL["3531_29"]
        other = sum((TOP_CAP[q] for q in present - {3, 5, 31}), Fraction())
        cands.append((max(p[frozenset({29})] + other + prefix(1, g - 1),
                          p[frozenset()] + other + prefix(1, g)), "sp3531"))
    if {3, 7, 23} <= present and g > 0:
        p = SPECIAL["3723_31_29"]
        sel = frozenset(present & {31})
        other = sum((TOP_CAP[q] for q in present - {3, 7, 23, 31}), Fraction())
        cands.append((max(p[sel | {29}] + other + prefix(1, g - 1),
                          p[sel] + other + prefix(1, g)), "sp3723"))
    if {3, 5, 23} <= present and g > 0:
        sel = frozenset(present & {31})
        other = sum((TOP_CAP[q] for q in present - {3, 5, 23, 31}), Fraction())
        p = SPECIAL["3523_31_29"]
        cands.append((max(p[sel | {29}] + other + prefix(1, g - 1),
                          p[sel] + other + prefix(1, g)), "sp3523a"))
        if g > 1:
            p = SPECIAL["3523_31_29_43"]
            cands.append((max(
                p[sel | {29, 43}] + other + prefix(2, g - 2),
                p[sel | {29}] + other + prefix(2, g - 1),
                p[sel | {43}] + other + prefix(2, g - 1),
                p[sel] + other + prefix(2, g)), "sp3523b"))
    if {3, 11, 13} <= present and g > 1:
        p = SPECIAL["31113_top_29_43"]
        tt = {17, 19, 23, 31}
        sel = frozenset(present & tt)
        other = sum((TOP_CAP[q] for q in present - {3, 11, 13} - tt), Fraction())
        cands.append((max(
            p[sel | {29, 43}] + other + prefix(2, g - 2),
            p[sel | {29}] + other + prefix(2, g - 1),
            p[sel | {43}] + other + prefix(2, g - 1),
            p[sel] + other + prefix(2, g)), "sp31113"))
    return min(cands, key=lambda c: c[0])

for budget in (17, 28, 31):
    fails = []
    worst = (Fraction(0), None, None)
    for bits in range(1 << 9):
        present = frozenset(q for i, q in enumerate(TOP) if bits >> i & 1)
        val, src = sound_bound(present, budget)
        cl, cname = corrected_legacy(present, budget)
        if cl is not None and cl < val:
            val, src = cl, "corrected_" + cname
        if val >= 1:
            fails.append((sorted(present), float(val), src))
        if val > worst[0]:
            worst = (val, sorted(present), src)
    print(f"budget {budget}: failures={len(fails)} worst={worst[1]} "
          f"src={worst[2]} bound={float(worst[0]):.6f}")
    for m, v, s in fails:
        print("   FAIL", m, f"{v:.4f}", s)
print("DONE")
