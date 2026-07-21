#!/usr/bin/env python3
"""Exact-fraction certificate for ENDGAME_GPTCB_C4_SHARPENING.md."""

from fractions import Fraction as F


alpha0 = F(18166889563441, 10**14)
rho0 = F(60277507518876, 10**14)
s0 = F(152715676124304, 10**14)

# Strict inclusion of the fixed rho event.
square_gap = 2 * alpha0 - rho0 * rho0
assert square_gap == F(2955406481039, 625000000000000000000000000)
assert square_gap > 0
onset_m = 211476832039793
assert F(1, onset_m) < square_gap
assert F(1, onset_m - 1) >= square_gap

# I_0(s0): sum k=0..8, then dominate t_9+t_10+... geometrically.
x = s0 * s0 / 4
term = F(1)
i0_partial = F(1)
for k in range(1, 9):
    term *= x / (k * k)
    i0_partial += term
t9 = term * x / (9 * 9)
tail_ratio = x / (10 * 10)
i0_upper = i0_partial + t9 / (1 - tail_ratio)
i0_simple_upper = F(1673750511250158, 10**15)
assert i0_upper < i0_simple_upper

# exp(s0*rho0): the positive degree-fifteen partial sum is a lower bound.
y = s0 * rho0
term = F(1)
exp_lower = F(1)
for k in range(1, 16):
    term *= y / k
    exp_lower += term
exp_simple_lower = F(2510625766875247, 10**15)
assert exp_lower > exp_simple_lower

# exp(s*rho) > (3/2) I_0(s), with an explicit simple-rational gap.
comparison_gap = exp_simple_lower - F(3, 2) * i0_simple_upper
assert comparison_gap == F(1, 10**14)
assert comparison_gap > 0

print("PASS: 2 alpha0-rho0^2 =", square_gap)
print("PASS: fixed-rho event inclusion holds for every m >=", onset_m)
print("PASS: I0(s0) upper bound is below 1673750511250158/10^15")
print("PASS: degree-15 exp(s0*rho0) lower bound exceeds 2510625766875247/10^15")
print("PASS: I(rho0)>log(3/2); alpha0=18166889563441/10^14 certified")
