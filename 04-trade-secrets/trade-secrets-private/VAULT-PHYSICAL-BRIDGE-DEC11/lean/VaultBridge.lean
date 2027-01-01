/-
  PRIVATE - TRADE SECRET - DO NOT SHARE
  ref-item-159: vault physical bridge platform interlock.
  Scope of what is proven: the discrete interlock logic below. The position variable is
  an angle (Mode A rotating turret) or a cam slide position (Mode B non-rotating
  quick-connect); the logic is identical. Not proven here: any physical property
  (shutter opacity, spring force, wear, sensor accuracy), and double faults
  (a jam plus a power loss together are outside the single-fault claims, though the
  mutual-exclusion invariant itself still holds in every reachable state).
-/

namespace VaultBridge

/-- Platform or cam position. ing = facing ingress port, vault = facing vault port,
    perp = perpendicular rest (dead zone), midI and midV are in-between positions. -/
inductive Pos where
  | ing | midI | perp | midV | vault
deriving Repr, DecidableEq

/-- Moves allowed per single step of the crank or motor: neighbours only. -/
def adj : Pos -> Pos -> Bool
  | .ing, .midI => true
  | .midI, .ing => true
  | .midI, .perp => true
  | .perp, .midI => true
  | .perp, .midV => true
  | .midV, .perp => true
  | .midV, .vault => true
  | .vault, .midV => true
  | _, _ => false

structure St where
  pos : Pos
  iOpen : Bool   -- ingress shutter open
  vOpen : Bool   -- vault shutter open
  iPow : Bool    -- ingress-side drive/link powered
  vPow : Bool    -- vault-side drive/link powered
  jI : Bool      -- ingress shutter jammed (frozen where it is)
  jV : Bool      -- vault shutter jammed
deriving Repr, DecidableEq

/-- Safe baseline: platform risen, facing perpendicular, everything closed and unpowered. -/
def init : St :=
  { pos := .perp, iOpen := false, vOpen := false, iPow := false, vPow := false,
    jI := false, jV := false }

/-- Everything closed and unpowered. -/
def Quiet (s : St) : Prop :=
  s.iOpen = false /\ s.vOpen = false /\ s.iPow = false /\ s.vPow = false

inductive Step : St -> St -> Prop where
  | openI (s : St) : s.pos = .ing -> s.iOpen = false -> s.vOpen = false -> s.vPow = false ->
      s.jI = false -> Step s { s with iOpen := true }
  | openV (s : St) : s.pos = .vault -> s.vOpen = false -> s.iOpen = false -> s.iPow = false ->
      s.jV = false -> Step s { s with vOpen := true }
  | powI (s : St) : s.iOpen = true -> s.vOpen = false -> Step s { s with iPow := true }
  | powV (s : St) : s.vOpen = true -> s.iOpen = false -> Step s { s with vPow := true }
  | unpowI (s : St) : Step s { s with iPow := false }
  | unpowV (s : St) : Step s { s with vPow := false }
  | closeI (s : St) : s.jI = false -> Step s { s with iOpen := false, iPow := false }
  | closeV (s : St) : s.jV = false -> Step s { s with vOpen := false, vPow := false }
  | rotate (s : St) (p : Pos) : Quiet s -> adj s.pos p = true -> Step s { s with pos := p }
  | powerLoss (s : St) : Step s { s with iOpen := (s.jI && s.iOpen), vOpen := (s.jV && s.vOpen),
                                         iPow := false, vPow := false }
  | jamI (s : St) : Step s { s with jI := true }
  | jamV (s : St) : Step s { s with jV := true }
  | crankStop (s : St) : Step s s

inductive Star : St -> St -> Prop where
  | refl (s : St) : Star s s
  | tail {a b c : St} : Star a b -> Step b c -> Star a c

def Inv (s : St) : Prop :=
  (s.iOpen = true -> s.pos = .ing /\ s.vOpen = false /\ s.vPow = false) /\
  (s.vOpen = true -> s.pos = .vault /\ s.iOpen = false /\ s.iPow = false) /\
  (s.iPow = true -> s.iOpen = true) /\
  (s.vPow = true -> s.vOpen = true)

