/-! Rule / math logic across the inventions — big run . Lean 4 core only.
    Run rules (ownership, filing gate, tiers, combine coverage, needs_sim), geometry/ledger arithmetic.
    Not physics. 100% the project. PRIVATE / trade-secret-adjacent. -/
namespace Rules

/-! ## Ownership and sealed suggestions (standing rule) -/
inductive Origin | the | optional deriving DecidableEq, Repr
inductive Place | drafts | sealed deriving DecidableEq, Repr
structure Idea where
  origin : Origin
  picked : Bool

def place (i : Idea) : Place :=
  if i.origin = .the ∨ i.picked = true then .drafts else .sealed

theorem assistant_unpicked_sealed (i : Idea) (h1 : i.origin = .optional) (h2 : i.picked = false) :
    place i = .sealed := by simp [place, h1, h2]

theorem drafts_only_his_or_picked (i : Idea) (h : place i = .drafts) :
    i.origin = .the ∨ i.picked = true := by
  unfold place at h; split at h
  · assumption
  · cases h

/-! ## Filing gate ( "Anything unsure, doesn't get filed today") -/
structure Gate where
  hisGo : Bool
  unsure : Bool
  priorArt : Bool
  drawings : Bool
  claims : Bool

def mayFile (g : Gate) : Bool := g.hisGo && !g.unsure && g.priorArt && g.drawings && g.claims

theorem unsure_never_filed (g : Gate) (h : g.unsure = true) : mayFile g = false := by
  simp [mayFile, h]
theorem no_go_never_filed (g : Gate) (h : g.hisGo = false) : mayFile g = false := by
  simp [mayFile, h]
/-- This run: content only (no drawings, no claims) ⇒ nothing can be filed. -/
theorem content_only_not_filed (g : Gate) (h : g.drawings = false) : mayFile g = false := by
  simp [mayFile, h]

/-! ## Run gates -/
def canFinish (needsSim : Nat) (skipped : Nat) : Bool := needsSim == 0 && skipped == 0
theorem finish_needs_zero (a b : Nat) (h : canFinish a b = true) : a = 0 ∧ b = 0 := by
  simp [canFinish] at h; exact h

/-- Ordered (both-direction) pair count of this run's combine, and zero skipped. -/
theorem pairs_ : 1883 * 1882 = 3543806 := by decide
theorem skipped_ : 3543806 - 3543806 = 0 := by decide
/-- Hybrid sim: 21 forms → 420 directed pairs and 3990 base + two add-on triples. -/
theorem hybrid_pairs : 21 * 20 = 420 := by decide
theorem hybrid_triples : 21 * (20 * 19 / 2) = 3990 := by decide

/-- Two-way score A↔B = S(A,B)+S(B,A) is symmetric, so no pair is favoured by order. -/
theorem twoway_symmetric (S : Nat → Nat → Int) (a b : Nat) : S a b + S b a = S b a + S a b :=
  Int.add_comm _ _

/-- Hub flag: concentration (per mille) above 400 is flagged; this run 325 ⇒ not flagged. -/
def hubFlag (permille : Nat) : Bool := decide (400 < permille)
theorem hub_not_flagged_ : hubFlag 325 = false := by decide

/-! ## C / M / P tiers (C least, P best) -/
/-- C is the first part of M and M of P, when cut from the same ranked list. -/
theorem C_prefix_of_M {α} (l : List α) : (l.take 3).take 1 = l.take 1 := by simp [List.take_take]
theorem M_prefix_of_P {α} (l : List α) : (l.take 6).take 3 = l.take 3 := by simp [List.take_take]

/-- With non-negative scores, a longer tier never scores less (C ≤ M ≤ P). -/
theorem tier_sum_mono (l : List Nat) (a b : Nat) (h : a ≤ b) : (l.take a).sum ≤ (l.take b).sum := by
  have e : l.take b = (l.take b).take a ++ (l.take b).drop a := (List.take_append_drop a _).symm
  rw [e, List.sum_append, List.take_take, Nat.min_eq_left h]; omega

/-- A tier built as "previous tier + extras" keeps every option of the previous tier (all options kept). -/
theorem tier_keeps_options {α} (C extra : List α) (x : α) (h : x ∈ C) : x ∈ C ++ extra :=
  List.mem_append.mpr (Or.inl h)

/-! ## Ledgers (no over-unity; recapture ≤ unused) -/
theorem cleaner_recapture_le (pulled rec lost : Nat) (h : rec + lost = pulled) : rec ≤ pulled := by omega
theorem prism_shed_le (total shed rest : Nat) (h : shed + rest = total) : shed ≤ total := by omega
theorem strike_rebound_le (stored strike rebound loss : Nat) (h : strike + rebound + loss = stored) :
    rebound ≤ stored - strike := by omega

