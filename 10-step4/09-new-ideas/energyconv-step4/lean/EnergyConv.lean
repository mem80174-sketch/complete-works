/-! Energy-conversion bookkeeping for the project step-4 run ().
    Lean 4 core only. Proves logic/arithmetic of the ledgers, not physics. -/

/-- One conversion stage: out + loss = input (energy ledger, natural units). -/
structure Stage where
  input : Nat
  out   : Nat
  loss  : Nat
  ledger : out + loss = input

theorem stage_out_le_in (s : Stage) : s.out ≤ s.input := by
  have := s.ledger; omega

/-- A chain where each stage feeds the next. Output never exceeds the first input. -/
def chainOK : List Stage → Prop
  | [] => True
  | [_] => True
  | a :: b :: rest => b.input ≤ a.out ∧ chainOK (b :: rest)

theorem chain_out_le_first_in : ∀ (a : Stage) (l : List Stage),
    chainOK (a :: l) → ∀ s ∈ (a :: l), s.out ≤ a.input
  | a, [], _, s, hs => by
      simp at hs; subst hs; exact stage_out_le_in s
  | a, b :: rest, h, s, hs => by
      simp [chainOK] at h
      have hab := h.1
      have ih := chain_out_le_first_in b rest h.2
      have ha := stage_out_le_in a
      simp at hs
      rcases hs with hs | hs
      · subst hs; exact ha
      · have := ih s (by simp; exact hs)
        have hb := stage_out_le_in b
        omega

/-- Carnot bound in integer form: with W + Qc = Qh and the entropy condition
    Qh*Tc ≤ Qc*Th (Clausius), the work satisfies W*Th ≤ Qh*(Th - Tc). -/
theorem carnot_bound (W Qh Qc Th Tc : Nat) (hE : W + Qc = Qh)
    (hS : Qh * Tc ≤ Qc * Th) (_hT : Tc ≤ Th) : W * Th ≤ Qh * (Th - Tc) := by
  have h1 : W * Th + Qc * Th = Qh * Th := by rw [← Nat.add_mul, hE]
  rw [Nat.mul_sub]; omega

/-- No heat-to-work without a temperature difference. -/
theorem no_work_without_dT (W Qh Qc T : Nat) (hE : W + Qc = Qh)
    (hS : Qh * T ≤ Qc * T) (hT : 0 < T) : W = 0 := by
  have : Qh ≤ Qc := Nat.le_of_mul_le_mul_right hS hT
  omega

/-- Refrigerator (cold path / supers) minimum work: Qc + W = Qh, Qc*Th ≤ Qh*Tc
    gives W*Tc ≥ Qc*(Th - Tc). -/
theorem fridge_min_work (W Qh Qc Th Tc : Nat) (hE : Qc + W = Qh)
    (hS : Qc * Th ≤ Qh * Tc) : Qc * (Th - Tc) ≤ W * Tc := by
  have h1: Qh * Tc = Qc * Tc + W * Tc:= by rw [← the owner, Nat.add_mul]
  rw [Nat.mul_sub]; omega

/-- Recapture never exceeds the unused remainder (standing  rule). -/
theorem recapture_le_unused (used total rec : Nat) (h : rec ≤ total - used) :
    used + rec ≤ total ∨ used > total := by omega

/-- A closed loop of stages returning to its own input cannot add energy. -/
theorem loop_no_gain (a b : Stage) (h1 : b.input ≤ a.out) (h2 : a.input ≤ b.out) :
    a.loss = 0 ∧ b.loss = 0 := by
  have := a.ledger; have := b.ledger; omega

/-- Energy forms and mat classes; every mat class has at least one route. -/
inductive Mat | metal | semiCrystalGlass | polymerComposite | superc | liquid | gas | plasma | gelFoam | phaseChange | bio
  deriving DecidableEq, Repr
inductive Route | potKin | kinElec | elecMotion | combustion | photosynth | battery | elecLight | solar | joule
  | thermoElec | heatEngine | wasteHeat | conduction | convection | radiation | friction | elastic | metabolism | phaseLatent | emRadio
  deriving DecidableEq, Repr
def uses : Mat → List Route
  | .metal => [.conduction, .joule, .kinElec, .elecMotion, .battery, .elastic, .emRadio]
  | .semiCrystalGlass => [.solar, .elecLight, .thermoElec, .conduction, .radiation]
  | .polymerComposite => [.elastic, .conduction, .friction]
  | .superc => [.joule, .emRadio]
  | .liquid => [.convection, .phaseLatent, .potKin, .heatEngine, .battery]
  | .gas => [.convection, .heatEngine, .combustion, .phaseLatent]
  | .plasma => [.elecLight, .radiation, .heatEngine]
  | .gelFoam => [.conduction, .convection, .phaseLatent]
  | .phaseChange => [.phaseLatent, .wasteHeat]
  | .bio => [.photosynth, .metabolism, .combustion]
def allMats : List Mat := [.metal, .semiCrystalGlass, .polymerComposite, .superc, .liquid, .gas, .plasma, .gelFoam, .phaseChange, .bio]
theorem every_mat_has_route : ∀ m ∈ allMats, (uses m).length > 0 := by decide
