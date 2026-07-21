#!/usr/bin/env python3
# fn_histogram_probe.py — THE F_n(eta) HISTOGRAM PROBE (FABLE_CENSUS_CAVEAT §3.3/§3.5)
#
# Object of record (FABLE_CENSUS_R2 §4 / FABLE_CENSUS_VERDICT 4.A/4.C — the corrected
# JOINT-average formula of MATH_NOTES §95; NEVER the marginal product):
#
#   J_S(c) := D_S^{-2} · Σ_{(u,w) in (Z/D_S)^2} Π_{p in S} (p/(p−1)) · 1[p ∤ c − 2^u − 2^w]
#   D_S := lcm_{p in S} ord_p(2),  classes c mod M_S := Π_{p in S} p  (CRT-uniform).
#
# F_n(η) := #{c mod M_{S_n} : J_{S_n}(c) < η} / M_{S_n},  η = 2^{-k}, k = 1..12.
#
# Ladders: (i) all odd p ≤ P_n (CAVEAT §3.5 canonical), exact for P ≤ 19, seeded MC
# for P = 23, 29, 43; (ii) the rung ladder {3},{3,5},{3,5,17},{+257},{+641} exact
# (incl. the 42,007,935-class enumeration). Exact integer/rational arithmetic in all
# exact stages and in every per-sample tail classification (surv counts are ints;
# thresholds compared as integers). Stratum floors per v2-stratum per pool (CAVEAT
# §3.3 L1–L4 machinery). Anchor validations against banked values are ASSERTED.
#
# Stages (CLI):  fast | rung5 | mc23 | mc29 | mc43 | report
import sys, os, json, time, random
from fractions import Fraction
from math import gcd
import numpy as np

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fn_probe_results")
os.makedirs(OUT, exist_ok=True)

ETA_KS = list(range(1, 13))          # eta = 2^-1 .. 2^-12

# ---------- number-theory helpers ----------
def sieve(n):
    s = np.ones(n + 1, dtype=bool); s[:2] = False
    for i in range(2, int(n ** .5) + 1):
        if s[i]: s[i*i::i] = False
    return [int(i) for i in np.nonzero(s)[0]]

def ord2(p):
    d, x = 1, 2 % p
    while x != 1:
        x = (x * 2) % p; d += 1
    return d

def lcml(xs):
    r = 1
    for x in xs: r = r * x // gcd(r, x)
    return r

def v2(n):
    k = 0
    while n % 2 == 0: n //= 2; k += 1
    return k

def boost(S):
    b = Fraction(1)
    for p in S: b *= Fraction(p, p - 1)
    return b

def base_survival(p, d, r):
    """(d,d) bool array: True = cell (u,w) SURVIVES prime p at class residue r."""
    pw = [pow(2, i, p) for i in range(d)]
    arr = np.ones((d, d), dtype=bool)
    rm = r % p
    for u in range(d):
        su = pw[u]
        for w in range(d):
            if (su + pw[w]) % p == rm:
                arr[u, w] = False
    return arr

