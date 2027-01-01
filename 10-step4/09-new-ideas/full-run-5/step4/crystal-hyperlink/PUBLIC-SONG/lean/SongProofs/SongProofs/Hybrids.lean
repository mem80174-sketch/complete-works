import Mathlib

/-! Hybrid / look-elsewhere / blind-injection logic invariants (, late pass).
Lean checks the bookkeeping logic only, NOT any physics claim. -/

/-- Adding hybrid families never lowers the trial count. -/
theorem trials_monotone (base hybrids : List ℕ) : base.sum ≤ (base ++ hybrids).sum := by
  rw [List.sum_append]; exact Nat.le_add_right _ _

/-- Bonferroni-corrected p never decreases when more trials are counted. -/
theorem bonferroni_monotone (p : ℝ) (n m : ℕ) (hp : 0 ≤ p) (h : n ≤ m) : (n : ℝ) * p ≤ (m : ℝ) * p := by
  have : (n : ℝ) ≤ m := by exact_mod_cast h
  exact mul_le_mul_of_nonneg_right this hp

/-- Nested hybrid: if every parent parameter point is reproduced by some hybrid point, any lower bound on the
hybrid chi2 is a lower bound on the parent chi2 (so the hybrid best fit can only be as good or better). -/
theorem nested_bound {α β: Type*} (F: α → ℝ) (G: β → ℝ) (e: β → α) (the owner: ∀ y, F (e y) = G y)
    (c : ℝ) (hc : ∀ x, c ≤ F x) : ∀ y, c ≤ G y := by
  intro y; rw [← the owner y]; exact hc _

/-- BIC rule used for 'surprise combos': hybrid BIC below parent BIC iff the chi2 gain exceeds the extra-parameter penalty. -/
theorem bic_better_iff (c_h c_p k_h k_p lnN : ℝ) :
    c_h + k_h * lnN < c_p + k_p * lnN ↔ (k_h - k_p) * lnN < c_p - c_h := by
  constructor <;> intro h <;> nlinarith

/-- Blind unseal: a recovery rate is a fraction in [0, 1]. -/
theorem recovery_rate_le_one (r n : ℕ) (hn : 0 < n) (h : r ≤ n) : (r : ℝ) / n ≤ 1 := by
  have hn' : (0 : ℝ) < n := by exact_mod_cast hn
  rw [div_le_one hn']; exact_mod_cast h
