import Mathlib

/-! STILL-POINT and DARK-PORT math checks ().
Credit: the project, with the AI assistant review (Project-tooling Bot).
Lean proves the math only, not the physics. -/

open Real

/-- Two equal-amplitude antiphase sinusoids from sources equidistant to a point sum to zero there, for all t. -/
theorem antiphase_cancel (A ω c r₁ r₂ : ℝ) (h : r₁ = r₂) :
    ∀ t : ℝ, A * Real.sin (ω * (t - r₁ / c)) + (-A) * Real.sin (ω * (t - r₂ / c)) = 0 := by
  intro t; subst h; ring

/-- Null-depth identity: |1 - (1+δ) e^{iφ}|² = δ² + 2(1+δ)(1 - cos φ). -/
theorem null_depth_sq (δ φ : ℝ) :
    Complex.normSq (1 - (1 + δ) * Complex.exp (φ * Complex.I)) = δ ^ 2 + 2 * (1 + δ) * (1 - Real.cos φ) := by
  rw [Complex.normSq_apply]
  have hre : (1 - (1 + (δ:ℂ)) * Complex.exp (φ * Complex.I)).re = 1 - (1 + δ) * Real.cos φ := by
    simp [Complex.exp_ofReal_mul_I_re, Complex.mul_re, Complex.exp_ofReal_mul_I_im]
  have the owner: (1 - (1 + (δ:ℂ)) * Complex.exp (φ * Complex.I)).im = -((1 + δ) * Real.sin φ):= by
    simp [Complex.exp_ofReal_mul_I_re, Complex.mul_im, Complex.exp_ofReal_mul_I_im]
  rw [hre, him]
  have hs := Real.sin_sq_add_cos_sq φ
  linear_combination (1 + δ) ^ 2 * hs

/-- With perfect amplitude match the null depth is governed by phase only. -/
theorem null_depth_matched (φ : ℝ) :
    Complex.normSq (1 - (1 + ((0:ℝ):ℂ)) * Complex.exp (φ * Complex.I)) = 2 * (1 - Real.cos φ) := by
  rw [null_depth_sq]; ring

/-- The null is never deeper than the amplitude mismatch alone allows: δ² ≤ |1-(1+δ)e^{iφ}|² for δ ≥ -1. -/
theorem null_floor_amp (δ φ : ℝ) (hδ : -1 ≤ δ) :
    δ ^ 2 ≤ Complex.normSq (1 - (1 + δ) * Complex.exp (φ * Complex.I)) := by
  rw [null_depth_sq]
  have hc := Real.cos_le_one φ
  nlinarith
