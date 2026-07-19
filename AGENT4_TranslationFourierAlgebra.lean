import Mathlib.Tactic

/-!
# Agent 4: translation/Fourier row algebra

Exact algebraic certificates for the parity-normalized upper-endpoint row,
its physical target-coordinate Mobius map, and the two-row composition.
-/

namespace Agent4TranslationFourierAlgebra

/-- The translated numerator is linear in the compatible gap displacement. -/
theorem translatedUpperRowNumerator (a d h p K s : ℚ) :
    let b := a + s * d
    let f := b - K * h
    let e := d + 2 * K * p
    let c := f - s * e
    let E := b ^ 2 - s * K * d * h
    let G := d * h * ((a + b) / 2 - K * h / 2)
    d * c * f - e * a * b = -2 * K * (E * p + G) := by
  dsimp
  ring

/-- Exact valuation fixes `p` modulo `2*lambda`: advancing by that
modulus advances the odd quotient `z` by `2*E`. -/
theorem exactValuationPhysicalStep
    (E p₀ G lambda z₀ n : ℚ)
    (hrow : E * p₀ + G = lambda * z₀) :
    E * (p₀ + 2 * lambda * n) + G =
      lambda * (z₀ + 2 * E * n) := by
  linear_combination hrow

/-- The row denominator collapses to the product of the three physical
endpoints. -/
theorem rowDenominatorProduct (a d h K s : ℚ) :
    let b := a + s * d
    let f := b - K * h
    let E := b ^ 2 - s * K * d * h
    let G := d * h * ((a + b) / 2 - K * h / 2)
    (a - K * h) * E + 2 * s * K * G = a * b * f := by
  dsimp
  ring

/-- The odd row energy factor is the symmetric three-endpoint expression. -/
theorem rowEnergyThreeEndpoint (a b f s d K h : ℚ)
    (hb : b = a + s * d) (hf : f = b - K * h) :
    b ^ 2 - s * K * d * h = a * b + b * f - a * f := by
  subst b
  subst f
  ring

