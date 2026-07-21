#!/usr/bin/env python3
"""Exact rational certificate for ENDGAME_GPT9B_JOINT_CUTOFF.md."""

from fractions import Fraction as F


alpha0 = F(18_167, 100_000)
rho0 = F(6_027_769, 10_000_000)
s0 = F(153, 100)

gap = 2 * alpha0 - rho0 * rho0
assert gap == F(882_639, 100_000_000_000_000)
assert gap > 0

# I_0(s0)=sum x^k/(k!)^2.  Sum k=0..10; from t_11 onward
# each subsequent ratio is at most x/12^2.
x = s0 * s0 / 4
term = F(1)
i0_partial = F(1)
for k in range(1, 11):
    term *= x / (k * k)
    i0_partial += term
t11 = term * x / (11 * 11)
i0_upper = i0_partial + t11 / (1 - x / (12 * 12))
i0_simple_upper = F(167_662_314, 100_000_000)
assert i0_upper < i0_simple_upper

# Positive degree-13 Taylor lower bound for exp(s0*rho0).
y = s0 * rho0
term = F(1)
exp_lower = F(1)
for k in range(1, 14):
    term *= y / k
    exp_lower += term
exp_simple_lower = F(25_149_392, 10_000_000)
assert exp_lower > exp_simple_lower

# exp(s0*rho0) > (3/2) I_0(s0).
assert exp_simple_lower - F(3, 2) * i0_simple_upper == F(449, 100_000_000)
assert exp_lower > F(3, 2) * i0_upper

print("PASS: 2 alpha0-rho0^2 =", gap)
print("PASS: I0(153/100) < 167662314/100000000")
print("PASS: exp((153/100)rho0) > 25149392/10000000")
print("PASS: I(rho0)>log(3/2) at alpha0=18167/100000")
