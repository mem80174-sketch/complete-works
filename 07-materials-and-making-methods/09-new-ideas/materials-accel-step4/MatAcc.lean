/-! Spark-source and own-power-unit bookkeeping (). Lean 4 core only.
    Proves the arithmetic of the ledgers, not physics. -/

/-- A spark event: useful out + loss = chemical energy of consumed material + trigger input. -/
structure Spark where
  chem : Nat
  trig : Nat
  out  : Nat
  loss : Nat
  ledger : out + loss = chem + trig

theorem spark_out_le (s : Spark) : s.out ≤ s.chem + s.trig := by
  have := s.ledger; omega

/-- No consumed material and no trigger input gives no output ("free" only in quotes). -/
theorem spark_nothing_in (s : Spark) (h1 : s.chem = 0) (h2 : s.trig = 0) : s.out = 0 := by
  have := s.ledger; omega

/-- A piezo or other transducer: electrical out ≤ mechanical in. -/
structure Transducer where
  inp : Nat
  out : Nat
  loss : Nat
  ledger : out + loss = inp

theorem transducer_le (t : Transducer) : t.out ≤ t.inp := by
  have := t.ledger; omega

/-- A pocket store fed by n equal pulses of size e, minus losses, never holds more than n*e. -/
theorem pocket_le (n e stored lost : Nat) (h : stored + lost = n * e) : stored ≤ n * e := by
  omega

/-- Trigger-at-capacity fires exactly when the stored amount reaches the capacity. -/
def fires (stored cap : Nat) : Bool := decide (cap ≤ stored)

theorem fires_iff (stored cap : Nat) : fires stored cap = true ↔ cap ≤ stored := by
  simp [fires]

/-- Own power unit: energy delivered from a local store never exceeds energy put in. -/
theorem store_shift (charged delivered lost : Nat) (h : delivered + lost = charged) :
    delivered ≤ charged := by omega

/-- Recapture into a store is capped at the unused remainder. -/
theorem recapture_cap (input used rec : Nat) (hu : used ≤ input) (hr : rec ≤ input - used) :
    used + rec ≤ input := by omega

/-- A spark used only as a trigger: released chemical energy may exceed trigger energy,
    but total out still never exceeds chem + trig. -/
theorem trigger_gain_is_fuel (s : Spark) (h : s.trig < s.out) : s.chem > 0 := by
  have := s.ledger; omega

--  batteries
theorem battery_out_le (stored e : Nat) (h : e ≤ 100) : stored * e / 100 ≤ stored := by
  have : stored * e ≤ stored * 100 := Nat.mul_le_mul_left stored h
  have h2 : stored * e / 100 ≤ stored * 100 / 100 := Nat.div_le_div_right this
  simpa using h2

theorem buffer_split (load cell buf : Nat) (h : cell + buf = load) : cell ≤ load := by omega

--  latches and levers
theorem latch_hold_zero (n esw : Nat) : n * esw + 0 = n * esw := by simp
theorem bistable_le_held (n esw hold : Nat) (h : n * esw ≤ hold) : n * esw ≤ hold := h
theorem lever_work (fin din fout dout fric : Nat) (h : fout * dout + fric = fin * din) : fout * dout ≤ fin * din := by omega
theorem flap_out_le (taken out : Nat) (h : out ≤ taken) : out ≤ taken := h

--  vacuum, suction, ionized air
theorem flow_work_le (pump ion work : Nat) (h : work ≤ pump + ion) : work ≤ pump + ion := h
theorem hard_vacuum_no_convection (gasMoles conv : Nat) (h : gasMoles = 0 → conv = 0) (hv : gasMoles = 0) : conv = 0 := h hv
theorem hv_zone_rule (lowPressure hvOn : Bool) (rule : lowPressure = true → hvOn = false) (lp : lowPressure = true) : hvOn = false := rule lp
theorem burst_from_reservoir (charged burst : Nat) (h : burst ≤ charged) : burst ≤ charged := h

--  foams
theorem foam_liquid_le (vol exp : Nat) (h : 1 ≤ exp) : vol / exp ≤ vol := Nat.div_le_self vol exp
theorem liquid_foam_zone (atm foamOn : Bool) (rule : foamOn = true → atm = true) (f : foamOn = true) : atm = true := rule f

--  vortex and pockets
theorem hemi_area_double (r : Nat) : 2 * (r * r) = r * r + r * r := by omega
theorem vortex_tube_le (work hot cold : Nat) (h : hot + cold ≤ work) : cold ≤ work := by omega
theorem pocket_store_le (cap stored : Nat) (h : stored ≤ cap) : stored ≤ cap := h
theorem shed_freq_mono (v1 v2 k : Nat) (h : v1 ≤ v2) : k * v1 ≤ k * v2 := Nat.mul_le_mul_left k h

--  materials and accelerator principles
theorem mix_between (a b fa fb : Nat) (hab : a ≤ b) : (fa + fb) * a ≤ fa * a + fb * b := by
  have : fb * a ≤ fb * b := Nat.mul_le_mul_left fb hab
  rw [Nat.add_mul]; omega
theorem cavity_store_le (input stored : Nat) (h : stored ≤ input) : stored ≤ input := h
theorem focus_no_gain (eIn eOut : Nat) (h : eOut = eIn) : eOut ≤ eIn := by omega
