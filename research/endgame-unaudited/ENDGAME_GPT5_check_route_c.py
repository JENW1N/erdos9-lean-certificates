#!/usr/bin/env python3
"""Exact arithmetic checks for ENDGAME_GPT5_ROUTE_C.md.

The script checks the finite Bessel certificate and small-dimensional forms of
the carry-free fourth-moment/class identity.  The manuscript contains the
general proofs and the analytic limit arguments.
"""

from fractions import Fraction
from itertools import product
from math import factorial


def check(name: str, condition: bool) -> None:
    if not condition:
        raise AssertionError(name)
    print(f"PASS: {name}")


beta = Fraction(91, 500)
rho = Fraction(6033, 10000)
s = Fraction(3, 2)

check("rho^2 < 2 beta", rho * rho < 2 * beta)
check(
    "exact rho gap is 2911/10^8",
    2 * beta - rho * rho == Fraction(2911, 100_000_000),
)

y = rho * s
exp_lower = sum(y**j / factorial(j) for j in range(6))
check("5th exponential partial sum > 1581/640", exp_lower > Fraction(1581, 640))

z = s * s / 4
i0_terms = [Fraction(1)]
for k in range(1, 3):
    i0_terms.append(i0_terms[-1] * z / (k * k))
i0_upper = sum(i0_terms) + i0_terms[2] / 15
check("I0 geometric upper bound = 527/320", i0_upper == Fraction(527, 320))

check("certificate endpoints match", Fraction(1581, 640) == Fraction(3, 2) * i0_upper)

for m in range(1, 5):
    cube = list(product((0, 1), repeat=m))
    weights = {x: 1 + sum((j + 1) * bit for j, bit in enumerate(x)) for x in cube}

    classes: dict[tuple[int, ...], int] = {}
    for x, y_vec in product(cube, repeat=2):
        u = tuple(x[j] + y_vec[j] for j in range(m))
        classes[u] = classes.get(u, 0) + weights[x] * weights[y_vec]
    class_energy = sum(value * value for value in classes.values())

    direct_energy = 0
    profile_count = 0
    for x1, x2, x3, x4 in product(cube, repeat=4):
        if all(x1[j] + x2[j] == x3[j] + x4[j] for j in range(m)):
            profile_count += 1
            direct_energy += weights[x1] * weights[x2] * weights[x3] * weights[x4]

    check(f"six-profile enumeration m={m}", profile_count == 6**m)
    check(f"fourth-moment class identity m={m}", direct_energy == class_energy)

print("ALL CHECKS PASSED")
