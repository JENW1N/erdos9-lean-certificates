#!/usr/bin/env python3
"""Independent check of PARABOLIC_CARRY_COUNTEREXAMPLE.md.

Part 1: small analog (F=2^6, M=7): brute force over ALL ordered pairs (i,j),
i-j odd, tally m(i,j) mod 2^M for every odd target; compare against the
per-j-solve method. Confirms the counting structure on the FULL object.

Part 2: full size (F=2^20, M=21): for each j solve for i mod 2^20 ONLY
(mod-F solve, different path than the author's mod-2^21 solve), take the
unique physical i in [0,F), forward-evaluate m(i,j) mod 2^21 directly,
tally targets 1 and 1+F.
"""

def m_val(i, j, Kc, mod):
    num = (j - i) % mod
    den = ((1 + Kc * i) * (1 + Kc * j)) % mod
    return num * pow(den, -1, mod) % mod

# ---------- Part 1: small analog, full brute force ----------
Kc = 8
Fs = 1 << 6
Ms = 7
mods = 1 << Ms
from collections import Counter
brute = Counter()
for i in range(Fs):
    for j in range(Fs):
        if (i - j) & 1:
            brute[m_val(i, j, Kc, mods)] += 1

# solve method at small size
solve = Counter()
for j in range(Fs):
    # solve i mod Fs for m == y0 mod Fs, y0 odd, then forward evaluate mod 2^Ms
    for y0 in range(1, Fs, 2):
        num = ((1 - Kc * y0) * j - y0) % Fs
        den = (1 + Kc * y0 + Kc * Kc * y0 * j) % Fs
        assert den & 1
        i = num * pow(den, -1, Fs) % Fs
        t = m_val(i, j, Kc, mods)
        assert t % Fs == y0
        assert (i - j) & 1
        solve[t] += 1

assert brute == solve, "small-analog brute force disagrees with solve method"
assert sum(brute.values()) == Fs * Fs // 2
assert all((t & 1) for t in brute)
print("part1 OK: small analog brute force == solve method; chart size", sum(brute.values()))
print("part1 small-analog counts for lifts of 1 mod F:", brute[1], brute[1 + Fs])

# ---------- Part 2: full size, independent path ----------
F = 1 << 20
M = 21
MOD = 1 << M
c1 = 0
c1F = 0
other = 0
for j in range(F):
    # solve mod F only: i s.t. j - i == 1*(1+8i)(1+8j) mod F
    num = ((1 - 8) * j - 1) % F
    den = (1 + 8 + 64 * j) % F
    i = num * pow(den, -1, F) % F        # unique physical source index
    assert (i - j) & 1
    t = m_val(i, j, 8, MOD)              # forward evaluation mod 2^21
    if t == 1:
        c1 += 1
    elif t == 1 + F:
        c1F += 1
    else:
        other += 1

print("part2: mu21(1) =", c1, " mu21(1+F) =", c1F, " other =", other)
assert other == 0
assert c1 + c1F == F
mean = (F * F // 2) // (1 << (M - 1))
print("mean =", mean, " discrepancy(1+F) =", c1F - mean, " carry_sum =", c1 - c1F)
