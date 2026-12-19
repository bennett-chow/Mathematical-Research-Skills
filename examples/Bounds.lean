/- Two different orders of quantifiers. Only Lean's core library is used. -/
namespace Bounds

theorem separate : ∀ n : Nat, ∃ C : Nat, n ≤ C :=
  fun n => ⟨n, Nat.le_refl n⟩

theorem noUniform : ¬ ∃ C : Nat, ∀ n : Nat, n ≤ C := by
  intro h
  obtain ⟨C, bound⟩ := h
  exact Nat.not_succ_le_self C (bound (C + 1))

end Bounds

#check Bounds.separate
#check Bounds.noUniform
#print axioms Bounds.separate
#print axioms Bounds.noUniform
