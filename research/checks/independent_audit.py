#!/usr/bin/env python3
"""Independent fail-closed re-verification of the TRIPLE_UNIT_ESCAPE ladder.

Everything is recomputed from scratch here except the raw FACTORS data
(whose correctness is *checked* below via the cyclotomic recursion,
sympy primality, and multiplicity-1 products).

Crucially, the mask audit below EXCLUDES the thirteen legacy branches
A_357_11_13 ... M_no3, whose validity for strict sub-masks is questionable.
Only certificates whose union-bound logic I verified by hand are used:
  * direct ranked sums,
  * subset-profile conditional branches (base + selected top tails),
  * base-probe generic splits (first-present-generic case analysis),
  * joint top+generic conditional profiles.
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
import triple_unit_escape_twenty_eight as t28  # data source only (FACTORS)

TOP = (3, 7, 5, 11, 13, 17, 19, 23, 31)

# ---------- 1. census -------------------------------------------------------
phi = {1: 1}
rows = []          # (q, d, alpha_max as Fraction)
for d in range(2, 83):
    denom = prod(phi[e] for e in phi if e < d and d % e == 0)
    val, rem = divmod((1 << d) - 1, denom)
    assert rem == 0
    phi[d] = val
    facs = t28.FACTORS[d]
    assert prod(q ** e for q, e in facs) == val, d
    for q, e in facs:
        assert e == 1
        assert sp.isprime(q), q          # independent primality
        order = sp.n_order(2, q)
        if order != d:
            continue
        # my own row maximum: pair Counter then triple
        powers = [pow(2, a, q) for a in range(d)]
        assert len(set(powers)) == d
        pairs = Counter((x + y) % q for x in powers for y in powers)
        triples = Counter()
        for v, m in pairs.items():
            for z in powers:
                triples[(v + z) % q] += m
        assert sum(triples.values()) == d ** 3
        rows.append((q, d, Fraction(max(triples.values()), d ** 3)))

print("census rows (primes with ord_2 <= 82):", len(rows))
TOP_CAP = {q: cap for q, d, cap in rows if q in TOP}
assert TOP_CAP == {3: Fraction(3, 8), 7: Fraction(2, 9), 5: Fraction(13, 64),
                   11: Fraction(91, 1000), 13: Fraction(133, 1728),
                   17: Fraction(33, 512), 19: Fraction(307, 5832),
                   23: Fraction(66, 1331), 31: Fraction(6, 125)}, TOP_CAP
TAIL = Fraction(1, 83)
generic = sorted((cap for q, d, cap in rows if q not in TOP), reverse=True)
above = [c for c in generic if c > TAIL]
assert len(above) == 16
assert all(c <= TAIL for c in generic[16:])
# identify the ranked generic primes for the split logic
ranked = sorted(((cap, q) for q, d, cap in rows if q not in TOP), reverse=True)
GEN_PRIMES = [q for cap, q in ranked[:16]]
GENERIC_CAPS = [cap for cap, q in ranked[:16]]
assert GEN_PRIMES[:5] == [29, 43, 37, 41, 73], GEN_PRIMES[:5]
print("ranked generic primes:", GEN_PRIMES)
# analytic tail bound: any prime with ord >= 83 has alpha <= 1/ord <= 1/83
# (fix a,b: at most one c);  checked rows cover every ord <= 82.

def prefix(start, count):
    assert start >= 0 and count >= 0
    stop = min(start + count, 16)
    return sum(GENERIC_CAPS[start:stop], Fraction()) + max(0, count - (stop - start)) * TAIL

# ---------- 2. independent payload regeneration ----------------------------
def my_table(base, q):
    moduli = tuple(base) + (q,)
    period = lcm(*(int(sp.n_order(2, p)) for p in moduli))
    modulus = prod(moduli)
    A = np.array([pow(2, e, modulus) for e in range(period)], dtype=np.int64)
    # crt residue of 2^e mod modulus IS pow(2,e,modulus); consistent w/ crt_index
    dist2 = np.bincount(((A[:, None] + A[None, :]) % modulus).ravel(),
                        minlength=modulus).astype(np.int64)
    dist3 = np.zeros(modulus, dtype=np.int64)
    for a in A.tolist():
        dist3 += np.roll(dist2, a)
    assert int(dist3.sum()) == period ** 3
    x = np.arange(modulus)
    p0, p1, p2 = base
    cells = np.zeros((p0, p1, p2, q), dtype=np.int64)
    np.add.at(cells, (x % p0, x % p1, x % p2, x % q), dist3)
    res_sizes, maxima, assigns = [], [], []
    for t0 in range(p0):
        m0 = np.arange(p0) != t0
        for t1 in range(p1):
            m1 = np.arange(p1) != t1
            for t2 in range(p2):
                m2 = np.arange(p2) != t2
                sub = cells[m0][:, m1][:, :, m2]
                tail = sub.sum(axis=(0, 1, 2))
                assigns.append([t0, t1, t2])
                res_sizes.append(int(tail.sum()))
                maxima.append(int(tail.max()))
    return dict(period=period, cube=period ** 3, assignments=assigns,
                residual_sizes=res_sizes, maxima=maxima)

PAYLOADS = {
 "31113_top": ((3, 11, 13), "branch_capacity_31113_top.json"),
 "3723_top": ((3, 7, 23), "branch_capacity_3723_top.json"),
 "3523_top": ((3, 5, 23), "branch_capacity_3523_top.json"),
 "5713_top": ((5, 7, 13), "branch_capacity_5713_top.json"),
 "3731_probe": ((3, 7, 31), "branch_capacity_3731_probe.json"),
 "31117_top": ((3, 11, 17), "branch_capacity_31117_top.json"),
 "3531_probe": ((3, 5, 31), "branch_capacity_3531_probe.json"),
 "31317_top": ((3, 13, 17), "branch_capacity_31317_top.json"),
 "5717_top": ((5, 7, 17), "branch_capacity_5717_top.json"),
 "31119_top": ((3, 11, 19), "branch_capacity_31119_top.json"),
 "31319_top": ((3, 13, 19), "branch_capacity_31319_top.json"),
 "31719_top": ((3, 17, 19), "branch_capacity_31719_top.json"),
 "31123_top": ((3, 11, 23), "branch_capacity_31123_top.json"),
 "5719_top": ((5, 7, 19), "branch_capacity_5719_top.json"),
 "71113_top": ((7, 11, 13), "branch_capacity_71113_top.json"),
 "3729_probe": ((3, 7, 29), "branch_capacity_3729_probe.json"),
 "3743_probe": ((3, 7, 43), "branch_capacity_3743_probe.json"),
 "3529_probe": ((3, 5, 29), "branch_capacity_3529_probe.json"),
 "3737_probe": ((3, 7, 37), "branch_capacity_3737_probe.json"),
 "3543_probe": ((3, 5, 43), "branch_capacity_3543_probe.json"),
 "3741_probe": ((3, 7, 41), "branch_capacity_3741_probe.json"),
 "3537_probe": ((3, 5, 37), "branch_capacity_3537_probe.json"),
 "3773_probe": ((3, 7, 73), "branch_capacity_3773_probe.json"),
 "3531_g29": ((3, 5, 31), "branch_capacity_3531_generic29.json"),
 "3723_g29": ((3, 7, 23), "branch_capacity_3723_top_generic29.json"),
 "3523_g29": ((3, 5, 23), "branch_capacity_3523_top_generic29.json"),
 "3523_g2943": ((3, 5, 23), "branch_capacity_3523_top_generic29_43.json"),
 "31113_g2943": ((3, 11, 13), "branch_capacity_31113_top_generic29_43.json"),
}

stored = {}
for key, (base, fname) in PAYLOADS.items():
    payload = json.loads((ROOT / fname).read_text())
    assert tuple(payload["base"]) == base, key
    for tab in payload["tables"]:
        mine = my_table(base, tab["prime"])
        assert tab["assignments"] == mine["assignments"], (key, tab["prime"])
        assert tab["residual_sizes"] == mine["residual_sizes"], (key, tab["prime"])
        assert tab["maxima"] == mine["maxima"], (key, tab["prime"])
        assert tab["cube"] == mine["cube"], (key, tab["prime"])
    stored[key] = payload
    print("payload OK:", key, "tails", payload["primes"])

def subset_profile(key, conditioned):
    payload = stored[key]
    tables = {t["prime"]: t for t in payload["tables"]}
    assert set(conditioned) <= set(tables)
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

def base_bad(key):
    ref = stored[key]["tables"][0]
    return max(Fraction(ref["cube"] - r, ref["cube"]) for r in ref["residual_sizes"])

BRANCHES = {  # name: (base set, conditioned tuple, profile)
 "N_31113": ({3, 11, 13}, (17, 19, 23, 31), None),
 "O_3723": ({3, 7, 23}, (31,), None),
 "P_3523": ({3, 5, 23}, (31,), None),
 "Q_5713": ({5, 7, 13}, (17, 19, 23, 31), None),
 "R_3731": ({3, 7, 31}, (), None),
 "S_31117": ({3, 11, 17}, (19, 23, 31), None),
 "T_3531": ({3, 5, 31}, (), None),
 "U_31317": ({3, 13, 17}, (19, 23, 31), None),
 "V_5717": ({5, 7, 17}, (19, 23, 31), None),
 "W_31119": ({3, 11, 19}, (23, 31), None),
 "X_31319": ({3, 13, 19}, (23, 31), None),
 "Y_31719": ({3, 17, 19}, (23, 31), None),
 "Z_31123": ({3, 11, 23}, (31,), None),
 "AA_5719": ({5, 7, 19}, (23, 31), None),
 "AB_71113": ({7, 11, 13}, (17, 19, 23, 31), None),
}
KEY_OF = {"N_31113": "31113_top", "O_3723": "3723_top", "P_3523": "3523_top",
          "Q_5713": "5713_top", "R_3731": "3731_probe", "S_31117": "31117_top",
          "T_3531": "3531_probe", "U_31317": "31317_top", "V_5717": "5717_top",
          "W_31119": "31119_top", "X_31319": "31319_top", "Y_31719": "31719_top",
          "Z_31123": "31123_top", "AA_5719": "5719_top", "AB_71113": "71113_top"}
for name in BRANCHES:
    b, cond, _ = BRANCHES[name]
    BRANCHES[name] = (b, cond, subset_profile(KEY_OF[name], cond))

PROBE = {k: base_bad(k) for k in
         ("3729_probe", "3743_probe", "3529_probe", "3737_probe", "3543_probe",
          "3741_probe", "3537_probe", "3773_probe")}
SPECIAL = {
 "3531_29": subset_profile("3531_g29", (29,)),
 "3723_31_29": subset_profile("3723_g29", (31, 29)),
 "3523_31_29": subset_profile("3523_g29", (31, 29)),
 "3523_31_29_43": subset_profile("3523_g2943", (31, 29, 43)),
 "31113_top_29_43": subset_profile("31113_g2943", (17, 19, 23, 31, 29, 43)),
}

# ---------- 3. sound-only mask audit ---------------------------------------
def sound_bound(present, budget):
    g = budget - len(present)
    assert g >= 0
    cands = [(sum((TOP_CAP[q] for q in present), Fraction()) + prefix(0, g),
              "direct")]
    for name, (b, cond, prof) in BRANCHES.items():
        if b <= present:
            sel = frozenset(present & set(cond))
            other = sum((TOP_CAP[q] for q in present - b - set(cond)), Fraction())
            cands.append((prof[sel] + other + prefix(0, g), name))
    if {3, 7} <= present and g > 0:
        other = sum((TOP_CAP[q] for q in present - {3, 7}), Fraction())
        cands.append((max([
            PROBE["3729_probe"] + other + prefix(1, g - 1),
            PROBE["3743_probe"] + other + prefix(2, g - 1),
            PROBE["3737_probe"] + other + prefix(3, g - 1),
            PROBE["3741_probe"] + other + prefix(4, g - 1),
            PROBE["3773_probe"] + other + prefix(5, g - 1),
            TOP_CAP[3] + TOP_CAP[7] + other + prefix(5, g)]),
            "split37_five"))
    if {3, 5} <= present and g > 0:
        other = sum((TOP_CAP[q] for q in present - {3, 5}), Fraction())
        cands.append((max([
            PROBE["3529_probe"] + other + prefix(1, g - 1),
            PROBE["3543_probe"] + other + prefix(2, g - 1),
            PROBE["3537_probe"] + other + prefix(3, g - 1),
            TOP_CAP[3] + TOP_CAP[5] + other + prefix(3, g)]),
            "split35_three"))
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
        p = SPECIAL["3523_31_29"]
        sel = frozenset(present & {31})
        other = sum((TOP_CAP[q] for q in present - {3, 5, 23, 31}), Fraction())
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

for budget in (17, 28, 31, 32):
    recs = []
    for bits in range(1 << 9):
        present = frozenset(q for i, q in enumerate(TOP) if bits >> i & 1)
        if budget == 17 and len(present) > budget:
            continue
        recs.append((sound_bound(present, budget), present))
    fails = [(sorted(p), b) for (b, s), p in recs if b >= 1]
    worst = max(recs, key=lambda r: r[0][0])
    print(f"budget {budget}: masks={len(recs)} failures={len(fails)} "
          f"worst_mask={sorted(worst[1])} src={worst[0][1]}")
    print("   worst bound =", worst[0][0].numerator, "/", worst[0][0].denominator,
          float(worst[0][0]))
    for m, b in fails:
        print("   FAIL", m, float(b))

# ---------- 4. md constants -------------------------------------------------
c = GENERIC_CAPS
md17 = Fraction(135066490548195515699603182553, 136107799320289333506697728000)
md28 = TOP_CAP[3] + TOP_CAP[7] + sum(c[2:16], Fraction()) + 12 * TAIL
print("md28 (3/8+2/9+G_2(26)) match:",
      md28 == Fraction(27569005506725933962442977705427,
                       27629883262018734701859638784000))
P0 = {5, 11, 13, 17, 19, 23, 31}
md31 = sum((TOP_CAP[q] for q in P0), Fraction()) + sum(c[0:16], Fraction()) + 8 * TAIL
print("md31 (sum P0 + G_0(24)) match:",
      md31 == Fraction(3069899428591319727691315949267,
                       3069987029113192744651070976000))
# seventeen's (6) = legacy branch A value; recompute its ledger arithmetic:
sel = (11, 13, 17, 19, 23, 31) + tuple(GEN_PRIMES[:12])
tabs = [my_table((3, 5, 7), q) for q in sel]
ref = tabs[0]
best = Fraction()
for i in range(len(ref["assignments"])):
    v = Fraction(ref["cube"] - ref["residual_sizes"][i], ref["cube"])
    v += sum(Fraction(t["maxima"][i], t["cube"]) for t in tabs)
    best = max(best, v)
branchA = best + sum(c[12:16], Fraction()) + 3 * TAIL
print("seventeen (6) = legacy A ledger value:", branchA == md17, float(branchA))
print("ALL DONE")
