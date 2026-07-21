#!/usr/bin/env python3
"""Finite checks for the GPT-10B top-bit completion identities.

These numerical checks corroborate constants and signs only.  The manuscript
contains the proofs.
"""

from __future__ import annotations

import cmath
import math
import random


def e(x: float) -> complex:
    return cmath.exp(2j * math.pi * x)


def bit(n: int, j: int) -> int:
    return (n >> j) & 1


def walsh(n: int, positions: tuple[int, ...]) -> int:
    return -1 if sum(bit(n, j) for j in positions) % 2 else 1


def close(x: complex | float, y: complex | float, scale: float = 1.0) -> None:
    tol = 3e-8 * max(scale, 1.0, abs(x), abs(y))
    if abs(x - y) > tol:
        raise AssertionError(f"mismatch: {x!r} != {y!r}; tolerance={tol}")


def run_case(q: int, seed: int) -> int:
    rng = random.Random(seed)
    t = q.bit_length() - 2
    assert q == 2 ** (t + 1)
    mhalf = q // 2
    length = 3 * q + 5
    coeff = [complex(rng.randint(-4, 4), rng.randint(-4, 4)) for _ in range(length)]
    beta = rng.uniform(-0.17, 0.17)

    def poly(theta: float, positions: tuple[int, ...] = ()) -> complex:
        return sum(c * walsh(n, positions) * e(n * theta) for n, c in enumerate(coeff))

    packets = []
    for v in range(q):
        packets.append(
            sum(coeff[n] * e(n * beta) for n in range(v, length, q))
        )
    plus = [packets[u] + packets[u + mhalf] for u in range(mhalf)]
    minus = [packets[u] - packets[u + mhalf] for u in range(mhalf)]

    assertions = 0
    lower_positions = list(range(max(0, t)))
    for j in lower_positions:
        positions = (j, t)
        shell = sum(
            abs(poly(beta + a / q, positions)) ** 2
            for a in range(1, q, 2)
        )
        plus_energy = mhalf * sum(abs(z) ** 2 for z in plus)
        half_grid = sum(abs(poly(beta + b / mhalf)) ** 2 for b in range(mhalf))
        close(shell, plus_energy, scale=length**2)
        close(shell, half_grid, scale=length**2)
        assertions += 2

        # The native mixed shell.  h is even, as in the Erdos-9 labels.
        h = 2 * rng.randint(-q, q)
        mixed = sum(
            e(h * (beta + a / q))
            * poly(beta + a / q, positions)
            * poly(beta + a / q).conjugate()
            for a in range(1, q, 2)
        )

        def minus_antiperiodic(v: int) -> complex:
            v %= q
            if v < mhalf:
                return minus[v]
            return -minus[v - mhalf]

        rhs = mhalf * e(h * beta) * sum(
            walsh(u, (j,))
            * plus[u]
            * minus_antiperiodic(u + h).conjugate()
            for u in range(mhalf)
        )
        close(mixed, rhs, scale=length**2)
        assertions += 1

    # Cross-Gram identity for two arbitrary lower Walsh supports.
    candidates: list[tuple[int, ...]] = [()]
    candidates.extend((j,) for j in lower_positions)
    if len(lower_positions) >= 2:
        candidates.append((lower_positions[0], lower_positions[-1]))
    for lower_a in candidates:
        for lower_b in candidates:
            ja = tuple(sorted(lower_a + (t,)))
            jb = tuple(sorted(lower_b + (t,)))
            lhs = sum(
                poly(beta + a / q, ja)
                * poly(beta + a / q, jb).conjugate()
                for a in range(1, q, 2)
            )
            symmetric_difference = tuple(sorted(set(lower_a) ^ set(lower_b)))
            rhs = mhalf * sum(
                walsh(u, symmetric_difference) * abs(plus[u]) ** 2
                for u in range(mhalf)
            )
            close(lhs, rhs, scale=length**2)
            assertions += 1

    return assertions


def main() -> None:
    total = 0
    for q in (8, 16, 32, 64):
        for seed in range(7):
            total += run_case(q, 10_000 * q + seed)
    print(
        "PASS: top-bit completion flip, half-modulus descent, mixed covariance, "
        f"and cross-Gram identities ({total} assertions)"
    )


if __name__ == "__main__":
    main()