/-- Passing from the raw odd target `rho` to `(rho-1)/2` and from the
odd row parameter `z` to its physical coordinate `n` gives the stated
fractional-linear map. -/
theorem physicalTargetMobius
    (u c T z₀ E n : ℚ)
    (hden : c - T * (z₀ + 2 * E * n) ≠ 0) :
    (u * (z₀ + 2 * E * n) /
          (c - T * (z₀ + 2 * E * n)) - 1) / 2 =
      ((((u + T) * z₀ - c) / 2) + E * (u + T) * n) /
        ((c - T * z₀) - 2 * T * E * n) := by
  have hden' : (c - T * z₀) - 2 * T * E * n ≠ 0 := by
    intro hz
    apply hden
    linear_combination hz
  field_simp [hden, hden']
  ring

/-- The physical target Mobius matrix has odd-unit determinant `E*u*c`. -/
theorem physicalTargetDeterminant (u c T z₀ E : ℚ) :
    let alpha := ((u + T) * z₀ - c) / 2
    let beta := E * (u + T)
    let gamma := -2 * T * E
    let delta := c - T * z₀
    beta * delta - alpha * gamma = E * u * c := by
  dsimp
  ring

/-- Equality of two fractional-linear rows is one bilinear equation. -/
theorem pairPhysicalRowsBilinear
    (alpha beta gamma delta alpha' beta' gamma' delta' n n' : ℚ) :
    (alpha + beta * n) * (delta' + gamma' * n') -
        (alpha' + beta' * n') * (delta + gamma * n) =
      (beta * gamma' - beta' * gamma) * n * n' +
      (beta * delta' - alpha' * gamma) * n +
      (alpha * gamma' - beta' * delta) * n' +
      (alpha * delta' - alpha' * delta) := by
  ring

/-- In physical row coordinates the lower-left coefficient gains the
factor two coming from `z=z₀+2*E*n`. -/
theorem pairPhysicalLowerLeft
    (u u' T E E' : ℚ) :
    (E * (u + T)) * (-2 * T * E') -
        (E' * (u' + T)) * (-2 * T * E) =
      2 * T * E * E' * (u' - u) := by
  ring

/-- The determinant of the pair-row graph is the product of the two
row determinants. -/
theorem pairGraphDeterminant
    (alpha beta gamma delta alpha' beta' gamma' delta' : ℚ) :
    let C := beta * gamma' - beta' * gamma
    let P := beta * delta' - alpha' * gamma
    let Q := alpha * gamma' - beta' * delta
    let R := alpha * delta' - alpha' * delta
    R * C - P * Q =
      (beta * delta - alpha * gamma) *
        (beta' * delta' - alpha' * gamma') := by
  dsimp
  ring

/-- The row unit has the exact reciprocal partial-fraction form. -/
theorem rowUnitPartialFraction
    (a b f : ℚ) (ha : a ≠ 0) (hb : b ≠ 0) (hf : f ≠ 0) :
    -(a * b + b * f - a * f) / (a * b * f) =
      1 / b - 1 / a - 1 / f := by
  field_simp
  ring

/-- For one fixed source, changing only the partner upper endpoint is
an exact reciprocal isometry. -/
theorem fixedSourceRowUnitDifference
    (v f g : ℚ) (hf : f ≠ 0) (hg : g ≠ 0) :
    (v - 1 / f) - (v - 1 / g) = (f - g) / (f * g) := by
  field_simp
  ring

/-- At `T=0`, the physical target slope is `-u^2` once `u=-E/c`. -/
theorem affinePhysicalSlope
    (u E c : ℚ) (hc : c ≠ 0) (hu : u = -E / c) :
    E * u / c = -u ^ 2 := by
  subst u
  field_simp
  ring

/-- Before reduction, the physical affine slope differs from `E*u/c`
by `E*T*(c+u*z₀)/(c*(c-T*z₀))`.  The last numerator has an extra
factor two for odd `c,u,z₀`. -/
theorem physicalSlopeDefect
    (u E c T z₀ : ℚ) (hc : c ≠ 0) (hdelta : c - T * z₀ ≠ 0) :
    E * (u + T) / (c - T * z₀) - E * u / c =
      E * T * (c + u * z₀) / (c * (c - T * z₀)) := by
  field_simp
  ring

/-- After dividing the common slope congruence by `2*K`, squaring an
odd unit is again an exact 2-adic isometry. -/
theorem normalizedSlopeDifference (u₀ K x y : ℚ) :
    (-u₀ * x - (K / 2) * x ^ 2) -
        (-u₀ * y - (K / 2) * y ^ 2) =
      -(x - y) * (u₀ + (K / 2) * (x + y)) := by
  ring

/-- Pair composition for the conditional family
`F_B(v)=B^2*v/(1-T*B*v)`. -/
theorem conditionalFamilyPairEquation (B B' T v v' : ℚ) :
    B ^ 2 * v * (1 - T * B' * v') -
        B' ^ 2 * v' * (1 - T * B * v) =
      B ^ 2 * v - B' ^ 2 * v' +
        T * B * B' * (B' - B) * v * v' := by
  ring

/-- Full numerator factorization for the affine-row intercept
`beta_h = E_h*G_h/C_h^2`. -/
theorem affineInterceptNumeratorFactorization
    (a b d s K h k : ℚ) :
    let E_h := b ^ 2 - s * K * d * h
    let E_k := b ^ 2 - s * K * d * k
    let G_h := d * h * ((a + b) / 2 - K * h / 2)
    let G_k := d * k * ((a + b) / 2 - K * k / 2)
    let C_h := a * b * (b - K * h)
    let C_k := a * b * (b - K * k)
    let R :=
      K ^ 4 * d * h ^ 2 * k ^ 2 * s -
      2 * K ^ 3 * b * d * h ^ 2 * k * s -
      2 * K ^ 3 * b * d * h * k ^ 2 * s -
      K ^ 2 * a * b ^ 2 * h * k +
      2 * K ^ 2 * a * b * d * h * k * s +
      K ^ 2 * b ^ 3 * h * k +
      K ^ 2 * b ^ 2 * d * h ^ 2 * s +
      3 * K ^ 2 * b ^ 2 * d * h * k * s +
      K ^ 2 * b ^ 2 * d * k ^ 2 * s -
      K * a * b ^ 2 * d * h * s -
      K * a * b ^ 2 * d * k * s -
      K * b ^ 4 * h - K * b ^ 4 * k -
      K * b ^ 3 * d * h * s -
      K * b ^ 3 * d * k * s +
      a * b ^ 4 + b ^ 5
    E_h * G_h * C_k ^ 2 - E_k * G_k * C_h ^ 2 =
      a ^ 2 * d * b ^ 2 * (h - k) * R / 2 := by
  dsimp
  ring

/-- Full numerator factorization for
`alpha_h = E_h^2/C_h^2`, after `b=a+s*d`. -/
theorem affineSlopeNumeratorFactorization
    (a b d s K h k : ℚ) (hb : b = a + s * d) :
    let E_h := b ^ 2 - s * K * d * h
    let E_k := b ^ 2 - s * K * d * k
    let C_h := a * b * (b - K * h)
    let C_k := a * b * (b - K * k)
    let R :=
      -2 * K ^ 2 * d * h * k * s +
      K * b ^ 2 * h + K * b ^ 2 * k +
      K * b * d * h * s + K * b * d * k * s -
      2 * b ^ 3
    E_h ^ 2 * C_k ^ 2 - E_k ^ 2 * C_h ^ 2 =
      -K * a ^ 3 * b ^ 3 * (h - k) * R := by
  subst b
  dsimp
  ring

/-- Compact intercept factorization after replacing `s*d` by `b-a`. -/
theorem compactAffineInterceptFactorization
    (a b d K h k : ℚ) :
    let f_h := b - K * h
    let f_k := b - K * k
    let E_h := b ^ 2 - K * (b - a) * h
    let E_k := b ^ 2 - K * (b - a) * k
    let G_h := d * h * (a + b - K * h) / 2
    let G_k := d * k * (a + b - K * k) / 2
    let P :=
      -K ^ 4 * a * h ^ 2 * k ^ 2 +
      K ^ 4 * b * h ^ 2 * k ^ 2 +
      2 * K ^ 3 * a * b * (h ^ 2 * k + h * k ^ 2) -
      2 * K ^ 3 * b ^ 2 * (h ^ 2 * k + h * k ^ 2) -
      2 * K ^ 2 * a ^ 2 * b * h * k -
      K ^ 2 * a * b ^ 2 * (h ^ 2 + 2 * h * k + k ^ 2) +
      K ^ 2 * b ^ 3 * (h ^ 2 + 4 * h * k + k ^ 2) +
      K * a ^ 2 * b ^ 2 * (h + k) -
      2 * K * b ^ 4 * (h + k) +
      a * b ^ 4 + b ^ 5
    E_h * G_h * f_k ^ 2 - E_k * G_k * f_h ^ 2 =
      d * (h - k) * P / 2 := by
  dsimp
  ring

/-- Algebraic Jacobian certificate for the two coordinates
`u=-E/C` and `beta=E*G/C^2` when the source index advances both
`a` and `b` by `K`.  The symbols with suffix `i` and `h` are the
formal quotient-rule partial derivatives. -/
theorem rowUnitInterceptJacobian
    (a b d K h : ℚ)
    (ha : a ≠ 0) (hb : b ≠ 0) (hf : b - K * h ≠ 0) :
    let c := b - a
    let f := b - K * h
    let E := b ^ 2 - K * c * h
    let G := d * h * (a + b - K * h) / 2
    let C := a * b * f
    let E_i := 2 * K * b
    let E_h := -K * c
    let G_i := K * d * h
    let G_h := d * (a + b - 2 * K * h) / 2
    let C_i := K * (b * f + a * f + a * b)
    let C_h := -K * a * b
    let u_i := -(E_i * C - E * C_i) / C ^ 2
    let u_h := -(E_h * C - E * C_h) / C ^ 2
    let beta_i := ((E_i * G + E * G_i) * C - 2 * E * G * C_i) / C ^ 3
    let beta_h := ((E_h * G + E * G_h) * C - 2 * E * G * C_h) / C ^ 3
    u_i * beta_h - u_h * beta_i =
      K * d * (a + b) * E ^ 2 / (2 * a ^ 4 * b ^ 4 * f ^ 2) := by
  dsimp
  field_simp
  ring

/-- For a fixed partner gap `e`, moving the upper endpoint by `K*k`
is an exact isometry after the inevitable factor `2*K`. -/
theorem fixedGapPartnerDifference
    (b e s K k l : ℚ)
    (hk₁ : b - K * k ≠ 0) (hk₂ : b - K * k - s * e ≠ 0)
    (hl₁ : b - K * l ≠ 0) (hl₂ : b - K * l - s * e ≠ 0) :
    e / ((b - K * k - s * e) * (b - K * k)) -
        e / ((b - K * l - s * e) * (b - K * l)) =
      e * K * (k - l) * (2 * b - K * (k + l) - s * e) /
        ((b - K * k - s * e) * (b - K * k) *
          (b - K * l - s * e) * (b - K * l)) := by
  field_simp
  ring

/-- Compact finite-source-step factorization for the intercept numerator.
Here all three endpoints `a,b,f` advance by `L`, while
`E' = E + L*(2*b+L)`. -/
theorem sourceShiftInterceptNumerator
    (a b f E L d h : ℚ) :
    let a' := a + L
    let b' := b + L
    let f' := f + L
    let E' := E + L * (2 * b + L)
    let S := a + f
    let S' := S + 2 * L
    let P₀ := a ^ 2 * b ^ 2 * f ^ 2
    let P₁ := a' ^ 2 * b' ^ 2 * f' ^ 2
    let Q :=
      (2 * a + L) * b' ^ 2 * f' ^ 2 +
      a ^ 2 * (2 * b + L) * f' ^ 2 +
      a ^ 2 * b ^ 2 * (2 * f + L)
    let Rβ :=
      P₀ * (2 * E + (2 * b + L) * (S + 2 * L)) - E * S * Q
    E' * (d * h * S' / 2) * P₀ -
        E * (d * h * S / 2) * P₁ =
      L * d * h * Rβ / 2 := by
  dsimp
  ring

/-- Compact finite-source-step factorization for the slope numerator. -/
theorem sourceShiftSlopeNumerator
    (a b f E L : ℚ) :
    let a' := a + L
    let b' := b + L
    let f' := f + L
    let E' := E + L * (2 * b + L)
    let P₀ := a ^ 2 * b ^ 2 * f ^ 2
    let P₁ := a' ^ 2 * b' ^ 2 * f' ^ 2
    let Q :=
      (2 * a + L) * b' ^ 2 * f' ^ 2 +
      a ^ 2 * (2 * b + L) * f' ^ 2 +
      a ^ 2 * b ^ 2 * (2 * f + L)
    let Rα :=
      P₀ * (2 * E * (2 * b + L) + L * (2 * b + L) ^ 2) -
        E ^ 2 * Q
    E' ^ 2 * P₀ - E ^ 2 * P₁ = L * Rα := by
  dsimp
  ring

/-- Modulo four, the two finite-source-step residual factors are both
`2`.  The hypotheses are precisely the reductions of
`L ≡ 0`, `b ≡ f ≡ a`, `E ≡ a^2`, and oddness of `a`. -/
theorem sourceShiftResidualParityModFour
    (a b f E L : ZMod 4)
    (hb : b = a) (hf : f = a) (hE : E = a ^ 2) (hL : L = 0)
    (haSq : a ^ 2 = 1) (haOdd : 2 * a = 2) :
    let b' := b + L
    let f' := f + L
    let S := a + f
    let P₀ := a ^ 2 * b ^ 2 * f ^ 2
    let Q :=
      (2 * a + L) * b' ^ 2 * f' ^ 2 +
      a ^ 2 * (2 * b + L) * f' ^ 2 +
      a ^ 2 * b ^ 2 * (2 * f + L)
    let Rβ :=
      P₀ * (2 * E + (2 * b + L) * (S + 2 * L)) - E * S * Q
    let Rα :=
      P₀ * (2 * E * (2 * b + L) + L * (2 * b + L) ^ 2) -
        E ^ 2 * Q
    Rβ = 2 ∧ Rα = 2 := by
  subst b
  subst f
  subst E
  subst L
  dsimp
  simp only [add_zero, mul_zero, zero_mul]
  constructor
  · calc
      a ^ 2 * a ^ 2 * a ^ 2 *
            (2 * a ^ 2 + 2 * a * (a + a)) -
          a ^ 2 * (a + a) *
            (2 * a * a ^ 2 * a ^ 2 +
              a ^ 2 * (2 * a) * a ^ 2 +
              a ^ 2 * a ^ 2 * (2 * a)) = -6 * a ^ 8 := by ring
      _ = 2 := by
        rw [show a ^ 8 = (a ^ 2) ^ 4 by ring, haSq]
        decide
  · calc
      a ^ 2 * a ^ 2 * a ^ 2 * (2 * a ^ 2 * (2 * a)) -
          (a ^ 2) ^ 2 *
            (2 * a * a ^ 2 * a ^ 2 +
              a ^ 2 * (2 * a) * a ^ 2 +
              a ^ 2 * a ^ 2 * (2 * a)) = -2 * a ^ 9 := by ring
      _ = -(2 * a) := by
        rw [show a ^ 9 = a * (a ^ 2) ^ 4 by ring, haSq]
        ring
      _ = 2 := by rw [haOdd]; decide

/-- The odd denominator in the normalized finite source-step difference
changes by a multiple of `K*(h-k)`. -/
theorem sourceShiftDenominatorDifference
    (a b K L h k : ℚ) :
    let f_h := b - K * h
    let f_k := b - K * k
    let D_h :=
      a ^ 2 * b ^ 2 * f_h ^ 2 *
        ((a + L) ^ 2 * (b + L) ^ 2 * (f_h + L) ^ 2)
    let D_k :=
      a ^ 2 * b ^ 2 * f_k ^ 2 *
        ((a + L) ^ 2 * (b + L) ^ 2 * (f_k + L) ^ 2)
    let R_D :=
      f_h ^ 3 + f_h ^ 2 * f_k + f_h * f_k ^ 2 + f_k ^ 3 +
      2 * L * (f_h ^ 2 + f_h * f_k + f_k ^ 2) +
      L ^ 2 * (f_h + f_k)
    D_h - D_k =
      -K * (h - k) * a ^ 2 * b ^ 2 *
        (a + L) ^ 2 * (b + L) ^ 2 * R_D := by
  dsimp
  ring

/-- Clearing the two moving odd denominators preserves an odd first
difference, up to the denominator-difference correction. -/
theorem normalizedSourceShiftDifferenceNumerator
    (H_h H_k D_h D_k : ℚ) :
    H_h * D_k - H_k * D_h =
      (H_h - H_k) * D_k + H_k * (D_k - D_h) := by
  ring

/-- Lower-left coefficient of the fixed-upper pair graph after translating
one target by `v`.  The translation adds the deeper term `(2*s')^2*v`. -/
theorem shiftedFixedUpperPairLowerLeft
    (gamma_f gamma_g s' v : ℚ) :
    let beta_f := -(gamma_f + s')
    let beta_g := -(gamma_g + s')
    let Gamma := 2 * s'
    Gamma * (beta_f + v * Gamma) - beta_g * Gamma =
      2 * s' * (gamma_g - gamma_f + 2 * s' * v) := by
  dsimp
  ring

/-- Correct lower-left coefficient for the mixed conditional collision:
the first histogram is based at `u`, the second at `u+R`. -/
theorem conditionalCrossPairLowerLeft
    (gamma_f gamma_g s' v : ℚ) :
    let beta_a := -gamma_f
    let beta_b := -(gamma_g + s')
    let Gamma := 2 * s'
    Gamma * (beta_a + v * Gamma) - beta_b * Gamma =
      2 * s' * (gamma_g - gamma_f + s' * (1 + 2 * v)) := by
  dsimp
  ring

/-- For a fixed deep row step `ell`, the translated-target critical offset
is a scaled 2-adic isometry in the starting row index. -/
theorem fixedUpperCriticalOffsetDifference
    (f₀ K ell s' i k : ℚ)
    (hs : s' ≠ 0)
    (hi₀ : f₀ + K * i ≠ 0) (hi₁ : f₀ + K * (i + ell) ≠ 0)
    (hk₀ : f₀ + K * k ≠ 0) (hk₁ : f₀ + K * (k + ell) ≠ 0) :
    let f_i := f₀ + K * i
    let g_i := f₀ + K * (i + ell)
    let f_k := f₀ + K * k
    let g_k := f₀ + K * (k + ell)
    let v_i := K * ell / (2 * s' * f_i * g_i)
    let v_k := K * ell / (2 * s' * f_k * g_k)
    v_i - v_k =
      (K * ell / (2 * s')) * K * (k - i) *
        (2 * f₀ + K * (i + k + ell)) /
          (f_i * g_i * f_k * g_k) := by
  dsimp
  field_simp
  ring

/-- After odd-character orthogonality pairs the bands `a` and `a+R`,
the two `1/(2R)` Fourier normalizations and the surviving factor `R`
give exactly `1/(4R)`. -/
theorem conditionalCrossBandPairNormalization
    (R epsilon x y : ℚ) (hR : R ≠ 0) :
    (R * epsilon * x ^ 2 + R * epsilon * y ^ 2 -
        2 * R * epsilon * x * y) / (2 * R) ^ 2 =
      epsilon * (x - y) ^ 2 / (4 * R) := by
  field_simp
  ring

/-- At a fixed lower endpoint, changing the odd gap is a fractional-linear
isometry: the lower endpoint cancels from the numerator exactly. -/
theorem fixedLowerCrossGapDifference
    (a s d e : ℚ)
    (ha : a ≠ 0) (had : a + s * d ≠ 0) (hae : a + s * e ≠ 0) :
    d / (a * (a + s * d)) - e / (a * (a + s * e)) =
      (d - e) / ((a + s * d) * (a + s * e)) := by
  field_simp
  ring

/-- Exact first difference of the cross-gap phase along a source progression.
The residual factor is `2*A + K*(i+j) + s*(d+e)`. -/
theorem crossGapSourceDifference
    (A K s d e i j : ℚ)
    (hid : A + K * i + s * d ≠ 0)
    (hie : A + K * i + s * e ≠ 0)
    (hjd : A + K * j + s * d ≠ 0)
    (hje : A + K * j + s * e ≠ 0) :
    (d - e) /
          ((A + K * i + s * d) * (A + K * i + s * e)) -
        (d - e) /
          ((A + K * j + s * d) * (A + K * j + s * e)) =
      (d - e) * K * (j - i) *
          (2 * A + K * (i + j) + s * (d + e)) /
        ((A + K * i + s * d) * (A + K * i + s * e) *
          (A + K * j + s * d) * (A + K * j + s * e)) := by
  field_simp
  ring

/-- Exact cross-gap first difference after translating the source endpoint.
After division by `2 * L`, the residual factor is odd in the dyadic chart. -/
theorem sourceShiftCrossGapDifference
    (a L s d e : ℚ)
    (ha : a ≠ 0) (haL : a + L ≠ 0)
    (had : a + s * d ≠ 0) (hae : a + s * e ≠ 0)
    (haLd : a + L + s * d ≠ 0)
    (haLe : a + L + s * e ≠ 0) :
    (d / ((a + L) * (a + L + s * d)) - d / (a * (a + s * d))) -
        (e / ((a + L) * (a + L + s * e)) - e / (a * (a + s * e))) =
      -L * (d - e) * (2 * a + L + s * (d + e)) /
        ((a + s * d) * (a + s * e) *
          (a + L + s * d) * (a + L + s * e)) := by
  field_simp
  ring

/-- Proposition 3 pair-family bit ledger.  If
`J = n₂ - n₁ - η - ρ + 1`, then a fixed odd residue modulo `2^(J-B)`
has `n₁ + η + B - 3` free lift bits inside the odd chart
`d mod 2^(n₂-ρ-2)`. -/
theorem propositionThreeOccupancyExponent
    (n₂ n₁ η ρ B J : ℤ)
    (hJ : J = n₂ - n₁ - η - ρ + 1) :
    (n₂ - ρ - 2) - (J - B) = n₁ + η + B - 3 := by
  omega

/-- Multiplying the amplitude-cell length by the full odd-shell
occupancy leaves exactly one more power of two than the shell size:
`2^(J-B) * 2^(n₁+η+B-3) = 2 * 2^(n₂-ρ-3)`. -/
theorem propositionThreeGramShellExponent
    (n₂ n₁ η ρ B J : ℤ)
    (hJ : J = n₂ - n₁ - η - ρ + 1) :
    (J - B) + (n₁ + η + B - 3) =
      (n₂ - ρ - 3) + 1 := by
  omega

#print axioms translatedUpperRowNumerator
#print axioms exactValuationPhysicalStep
#print axioms rowDenominatorProduct
#print axioms rowEnergyThreeEndpoint
#print axioms physicalTargetMobius
#print axioms physicalTargetDeterminant
#print axioms pairPhysicalRowsBilinear
#print axioms pairPhysicalLowerLeft
#print axioms pairGraphDeterminant
#print axioms rowUnitPartialFraction
#print axioms fixedSourceRowUnitDifference
#print axioms affinePhysicalSlope
#print axioms physicalSlopeDefect
#print axioms normalizedSlopeDifference
#print axioms conditionalFamilyPairEquation
#print axioms affineInterceptNumeratorFactorization
#print axioms affineSlopeNumeratorFactorization
#print axioms compactAffineInterceptFactorization
#print axioms rowUnitInterceptJacobian
#print axioms fixedGapPartnerDifference
#print axioms sourceShiftInterceptNumerator
#print axioms sourceShiftSlopeNumerator
#print axioms sourceShiftResidualParityModFour
#print axioms sourceShiftDenominatorDifference
#print axioms normalizedSourceShiftDifferenceNumerator
#print axioms shiftedFixedUpperPairLowerLeft
#print axioms conditionalCrossPairLowerLeft
#print axioms fixedUpperCriticalOffsetDifference
#print axioms conditionalCrossBandPairNormalization
#print axioms fixedLowerCrossGapDifference
#print axioms crossGapSourceDifference
#print axioms sourceShiftCrossGapDifference
#print axioms propositionThreeOccupancyExponent
#print axioms propositionThreeGramShellExponent

end Agent4TranslationFourierAlgebra