# ---------- exact enumeration (tree-AND on packed bitmasks) ----------
def mask_int(p, d, D, r):
    t = np.tile(base_survival(p, d, r), (D // d, D // d))
    return int.from_bytes(np.packbits(t).tobytes(), 'big')

def exact_level(S, tag):
    t0 = time.time()
    S = sorted(S)
    ds = {p: ord2(p) for p in S}
    D = lcml([ds[p] for p in S])
    M = 1
    for p in S: M *= p
    inner_p, outer = S[-1], S[:-1]
    inner_masks = [mask_int(inner_p, ds[inner_p], D, r) for r in range(inner_p)]
    outer_masks = {p: [mask_int(p, ds[p], D, r) for r in range(p)] for p in outer}
    acc0 = int.from_bytes(np.packbits(np.ones((D, D), dtype=bool)).tobytes(), 'big')
    hist = [0] * (D * D + 1)

    def rec(i, acc):
        if i == len(outer):
            for m in inner_masks:
                hist[(acc & m).bit_count()] += 1
        else:
            for m in outer_masks[outer[i]]:
                rec(i + 1, acc & m)
    rec(0, acc0)

    # exact checks
    tot = sum(hist)
    assert tot == M, (tag, tot, M)
    ssum = sum(k * c for k, c in enumerate(hist))
    prod_pm1 = 1
    for p in S: prod_pm1 *= (p - 1)
    assert ssum == D * D * prod_pm1, (tag, "mean!=1")   # E_c[J]=1 exact
    b = boost(S)
    rec_ = dict(tag=tag, S=S, D=D, M=M,
                boost=[b.numerator, b.denominator],
                sum_inv_d=[sum(Fraction(1, ds[p]) for p in S).numerator,
                           sum(Fraction(1, ds[p]) for p in S).denominator],
                hist=[[k, c] for k, c in enumerate(hist) if c],
                elapsed=round(time.time() - t0, 2))
    with open(os.path.join(OUT, f"exact_{tag}.json"), "w") as f:
        json.dump(rec_, f)
    print(f"[exact {tag}] S={S} D={D} M={M} done in {rec_['elapsed']}s "
          f"(min surv={min(k for k,c in enumerate(hist) if c)}/{D*D})", flush=True)
    return rec_

# ---------- stratum floors (CAVEAT §3.3 L1–L4) ----------
def stratum_floor(S, tag):
    ds = {p: ord2(p) for p in S}
    D = lcml([ds[p] for p in S])
    forcing = [(p, ds[p]) for p in S if ds[p] % 2 == 0]
    vD = v2(D)
    strata = {}          # key -> [total_rows, killed_rows]
    killed_total = 0
    for t in range(D):
        if t % (1 << vD) == 0:
            key = f">={vD}"
        else:
            key = str(v2(t))
        st = strata.setdefault(key, [0, 0])
        st[0] += 1
        if any(t % d == d // 2 for (_, d) in forcing):
            st[1] += 1; killed_total += 1
    floor_bare = Fraction(D - killed_total, D)
    bf = boost([p for p, _ in forcing])   # fully-forced boost (forcing primes only)
    ba = boost(S)                          # all-primes boost
    per = {}
    for key, (tot, kil) in sorted(strata.items(), key=lambda kv: (kv[0].startswith(">"), kv[0].zfill(3))):
        per[key] = dict(density=str(Fraction(tot, D)), killed_frac=str(Fraction(kil, tot)),
                        forcing=[(p, d) for (p, d) in forcing
                                 if not key.startswith(">") and v2(d) - 1 == int(key)])
    rec_ = dict(tag=tag, S=sorted(S), D=D, v2D=vD,
                forcing=sorted(forcing),
                per_stratum=per,
                max_forced_kill=str(Fraction(killed_total, D)),
                floor_bare=str(floor_bare),
                floor_boosted_forcing=float(floor_bare * bf),
                floor_boosted_all=float(floor_bare * ba),
                boost_forcing=str(bf), boost_all=str(ba),
                sum_inv_d=str(sum(Fraction(1, d) for _, d in ((p, ds[p]) for p in S))))
    return rec_

# ---------- MC (packed row bitmasks, per-sample exact survivor count) ----------
def popcount_fn():
    if hasattr(np, "bitwise_count"):
        return lambda a: int(np.bitwise_count(a).sum())
    LUT = np.array([bin(i).count("1") for i in range(256)], dtype=np.uint32)
    return lambda a: int(LUT[a].sum())

def mc_level(S, n, seed, tag, cond=None):
    t0 = time.time()
    S = sorted(S); cond = cond or {}
    ds = {p: ord2(p) for p in S}
    A = [p for p in S if 360 % ds[p] == 0]
    B = [p for p in S if 360 % ds[p] != 0]
    MA = lcml([ds[p] for p in A]) if A else 1
    MB = lcml([ds[p] for p in B]) if B else 1
    D = lcml([MA, MB])
    assert D % 8 == 0 and D == lcml([ds[p] for p in S])
    base = {p: [base_survival(p, ds[p], r) for r in range(p)] for p in S}
    tA = (np.arange(D) % MA); tB = (np.arange(D) % MB)
    pc = popcount_fn()
    rng = random.Random(seed)
    survs, resids = [], []
    for i in range(n):
        rvec = {p: (cond[p] if p in cond else rng.randrange(p)) for p in S}
        mA = np.ones((MA, MA), dtype=bool)
        for p in A:
            d = ds[p]
            mA &= np.tile(base[p][rvec[p]], (MA // d, MA // d))
        accA = np.packbits(np.tile(mA, (1, D // MA)), axis=1)
        acc = accA[tA]
        if B:
            mB = np.ones((MB, MB), dtype=bool)
            for p in B:
                d = ds[p]
                mB &= np.tile(base[p][rvec[p]], (MB // d, MB // d))
            accB = np.packbits(np.tile(mB, (1, D // MB)), axis=1)
            acc &= accB[tB]
        survs.append(pc(acc))
        resids.append([rvec[p] for p in S])
        if (i + 1) % 500 == 0:
            print(f"[mc {tag}] {i+1}/{n} ({time.time()-t0:.0f}s)", flush=True)
    b = boost(S)
    rec_ = dict(tag=tag, S=S, D=D, n=n, seed=seed,
                cond={str(k): v for k, v in cond.items()},
                boost=[b.numerator, b.denominator],
                survs=survs, resids=resids,
                elapsed=round(time.time() - t0, 1))
    with open(os.path.join(OUT, f"mc_{tag}.json"), "w") as f:
        json.dump(rec_, f)
    print(f"[mc {tag}] DONE n={n} in {rec_['elapsed']}s", flush=True)
    return rec_

# ---------- F(eta) from exact hist / MC samples ----------
def F_exact(rec_):
    D2 = rec_["D"] ** 2
    bn, bd = rec_["boost"]
    out = {}
    for k in ETA_KS:
        # J < 2^-k  <=>  surv*bn*2^k < D2*bd
        cnt = sum(c for s, c in rec_["hist"] if s * bn * (1 << k) < D2 * bd)
        out[k] = Fraction(cnt, rec_["M"])
    return out

def F_mc(rec_):
    D2 = rec_["D"] ** 2
    bn, bd = rec_["boost"]
    out = {}
    for k in ETA_KS:
        cnt = sum(1 for s in rec_["survs"] if s * bn * (1 << k) < D2 * bd)
        out[k] = (cnt, rec_["n"])
    return out

# ---------- stages ----------
def stage_fast():
    res = {}
    # validation 1: rung inventory p<=3000 (fresh order scan; never assume)
    inv = [p for p in sieve(3000)[1:] if ord2(p) & (ord2(p) - 1) == 0]
    assert inv == [3, 5, 17, 257, 641], inv
    print("[val] rung inventory p<=3000 =", inv, "OK", flush=True)
    # validation 2: S_1536 pool + floors vs CAVEAT L4
    s1536 = [p for p in sieve(3000)[1:] if 1536 % ord2(p) == 0]
    sf = stratum_floor(s1536, "S1536")
    assert len(s1536) == 12 and sf["D"] == 384, (s1536, sf["D"])
    assert sf["sum_inv_d"] == "563/384", sf["sum_inv_d"]
    assert sf["max_forced_kill"] == "371/384" and sf["floor_bare"] == "13/384", sf
    print(f"[val] S1536={s1536} D=384 kill=371/384 floor=13/384 "
          f"boosted(forcing)={sf['floor_boosted_forcing']:.4f} "
          f"boosted(all)={sf['floor_boosted_all']:.4f} OK", flush=True)
    res["strata_S1536"] = sf
    # exact all-primes ladder P = 3..19
    for P in [3, 5, 7, 11, 13, 17, 19]:
        S = [p for p in sieve(P)[1:]]
        res[f"P{P}"] = exact_level(S, f"P{P}")
    # exact rung ladder to 257 (native D)
    for i, S in enumerate([[3], [3, 5], [3, 5, 17], [3, 5, 17, 257]], 1):
        res[f"R{i}"] = exact_level(S, f"R{i}")
    # anchor asserts on banked values
    r2 = res["R2"]; h = dict((s, c) for s, c in r2["hist"])
    minj = min(s for s, c in r2["hist"])
    assert Fraction(minj, r2["D"]**2) * Fraction(*r2["boost"]) == Fraction(15, 32)
    r4 = res["R4"]; hh = sorted(r4["hist"])[:3]
    assert hh == [[16, 1], [31, 16], [32, 240]], hh
    assert Fraction(16, 256) * Fraction(*r4["boost"]) == Fraction(65535, 524288)
    print("[val] {3,5} min J = 15/32 OK; Fermat head (16,1),(31,16),(32,240), "
          "min J = 65535/524288 OK", flush=True)
    # stratum floors for every pool of the ladders
    strata = {}
    for P in [3, 5, 7, 11, 13, 17, 19, 23, 29, 43]:
        S = [p for p in sieve(P)[1:]]
        strata[f"P{P}"] = stratum_floor(S, f"P{P}")
    strata["R5"] = stratum_floor([3, 5, 17, 257, 641], "R5")
    with open(os.path.join(OUT, "strata.json"), "w") as f:
        json.dump(strata, f, indent=1)
    print("[fast] all done", flush=True)

def stage_rung5():
    exact_level([3, 5, 17, 257, 641], "R5")

def stage_mc23():
    S = [p for p in sieve(23)[1:]]
    mc_level(S, 100000, 20260721, "P23_plain")
    mc_level(S, 3000, 20260722, "P23_c255", cond={3: 0, 5: 0, 17: 0})
    mc_level(S, 2000, 20260723, "P23_call",
             cond={p: 0 for p in S if ord2(p) % 2 == 0})

def stage_mc29():
    S = [p for p in sieve(29)[1:]]
    mc_level(S, 3000, 20260724, "P29_plain")
    mc_level(S, 1200, 20260725, "P29_c255", cond={3: 0, 5: 0, 17: 0})
    mc_level(S, 800, 20260726, "P29_call",
             cond={p: 0 for p in S if ord2(p) % 2 == 0})

def stage_mc43():
    S = [p for p in sieve(43)[1:]]
    mc_level(S, 3000, 20260727, "P43_plain")
    mc_level(S, 1500, 20260728, "P43_c15", cond={3: 0, 5: 0})
    mc_level(S, 1500, 20260729, "P43_c255", cond={3: 0, 5: 0, 17: 0})
    mc_level(S, 800, 20260730, "P43_call",
             cond={p: 0 for p in S if ord2(p) % 2 == 0})
    # MC validation against exact P19
    mc_level([p for p in sieve(19)[1:]], 2000, 20260731, "P19_mcval")

if __name__ == "__main__":
    stage = sys.argv[1]
    {"fast": stage_fast, "rung5": stage_rung5, "mc23": stage_mc23,
     "mc29": stage_mc29, "mc43": stage_mc43}[stage]()
