import Mathlib.Tactic

/-!
# Agent 4: translated centered conic and trace-row algebra

Algebraic certificates for the nonzero endpoint translation
`m(a,d)-m(c,e)=delta`, its upper-trace row, and the exact intersection
of two rows issued from a common source edge.
-/

namespace Agent4TranslatedConic

/-- Centering the two odd endpoint products, with the translated numerator
retained, gives the inhomogeneous diagonal conic. -/
theorem translatedCenteredIdentity (a c d e s delta : ℚ)
    (hdelta :
      d * c * (c + s * e) - e * a * (a + s * d) =
        delta * (a * (a + s * d) * c * (c + s * e))) :
    let x := a + s * d / 2
    let y := c + s * e / 2
    d * y ^ 2 - e * x ^ 2 =
      s ^ 2 * d * e * (e - d) / 4 +
        delta * (a * (a + s * d) * c * (c + s * e)) := by
  dsimp
  linear_combination hdelta

/-- The square-root coordinates turn the translated centered conic into
the product `4*d*U*V`. -/
theorem translatedUVProduct
    (x y d e theta A : ℚ) (htheta : d * theta ^ 2 = e)
    (hconic : d * y ^ 2 - e * x ^ 2 = A) :
    4 * d * ((y + theta * x) / 2) * ((y - theta * x) / 2) = A := by
  calc
    4 * d * ((y + theta * x) / 2) * ((y - theta * x) / 2) =
        d * y ^ 2 - (d * theta ^ 2) * x ^ 2 := by ring
    _ = d * y ^ 2 - e * x ^ 2 := by rw [htheta]
    _ = A := hconic

/-- The translated upper-endpoint numerator is linear in the gap shift
`q` after the upper displacement `h` is fixed. -/
theorem translatedUpperTraceNumerator (a b d h q K s : ℚ)
    (hab : b = a + s * d) :
    let f := b - K * h
    let e := d + 2 * K * q
    let c := f - s * e
    d * c * f - e * a * b =
      -2 * K *
        ((b ^ 2 - s * K * d * h) * q +
          d * h * ((a + b) / 2 - K * h / 2)) := by
  subst b
  dsimp
  ring

/-- The odd constant appearing after solving the trace row is exactly
the product of the three fixed endpoints `a*b*f`. -/
theorem translatedTraceRowConstant (a b d h K s : ℚ)
    (hab : b = a + s * d) :
    let E := b ^ 2 - s * K * d * h
    let G := d * h * ((a + b) / 2 - K * h / 2)
    let f := b - K * h
    (a - K * h) * E + 2 * s * K * G = a * b * f := by
  subst b
  dsimp
  ring

/-- If `E*q+G=lambda*z`, then clearing `q` from the lower endpoint gives
the row denominator used in the translated rho-map. -/
theorem translatedTraceLowerEndpoint
    (a b d h q z K s lambda : ℚ)
    (hab : b = a + s * d)
    (hrow : (b ^ 2 - s * K * d * h) * q +
        d * h * ((a + b) / 2 - K * h / 2) = lambda * z) :
    let E := b ^ 2 - s * K * d * h
    let c := a - K * h - 2 * s * K * q
    let f := b - K * h
    E * c = a * b * f - 2 * s * K * lambda * z := by
  subst b
  dsimp at hrow ⊢
  linear_combination -2 * s * K * hrow

/-- A translated trace row is a 2-adic isometry in its normalized odd
coordinate: its difference quotient has only odd factors. -/
theorem translatedTraceRowDifference
    (E C T z u : ℚ) (hCz : C - T * z ≠ 0)
    (hCu : C - T * u ≠ 0) (hC : C ≠ 0) :
    -E * z / (C * (C - T * z)) -
        (-E * u / (C * (C - T * u))) =
      -E * (z - u) / ((C - T * z) * (C - T * u)) := by
  field_simp
  ring

/-- Equality of two translated trace rows is one bilinear congruence after
denominators are cleared. -/
theorem translatedTracePairRow
    (Eh Ek Ch Ck T z u : ℚ) :
    Eh * z * Ck * (Ck - T * u) -
        Ek * u * Ch * (Ch - T * z) =
      Eh * Ck ^ 2 * z - Ek * Ch ^ 2 * u +
        T * (Ek * Ch - Eh * Ck) * z * u := by
  ring

/-- For two rows from one source edge, the mixed bilinear coefficient
factors by the upper displacement difference. -/
theorem translatedTraceMixedCoefficient
    (a d h k K s : ℚ) :
    let b := a + s * d
    let Eh := b ^ 2 - s * K * d * h
    let Ek := b ^ 2 - s * K * d * k
    let Ch := a * b * (b - K * h)
    let Ck := a * b * (b - K * k)
    Ek * Ch - Eh * Ck = -K * a ^ 2 * b ^ 2 * (h - k) := by
  dsimp
  ring

