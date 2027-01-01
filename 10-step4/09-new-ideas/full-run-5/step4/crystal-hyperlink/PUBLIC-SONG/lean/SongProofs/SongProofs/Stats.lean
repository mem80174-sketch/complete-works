import Mathlib

/-! Prereg threshold and noise checks (). Lean proves the math only. -/

/-- Minimum detectable effect: zβ ≤ (a - zα σ)/σ exactly when a ≥ (zα + zβ) σ, for σ > 0. -/
theorem mde_iff (a σ zα zβ : ℝ) (hσ : 0 < σ) :
    zβ ≤ (a - zα * σ) / σ ↔ (zα + zβ) * σ ≤ a := by
  rw [le_div_iff₀ hσ]; constructor <;> intro h <;> linarith

/-- Šidák vs Bonferroni: 1-(1-p)^n ≤ n·p for 0 ≤ p ≤ 1. -/
theorem sidak_le_bonferroni (p : ℝ) (n : ℕ) (h0 : 0 ≤ p) (h1 : p ≤ 1) :
    1 - (1 - p) ^ n ≤ n * p := by
  have := one_add_mul_le_pow (show (-2:ℝ) ≤ -p by linarith) n
  have e : (1 + -p) = 1 - p := by ring
  rw [e] at this
  linarith

/-- A fixed anti-wave cannot cancel random noise: for any fixed s, ∑ (nᵢ - s)² ≥ ∑ (nᵢ - mean)². -/
theorem fixed_antiwave_cannot_cancel {N : ℕ} (hN : 0 < N) (n : Fin N → ℝ) (s : ℝ) :
    ∑ i, (n i - (∑ j, n j) / N) ^ 2 ≤ ∑ i, (n i - s) ^ 2 := by
  set m := (∑ j, n j) / N with hm
  have hNr : (N:ℝ) ≠ 0 := by exact_mod_cast hN.ne'
  have hsum : ∑ i, (n i - m) = 0 := by
    rw [Finset.sum_sub_distrib]; simp [hm]; field_simp; ring
  have key : ∑ i, (n i - s) ^ 2 = ∑ i, (n i - m) ^ 2 + N * (m - s) ^ 2 := by
    have : ∀ i, (n i - s) ^ 2 = (n i - m) ^ 2 + 2 * (m - s) * (n i - m) + (m - s) ^ 2 := by intro i; ring
    simp_rw [this, Finset.sum_add_distrib, ← Finset.mul_sum, hsum]; simp
  rw [key]
  have : 0 ≤ (N:ℝ) * (m - s) ^ 2 := by positivity
  linarith

/-- Optical lever: the small-angle reading 2Lθ never exceeds the flat-screen displacement L·tan(2θ), 0 < 2θ < π/2. -/
theorem lever_small_angle_under (L θ : ℝ) (hL : 0 ≤ L) (h0 : 0 < 2 * θ) (h1 : 2 * θ < Real.pi / 2) :
    L * (2 * θ) ≤ L * Real.tan (2 * θ) := by
  have := Real.lt_tan h0 h1
  exact mul_le_mul_of_nonneg_left this.le hL
