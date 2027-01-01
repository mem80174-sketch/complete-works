import Mathlib

/-! VIRTUAL-BENCH bookkeeping invariants (). Logic/code only, NOT physics. -/

/-- Four-number scoring: MDC = k * noise with k ≥ 0 preserves the ordering of the noise corners
(BEST ≤ NORMAL ≤ WORST noise gives BEST ≤ NORMAL ≤ WORST MDC). -/
theorem mdc_order (k nb nn nw : ℝ) (hk : 0 ≤ k) (h1 : nb ≤ nn) (h2 : nn ≤ nw) :
    k * nb ≤ k * nn ∧ k * nn ≤ k * nw :=
  ⟨mul_le_mul_of_nonneg_left h1 hk, mul_le_mul_of_nonneg_left h2 hk⟩

/-- Longer integration never worsens a white-noise MDC: m / √t ≤ m for t ≥ 1, m ≥ 0. -/
theorem integration_counter (m t : ℝ) (hm : 0 ≤ m) (ht : 1 ≤ t) : m / Real.sqrt t ≤ m := by
  have hs : 1 ≤ Real.sqrt t := by rw [show (1:ℝ) = Real.sqrt 1 from Real.sqrt_one.symm]; exact Real.sqrt_le_sqrt ht
  exact div_le_self hm hs

/-- CALIBRATE-FIRST gate: a forecast is published only if the twin is calibrated. -/
def mayForecast (calibrated : Bool) : Bool := calibrated
theorem uncalibrated_blocked : mayForecast false = false := rfl

/-- Varying only instrument parameters leaves a hypothesis coupling unchanged (the scoring map ignores it). -/
theorem coupling_fixed {I : Type*} (score : I → ℝ → ℝ × ℝ) (hs : ∀ i g, (score i g).2 = g) (i j : I) (g : ℝ) :
    (score i g).2 = (score j g).2 := by rw [hs, hs]
