import Mathlib.Tactic

/-!
# Agent 4: algebraic certificates for the twice-iterated inverse difference

These identities isolate the exact numerator of the level-two parameter and
the completed-square coordinate used in the corrected fibre count.
-/

namespace Agent4JIterAlgebra

/-- Cross-multiplication for two level-one inverse-difference parameters. -/
theorem levelOneDifference
    (a c d e s : ℚ)
    (ha : a ≠ 0) (hasd : a + s * d ≠ 0)
    (hc : c ≠ 0) (hcse : c + s * e ≠ 0) :
    d / (a * (a + s * d)) - e / (c * (c + s * e)) =
      (d * c * (c + s * e) - e * a * (a + s * d)) /
        (a * (a + s * d) * c * (c + s * e)) := by
  field_simp
  ring

/-- On the reflection face `e = d`, the cross numerator factors into two
independent linear factors. -/
theorem sameDifferenceFactor
    (a c d s : ℚ)
    (ha : a ≠ 0) (hasd : a + s * d ≠ 0)
    (hc : c ≠ 0) (hcsd : c + s * d ≠ 0) :
    d / (a * (a + s * d)) - d / (c * (c + s * d)) =
      d * (c - a) * (a + c + s * d) /
        (a * (a + s * d) * c * (c + s * d)) := by
  field_simp
  ring

/-- Completing the square in the odd base variable. -/
theorem centeredDenominator (a d s : ℚ) :
    a * (a + s * d) =
      (a + s * d / 2) ^ 2 - (s * d / 2) ^ 2 := by
  ring

/-- The parity fact that deletes the spurious highly-even square branch:
an odd term plus an even correction is odd. -/
theorem correctedSquareRhsOdd
    (d u k : ℤ) (hd : Odd d) (hu : Odd u) (hk : Even k) :
    Odd (d * u + k * d ^ 2) := by
  exact (hd.mul hu).add_even (hk.mul_right (d ^ 2))

/-- Exact expansion of the generic cross-`d` quadratic numerator. -/
theorem crossDNumerator (a c d e s : ℤ) :
    d * c * (c + s * e) - e * a * (a + s * d) =
      d * c ^ 2 - e * a ^ 2 + s * d * e * (c - a) := by
  ring

/-- Centered form of the equality fibre. -/
theorem centeredEqualityFiber (a c d e s : ℚ) :
    d * (c + s * e / 2) ^ 2 - e * (a + s * d / 2) ^ 2 =
      d * c * (c + s * e) - e * a * (a + s * d) +
        s ^ 2 * d * e * (e - d) / 4 := by
  ring

/-- Square-root conjugation: if `q² = d/d₀` and
`α² = (a/d)(a/d+s)`, then the varying-`d` parameter becomes one
inverse square. -/
theorem inverseSquareConjugation
    (a d d₀ s q α : ℚ)
    (ha : a ≠ 0) (hd : d ≠ 0) (hd₀ : d₀ ≠ 0)
    (hasd : a + s * d ≠ 0)
    (hq : q ^ 2 = d / d₀)
    (hα : α ^ 2 = (a / d) * (a / d + s)) :
    d / (a * (a + s * d)) = 1 / (d₀ * (q * α) ^ 2) := by
  rw [mul_pow, hq, hα]
  field_simp
  ring

/-- Algebra behind the normalized inverse-square difference.  Here `2 * B`
is the step from `y` to `z`, and `4 * B` is the exact common factor of
`z⁻²-y⁻²`. -/
theorem normalizedInverseSquareDifference
    (y h B : ℚ)
    (hy : y ≠ 0) (hB : B ≠ 0) (hyh : y + 2 * B * h ≠ 0) :
    (1 / y ^ 2 - 1 / (y + 2 * B * h) ^ 2) / (4 * B) =
      (y ^ 2)⁻¹ *
        ((h / y) * (1 + B * (h / y)) /
          (1 + 2 * B * (h / y)) ^ 2) := by
  field_simp
  ring

