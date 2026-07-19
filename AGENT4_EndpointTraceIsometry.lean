import Mathlib.Tactic

/-!
# Agent 4: upper-endpoint trace isometry

Algebraic certificates for the full-shell trace congruence.  The sign convention is
`e = d + 2 K q` and `h' = (b - f) / K`.
-/

namespace Agent4EndpointTraceIsometry

/-- Clearing the endpoint collision from the upper endpoints exposes `q` linearly. -/
theorem upperEndpointTraceNumerator
    (b f d q K s : ℚ) (hK : K ≠ 0) :
    let e := d + 2 * K * q
    let a := b - s * d
    let c := f - s * e
    let h' := (b - f) / K
    d * c * f - e * a * b =
      -2 * K * (q * b ^ 2 + d * (b + c) * h' / 2) := by
  dsimp
  field_simp
  ring

/-- If the first edge `(b - sd,b,d)` is fixed and the second edge is written
using `f = b - Kh'` and `e = d + 2Kq`, the full trace is a fractional graph
from `h'` to `q`.  This identity records the numerator before division. -/
theorem upperTraceGraphNormalization
    (b d q h' K s : ℚ) :
    let c := b - K * h' - s * d - 2 * s * K * q
    q * b ^ 2 + d * (b + c) * h' / 2 =
      q * (b ^ 2 - s * K * d * h') +
        d * h' * (b - s * d / 2 - K * h' / 2) := by
  dsimp
  ring

/-- Difference factorization for
`Psi(h) = -d h (B-kh)/(C-Ah)`.  The factor other than `h-t` is a
2-adic unit under the parity hypotheses certified below. -/
theorem upperTraceGraphDifference
    (h t d A B C k : ℚ)
    (hh : C - A * h ≠ 0) (ht : C - A * t ≠ 0) :
    -d * h * (B - k * h) / (C - A * h) -
        (-d * t * (B - k * t) / (C - A * t)) =
      -d * (h - t) *
          (B * C - k * C * (h + t) + A * k * h * t) /
        ((C - A * h) * (C - A * t)) := by
  field_simp
  ring

/-- The residual factor in `upperTraceGraphDifference` is odd when
`B,C` are odd and `A,k` are even. -/
theorem upperTraceGraphResidualOdd
    (A B C k h t : ℤ)
    (hA : Even A) (hB : Odd B) (hC : Odd C) (hk : Even k) :
    Odd (B * C - k * C * (h + t) + A * k * h * t) := by
  have hBC : Odd (B * C) := hB.mul hC
  have hsecond : Even (-k * C * (h + t)) := by
    rcases hk with ⟨k₀, rfl⟩
    exact even_iff_two_dvd.mpr ⟨-(k₀ * C * (h + t)), by ring⟩
  have hthird : Even (A * k * h * t) := by
    rcases hA with ⟨A₀, rfl⟩
    exact even_iff_two_dvd.mpr ⟨A₀ * k * h * t, by ring⟩
  simpa [sub_eq_add_neg] using (hBC.add_even hsecond).add_even hthird

/-- Including the odd prefactor `-d`, the complete numerator multiplying
the graph difference remains odd. -/
theorem upperTraceGraphMultiplierOdd
    (d A B C k h t : ℤ)
    (hd : Odd d) (hA : Even A) (hB : Odd B) (hC : Odd C) (hk : Even k) :
    Odd (-d * (B * C - k * C * (h + t) + A * k * h * t)) := by
  exact hd.neg.mul (upperTraceGraphResidualOdd A B C k h t hA hB hC hk)

/-- Cleared algebraic inequality behind the C = 3 density-assisted cap.
If H = K F and X ≤ K² H, then the natural density term, multiplied by
K³, dominates the fixed-source cap F D² / K. -/
theorem densityAssistedCapC3Cleared
    (F D K X H : ℚ)
    (hF : 0 ≤ F) (hH : H = K * F) (hX : X ≤ K ^ 2 * H) :
    F * D ^ 2 * X ≤ K ^ 3 * F ^ 2 * D ^ 2 := by
  rw [hH] at hX
  have hscale : 0 ≤ F * D ^ 2 := mul_nonneg hF (sq_nonneg D)
  have hmul := mul_le_mul_of_nonneg_left hX hscale
  calc
    F * D ^ 2 * X ≤ (F * D ^ 2) * (K ^ 2 * (K * F)) := by
      simpa only [mul_assoc] using hmul
    _ = K ^ 3 * F ^ 2 * D ^ 2 := by ring

/-- After writing `q = rβ` and `h' = rα`, the collision descends by `r`.
The remaining denominator is `b² - s K d h'` with this sign convention. -/
theorem normalizedUpperEndpointGraph
    (b f d q h' r alpha beta K s : ℚ)
    (hq : q = r * beta) (hh : h' = r * alpha) :
    let c := f - s * (d + 2 * K * q)
    q * b ^ 2 + d * (b + c) * h' / 2 =
      r * (beta * (b ^ 2 - s * K * d * h') +
        d * alpha * (b + f - s * d) / 2) := by
  subst q
  subst h'
  dsimp
  ring

/-- Difference factorization for the normalized graph
`Phi(d) = -d(B-sd)/(2(C-Ad))`. -/
theorem normalizedGraphDifference
    (d e A B C s : ℚ)
    (hd : C - A * d ≠ 0) (he : C - A * e ≠ 0) :
    -d * (B - s * d) / (2 * (C - A * d)) -
        (-e * (B - s * e) / (2 * (C - A * e))) =
      (d - e) * (-A * s * d * e - B * C + C * s * (d + e)) /
        (2 * (C - A * d) * (C - A * e)) := by
  field_simp
  ring

/-- Parity certificate for the divided numerator in
`normalizedGraphDifference`.  Here `B = 2 B₀`, `A = 2 A₀`, and `s = 2 s₀`.
The first and third terms are even, while `B₀ C` is odd. -/
theorem normalizedGraphDerivativeOdd
    (A₀ B₀ C s₀ d e : ℤ)
    (hB : Odd B₀) (hC : Odd C) (hd : Odd d) (he : Odd e) :
    Odd (-2 * A₀ * s₀ * d * e - B₀ * C + C * s₀ * (d + e)) := by
  have hfirst : Even (-2 * A₀ * s₀ * d * e) := by
    exact even_iff_two_dvd.mpr ⟨-A₀ * s₀ * d * e, by ring⟩
  have hsum : Even (d + e) := hd.add_odd he
  have hthird : Even (C * s₀ * (d + e)) := hsum.mul_left (C * s₀)
  have hmiddle : Odd (-B₀ * C) := (hB.neg.mul hC)
  simpa [sub_eq_add_neg] using (hfirst.add_odd hmiddle).add_even hthird

#print axioms upperEndpointTraceNumerator
#print axioms upperTraceGraphNormalization
#print axioms upperTraceGraphDifference
#print axioms upperTraceGraphResidualOdd
#print axioms upperTraceGraphMultiplierOdd
#print axioms densityAssistedCapC3Cleared
#print axioms normalizedUpperEndpointGraph
#print axioms normalizedGraphDifference
#print axioms normalizedGraphDerivativeOdd

end Agent4EndpointTraceIsometry
