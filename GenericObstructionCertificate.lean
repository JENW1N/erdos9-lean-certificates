import ObstructionCertificate
import StandaloneExceptionCriterion

/-!
# Arbitrary-budget periodic obstruction certificates

This file upgrades the executable level-three certificate framework to lists
of arbitrary bounded length.  A coverage certificate makes one of its moduli
divide every candidate prime remainder.  A second periodic modulus excludes
the only surviving case in which that divisor equals the prime remainder.

The final theorem has exactly the quantifier pattern needed for a negative
resolution of Erdős Problem 10: a valid certificate pair for every budget
implies unbounded exceptional integers for every budget.
-/

namespace Erdos10.Obstruction

open StandaloneErdos10

/-- Reduce every exponent into one common period. -/
def reduceExponents (L : Nat) (as : List Nat) : List Nat :=
  as.map (fun a => a % L)

@[simp] theorem reduceExponents_length (L : Nat) (as : List Nat) :
    (reduceExponents L as).length = as.length := by
  simp [reduceExponents]

theorem mem_reduceExponents_lt {L a : Nat} {as : List Nat}
    (hL : 0 < L) (ha : a ∈ reduceExponents L as) : a < L := by
  simp only [reduceExponents, List.mem_map] at ha
  rcases ha with ⟨b, _, rfl⟩
  exact Nat.mod_lt b hL

/-- Periodicity of individual powers extends to a whole exponent list. -/
theorem powTwoSum_mod_reduce {q L : Nat}
    (hq : 1 < q) (hperiod : modPow 2 L q = 1) (as : List Nat) :
    StandaloneErdos10.powTwoSum as % q =
      StandaloneErdos10.powTwoSum (reduceExponents L as) % q := by
  induction as with
  | nil => rfl
  | cons a as ih =>
      simp only [StandaloneErdos10.powTwoSum, reduceExponents, List.map_cons]
      exact modEq_add (pow_two_mod_periodic hq hperiod a) ih

/-- A certificate captures every exponent list of length at most `budget`
after reduction into its common period. -/
def Certificate.ValidUpTo (c : Certificate) (budget : Nat) : Prop :=
  0 < c.period ∧
    c.AllGood ∧
      ∀ rs : List Nat,
        rs.length ≤ budget →
          (∀ a ∈ rs, a < c.period) →
            AnyP (fun q =>
              c.GoodModulus q ∧
                c.target % q = StandaloneErdos10.powTwoSum rs % q) c.moduli

/-- The equality killer excludes `target = q + powerSum` for every capturing
modulus and every exponent list within the budget. -/
def EqualityKiller.ValidUpTo (killer : EqualityKiller)
    (c : Certificate) (budget : Nat) : Prop :=
  killer.GoodFor c ∧
    ∀ q ∈ c.moduli,
      ∀ rs : List Nat,
        rs.length ≤ budget →
          (∀ a ∈ rs, a < killer.period) →
            c.target % killer.modulus ≠
              (q + StandaloneErdos10.powTwoSum rs) % killer.modulus

private theorem primeLike_of_prime {p : Nat} (hp : Prime p) :
    PrimeLike p := by
  have hp2 : 2 ≤ p := hp.1
  refine ⟨by omega, ?_⟩
  intro d hd
  rcases hd with ⟨e, he⟩
  rcases hp.2 d e he with hd1 | he1
  · exact Or.inl hd1
  · right
    subst e
    simpa using he.symm

private theorem divisor_eq_prime {q p : Nat}
    (hq : 1 < q) (hp : PrimeLike p) (hqp : q ∣ p) : q = p := by
  rcases hp.2 q hqp with hq1 | hqp
  · omega
  · exact hqp