/-- The derivative numerator of
`u(1+Bu)/(1+2Bu)²` collapses identically to one. -/
theorem psiDerivativeNumerator (B u : ℚ) :
    (1 + 2 * B * u) ^ 2 - 4 * B * u * (1 + B * u) = 1 := by
  ring

/-- A prescribed nonzero difference of inverse squares is exactly a
square-root translation graph. -/
theorem inverseSquareTranslationGraph
    (d₀ y z lambda : ℚ)
    (hd₀ : d₀ ≠ 0) (hy : y ≠ 0) (hz : z ≠ 0) :
    1 / (d₀ * y ^ 2) - 1 / (d₀ * z ^ 2) = lambda ↔
      z ^ 2 * (1 - d₀ * lambda * y ^ 2) = y ^ 2 := by
  constructor <;> intro h
  · have hcross : z ^ 2 - y ^ 2 = lambda * d₀ * y ^ 2 * z ^ 2 := by
      calc
        z ^ 2 - y ^ 2 =
            d₀ * y ^ 2 * z ^ 2 *
              (1 / (d₀ * y ^ 2) - 1 / (d₀ * z ^ 2)) := by
                field_simp
                <;> ring
        _ = lambda * d₀ * y ^ 2 * z ^ 2 := by rw [h]; ring
    linear_combination hcross
  · have hcross : z ^ 2 - y ^ 2 = lambda * d₀ * y ^ 2 * z ^ 2 := by
      linear_combination h
    calc
      1 / (d₀ * y ^ 2) - 1 / (d₀ * z ^ 2) =
          (z ^ 2 - y ^ 2) / (d₀ * y ^ 2 * z ^ 2) := by
            field_simp
            <;> ring
      _ = (lambda * d₀ * y ^ 2 * z ^ 2) /
          (d₀ * y ^ 2 * z ^ 2) := by rw [hcross]
      _ = lambda := by field_simp <;> ring

/-- For fixed `a`, the endpoint parameter is a fractional-linear isometry
in the difference variable: its difference has no hidden numerator factor. -/
theorem fixedAEndpointDifference
    (a d e s : ℚ)
    (ha : a ≠ 0) (had : a + s * d ≠ 0) (hae : a + s * e ≠ 0) :
    d / (a * (a + s * d)) - e / (a * (a + s * e)) =
      (d - e) / ((a + s * d) * (a + s * e)) := by
  field_simp
  ring

/-- Solving one endpoint fibre for `d`.  The factor `1 - u*s*a` is
the odd denominator in the 2-adic application. -/
theorem endpointInverseGraph
    (a d s u : ℚ)
    (ha : a ≠ 0) (had : a + s * d ≠ 0) (hden : 1 - u * s * a ≠ 0) :
    u = d / (a * (a + s * d)) ↔
      d = u * a ^ 2 / (1 - u * s * a) := by
  constructor <;> intro h
  · field_simp at h ⊢
    nlinarith [h]
  · field_simp at h ⊢
    nlinarith [h]

/-- Difference factorization for the inverse endpoint graph
`d_u(a)=u*a²/(1-u*s*a)`. -/
theorem endpointInverseGraphDifference
    (a c s u : ℚ)
    (ha : 1 - u * s * a ≠ 0) (hc : 1 - u * s * c ≠ 0) :
    u * a ^ 2 / (1 - u * s * a) -
        u * c ^ 2 / (1 - u * s * c) =
      u * (a - c) * (a + c - u * s * a * c) /
        ((1 - u * s * a) * (1 - u * s * c)) := by
  field_simp
  ring

/-- Coefficients of the fixed-`(a,c,R)` level-two fibre. -/
def bilinearA (a c s R : ℚ) : ℚ := s * (c - a) - R * s ^ 2 * a * c
def bilinearB (a c s R : ℚ) : ℚ := c ^ 2 * (1 - R * s * a)
def bilinearC (a c s R : ℚ) : ℚ := -a ^ 2 * (1 + R * s * c)
def bilinearD (a c s R : ℚ) : ℚ := -R * a ^ 2 * c ^ 2

