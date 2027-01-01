/-! Syldrun safety rules — big run  ( "Include lean into runs").
    Lean 4 core only. Abstract decision logic only: no owner codes, no recipes,
    no physics. 100% the project. PRIVATE / trade-secret-adjacent; do not publish. -/
namespace Syldrun

inductive Intent | normal | kill | duress | unknown deriving DecidableEq, Repr
inductive Mode | test | live deriving DecidableEq, Repr
inductive Outcome | unlock | killReported | killFired | duressUnlock | reject
  deriving DecidableEq, Repr

structure Req where
  isOwner : Bool
  intent  : Intent
  mode    : Mode

/-- Switchoff decision (– flow, owner-only, test mode never wipes). -/
def decideReq (r : Req) : Outcome :=
  if r.isOwner = false then .reject else
  match r.intent, r.mode with
  | .normal,  _     => .unlock
  | .kill,    .test => .killReported
  | .kill,    .live => .killFired
  | .duress,  _     => .duressUnlock
  | .unknown, _     => .reject

def wipes : Outcome → Bool
  | .killFired => true
  | _          => false

theorem nonowner_rejected (r : Req) (h : r.isOwner = false) : decideReq r = .reject := by
  simp [decideReq, h]

theorem unknown_rejected (r : Req) (h : r.intent = .unknown) : decideReq r = .reject := by
  cases r with
  | mk o i m => simp at h; subst h; cases o <;> cases m <;> rfl

theorem test_never_wipes (r : Req) (h : r.mode = .test) : wipes (decideReq r) = false := by
  cases r with
  | mk o i m => simp at h; subst h; cases o <;> cases i <;> rfl

/-- Only the owner, with kill intent, in live mode, can ever cause a wipe. -/
theorem wipe_only_owner_kill_live (r : Req) (h : wipes (decideReq r) = true) :
    r.isOwner = true ∧ r.intent = .kill ∧ r.mode = .live := by
  cases r with
  | mk o i m => cases o <;> cases i <;> cases m <;> simp_all [decideReq, wipes]

/-- Duress looks like a normal unlock and never wipes. -/
theorem duress_never_wipes (r : Req) (h : r.intent = .duress) : wipes (decideReq r) = false := by
  cases r with
  | mk o i m => simp at h; subst h; cases o <;> cases m <;> rfl

/-- Dead-man / missed check-in: in test mode it is only reported. -/
def deadman (missed : Bool) (m : Mode) : Outcome :=
  if missed then (match m with | .test => .killReported | .live => .killFired) else .unlock

theorem deadman_valid_checkin (m : Mode) : deadman false m = .unlock := by
  cases m <;> rfl
theorem deadman_test_no_wipe (b : Bool) : wipes (deadman b .test) = false := by
  cases b <;> rfl

/-- Multiple check-downs: the stop is authorized only if every layer passes. -/
def authorized (layers : List Bool) : Bool := layers.all id

theorem one_failed_layer_blocks (l : List Bool) (h : false ∈ l) : authorized l = false := by
  unfold authorized
  cases hc : l.all id with
  | false => rfl
  | true =>
    rw [List.all_eq_true] at hc
    exact absurd (hc false h) (by simp)

theorem more_layers_never_weaker (b : Bool) (l : List Bool) (h : authorized (b :: l) = true) :
    authorized l = true := by
  simp [authorized] at h ⊢; exact h.2

/-- Redundant ways to execute: reachable if any route still works (phone broken / absent). -/
def reachable (routes : List Bool) : Bool := routes.any id

theorem reachable_if_one_route (routes : List Bool) (h : true ∈ routes) : reachable routes = true := by
  unfold reachable; rw [List.any_eq_true]; exact ⟨true, h, rfl⟩

theorem phone_broken_deadman_still (rest : List Bool) : reachable (false :: true :: rest) = true := by
  simp [reachable]

/-- Containment: returns must be wiped or quarantined before they become active again. -/
inductive St | outside | returned | wiped | quarantined | active deriving DecidableEq, Repr

def allowedNext : St → St → Bool
  | .outside,     .returned    => true
  | .returned,    .wiped       => true
  | .returned,    .quarantined => true
  | .quarantined, .wiped       => true
  | .wiped,       .active      => true
  | .active,      .outside     => true
  | _,            _            => false

theorem returned_never_direct_active : allowedNext .returned .active = false := rfl

theorem returned_goes_to_wipe_or_quarantine (x : St) (h : allowedNext .returned x = true) :
    x = .wiped ∨ x = .quarantined := by
  cases x <;> simp_all [allowedNext]

theorem active_only_from_wiped (x : St) (h : allowedNext x .active = true) : x = .wiped := by
  cases x <;> simp_all [allowedNext]

/-- Syldrun is control-only (HSYLCTL1): what it serves never exceeds the door or the demand. -/
def served (demand door : Nat) : Nat := min demand door
theorem served_le_door (d c : Nat) : served d c ≤ c := Nat.min_le_right d c
theorem served_le_demand (d c : Nat) : served d c ≤ d := Nat.min_le_left d c

/-- Burst scheduling around heat: a burst is admitted only if it fits the heat headroom. -/
def admit (cur burst cap : Nat) : Bool := decide (cur + burst ≤ cap)
theorem admitted_stays_under (cur burst cap : Nat) (h : admit cur burst cap = true) :
    cur + burst ≤ cap := by simpa [admit] using h

/-- Recapture rule (): recapture is capped at the unused return; no over-unity. -/
theorem recapture_no_overunity (input used rec : Nat) (hu : used ≤ input) (hr : rec ≤ input - used) :
    used + rec ≤ input := by omega

/-- Redundancy N+1 / 2N: with at most the spare count failed, at least N still work. -/
theorem n_plus_k_ok (N k failed : Nat) (h : failed ≤ k) : N ≤ N + k - failed := by omega

/-- Reordering / prefetching work (Syldrun ordering) never changes the total work. -/
theorem reorder_same_work (a b : List Nat) (h : a.Perm b) : a.sum = b.sum := h.sum_nat

end Syldrun