/-- Exact factorization of the difference of the two leading row slopes.
The last factor is twice an odd integer when `s,K` are multiples of eight
and `a` is odd. -/
theorem translatedTraceLeadingSlopeNumerator
    (a d h k K s : ℚ) :
    let b := a + s * d
    let Eh := b ^ 2 - s * K * d * h
    let Ek := b ^ 2 - s * K * d * k
    let Ch := a * b * (b - K * h)
    let Ck := a * b * (b - K * k)
    let R :=
      K ^ 2 * s * d * h * k - K * s ^ 2 * d ^ 2 * (h + k) -
      2 * K * s * a * d * (h + k) - K * a ^ 2 * (h + k) +
      s ^ 3 * d ^ 3 + 4 * s ^ 2 * a * d ^ 2 +
      5 * s * a ^ 2 * d + 2 * a ^ 3
    Eh * Ck ^ 2 - Ek * Ch ^ 2 =
      K * a ^ 2 * b ^ 2 * (h - k) * R := by
  dsimp
  ring

/-- After writing `s=8*s0` and `K=8*K0`, half of the residual in the
leading-slope factorization is odd for odd `a`. -/
theorem translatedTraceLeadingSlopeHalfOdd
    (a d h k K0 s0 : ℤ) (ha : Odd a) :
    Odd
      (256 * K0 ^ 2 * s0 * d * h * k -
        256 * K0 * s0 ^ 2 * d ^ 2 * (h + k) -
        64 * K0 * s0 * a * d * (h + k) -
        4 * K0 * a ^ 2 * (h + k) +
        256 * s0 ^ 3 * d ^ 3 + 128 * s0 ^ 2 * a * d ^ 2 +
        20 * s0 * a ^ 2 * d + a ^ 3) := by
  have ha3 : Odd (a ^ 3) := ha.pow
  have heven : Even
      (256 * K0 ^ 2 * s0 * d * h * k -
        256 * K0 * s0 ^ 2 * d ^ 2 * (h + k) -
        64 * K0 * s0 * a * d * (h + k) -
        4 * K0 * a ^ 2 * (h + k) +
        256 * s0 ^ 3 * d ^ 3 + 128 * s0 ^ 2 * a * d ^ 2 +
        20 * s0 * a ^ 2 * d) := by
    apply even_iff_two_dvd.mpr
    refine ⟨
      128 * K0 ^ 2 * s0 * d * h * k -
        128 * K0 * s0 ^ 2 * d ^ 2 * (h + k) -
        32 * K0 * s0 * a * d * (h + k) -
        2 * K0 * a ^ 2 * (h + k) +
        128 * s0 ^ 3 * d ^ 3 + 64 * s0 ^ 2 * a * d ^ 2 +
        10 * s0 * a ^ 2 * d, by ring⟩
  simpa only [sub_eq_add_neg, add_assoc] using heven.add_odd ha3

/-- The determinant of the bilinear pair-row form is an odd product when
all four row constants are odd. -/
theorem translatedTracePairDeterminant
    (Eh Ek Ch Ck T : ℚ) :
    (Eh * Ck ^ 2) * (-Ek * Ch ^ 2) -
        (T * (Ek * Ch - Eh * Ck)) * 0 =
      -Eh * Ek * Ch ^ 2 * Ck ^ 2 := by
  ring

/-- The exterior phases in the two refined conditional bands collapse
to the phase with exponent k*R. -/
theorem conditionalCrossBandPhaseExponent (k u R : ℤ) :
    -(k * u) + k * (u + R) = k * R := by
  ring

/-- After odd-residue orthogonality pairs bands a and a+R, the two
diagonal terms and two cross terms form one square with coefficient
1/(4R). -/
theorem conditionalCrossBandPairedCoefficient
    (phase x y R : ℚ) (hR : R ≠ 0) :
    phase / (4 * R ^ 2) *
        (R * (x ^ 2 + y ^ 2 - 2 * x * y)) =
      phase / (4 * R) * (x - y) ^ 2 := by
  field_simp [hR]
  ring

#print axioms translatedCenteredIdentity
#print axioms translatedUVProduct
#print axioms translatedUpperTraceNumerator
#print axioms translatedTraceRowConstant
#print axioms translatedTraceLowerEndpoint
#print axioms translatedTraceRowDifference
#print axioms translatedTracePairRow
#print axioms translatedTraceMixedCoefficient
#print axioms translatedTraceLeadingSlopeNumerator
#print axioms translatedTraceLeadingSlopeHalfOdd
#print axioms translatedTracePairDeterminant
#print axioms conditionalCrossBandPhaseExponent
#print axioms conditionalCrossBandPairedCoefficient

end Agent4TranslatedConic