theorem inv_init : Inv init := by
  simp [Inv, init]

theorem inv_step {s t : St} (h : Step s t) (hi : Inv s) : Inv t := by
  obtain ⟨h1, h2, h3, h4⟩ := hi
  cases h <;> simp_all [Inv, Quiet]

theorem inv_star {a b : St} (h : Star a b) (hi : Inv a) : Inv b := by
  induction h with
  | refl => exact hi
  | tail _ hs ih => exact inv_step hs ih

theorem reach_inv {s : St} (h : Star init s) : Inv s := inv_star h inv_init

/-- T1 Mutual exclusion: never both shutters open in any reachable state. -/
theorem mutual_exclusion {s : St} (h : Star init s) : Not (s.iOpen = true /\ s.vOpen = true) := by
  intro ⟨a, b⟩
  obtain ⟨h1, _, _, _⟩ := reach_inv h
  have := (h1 a).2.1
  simp_all

/-- T2 Never both links powered at once. -/
theorem never_both_powered {s : St} (h : Star init s) : Not (s.iPow = true /\ s.vPow = true) := by
  intro ⟨a, b⟩
  obtain ⟨_, _, h3, h4⟩ := reach_inv h
  exact mutual_exclusion h ⟨h3 a, h4 b⟩

/-- T3 No direct ingress-to-vault data path in any reachable state: a live path would need
    both shutters open and both links powered. -/
theorem no_direct_path {s : St} (h : Star init s) :
    Not (s.iOpen = true /\ s.vOpen = true /\ s.iPow = true /\ s.vPow = true) := by
  intro ⟨a, b, _, _⟩
  exact mutual_exclusion h ⟨a, b⟩

/-- T4 A shutter is open only when the platform faces that port. -/
theorem open_only_at_face {s : St} (h : Star init s) :
    (s.iOpen = true -> s.pos = .ing) /\ (s.vOpen = true -> s.pos = .vault) := by
  obtain ⟨h1, h2, _, _⟩ := reach_inv h
  exact ⟨fun v => (h1 v).1, fun v => (h2 v).1⟩

/-- T5 Power is on only while the matching shutter is open. -/
theorem power_only_when_open {s : St} (h : Star init s) :
    (s.iPow = true -> s.iOpen = true) /\ (s.vPow = true -> s.vOpen = true) := by
  obtain ⟨_, _, h3, h4⟩ := reach_inv h
  exact ⟨h3, h4⟩

/-- T6 One step never jumps from ingress-facing to vault-facing. -/
theorem no_direct_jump {s t : St} (h : Step s t) (hs : s.pos = .ing) : Not (t.pos = .vault) := by
  intro hv
  cases h <;> simp_all [adj]

/-- T7 One step from ingress-facing lands only on ingress or the in-between position. -/
theorem from_ing_step {s t : St} (h : Step s t) (hs : s.pos = .ing) :
    t.pos = .ing \/ t.pos = .midI := by
  cases h <;> simp_all
  rename_i p q r
  cases p <;> simp_all [adj]

/-- Lemma for the dead-zone theorem. -/
theorem dead_zone_aux {a c : St} (h : Star a c) (ha : a.pos = .ing) :
    c.pos = .ing \/ c.pos = .midI \/
      (exists b, Star a b /\ b.pos = .perp /\ Quiet b) := by
  induction h with
  | refl => exact Or.inl ha
  | @tail b c hab hbc ih =>
      cases hbc with
      | rotate p q r =>
          rcases ih with h0 | h0 | ⟨w, hw1, hw2, hw3⟩
          . cases p
            all_goals first
              | (left; rfl)
              | (right; left; rfl)
              | (exfalso; simp [h0, adj] at r)
          . cases p
            all_goals first
              | (left; rfl)
              | (right; left; rfl)
              | (right; right; exact ⟨_, Star.tail hab (Step.rotate _ _ q r), rfl, q⟩)
              | (exfalso; simp [h0, adj] at r)
          . exact Or.inr (Or.inr ⟨w, hw1, hw2, hw3⟩)
      | openI _ _ _ _ _ => simpa using ih
      | openV _ _ _ _ _ => simpa using ih
      | powI _ _ => simpa using ih
      | powV _ _ => simpa using ih
      | unpowI => simpa using ih
      | unpowV => simpa using ih
      | closeI _ => simpa using ih
      | closeV _ => simpa using ih
      | powerLoss => simpa using ih
      | jamI => simpa using ih
      | jamV => simpa using ih
      | crankStop => exact ih

