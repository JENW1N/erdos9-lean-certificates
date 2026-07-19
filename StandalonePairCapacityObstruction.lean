import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/-!
# Abstract two-level capacity obstruction

This file formalizes the finite-union argument used by
`PAIR_CAPACITY_OBSTRUCTION.md`.  It is deliberately independent of powers of
two: an application supplies the exact singleton and pair fiber bounds.
-/

namespace StandalonePairCapacityObstruction

open scoped BigOperators

variable {ι α β : Type*}
variable [DecidableEq ι] [DecidableEq α] [DecidableEq β]

/-- If the rows classified as `inside` need enough singleton capacity to
cover `singles`, but every such selection has total pair capacity strictly
smaller than `pairs.card`, then the two universes cannot both be covered. -/
theorem no_two_level_cover_of_capacity
    (rows : Finset ι)
    (singles : Finset α) (pairs : Finset β)
    (inside : ι → Prop) [DecidablePred inside]
    (singleCap pairInsideCap pairOutsideCap : ι → Nat)
    (singleFiber : ι → Finset α) (pairFiber : ι → Finset β)
    (hsingleInside : ∀ i ∈ rows, inside i →
      (singleFiber i).card ≤ singleCap i)
    (hsingleOutside : ∀ i ∈ rows, ¬ inside i →
      (singleFiber i).card = 0)
    (hpairInside : ∀ i ∈ rows, inside i →
      (pairFiber i).card ≤ pairInsideCap i)
    (hpairOutside : ∀ i ∈ rows, ¬ inside i →
      (pairFiber i).card ≤ pairOutsideCap i)
    (hcapacity : ∀ chosen : Finset ι, chosen ⊆ rows →
      singles.card ≤ ∑ i ∈ chosen, singleCap i →
      (∑ i ∈ chosen, pairInsideCap i) +
          (∑ i ∈ rows \ chosen, pairOutsideCap i) < pairs.card) :
    ¬(singles ⊆ rows.biUnion singleFiber ∧
      pairs ⊆ rows.biUnion pairFiber) := by
  intro hcovers
  rcases hcovers with ⟨hsingleCover, hpairCover⟩
  let chosen := rows.filter inside
  have hchosen : chosen ⊆ rows := Finset.filter_subset _ _
  have hsingleUnion :
      singles.card ≤ ∑ i ∈ rows, (singleFiber i).card :=
    (Finset.card_le_card hsingleCover).trans Finset.card_biUnion_le
  have hsingleTerm : ∀ i ∈ rows,
      (singleFiber i).card ≤ if inside i then singleCap i else 0 := by
    intro i hi
    by_cases hinside : inside i
    · simpa [hinside] using hsingleInside i hi hinside
    · simp [hinside, hsingleOutside i hi hinside]
  have hsingleSum :
      (∑ i ∈ rows, (singleFiber i).card) ≤
        ∑ i ∈ rows, if inside i then singleCap i else 0 :=
    Finset.sum_le_sum fun i hi => hsingleTerm i hi
  have hsingleChosen : singles.card ≤ ∑ i ∈ chosen, singleCap i := by
    calc
      singles.card ≤ ∑ i ∈ rows, (singleFiber i).card := hsingleUnion
      _ ≤ ∑ i ∈ rows, if inside i then singleCap i else 0 := hsingleSum
      _ = ∑ i ∈ chosen, singleCap i := by
        simp [chosen, Finset.sum_filter]
  have hpairUnion :
      pairs.card ≤ ∑ i ∈ rows, (pairFiber i).card :=
    (Finset.card_le_card hpairCover).trans Finset.card_biUnion_le
  have hpairTerm : ∀ i ∈ rows,
      (pairFiber i).card ≤
        if inside i then pairInsideCap i else pairOutsideCap i := by
    intro i hi
    by_cases hinside : inside i
    · simpa [hinside] using hpairInside i hi hinside
    · simpa [hinside] using hpairOutside i hi hinside
  have hpairSum :
      (∑ i ∈ rows, (pairFiber i).card) ≤
        ∑ i ∈ rows,
          if inside i then pairInsideCap i else pairOutsideCap i :=
    Finset.sum_le_sum fun i hi => hpairTerm i hi
  have hsplit :
      (∑ i ∈ rows,
          if inside i then pairInsideCap i else pairOutsideCap i) =
        (∑ i ∈ chosen, pairInsideCap i) +
          (∑ i ∈ rows \ chosen, pairOutsideCap i) := by
    let f := fun i ↦
      if inside i then pairInsideCap i else pairOutsideCap i
    calc
      ∑ i ∈ rows, f i =
          ∑ i ∈ chosen ∪ (rows \ chosen), f i := by
            rw [Finset.union_sdiff_of_subset hchosen]
      _ = (∑ i ∈ chosen, f i) +
          (∑ i ∈ rows \ chosen, f i) := by
            rw [Finset.sum_union Finset.disjoint_sdiff]
      _ = (∑ i ∈ chosen, pairInsideCap i) +
          (∑ i ∈ rows \ chosen, pairOutsideCap i) := by
            apply congrArg₂ (fun a b : Nat ↦ a + b)
            · apply Finset.sum_congr rfl
              intro i hi
              have hinside : inside i := (Finset.mem_filter.mp hi).2
              simp [f, hinside]
            · apply Finset.sum_congr rfl
              intro i hi
              have hiRows : i ∈ rows := (Finset.mem_sdiff.mp hi).1
              have hiChosen : i ∉ chosen := (Finset.mem_sdiff.mp hi).2
              have houtside : ¬ inside i := by
                intro hinside
                exact hiChosen (Finset.mem_filter.mpr ⟨hiRows, hinside⟩)
              simp [f, houtside]
  have hstrict := hcapacity chosen hchosen hsingleChosen
  have : pairs.card < pairs.card := by
    calc
      pairs.card ≤ ∑ i ∈ rows, (pairFiber i).card := hpairUnion
      _ ≤ ∑ i ∈ rows,
          if inside i then pairInsideCap i else pairOutsideCap i := hpairSum
      _ = (∑ i ∈ chosen, pairInsideCap i) +
          (∑ i ∈ rows \ chosen, pairOutsideCap i) := hsplit
      _ < pairs.card := hstrict
  exact Nat.lt_irrefl _ this

end StandalonePairCapacityObstruction
