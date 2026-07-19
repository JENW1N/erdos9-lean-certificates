import Mathlib.Tactic

/-!
# Algebraic certificate for the large reciprocal pair fibre

Put F = 4*r^2, so the modulus is F^2, and use the reduced reciprocal
phase G(x) = -x + F*x^2.  The two parity cases below certify that every
pair in the displayed family has the same phase sum modulo F^2.
-/

namespace SOL2PairFiberCounterexample

def F (r : ℤ) : ℤ := 4 * r ^ 2

def G (r x : ℤ) : ℤ := -x + F r * x ^ 2

def target (r : ℤ) : ℤ := 4 * r ^ 4 - 4 * r ^ 2 + r

/-- The polynomial G is the reciprocal phase -x/(1+Fx) modulo F^2. -/
theorem reciprocalReduction (r x : ℤ) :
    (1 + F r * x) * G r x = -x + (F r) ^ 2 * x ^ 3 := by
  simp only [F, G]
  ring

/-- Even parameter t=2u: the phase difference is an explicit multiple
of the modulus F^2. -/
theorem commonFiberEven (r u : ℤ) :
    let t := 2 * u
    let x := r * t
    let y := F r - r - x
    G r x + G r y - target r =
      (F r) ^ 2 *
        (4 * r ^ 2 - 4 * r * u - 2 * r + 2 * u ^ 2 + u) := by
  dsimp [F, G, target]
  ring

/-- Odd parameter t=2u+1: the same residue with the other explicit
integer quotient. -/
theorem commonFiberOdd (r u : ℤ) :
    let t := 2 * u + 1
    let x := r * t
    let y := F r - r - x
    G r x + G r y - target r =
      (F r) ^ 2 *
        (4 * r ^ 2 - 4 * r * u - 4 * r + 2 * u ^ 2 + 3 * u + 1) := by
  dsimp [F, G, target]
  ring

/-- The proposed fibre size is 4r; under F=4r^2 this equals
2*sqrt(F) in the exact algebraic form (2r)^2=F. -/
theorem fiberScale (r : ℤ) :
    (2 * r) ^ 2 = F r ∧ 4 * r = 2 * (2 * r) := by
  constructor
  · simp only [F]
    ring
  · ring

/-- The exponent computation behind 2^(L/4+1) when L=4n. -/
theorem exponentArithmetic (n : ℕ) :
    2 ^ (n + 1) = 2 * 2 ^ n := by
  rw [pow_succ]
  ring

end SOL2PairFiberCounterexample
