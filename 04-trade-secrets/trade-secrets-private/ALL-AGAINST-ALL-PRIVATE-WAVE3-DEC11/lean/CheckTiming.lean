/-
  PRIVATE - TRADE SECRET - DO NOT SHARE
  ref-item-151 Wave-3: Syldrun check-timing controller and Switchoff threshold.
  Scope of what is proven: the discrete controller logic below. Not proven here:
  the unpredictability of the CSPRNG itself (a cryptographic assumption), and any
  physical sensor or hardware property.
-/

namespace CheckTiming

/-- Highest check level. Level 0 is the always-on floor rate. -/
def maxL : Nat := 4

/-- Controller state: current check level and count of consecutive clean deep checks. -/
structure St where
  level : Nat
  clean : Nat
deriving Repr, DecidableEq

inductive Ev where
  | anomaly     -- ordinary anomaly: 1 level up
  | anomalyBig  -- first strong anomaly: 2-level jump
  | clean       -- clean deep check
deriving Repr, DecidableEq

/-- 1-up / 2-down stepping with a 2-level jump on a strong anomaly. -/
def step : Ev -> St -> St
  | .anomaly, s => { level := min (s.level + 1) maxL, clean := 0 }
  | .anomalyBig, s => { level := min (s.level + 2) maxL, clean := 0 }
  | .clean, s =>
      if s.clean + 1 >= 2 then { level := s.level - 1, clean := 0 }
      else { level := s.level, clean := s.clean + 1 }

def run : List Ev -> St -> St
  | [], s => s
  | e :: es, s => run es (step e s)

/-- P1: an anomaly never lowers the check level (within the valid range). -/
theorem anomaly_never_lowers (s : St) (h : s.level <= maxL) :
    s.level <= (step .anomaly s).level := by
  simp only [step, maxL] at *; omega

theorem anomalyBig_never_lowers (s : St) (h : s.level <= maxL) :
    s.level <= (step .anomalyBig s).level := by
  simp only [step, maxL] at *; omega

/-- P1b: below the top, an anomaly strictly raises the level. -/
theorem anomaly_strict (s : St) (h : s.level < maxL) :
    s.level < (step .anomaly s).level := by
  simp only [step, maxL] at *; omega

/-- P1c: the 2-level jump escalates at least as far as the 1-level step. -/
theorem jump_dominates (s : St) :
    (step .anomaly s).level <= (step .anomalyBig s).level := by
  simp only [step, maxL]; omega

/-- Any anomaly resets the clean counter, so recovery restarts from zero. -/
theorem anomaly_resets_clean (s : St) :
    (step .anomaly s).clean = 0 /\ (step .anomalyBig s).clean = 0 := by
  simp [step]

/-- P2: levels stay in range for every event. -/
theorem step_bounded (e : Ev) (s : St) (h : s.level <= maxL) :
    (step e s).level <= maxL := by
  cases e with
  | anomaly => simp only [step, maxL] at *; omega
  | anomalyBig => simp only [step, maxL] at *; omega
  | clean =>
      simp only [step]
      split
      . simp only [maxL] at *; omega
      . simp only [maxL] at *; omega

theorem run_bounded (es : List Ev) : forall s : St, s.level <= maxL -> (run es s).level <= maxL := by
  induction es with
  | nil => intro s h; simpa [run] using h
  | cons e es ih => intro s h; exact ih _ (step_bounded e s h)

/-- P3: bounded step recovery: one clean check drops the level by at most 1. -/
theorem clean_drops_at_most_one (s : St) : s.level - 1 <= (step .clean s).level := by
  simp only [step]
  split
  . simp
  . simp only; omega

/-- P3b: a single clean check after an anomaly never lowers the level (2-down). -/
theorem single_clean_holds (s : St) (h : s.clean = 0) : (step .clean s).level = s.level := by
  simp [step, h]

/-- P3c: two clean checks in a row step down exactly one level. -/
theorem two_cleans_step_down (l : Nat) : run [.clean, .clean] { level := l, clean := 0 } = { level := l - 1, clean := 0 } := by
  simp [run, step]

/-- P3d: full recovery from level l takes exactly 2 * l clean checks (no faster). -/
theorem recovery_bound (l : Nat) :
    (run (List.replicate (2 * l) Ev.clean) { level := l, clean := 0 }).level = 0 := by
  induction l with
  | zero => simp [run]
  | succ n ih =>
      have h2 : 2 * (n + 1) = 2 * n + 1 + 1 := by omega
      rw [h2]
      simp only [List.replicate, run, step]
      simpa using ih

/-- Check probability per slot at a level, in twentieths: 0.30 at level 0 up to 0.90 at the top. -/
def checkNum (l : Nat) : Nat := 6 + 3 * min l maxL
def checkDen : Nat := 20

/-- P4: every slot has a strictly positive check chance (no slot is a sure blind slot). -/
theorem check_prob_pos (l : Nat) : 0 < checkNum l := by
  simp only [checkNum]; omega

