#!/usr/bin/env python3
"""Exact rational certificate for ENDGAME_CODEX_ROOT_SHARP_CUTOFF.md."""

from fractions import Fraction as F
from math import factorial


alpha = F(181669, 10**6)
rho = F(6027752, 10**7)
s = F(1527, 1000)

rho_gap = 2 * alpha - rho * rho
assert rho_gap == F(91039, 1562500000000)
assert rho_gap > 0
print(f"PASS: 2 alpha-rho^2 = {rho_gap}")

z = s * s / 4
terms = [z**k / F(factorial(k) ** 2) for k in range(5)]
i0_upper = sum(terms[:4], F(0)) + terms[4] / (1 - z / 25)
i0_target = F(669437, 400000)
assert i0_upper < i0_target
print(f"PASS: geometric I0 upper bound < {i0_target}")

y = s * rho
assert y == F(1150547163, 1250000000)
exp_lower = sum((y**k) / F(factorial(k)) for k in range(11))
exp_target = F(2510389, 1000000)
assert exp_lower > exp_target
print(f"PASS: degree-10 exponential lower bound > {exp_target}")

rate_gap = exp_target - F(3, 2) * i0_target
assert rate_gap == F(1, 4000000)
assert rate_gap > 0
print(f"PASS: endpoint gap = {rate_gap}")
print("ENDGAME_CODEX_ROOT_check_sharp_cutoff: ALL EXACT CHECKS PASS")
