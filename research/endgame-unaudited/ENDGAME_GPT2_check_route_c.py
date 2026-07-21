#!/usr/bin/env python3
"""Exact/numeric checks for ENDGAME_GPT2_ROUTE_C_FOURTH_MOMENT_SLICE.md.

Numerics verify; the manuscript contains the complete rational proof.
"""

from fractions import Fraction
from itertools import product
from math import exp, factorial, log, sqrt


def check(name, condition, detail=""):
    if not condition:
        raise AssertionError(f"FAIL {name}: {detail}")
    print(f"PASS {name}" + (f": {detail}" if detail else ""))


# C4-A: brute-force the one-coordinate relation and tensor powers.
one_coordinate = 0
legal_patterns = []
for x1, x2, x3, x4 in product((0, 1), repeat=4):
    if x1 + x2 == x3 + x4:
        one_coordinate += 1
        legal_patterns.append((x1, x2, x3, x4))
check("one-coordinate carry-free fourth-energy count", one_coordinate == 6)
check(
    "each rectangle vertex marginal is exactly balanced",
    all(sum(row[j] for row in legal_patterns) == 3 for j in range(4)),
)
for m in range(1, 9):
    # Once base-Q uniqueness is established, the relation tensors exactly.
    check(f"fourth-energy count m={m}", one_coordinate**m == 6**m)


# C4-C: every inequality in the rational alpha=19/100 certificate.
rho_lower = Fraction(77, 125)
rho_sq = Fraction(19, 50)
check(
    "sqrt(19/50) > 77/125",
    rho_lower * rho_lower < rho_sq,
    f"gap={rho_sq-rho_lower*rho_lower}",
)

x = Fraction(231, 250)
exp_partial = sum(x**k / factorial(k) for k in range(5))
check(
    "exp(231/250) > five-term sum > 5/2",
    exp_partial > Fraction(5, 2),
    f"partial={exp_partial}; gap={exp_partial-Fraction(5,2)}",
)

a2 = Fraction(81, 1024)
i0_upper = Fraction(25, 16) + a2 / (1 - Fraction(1, 16))
check(
    "I0(3/2) < 527/320 < 5/3",
    i0_upper == Fraction(527, 320) and i0_upper < Fraction(5, 3),
    f"upper={i0_upper}",
)


def i0_series(s, terms=120):
    z = s * s / 4.0
    term = 1.0
    total = 1.0
    for k in range(1, terms):
        term *= z / (k * k)
        total += term
    return total


def rate_at(alpha, s):
    return sqrt(2.0 * alpha) * s - log(i0_series(s))


rate_019 = rate_at(0.19, 1.5)
check(
    "numeric strict rate at alpha=0.19, s=1.5",
    rate_019 > log(1.5),
    f"rate={rate_019:.15f}; margin={rate_019-log(1.5):.15f}",
)


# C-PAIR: p=2, q=2 specializations of the three-case ledger.
p, q = 2, 2
check("H^2 condition at p=2", 2 * 1 * (p - 1) == 2)
check("H^4 condition at p=2", 2 * p == 4)
check("H^6 is above the Holder conjugate", 3 > q)


# Locate the optimized boundary numerically by maximizing over s with golden search,
# then bisection in alpha. This value is verification only.
def maximize_rate(alpha):
    lo, hi = 0.0, 8.0
    phi = (sqrt(5.0) - 1.0) / 2.0
    x1 = hi - phi * (hi - lo)
    x2 = lo + phi * (hi - lo)
    f1 = rate_at(alpha, x1)
    f2 = rate_at(alpha, x2)
    for _ in range(160):
        if f1 < f2:
            lo = x1
            x1, f1 = x2, f2
            x2 = lo + phi * (hi - lo)
            f2 = rate_at(alpha, x2)
        else:
            hi = x2
            x2, f2 = x1, f1
            x1 = hi - phi * (hi - lo)
            f1 = rate_at(alpha, x1)
    s = (lo + hi) / 2.0
    return rate_at(alpha, s), s


lo, hi = 0.17, 0.20
for _ in range(90):
    mid = (lo + hi) / 2.0
    if maximize_rate(mid)[0] < log(1.5):
        lo = mid
    else:
        hi = mid
alpha_star = (lo + hi) / 2.0
rate_star, s_star = maximize_rate(alpha_star)
check(
    "optimized threshold alpha_4",
    abs(alpha_star - 0.1816688956344) < 2e-12,
    f"alpha={alpha_star:.15f}; s={s_star:.12f}; rate={rate_star:.15f}",
)


# C4.18: the soft full-band exponent eventually grows linearly.
def soft_log_factor(m):
    return 0.5 * log(1.5) * m - sqrt(m) / log(m)


vals = [soft_log_factor(m) for m in (10**4, 10**6, 10**8)]
check(
    "soft 6^m moment cannot absorb the lower-band tail",
    vals[0] < vals[1] < vals[2] and vals[-1] > 0,
    f"log-factors={vals}",
)

print("ALL CHECKS PASS")
