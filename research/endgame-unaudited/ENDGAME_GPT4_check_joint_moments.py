#!/usr/bin/env python3
"""Numerical checks for ENDGAME_GPT4_JOINT_MOMENTS.md.

Numerics only verify the entropy endpoint and the leading sparse-support
constant.  All mathematical claims in the manuscript are proved separately.
"""

import math
import random


def carry_free_fourth_moment_checks() -> None:
    """Independent pair-sum and pair-difference hashes at small m."""
    rng = random.Random(20260721)
    for m in range(2, 7):
        size = 1 << m
        coeff = [rng.randrange(-3, 4) for _ in range(size)]
        sum_hash: dict[int, int] = {}
        diff_hash: dict[int, int] = {}
        for x in range(size):
            for y in range(size):
                sum_key = 0
                diff_key = 0
                power = 1
                for a in range(m):
                    xb = (x >> a) & 1
                    yb = (y >> a) & 1
                    sum_key += (xb + yb) * power
                    diff_key += (xb - yb + 1) * power
                    power *= 3
                weight = coeff[x] * coeff[y]
                sum_hash[sum_key] = sum_hash.get(sum_key, 0) + weight
                diff_hash[diff_key] = diff_hash.get(diff_key, 0) + weight
        via_sums = sum(value * value for value in sum_hash.values())
        via_differences = sum(value * value for value in diff_hash.values())
        assert via_sums == via_differences
        constant_moment = 6**m
        constant_from_profiles = sum(
            count * count
            for count in (
                sum(
                    1
                    for x in range(size)
                    for y in range(size)
                    if sum(
                        ((((x >> a) & 1) + ((y >> a) & 1)) * (3**a))
                        for a in range(m)
                    )
                    == key
                )
                for key in range(3**m)
            )
        )
        assert constant_from_profiles == constant_moment
        print(
            f"m={m}: random E4 hashes agree ({via_sums}); "
            f"constant moment={constant_moment}=6^m"
        )


def entropy(rho: float) -> float:
    return -rho * math.log(rho) - (1.0 - rho) * math.log(1.0 - rho)


carry_free_fourth_moment_checks()

lo, hi = 1.0 / 3.0, 1.0 - 1e-15
for _ in range(200):
    mid = (lo + hi) / 2.0
    if entropy(mid) - mid * math.log(2.0) > 0.0:
        lo = mid
    else:
        hi = mid

rho0 = (lo + hi) / 2.0
print(f"rho0={rho0:.15f}")
print(f"H(rho0)-rho0*log(2)={entropy(rho0)-rho0*math.log(2.0):.3e}")
derivative = math.log((1.0 - rho0) / (2.0 * rho0))
print(f"f'(rho0)={derivative:.15f}")
print(f"high-support inward constant 2/abs(f')={2.0/abs(derivative):.15f}")

for a_const in (3.5, 3.9, 4.0, 4.1):
    # The ratio below tends to A/2.  Closure by the audited band tail
    # exp(-(2+o(1))*sqrt(m)/log(m)) therefore has endpoint A=4.
    print(f"A={a_const:.1f}: predicted limit A/2={a_const/2.0:.8f}")
    for exponent in (18, 50, 100, 200):
        m = 10**exponent
        logm = math.log(m)
        k = a_const * math.sqrt(m) / (logm * logm)
        defect = k * math.log(math.e * m / (2.0 * k))
        scale = math.sqrt(m) / logm
        print(
            f"A={a_const:.1f} m=1e{exponent}: "
            f"defect/(sqrt(m)/log(m))={defect/scale:.8f}"
        )
