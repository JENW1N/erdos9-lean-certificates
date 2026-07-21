#!/usr/bin/env python3
"""Exact/numerical checks for ENDGAME_GPT8_ROUTE_C.md.

All theorem proofs are in the manuscript.  This script only verifies the finite
rational certificate, small-dimensional energy identities, and quoted decimals.
"""

from fractions import Fraction as F
from itertools import product
from math import comb, exp, log


def bessel_certificate() -> None:
    alpha = F(91, 500)
    rho = F(6033, 10000)
    s = F(153, 100)
    gap = 2 * alpha - rho * rho
    assert gap == F(2911, 100000000) and gap > 0

    x = s * s / 4
    terms = [F(1)]
    for k in range(1, 5):
        terms.append(terms[-1] * x / (k * k))
    # Sum k=0..3, then dominate t_4+t_5+... geometrically.  For
    # k>=4, t_{k+1}/t_k=x/(k+1)^2 <= x/25.
    i0_upper = sum(terms[:4], F(0)) + terms[4] / (1 - x / 25)
    assert i0_upper < F(1677, 1000)

    y = s * rho
    exp_terms = [F(1)]
    for k in range(1, 7):
        exp_terms.append(exp_terms[-1] * y / k)
    exp_lower = sum(exp_terms, F(0))
    assert exp_lower > F(629, 250)
    assert F(629, 250) > F(3, 2) * F(1677, 1000)
    print("PASS exact Bessel certificate at alpha=91/500")


def energy_checks() -> None:
    # C_k = binom(2k,k)/2^k and the k=2 moment is cheapest among
    # integer k>=2 under the coefficient-blind tensor inequality.
    constants = []
    for k in range(2, 11):
        ck = F(comb(2 * k, k), 2**k)
        constants.append((k, ck, log(float(ck)) / (2 * (k - 1))))
        assert ck >= F(3, 2) ** (k - 1)
    assert constants[0][1] == F(3, 2)

    # Direct verification of E_4=sum_epsilon |C_epsilon|^2 and
    # E_4 <= (3/2)^m (sum |a_x|^2)^2 for deterministic test fields.
    for m in range(1, 6):
        cube = list(product((0, 1), repeat=m))
        fields = [
            {x: 1 for x in cube},
            {x: (-1) ** sum(x) for x in cube},
            {x: (1 + sum((j + 1) * bit for j, bit in enumerate(x))) for x in cube},
        ]
        for a in fields:
            energy = F(0)
            for eps in product((-1, 0, 1), repeat=m):
                corr = 0
                for x in cube:
                    y = tuple(x[j] + eps[j] for j in range(m))
                    if all(bit in (0, 1) for bit in y):
                        corr += a[y] * a[x]
                energy += corr * corr
            l2 = sum(v * v for v in a.values())
            assert energy <= F(3, 2) ** m * l2 * l2
            if all(v == 1 for v in a.values()):
                assert energy == 6**m
    print("PASS carry-free fourth-energy identity and tensor bound, m<=5")

    # Entropy root H(rho)=rho log 2, used only for the displayed decimal.
    lo, hi = 0.7, 0.9
    for _ in range(100):
        mid = (lo + hi) / 2
        entropy = -mid * log(mid) - (1 - mid) * log(1 - mid)
        if entropy - mid * log(2) > 0:
            lo = mid
        else:
            hi = mid
    rho_star = (lo + hi) / 2
    assert abs(rho_star - 0.7729078047806518) < 1e-14
    print(f"PASS entropy root rho_*={rho_star:.15f}")


if __name__ == "__main__":
    bessel_certificate()
    energy_checks()

