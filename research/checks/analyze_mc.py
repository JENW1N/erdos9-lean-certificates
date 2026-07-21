#!/usr/bin/env python3
# MC-level analysis: F_hat(eta) with SE, min/median, conditional runs, stratified tail.
import json, os, math, sys
from fractions import Fraction

OUT = "fn_probe_results"
ETA_KS = list(range(1, 13))

def load(tag):
    p = os.path.join(OUT, f"mc_{tag}.json")
    if not os.path.exists(p): return None
    with open(p) as f: return json.load(f)

def fhat(rec, k, subset=None):
    D2 = rec["D"]**2; bn, bd = rec["boost"]
    idx = range(rec["n"]) if subset is None else subset
    cnt = sum(1 for i in idx if rec["survs"][i]*bn*(1 << k) < D2*bd)
    n = rec["n"] if subset is None else len(subset)
    return cnt, n

def summary(tag):
    r = load(tag)
    if r is None:
        print(f"{tag}: pending"); return None
    D2 = r["D"]**2; bn, bd = r["boost"]
    js = sorted(s*bn/(D2*bd) for s in r["survs"])
    print(f"== {tag}: n={r['n']} D={r['D']} minJ={js[0]:.5f} q1%={js[max(0,len(js)//100-1)]:.4f} "
          f"med={js[len(js)//2]:.4f}")
    row = "   F: "
    for k in ETA_KS[:6]:
        cnt, n = fhat(r, k)
        se = math.sqrt(max(cnt,1)*(1-cnt/n))/n
        row += f" 2^-{k}:{cnt/n:.3e}({cnt})"
    print(row)
    return r

for tag in ["P23_plain", "P23_c255", "P23_call", "P29_plain", "P29_c255", "P29_call",
            "P43_plain", "P43_c15", "P43_c255", "P43_call", "P19_mcval"]:
    summary(tag)

# MC validation vs exact P19
rv = load("P19_mcval")
if rv:
    with open(os.path.join(OUT, "exact_P19.json")) as f: ex = json.load(f)
    D2 = ex["D"]**2; bn, bd = ex["boost"]
    for k in [1, 2]:
        cnt = sum(c for s, c in ex["hist"] if s*bn*(1 << k) < D2*bd)
        mc_cnt, n = fhat(rv, k)
        print(f"[val P19] k={k}: exact {cnt/ex['M']:.4e} vs MC {mc_cnt/n:.4e} (n={n})")

# stratified tail estimate at P43 (disjoint strata by (c3,c5,c17))
r0 = load("P43_plain"); r15 = load("P43_c15"); r255 = load("P43_c255")
if r0 and r15 and r255:
    S = r0["S"]; i3, i5, i17 = S.index(3), S.index(5), S.index(17)
    sub0 = [i for i in range(r0["n"]) if not (r0["resids"][i][i3] == 0 and r0["resids"][i][i5] == 0)]
    sub15 = [i for i in range(r15["n"]) if r15["resids"][i][i17] != 0]
    print("\nStratified F_43(eta) = (14/15)F|15nmid + (16/255)F|15|c,17nmid + (1/255)F|255|c :")
    for k in ETA_KS[:8]:
        c0, n0 = fhat(r0, k, sub0)
        c1, n1 = fhat(r15, k, sub15)
        c2, n2 = fhat(r255, k)
        F = (14/15)*(c0/n0) + (16/255)*(c1/n1) + (1/255)*(c2/n2)
        print(f"  2^-{k:<2}: {F:.4e}   [parts {c0}/{n0}, {c1}/{n1}, {c2}/{n2}]")