/-- A valid arbitrary-budget certificate and equality killer exclude every
prime-plus-power-list representation in their progression. -/
theorem no_primeLike_representationList
    (c : Certificate) (killer : EqualityKiller) (budget : Nat)
    (hc : c.ValidUpTo budget) (hk : killer.ValidUpTo c budget)
    (N p : Nat) (as : List Nat)
    (hclass : N % c.progression = c.target % c.progression)
    (hrep : N = p + StandaloneErdos10.powTwoSum as) (hp : PrimeLike p)
    (hlen : as.length ≤ budget) : False := by
  rcases hc with ⟨hcL, hcgood, hcover⟩
  let rs := reduceExponents c.period as
  have hrsLen : rs.length ≤ budget := by
    simpa [rs] using hlen
  have hrsLt : ∀ a ∈ rs, a < c.period := by
    intro a ha
    exact mem_reduceExponents_lt hcL (by simpa [rs] using ha)
  rcases (anyP_iff_exists_mem.mp (hcover rs hrsLen hrsLt)) with
    ⟨q, hqmem, hqgood, htargetq⟩
  have hNq : N % q = c.target % q :=
    mod_eq_of_progression hqgood.2.1 hclass
  have hsumq : StandaloneErdos10.powTwoSum as % q =
      StandaloneErdos10.powTwoSum rs % q := by
    simpa [rs] using powTwoSum_mod_reduce hqgood.1 hqgood.2.2 as
  have hmodq : N % q = StandaloneErdos10.powTwoSum as % q := by
    rw [hNq, htargetq]
    exact hsumq.symm
  have hqdiff : q ∣ N - StandaloneErdos10.powTwoSum as :=
    dvd_sub_of_mod_eq hmodq
  have hpEq : N - StandaloneErdos10.powTwoSum as = p := by omega
  have hqp : q ∣ p := by simpa [hpEq] using hqdiff
  have hqEq : q = p := divisor_eq_prime hqgood.1 hp hqp

  rcases hk with ⟨hkgood, hkill⟩
  rcases hkgood with ⟨hkL, hkm, hkmProg, hkperiod⟩
  let ks := reduceExponents killer.period as
  have hksLen : ks.length ≤ budget := by
    simpa [ks] using hlen
  have hksLt : ∀ a ∈ ks, a < killer.period := by
    intro a ha
    exact mem_reduceExponents_lt hkL (by simpa [ks] using ha)
  have hne := hkill q hqmem ks hksLen hksLt
  apply hne
  have hNk : N % killer.modulus = c.target % killer.modulus :=
    mod_eq_of_progression hkmProg hclass
  have hsumk : StandaloneErdos10.powTwoSum as % killer.modulus =
      StandaloneErdos10.powTwoSum ks % killer.modulus := by
    simpa [ks] using powTwoSum_mod_reduce hkm hkperiod as
  calc
    c.target % killer.modulus = N % killer.modulus := hNk.symm
    _ = (p + StandaloneErdos10.powTwoSum as) % killer.modulus := by rw [hrep]
    _ = (q + StandaloneErdos10.powTwoSum as) % killer.modulus := by rw [hqEq]
    _ = (q % killer.modulus +
          StandaloneErdos10.powTwoSum as % killer.modulus) %
          killer.modulus := Nat.add_mod ..
    _ = (q % killer.modulus +
          StandaloneErdos10.powTwoSum ks % killer.modulus) %
          killer.modulus := by rw [hsumk]
    _ = (q + StandaloneErdos10.powTwoSum ks) % killer.modulus :=
      (Nat.add_mod ..).symm

/-- Every member of the certified progression is exceptional at the stated
budget. -/
theorem exceptional_of_generic_certificate
    (c : Certificate) (killer : EqualityKiller) (budget N : Nat)
    (hc : c.ValidUpTo budget) (hk : killer.ValidUpTo c budget)
    (hclass : N % c.progression = c.target % c.progression) :
    Exceptional budget N := by
  intro hrep
  rcases hrep with ⟨p, as, hp, hlen, hEq⟩
  exact no_primeLike_representationList c killer budget hc hk N p as
    hclass hEq (primeLike_of_prime hp) hlen

/-- A positive certified progression supplies arbitrarily large exceptions. -/
theorem unboundedExceptions_of_generic_certificate
    (c : Certificate) (killer : EqualityKiller) (budget : Nat)
    (hprog : 0 < c.progression)
    (hc : c.ValidUpTo budget) (hk : killer.ValidUpTo c budget) :
    UnboundedExceptions budget := by
  intro N0
  let N := c.target + (N0 + 1) * c.progression
  have hN0 : N0 ≤ N := by
    dsimp [N]
    have hm : N0 ≤ (N0 + 1) * c.progression := by
      calc
        N0 ≤ N0 + 1 := Nat.le_succ N0
        _ = (N0 + 1) * 1 := by simp
        _ ≤ (N0 + 1) * c.progression :=
          Nat.mul_le_mul_left (N0 + 1) hprog
    omega
  have hclass : N % c.progression = c.target % c.progression := by
    dsimp [N]
    rw [Nat.add_mod]
    have hz : ((N0 + 1) * c.progression) % c.progression = 0 := by
      exact Nat.mul_mod_left _ _
    rw [hz, Nat.add_zero, Nat.mod_mod]
  exact ⟨N, hN0,
    exceptional_of_generic_certificate c killer budget N hc hk hclass⟩

/-- The exact all-budget certificate target for a negative resolution. -/
def HasGenericCertificateFamily : Prop :=
  ∀ budget : Nat,
    ∃ c : Certificate, ∃ killer : EqualityKiller,
      0 < c.progression ∧
        c.ValidUpTo budget ∧ killer.ValidUpTo c budget

/-- A generic certificate pair at every finite budget resolves the Erdős
statement in the negative. -/
theorem not_erdosProblem10_of_genericCertificateFamily
    (h : HasGenericCertificateFamily) : Not ErdosProblem10 := by
  apply not_erdosProblem10_of_unbounded_exceptions
  intro budget
  rcases h budget with ⟨c, killer, hprog, hc, hk⟩
  exact unboundedExceptions_of_generic_certificate
    c killer budget hprog hc hk

end Erdos10.Obstruction
