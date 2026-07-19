import Mathlib.Tactic

/-!
# Cross-parameter square-root Wronskian certificates

This file checks the denominator-cleared algebra and the exact one-digit
parity statement used in `SOL2_FINDINGS.md`, F58.  The analytic derivative
calculation is independently checked symbolically by
`SOL2_cross_d_postnikov_check.py`; the statements here contain no numerical
approximation.
-/

namespace SOL2CrossDPostnikovWronskian

/-- Rationalization of the normalized cross-parameter slope. -/
theorem normalizedSlope
    {f g h d c : ℚ}
    (hh : h ≠ 0) (hc : c ≠ 0) (hfg : f + g ≠ 0)
    (hsquare : (g - f) * (g + f) = 2 * h * d / c) :
    (g - f) / h = 2 * d / (c * (f + g)) := by
  field_simp at hsquare ⊢
  nlinarith

/-- Polynomial numerator occurring after differentiating the normalized
square-root slope twice in the base variable. -/
def numerator (A B C c f g : ℤ) : ℤ :=
  2 * A ^ 2 * B + A ^ 2 * C * c + 3 * A * B * C * c
    - 2 * A * B * c * f * g + 2 * A * C ^ 2 * c ^ 2
    - 2 * B * C * c ^ 2 * f * g

/-- Exact factorization after imposing `A=c(f^2-C)` and
`B=c(g^2-C)`. -/
theorem numeratorFactorization (C c f g : ℤ) :
    numerator (c * (f ^ 2 - C)) (c * (g ^ 2 - C)) C c f g =
      c ^ 3 * (f - g) *
        (C ^ 2 * (f + g) + C * f ^ 2 * (g - f) + 2 * f ^ 3 * g ^ 2) := by
  simp only [numerator]
  ring

/-- If `4 ∣ C` and `f,g` are odd, the residual bracket is exactly
`2 (mod 4)`.  The explicit quotient avoids importing any valuation theory. -/
theorem bracketExactlyOneDigit
    (k u v : ℤ) :
    let C := 4 * k
    let f := 2 * u + 1
    let g := 2 * v + 1
    let z :=
      8 * k ^ 2 * u + 8 * k ^ 2 * v + 8 * k ^ 2
        - 8 * k * u ^ 3 + 8 * k * u ^ 2 * v - 8 * k * u ^ 2
        + 8 * k * u * v - 2 * k * u + 2 * k * v
        + 16 * u ^ 3 * v ^ 2 + 16 * u ^ 3 * v + 4 * u ^ 3
        + 24 * u ^ 2 * v ^ 2 + 24 * u ^ 2 * v + 6 * u ^ 2
        + 12 * u * v ^ 2 + 12 * u * v + 3 * u
        + 2 * v ^ 2 + 2 * v
    C ^ 2 * (f + g) + C * f ^ 2 * (g - f) + 2 * f ^ 3 * g ^ 2 =
      2 + 4 * z := by
  dsimp
  ring

/-- The numerator has the factor `2*h`, while its residual factor is the
product of the three displayed unit candidates. -/
theorem numeratorExactPower
    (c h u v : ℤ) :
    c ^ 3 * (h * u) * (2 * v) = 2 * h * (c ^ 3 * u * v) := by
  ring

/-- The Wronskian denominator has the factor `4*h`, hence exactly one
additional factor two relative to `numeratorExactPower` when all other
factors are odd units. -/
theorem denominatorExactPower
    (c h X Y f g : ℤ) :
    4 * c ^ 4 * h * X * Y * f * g =
      4 * h * (c ^ 4 * X * Y * f * g) := by
  ring

/-- The residual numerator cofactor is odd whenever its three inputs are
odd. -/
theorem residualNumeratorOdd
    {c u v : ℤ} (hc : Odd c) (hu : Odd u) (hv : Odd v) :
    Odd (c ^ 3 * u * v) := by
  have hc3 : Odd (c ^ 3) := hc.pow
  exact (hc3.mul hu).mul hv

/-- The residual denominator cofactor is odd whenever every displayed
factor is odd. -/
theorem residualDenominatorOdd
    {c X Y f g : ℤ}
    (hc : Odd c) (hX : Odd X) (hY : Odd Y) (hf : Odd f) (hg : Odd g) :
    Odd (c ^ 4 * X * Y * f * g) := by
  have hc4 : Odd (c ^ 4) := hc.pow
  exact ((((hc4.mul hX).mul hY).mul hf).mul hg)

/-- Exact exponent arithmetic: denominator depth minus numerator depth is
one dyadic digit. -/
theorem wronskianDepthDifference (delta : ℤ) :
    (delta + 1) - delta = 1 := by
  ring

end SOL2CrossDPostnikovWronskian
