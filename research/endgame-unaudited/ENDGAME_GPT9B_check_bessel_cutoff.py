#!/usr/bin/env python3
"""Exact-rational certificate for ENDGAME_GPT9B_BESSEL_CUTOFF.md.

This verifies only finite rational inequalities.  It is a certificate for the
analytic proof in the manuscript, not a numerical substitute for that proof.
"""

from fractions import Fraction as F


alpha0 = F(28_377, 100_000)
rho0 = F(753_352_507, 1_000_000_000)
s = F(12, 5)

# rho0 is a strict fixed lower threshold below sqrt(2*alpha0).
assert rho0 * rho0 < 2 * alpha0
rho_square_gap = 2 * alpha0 - rho0 * rho0
assert rho_square_gap == F(196_814_951, 1_000_000_000_000_000_000)

# I_0(s) = sum_{k>=0} x^k/(k!)^2 with x=s^2/4.  Sum through
# k=12 and dominate the tail from k=13 by a geometric series.  For
# k>=15, t_{k+1}/t_k = x/(k+1)^2 <= x/16^2.
x = s * s / 4
term = F(1)
i0_partial = F(1)
for k in range(1, 15):
    term *= x / (k * k)
    i0_partial += term
t15 = term * x / (15 * 15)
tail_ratio = x / (16 * 16)
i0_upper = i0_partial + t15 / (1 - tail_ratio)
i0_simple_upper = F(3_049_256_658, 1_000_000_000)
assert i0_upper < i0_simple_upper

# exp(s*rho0) is larger than its degree-20 Taylor polynomial because
# every omitted term is positive.  The latter already exceeds 6.098519.
y = s * rho0
term = F(1)
exp_lower = F(1)
for k in range(1, 21):
    term *= y / k
    exp_lower += term
exp_simple_lower = F(6_098_519, 1_000_000)
assert exp_lower > exp_simple_lower

# Therefore exp(s*rho0) > 6.098519 > 2 I_0(s), equivalently
# s*rho0 - log I_0(s) > log 2.
assert exp_simple_lower > 2 * i0_simple_upper
assert exp_lower > 2 * i0_upper

print("PASS: rho0^2 < 2 alpha0 with exact gap", rho_square_gap)
print("PASS: rigorous I0(12/5) upper bound is below 3049256658/1000000000")
print("PASS: degree-20 exp((12/5)rho0) lower bound exceeds 6098519/1000000")
print("PASS: I(rho0) > log 2; alpha0 = 28377/100000 is certified")