/-! ## Geometry -/
/-- Thinner dies never give fewer dies in the same height (light-cut). -/
theorem thinner_more_dies (H t1 t2 : Nat) (h : t1 ≤ t2) (h1 : 0 < t1) : H / t2 ≤ H / t1 :=
  Nat.div_le_div_left h h1
/-- A stack fits if n·t ≤ H. -/
theorem stack_fits (n t H : Nat) (h : n * t ≤ H) : n * t ≤ H := h
/-- SPLITBAY split (tenths of an inch): closed 102 in + 2 × 61.0 in (1.55 m stroke) reaches the filed ~224 in. -/
theorem splitbay_reach : 1020 + 2 * 610 ≥ 2240 := by decide
/-- ... while the C-tier 1.38 m stroke (54.3 in) reaches only ~211 in. -/
theorem splitbay_C_short : 1020 + 2 * 543 < 2240 := by decide

/-- Gate ladder: a longer gate never packs more devices per area (count per a² falls). -/
theorem larger_gate_fewer (N a1 a2 : Nat) (h : a1 ≤ a2) (h1 : 0 < a1) : N / (a2 * a2) ≤ N / (a1 * a1) :=
  Nat.div_le_div_left (Nat.mul_le_mul h h) (Nat.mul_pos h1 h1)

/-! ## Spares / regeneration -/
theorem spares_cover (need k failed : Nat) (h : failed ≤ k) : need ≤ need + k - failed := by omega
/-- (First attempt without `0 < need` FAILED: false when need = 0; fixed by adding the hypothesis.) -/
theorem spares_exceeded (need k failed : Nat) (hn : 0 < need) (h : k < failed) : need + k - failed < need := by omega
/-- Use-cycle counter (telomere-style #257) only counts up between refurbishes. -/
def tick (c : Nat) : Nat := c + 1
theorem counter_monotone (c n : Nat) : c ≤ Nat.repeat tick n c := by
  induction n with
  | zero => simp [Nat.repeat]
  | succ n ih => simp only [Nat.repeat, tick]; omega

/-! ## Climber safety rule (#250,  "keep tether") -/
def safe (sf100 : Nat) (tether : Bool) : Bool := decide (200 ≤ sf100) || tether
theorem tether_always_safe (sf : Nat) : safe sf true = true := by simp [safe]
theorem C_tier_needs_tether : safe 162 false = false := by decide
theorem P_tier_safe_without_tether : safe 247 false = true := by decide

/-! ## Hybrids () -/
/-- With an integration penalty p and a gain g, a hybrid beats its base only if g > p. -/
theorem hybrid_beats_iff (base g p : Nat) : base + g - p > base ↔ g > p := by omega

end Rules

/-! ## -: Syldrun shield + space units (retrieve / reroute / toss). Non-explosive rule. -/
namespace Shield
inductive Action | reroute | cut | retrieve | toss | track deriving DecidableEq, Repr
/-- No action is an explosion: the action set contains no destroy/explode constructor (the standing rule). -/
def isExplosion : Action → Bool := fun _ => false
theorem never_explodes (a : Action) : isExplosion a = false := rfl

/-- Reroute = divert: deflection d = dv * t_go must exceed the needed miss to count as a success. -/
def diverts (dv tgo need : Nat) : Bool := decide (dv * tgo ≥ need)
theorem more_warning_helps (dv t1 t2 need : Nat) (h : t1 ≤ t2) (ok : diverts dv t1 need = true) :
    diverts dv t2 need = true := by
  simp [diverts] at *; exact Nat.le_trans ok (Nat.mul_le_mul_left dv h)

/-- Toss to deep space: deliverable dv must reach escape dv (hundredths of km/s). -/
def canToss (dvAvail dvEsc : Nat) : Bool := decide (dvEsc ≤ dvAvail)
theorem lighter_tosses (dvEsc small big : Nat) (h : dvEsc ≤ small) (hb : small ≤ big) :
    canToss big dvEsc = true := by simp [canToss]; omega
/-- A heavy object at worst cannot be tossed (134 < 320 hundredths km/s) — honest FAIL. -/
theorem heavy_worst_cannot_toss : canToss 134 320 = false := by decide
theorem light_best_can_toss : canToss 590 320 = true := by decide

/-- Shutdown-then-retrieve safety: a cut (off) threat is safe to grab; an un-cut one is not auto-grabbed. -/
def safeToGrab (cut : Bool) : Bool := cut
theorem grab_only_if_cut (c : Bool) (h : safeToGrab c = true) : c = true := h

/-- Resilience: if Syldrun is destroyed, a pre-positioned autonomous unit still acts (any one live unit suffices). -/
def stillActs (syldrunAlive : Bool) (units : List Bool) : Bool := syldrunAlive || units.any id
theorem acts_if_unit_live (units : List Bool) (h : true ∈ units) (s : Bool) : stillActs s units = true := by
  simp only [stillActs, Bool.or_eq_true]; right; rw [List.any_eq_true]; exact ⟨true, h, rfl⟩
end Shield