/-- T8 Mandatory dead zone: any run from an ingress-facing state to a vault-facing state
    passes through a perpendicular state that is fully closed and unpowered. -/
theorem dead_zone {a c : St} (h : Star a c) (ha : a.pos = .ing) (hc : c.pos = .vault) :
    exists b, Star a b /\ b.pos = .perp /\ Quiet b := by
  rcases dead_zone_aux h ha with h0 | h0 | h0
  . simp_all
  . simp_all
  . exact h0

theorem dead_zone_aux' {a c : St} (h : Star a c) (ha : a.pos = .vault) :
    c.pos = .vault \/ c.pos = .midV \/
      (exists b, Star a b /\ b.pos = .perp /\ Quiet b) := by
  induction h with
  | refl => exact Or.inl ha
  | @tail b c hab hbc ih =>
      cases hbc with
      | rotate p q r =>
          rcases ih with h0 | h0 | ⟨w, hw1, hw2, hw3⟩
          . cases p
            all_goals first
              | (left; rfl)
              | (right; left; rfl)
              | (exfalso; simp [h0, adj] at r)
          . cases p
            all_goals first
              | (left; rfl)
              | (right; left; rfl)
              | (right; right; exact ⟨_, Star.tail hab (Step.rotate _ _ q r), rfl, q⟩)
              | (exfalso; simp [h0, adj] at r)
          . exact Or.inr (Or.inr ⟨w, hw1, hw2, hw3⟩)
      | openI _ _ _ _ _ => simpa using ih
      | openV _ _ _ _ _ => simpa using ih
      | powI _ _ => simpa using ih
      | powV _ _ => simpa using ih
      | unpowI => simpa using ih
      | unpowV => simpa using ih
      | closeI _ => simpa using ih
      | closeV _ => simpa using ih
      | powerLoss => simpa using ih
      | jamI => simpa using ih
      | jamV => simpa using ih
      | crankStop => exact ih

/-- T9 Same dead-zone rule in the other direction (vault-facing to ingress-facing). -/
theorem dead_zone_back {a c : St} (h : Star a c) (ha : a.pos = .vault) (hc : c.pos = .ing) :
    exists b, Star a b /\ b.pos = .perp /\ Quiet b := by
  rcases dead_zone_aux' h ha with h0 | h0 | h0
  . simp_all
  . simp_all
  . exact h0

/-- T10 Mid-turn stop: in every reachable state away from a face (in-between or perpendicular),
    both shutters are closed and both links are unpowered. A crank that stops mid-turn leaves
    the platform in such a state. -/
theorem mid_turn_closed {s : St} (h : Star init s)
    (hp : s.pos = .midI \/ s.pos = .perp \/ s.pos = .midV) : Quiet s := by
  obtain ⟨h1, h2, h3, h4⟩ := reach_inv h
  unfold Quiet
  rcases hp with x | x | x <;> simp_all

/-- T11 Crank stop is a stutter: it changes nothing, so a stalled crank cannot open anything. -/
theorem crank_stop_changes_nothing (s : St) : Step s s := Step.crankStop s

/-- T12 Power loss with no jam present: both shutters closed, both links unpowered. -/
theorem power_loss_fail_closed (s : St) (h1 : s.jI = false) (h2 : s.jV = false) :
    Quiet { s with iOpen := (s.jI && s.iOpen), vOpen := (s.jV && s.vOpen),
                   iPow := false, vPow := false } := by
  simp [Quiet, h1, h2]

