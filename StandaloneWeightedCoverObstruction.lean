import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/-!
# Weighted finite-union obstruction

This is the abstract counting theorem used by translation-orbit capacity
certificates.  Each row may capture an arbitrary finite fiber, overlaps are
allowed, and a nonnegative integer weight is assigned to every cell.
-/

namespace StandaloneWeightedCoverObstruction

open scoped BigOperators

variable {ι α : Type*} [DecidableEq ι] [DecidableEq α]

theorem sum_union_le (s t : Finset α) (w : α → Nat) :
    (∑ x ∈ s ∪ t, w x) ≤ (∑ x ∈ s, w x) + ∑ x ∈ t, w x := by
  calc
    (∑ x ∈ s ∪ t, w x) = ∑ x ∈ s ∪ (t \ s), w x := by
      rw [Finset.union_sdiff_self_eq_union]
    _ = (∑ x ∈ s, w x) + ∑ x ∈ t \ s, w x := by
      rw [Finset.sum_union Finset.disjoint_sdiff]
    _ ≤ (∑ x ∈ s, w x) + ∑ x ∈ t, w x := by
      exact Nat.add_le_add_left
        (Finset.sum_le_sum_of_subset Finset.sdiff_subset) _

theorem sum_biUnion_le (rows : Finset ι) (fiber : ι → Finset α)
    (w : α → Nat) :
    (∑ x ∈ rows.biUnion fiber, w x) ≤
      ∑ i ∈ rows, ∑ x ∈ fiber i, w x := by
  induction rows using Finset.induction_on with
  | empty => simp
  | @insert i rows hi ih =>
      rw [Finset.biUnion_insert, Finset.sum_insert hi]
      exact (sum_union_le (fiber i) (rows.biUnion fiber) w).trans
        (Nat.add_le_add_left ih _)

/-- If the sum of certified row capacities is strictly smaller than the
total cell weight, the row fibers cannot cover all cells. -/
theorem no_cover_of_weighted_capacities
    (rows : Finset ι) (cells : Finset α)
    (w : α → Nat) (fiber : ι → Finset α) (capacity : ι → Nat)
    (hcap : ∀ i ∈ rows,
      (∑ x ∈ fiber i, w x) ≤ capacity i)
    (hstrict : (∑ i ∈ rows, capacity i) < ∑ x ∈ cells, w x) :
    ¬ cells ⊆ rows.biUnion fiber := by
  intro hcover
  have hcells : (∑ x ∈ cells, w x) ≤
      ∑ x ∈ rows.biUnion fiber, w x :=
    Finset.sum_le_sum_of_subset hcover
  have hrows : (∑ x ∈ rows.biUnion fiber, w x) ≤
      ∑ i ∈ rows, capacity i := by
    exact (sum_biUnion_le rows fiber w).trans
      (Finset.sum_le_sum fun i hi => hcap i hi)
  exact (Nat.not_lt_of_ge (hcells.trans hrows)) hstrict

end StandaloneWeightedCoverObstruction