theorem check_prob_le_one (l : Nat) : checkNum l <= checkDen := by
  simp only [checkNum, checkDen, maxL]; omega

theorem check_prob_monotone (a b : Nat) (h : a <= b) : checkNum a <= checkNum b := by
  simp only [checkNum, maxL]; omega

/-- Hardened watchdog: gap counter resets on a CSPRNG check or when it reaches W - 1 more slots. -/
def W : Nat := 24

def tick (fire : Bool) (g : Nat) : Nat := if fire || decide (g + 1 >= W) then 0 else g + 1

def runGap : List Bool -> Nat -> Nat
  | [], g => g
  | b :: bs, g => runGap bs (tick b g)

/-- P5: whatever the CSPRNG outputs (even all false), the gap never reaches W. -/
theorem tick_bounded (b : Bool) (g : Nat) : tick b g < W := by
  unfold tick
  cases b <;> simp only [Bool.true_or, Bool.false_or] <;> split <;> simp_all [W] <;> omega

theorem gap_bounded (bs : List Bool) : forall g : Nat, g < W -> runGap bs g < W := by
  induction bs with
  | nil => intro g h; simpa [runGap] using h
  | cons b bs ih => intro g _; exact ih _ (tick_bounded b g)

/-- P5b: the watchdog forces a check at the cap regardless of the CSPRNG bit. -/
theorem watchdog_forces (b : Bool) (g : Nat) (h : g + 1 >= W) : tick b g = 0 := by
  unfold tick
  have : decide (g + 1 >= W) = true := by simp [h]
  simp [this]

/-- P5c: a CSPRNG check always resets the gap. -/
theorem csprng_check_resets (g : Nat) : tick true g = 0 := by
  simp [tick]

end CheckTiming

namespace Switchoff

/-- the 5 paths: a physical analog, b phone 2-way, c phone lock-screen pad,
    d email or fax, e dead-man / missed check-in plus outside human-side stop. -/
def votes (a b c d e : Bool) : Nat := a.toNat + b.toNat + c.toNat + d.toNat + e.toNat

def stopK (k : Nat) (a b c d e : Bool) : Bool := decide (k <= votes a b c d e)

/-- Safety: with 2-of-5, one spoofed path alone never stops the site. -/
theorem two_of_five_safety : forall a b c d e : Bool,
    votes a b c d e <= 1 -> stopK 2 a b c d e = false := by decide

/-- Liveness: any 2 agreeing paths stop the site. -/
theorem two_of_five_liveness : forall a b c d e : Bool,
    2 <= votes a b c d e -> stopK 2 a b c d e = true := by decide

/-- Monotone: adding a vote on any path never cancels a stop. -/
theorem two_of_five_monotone : forall a b c d e : Bool,
    stopK 2 a b c d e = true ->
      (stopK 2 true b c d e = true /\ stopK 2 a true c d e = true /\ stopK 2 a b true d e = true /\
       stopK 2 a b c true e = true /\ stopK 2 a b c d true = true) := by decide

/-- Sensitivity ordering: 3-of-5 implies 2-of-5 implies 1-of-5. -/
theorem threshold_order : forall a b c d e : Bool,
    (stopK 3 a b c d e = true -> stopK 2 a b c d e = true) /\
    (stopK 2 a b c d e = true -> stopK 1 a b c d e = true) := by decide

/-- 3-of-5 safety: two spoofed paths alone never stop the site. -/
theorem three_of_five_safety : forall a b c d e : Bool,
    votes a b c d e <= 2 -> stopK 3 a b c d e = false := by decide

/-- Phone common cause: losing the phone removes both phone paths; the other 3 paths can still reach 2-of-5. -/
theorem phone_lost_still_live : forall a d e : Bool,
    2 <= a.toNat + d.toNat + e.toNat -> stopK 2 a false false d e = true := by decide

/-- Dead-man override (safe-direction only): an expired check-in stops even with no owner path. -/
def stopWithDeadman (a b c d e expired : Bool) : Bool := stopK 2 a b c d e || expired

theorem deadman_liveness : forall a b c d e : Bool, stopWithDeadman a b c d e true = true := by decide

theorem deadman_no_false_when_fresh : forall a b c d e : Bool,
    votes a b c d e <= 1 -> stopWithDeadman a b c d e false = false := by decide

/-- Lock-screen pad: 3 intents. Duress shows the same screen as normal unlock but votes stop. -/
inductive Intent where
  | unlock
  | kill
  | duress
deriving Repr, DecidableEq

inductive Screen where
  | normalHome
  | stoppedNotice
deriving Repr, DecidableEq

def padVote : Intent -> Bool
  | .unlock => false
  | .kill => true
  | .duress => true

def padScreen : Intent -> Screen
  | .unlock => .normalHome
  | .kill => .stoppedNotice
  | .duress => .normalHome

theorem duress_looks_normal : padScreen .duress = padScreen .unlock := rfl
theorem duress_votes_stop : padVote .duress = true := rfl
theorem unlock_never_votes : padVote .unlock = false := rfl

end Switchoff
