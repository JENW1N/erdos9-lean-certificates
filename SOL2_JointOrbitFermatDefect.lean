import Mathlib

/-!
# Exact certificate for the four-Fermat joint-orbit defect

The finite computation is over the genuine joint exponent orbit modulo
`lcm (2,4,8,16) = 16`.  It checks that the four divisibility events are
the four disjoint 2-adic rungs and certifies the two rational census values.
-/

namespace SOL2JointOrbitFermatDefect

def diff16 (a b : Fin 16) : Nat := (a.val + 16 - b.val) % 16

def kill (p : Nat) (a b : Fin 16) : Bool :=
  ((2 ^ a.val + 2 ^ b.val) % p == 0)

def rung (r : Nat) (a b : Fin 16) : Bool :=
  (diff16 a b) % (2 ^ (r + 1)) == 2 ^ r

def pairs : Finset (Fin 16 × Fin 16) := Finset.univ

def noFermatKill (a b : Fin 16) : Bool :=
  !(kill 3 a b) && !(kill 5 a b) && !(kill 17 a b) && !(kill 257 a b)

theorem exactRungClassification :
    ∀ a b : Fin 16,
      kill 3 a b = rung 0 a b ∧
      kill 5 a b = rung 1 a b ∧
      kill 17 a b = rung 2 a b ∧
      kill 257 a b = rung 3 a b := by
  native_decide

theorem exactRungCounts :
    (pairs.filter fun z => rung 0 z.1 z.2).card = 128 ∧
    (pairs.filter fun z => rung 1 z.1 z.2).card = 64 ∧
    (pairs.filter fun z => rung 2 z.1 z.2).card = 32 ∧
    (pairs.filter fun z => rung 3 z.1 z.2).card = 16 := by
  native_decide

theorem exactJointSurvivorCount :
    (pairs.filter fun z => noFermatKill z.1 z.2).card = 16 := by
  native_decide

theorem exactJointAndProductFactors :
    ((1 : ℚ) / 16) * (3 / 2) * (5 / 4) * (17 / 16) * (257 / 256)
        = 65535 / 524288 ∧
    ((1 : ℚ) / 2) * (3 / 4) * (7 / 8) * (15 / 16)
        = 315 / 1024 ∧
    ((315 : ℚ) / 1024) * (3 / 2) * (5 / 4) * (17 / 16) * (257 / 256)
        = 20643525 / 33554432 ∧
    ((20643525 : ℚ) / 33554432) / (65535 / 524288) = 315 / 64 := by
  norm_num

theorem explicitSurvivingProgression :
    ∀ a b : Fin 16, a = b → noFermatKill a b = true := by
  native_decide

#print axioms exactRungClassification
#print axioms exactRungCounts
#print axioms exactJointSurvivorCount
#print axioms exactJointAndProductFactors
#print axioms explicitSurvivingProgression

end SOL2JointOrbitFermatDefect