/-- T13 Any single step from a reachable state (power loss included) never leaves both
    shutters open, even with a jam present. -/
theorem step_never_both {s t : St} (h : Star init s) (ht : Step s t) :
    Not (t.iOpen = true /\ t.vOpen = true) :=
  mutual_exclusion (Star.tail h ht)

/-- T14 A jam is permanent (nothing in the model clears it). -/
theorem jam_sticky {s t : St} (h : Step s t) :
    (s.jI = true -> t.jI = true) /\ (s.jV = true -> t.jV = true) := by
  cases h <;> simp_all

/-- T15 A shutter jammed closed never opens. -/
theorem jammed_closed_never_opens {s t : St} (h : Step s t) (hj : s.jI = true)
    (hc : s.iOpen = false) : t.iOpen = false := by
  cases h <;> simp_all

theorem jammed_closed_never_opens_v {s t : St} (h : Step s t) (hj : s.jV = true)
    (hc : s.vOpen = false) : t.vOpen = false := by
  cases h <;> simp_all

/-- T16 A shutter that is open keeps the platform from rotating away. -/
theorem open_blocks_rotation {s t : St} (h : Step s t) (ho : s.iOpen = true) :
    t.pos = s.pos := by
  cases h <;> simp_all [Quiet]

theorem open_blocks_rotation_v {s t : St} (h : Step s t) (ho : s.vOpen = true) :
    t.pos = s.pos := by
  cases h <;> simp_all [Quiet]

/-- T17 Jammed or not, an open ingress shutter means the vault side is closed and unpowered
    and the platform faces ingress. -/
theorem open_other_closed {s : St} (h : Star init s) (ho : s.iOpen = true) :
    s.vOpen = false /\ s.vPow = false /\ s.pos = .ing := by
  obtain ⟨h1, _, _, _⟩ := reach_inv h
  obtain ⟨x, y, z⟩ := h1 ho
  exact ⟨y, z, x⟩

/-- Non-vacuity T18: a full ingress receive state is reachable. -/
theorem ingress_receive_reachable :
    exists s, Star init s /\ s.iOpen = true /\ s.iPow = true /\ s.pos = .ing := by
  let s1 : St := { init with pos := .midI }
  let s2 : St := { s1 with pos := .ing }
  let s3 : St := { s2 with iOpen := true }
  let s4 : St := { s3 with iPow := true }
  have e1 : Step init s1 := Step.rotate init .midI ⟨rfl, rfl, rfl, rfl⟩ rfl
  have e2 : Step s1 s2 := Step.rotate s1 .ing ⟨rfl, rfl, rfl, rfl⟩ rfl
  have e3 : Step s2 s3 := Step.openI s2 rfl rfl rfl rfl rfl
  have e4 : Step s3 s4 := Step.powI s3 rfl rfl
  exact ⟨s4, Star.tail (Star.tail (Star.tail (Star.tail (Star.refl init) e1) e2) e3) e4,
    rfl, rfl, rfl⟩

/-- Non-vacuity T19: a full vault send state is reachable too. -/
theorem vault_send_reachable :
    exists s, Star init s /\ s.vOpen = true /\ s.vPow = true /\ s.pos = .vault := by
  let s1 : St := { init with pos := .midV }
  let s2 : St := { s1 with pos := .vault }
  let s3 : St := { s2 with vOpen := true }
  let s4 : St := { s3 with vPow := true }
  have e1 : Step init s1 := Step.rotate init .midV ⟨rfl, rfl, rfl, rfl⟩ rfl
  have e2 : Step s1 s2 := Step.rotate s1 .vault ⟨rfl, rfl, rfl, rfl⟩ rfl
  have e3 : Step s2 s3 := Step.openV s2 rfl rfl rfl rfl rfl
  have e4 : Step s3 s4 := Step.powV s3 rfl rfl
  exact ⟨s4, Star.tail (Star.tail (Star.tail (Star.tail (Star.refl init) e1) e2) e3) e4,
    rfl, rfl, rfl⟩

end VaultBridge
