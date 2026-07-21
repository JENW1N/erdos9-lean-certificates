#!/usr/bin/env python3
# Quick analysis of exact levels: F_n(eta) table, min J, quantiles, exponents.
import json, os, math
from fractions import Fraction

OUT = "fn_probe_results"
ETA_KS = list(range(1, 13))

def load(tag):
    with open(os.path.join(OUT, f"exact_{tag}.json")) as f:
        return json.load(f)

def stats(rec):
    D2 = rec["D"] ** 2
    bn, bd = rec["boost"]
    M = rec["M"]
    hist = rec["hist"]
    b = Fraction(bn, bd)
    minJ = Fraction(min(s for s, c in hist), D2) * b
    maxJ = Fraction(max(s for s, c in hist), D2) * b
    # F(eta)
    F = {}
    for k in ETA_KS:
        cnt = sum(c for s, c in hist if s * bn * (1 << k) < D2 * bd)
        F[k] = Fraction(cnt, M)
    # quantiles
    tot = 0
    qs = {}
    targets = [(0.001, "q0.1%"), (0.01, "q1%"), (0.10, "q10%"), (0.5, "med")]
    for s, c in sorted(hist):
        tot += c
        for t, name in targets:
            if name not in qs and tot >= t * M:
                qs[name] = float(Fraction(s, D2) * b)
    return minJ, maxJ, F, qs

tags = ["P3", "P5", "P7", "P11", "P13", "P17", "P19", "R1", "R2", "R3", "R4"]
if os.path.exists(os.path.join(OUT, "exact_R5.json")):
    tags.append("R5")

print(f"{'tag':6} {'M':>10} {'minJ':>12} {'q0.1%':>8} {'q1%':>8} {'med':>7}", flush=True)
recs = {}
for t in tags:
    r = load(t); recs[t] = r
    minJ, maxJ, F, qs = stats(r)
    print(f"{t:6} {r['M']:>10} {float(minJ):>12.6f} {qs.get('q0.1%',float('nan')):>8.4f} "
          f"{qs.get('q1%',float('nan')):>8.4f} {qs.get('med',float('nan')):>7.4f}")

print("\nF_n(eta) table (exact; rows eta=2^-k, cols levels):")
hdr = "k    " + "".join(f"{t:>12}" for t in tags)
print(hdr)
for k in ETA_KS:
    row = f"2^-{k:<2}"
    for t in tags:
        _, _, F, _ = stats(recs[t])
        v = F[k]
        row += f"{float(v):>12.3e}" if v else f"{'0':>12}"
    print(row)

print("\nexact F fractions at the deepest levels:")
for t in tags:
    _, _, F, _ = stats(recs[t])
    nz = {k: str(F[k]) for k in ETA_KS if F[k]}
    print(t, nz)