/-- After clearing the two odd denominators, a prescribed level-two
difference is a bilinear congruence in `d,e`. -/
theorem levelTwoBilinearNumerator (a c d e s R : ℚ) :
    d * c * (c + s * e) - e * a * (a + s * d) -
        R * (a * (a + s * d) * c * (c + s * e)) =
      bilinearA a c s R * d * e + bilinearB a c s R * d +
        bilinearC a c s R * e + bilinearD a c s R := by
  simp [bilinearA, bilinearB, bilinearC, bilinearD]
  ring

/-- The bilinear fibre has unit discriminant on odd endpoint variables:
all dependence on `s` and the target `R` cancels. -/
theorem bilinearUnitDeterminant (a c s R : ℚ) :
    bilinearB a c s R * bilinearC a c s R -
        bilinearA a c s R * bilinearD a c s R = -a ^ 2 * c ^ 2 := by
  simp [bilinearA, bilinearB, bilinearC, bilinearD]
  ring

/-- Algebraic factorization converting a bilinear fibre into a modular
hyperbola. -/
theorem bilinearHyperbolaFactorization (A B C D d e : ℚ) :
    (A * d + C) * (A * e + B) - (B * C - A * D) =
      A * (A * d * e + B * d + C * e + D) := by
  ring

/-- Difference identity for the reciprocal permutation
`g(i)=(a_i⁻¹-A⁻¹)/K`. -/
theorem reciprocalCoordinateDifference
    (A K i j : ℚ)
    (hA : A ≠ 0) (hi : A + K * i ≠ 0) (hj : A + K * j ≠ 0) :
    (-i / (A * (A + K * i))) - (-j / (A * (A + K * j))) =
      (j - i) / ((A + K * i) * (A + K * j)) := by
  field_simp
  ring

/-- Explicit inverse of the reciprocal coordinate. -/
theorem reciprocalCoordinateInverse
    (A K i g : ℚ)
    (hA : A ≠ 0) (hi : A + K * i ≠ 0)
    (hden : 1 + A * K * g ≠ 0)
    (hg : g = -i / (A * (A + K * i))) :
    i = -A ^ 2 * g / (1 + A * K * g) := by
  field_simp at hg ⊢
  nlinarith [hg]

/-- Numerator obtained from the zero-shift endpoint collision after
`c=a-Kh`, `e=d+2Kq`, and `s=KR`. -/
theorem reducedEndpointCollision
    (a d K R h q : ℚ) :
    d * (a - K * h) * (a - K * h + K * R * (d + 2 * K * q)) -
        (d + 2 * K * q) * a * (a + K * R * d) =
      -2 * K *
        (q * (a ^ 2 + K ^ 2 * R * d * h) +
          d * h * (a + (K * R * d - K * h) / 2)) := by
  ring

/-- The one-chart endpoint coordinate is a unit-determinant Möbius map.
This is equation (32) in the continuation report. -/
theorem endpointMobiusDeterminant (a d₀ s : ℚ) :
    (d₀ - a * s) * (a * (a + s * d₀)) -
        8 * a * s * ((d₀ ^ 2 - a * (a + s * d₀)) / 8) =
      d₀ * a ^ 2 := by
  ring

/-- Algebra behind the divisor parametrization of an exact endpoint atom:
`h=y²k`, `a=ykx` reduces `v h=a(a+s u h)` to
`v=kx(x+suy)`. -/
theorem exactAtomParametrization (s u v y k x : ℚ)
    (hv : v = k * x * (x + s * u * y)) :
    v * (y ^ 2 * k) =
      (y * k * x) * (y * k * x + s * u * (y ^ 2 * k)) := by
  rw [hv]
  ring

/-- Splitting the endpoint inverse after writing one odd square class as
`d = d₀ z²`: in the coordinates `a = z x`, its reciprocal is the split
quadratic product `x (x + s d₀ z)`. -/
theorem splitEndpointProduct (s d₀ z x : ℚ) :
    (z * x) * (z * x + s * (d₀ * z ^ 2)) =
      z ^ 2 * (x * (x + s * d₀ * z)) := by
  ring

