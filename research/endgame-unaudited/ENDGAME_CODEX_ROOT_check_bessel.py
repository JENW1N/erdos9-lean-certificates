#!/usr/bin/env python3
"""Exact-rational certificate for ENDGAME_CODEX_ROOT_BESSEL_SHARPENING.md.

The analytic proof is in the manuscript.  This script verifies only the
finite rational comparisons used there; it performs no floating-point work.
"""

from fractions import Fraction as F


alpha0 = F(567_541, 2_000_000)
rho0 = F(301_341, 400_000)
s0 = F(23_973, 10_000)

# The fixed rho threshold lies strictly below sqrt(2 alpha0).
square_gap = 2 * alpha0 - rho0 * rho0
assert square_gap == F(161_719, 160_000_000_000)
assert square_gap > 0

# I_0(s0)=sum_{k>=0} x^k/(k!)^2, x=s0^2/4.  Sum through k=12.
# Starting with t_13, all successive ratios are at most x/14^2.
x = s0 * s0 / 4
term = F(1)
i0_partial = F(1)
for k in range(1, 13):
    term *= x / (k * k)
    i0_partial += term
t13 = term * x / (13 * 13)
tail_ratio = x / (14 * 14)
i0_upper = i0_partial + t13 / (1 - tail_ratio)

# A single rational separates the I_0 upper bound from half the exponential
# lower bound.
separator = F(152_153, 50_000)
assert i0_upper < separator

# Every omitted exponential-series term is positive.
y = s0 * rho0
term = F(1)
exp_lower = F(1)
for k in range(1, 19):
    term *= y / k
    exp_lower += term
assert exp_lower > 2 * separator
assert exp_lower > 2 * i0_upper

print("PASS: 2 alpha0-rho0^2 =", square_gap)
print("PASS: I0(s0) upper bound < 152153/50000")
print("PASS: degree-18 exp(s0*rho0) lower bound > 152153/25000")
print("PASS: I(rho0)>log(2) at alpha0=567541/2000000")