/-- The square-root parameters used to split one fixed valuation shell.
If `δ² = H(H-2sQ)`, then `r=(H-δ)/(2Q)` and `t=(H+δ)/2`
obey the three identities making the change of variables unimodular. -/
theorem shellSplitParameters
    (H Q s δ : ℚ) (hQ : Q ≠ 0)
    (hδ : δ ^ 2 = H * (H - 2 * s * Q)) :
    let r := (H - δ) / (2 * Q)
    let t := (H + δ) / 2
    r * t = s * H / 2 ∧ t + Q * r = H ∧ t - Q * r = δ := by
  dsimp
  constructor
  · field_simp
    nlinarith [hδ]
  constructor <;> field_simp <;> ring

/-- Exact fixed-shell hyperbola factorization.  The reduced collision
polynomial has unit Hessian and, after translation by its critical point,
is a product of two linear forms plus one constant. -/
theorem shellHyperbolaFactorization
    (a d Q H H' s L r t : ℚ)
    (hH' : H' = H - 2 * s * Q)
    (ht : t = H - Q * r)
    (hrt : r * t = s * H / 2) :
    let x := a - L * H / 2
    let y := d + L * Q
    Q * a ^ 2 + H * a * d + (s * H / 2) * d ^ 2 -
        (L * H * H' / 2) * d =
      (x + r * y) * (Q * x + t * y) + L ^ 2 * Q * H * H' / 4 := by
  subst H'
  subst t
  dsimp
  linear_combination -(d + L * Q) ^ 2 * hrt

/-- The fixed-shell quadratic has unit Hessian determinant after putting
`H' = H - 2sQ`; algebraically the determinant is `-H H'`. -/
theorem shellHessianDeterminant
    (Q H H' s : ℚ) (hH' : H' = H - 2 * s * Q) :
    (2 * Q) * (s * H) - H ^ 2 = -H * H' := by
  rw [hH']
  ring

/-- Pell/norm form of the centered shell.  This identity is the integer
counterpart of the split hyperbola: `A = 2Qx + Hy` has norm equal to four
times the centered quadratic. -/
theorem shellNormIdentity
    (x y Q H H' s : ℚ) (hH' : H' = H - 2 * s * Q) :
    (2 * Q * x + H * y) ^ 2 - (H * H') * y ^ 2 =
      4 * Q * (Q * x ^ 2 + H * x * y + (s * H / 2) * y ^ 2) := by
  rw [hH']
  ring

/-- The integral centered polynomial used in the Pell--wrap count.  This is
the same translation as `shellHyperbolaFactorization`, written with the
reduced shell variables `alpha`, `beta`, and `alpha'`. -/
theorem shellCenteredPolynomial
    (a d beta alpha alpha' s L : ℚ)
    (halpha' : alpha' = alpha - 2 * s * beta) :
    let x := a - L * alpha / 2
    let y := d + L * beta
    beta * a ^ 2 + alpha * a * d + (s * alpha / 2) * d ^ 2 -
        (L * alpha * alpha' / 2) * d =
      beta * x ^ 2 + alpha * x * y + (s * alpha / 2) * y ^ 2 +
        L ^ 2 * beta * alpha * alpha' / 4 := by
  rw [halpha']
  dsimp
  ring

/-- If the centered shell polynomial equals the integer wrap `m*T`, its
quadratic norm is exactly the affine norm value used in the representation
count. -/
theorem shellWrapNormIdentity
    (x y beta alpha alpha' s L m T : ℚ)
    (halpha' : alpha' = alpha - 2 * s * beta)
    (hwrap :
      beta * x ^ 2 + alpha * x * y + (s * alpha / 2) * y ^ 2 +
          L ^ 2 * beta * alpha * alpha' / 4 = m * T) :
    (2 * beta * x + alpha * y) ^ 2 - alpha * alpha' * y ^ 2 =
      4 * beta * m * T - L ^ 2 * beta ^ 2 * alpha * alpha' := by
  rw [halpha'] at hwrap ⊢
  linear_combination 4 * beta * hwrap

/-- The terminal SD substitution for the global wrap count. -/
theorem terminalWrapIdentity
    (H Q V s : ℚ) (hQ : Q ≠ 0) (hs : s ≠ 0) :
    16 * H ^ 3 / (s * (Q / (16 * V * s))) =
      256 * V * H ^ 3 / Q := by
  field_simp
  ring

/-- Trace conjugacy for one endpoint fiber.  With `t=1-u*s*a`, the
quadratic-over-linear inverse graph becomes the multiplicative trace
`t+t⁻¹-2`. -/
theorem endpointTraceConjugation
    (a u s : ℚ) (ht : 1 - u * s * a ≠ 0) :
    let t := 1 - u * s * a
    t + 1 / t - 2 =
      u * s ^ 2 * (u * a ^ 2 / t) := by
  dsimp
  field_simp
  ring

/-- Two representations of the same endpoint value have a multiplicative
ratio law.  The upper endpoint attached to `a` is `a/(1-u*s*a)`, so the
product of the two principal units sends the upper-endpoint difference back
to the lower-endpoint difference. -/
theorem endpointFiberProductRatio
    (a c u s : ℚ)
    (ha : 1 - u * s * a ≠ 0) (hc : 1 - u * s * c ≠ 0) :
    (1 - u * s * a) * (1 - u * s * c) *
        (a / (1 - u * s * a) - c / (1 - u * s * c)) =
      a - c := by
  field_simp
  ring

/-- Difference factorization for the multiplicative trace. -/
theorem multiplicativeTraceDifference
    (t z : ℚ) (ht : t ≠ 0) (hz : z ≠ 0) :
    (t + 1 / t) - (z + 1 / z) =
      (t - z) * (t * z - 1) / (t * z) := by
  field_simp
  ring

/-- Quotient-lattice elimination on a principal-unit progression.  The two
ratio equations eliminate `r` and expose the reduced conductor carried by
the common factor `C`. -/
theorem principalUnitQuotientElimination
    (C i j r a b : ℚ)
    (hpair : i - j = r * (1 + C * j))
    (hwitness : a = (1 + C * r) * b) :
    C * (b * i - a * j) = a - b := by
  rw [hwitness]
  linear_combination C * b * hpair

/-- Exact discriminant identity for two reciprocal-pair sums.  When the
right-hand numerator vanishes, the two small discriminants differ by a
single scaled square-hyperbola term. -/
theorem reciprocalPairDiscriminantIdentity
    (c x p y q : ℚ) :
    c * ((2 + c * x) * (y ^ 2 - 4 * q) -
          (2 + c * y) * (x ^ 2 - 4 * p)) +
        (x - y) * (2 + c * x) * (2 + c * y) =
      4 * ((x - y) * (1 - c ^ 2 * p) +
        c * (p - q) * (2 + c * x)) := by
  ring

#print axioms levelOneDifference
#print axioms sameDifferenceFactor
#print axioms centeredDenominator
#print axioms correctedSquareRhsOdd
#print axioms crossDNumerator
#print axioms centeredEqualityFiber
#print axioms inverseSquareConjugation
#print axioms normalizedInverseSquareDifference
#print axioms psiDerivativeNumerator
#print axioms inverseSquareTranslationGraph
#print axioms fixedAEndpointDifference
#print axioms endpointInverseGraph
#print axioms endpointInverseGraphDifference
#print axioms levelTwoBilinearNumerator
#print axioms bilinearUnitDeterminant
#print axioms bilinearHyperbolaFactorization
#print axioms reciprocalCoordinateDifference
#print axioms reciprocalCoordinateInverse
#print axioms reducedEndpointCollision
#print axioms endpointMobiusDeterminant
#print axioms exactAtomParametrization
#print axioms splitEndpointProduct
#print axioms shellSplitParameters
#print axioms shellHyperbolaFactorization
#print axioms shellHessianDeterminant
#print axioms shellNormIdentity
#print axioms shellCenteredPolynomial
#print axioms shellWrapNormIdentity
#print axioms terminalWrapIdentity
#print axioms endpointTraceConjugation
#print axioms endpointFiberProductRatio
#print axioms multiplicativeTraceDifference
#print axioms principalUnitQuotientElimination
#print axioms reciprocalPairDiscriminantIdentity

end Agent4JIterAlgebra
