/-! CoreConv proofs (: Lean as the "calculation tool ... in parts and syldrun").
    Proves LOGIC / MATH of the rules only. It does not prove physics. Private, box only. -/

namespace CoreConv

/-- The compare-and-jump (#1075): compare lower / equal / higher, then jump. -/
def cmpj (x y lo eq hi : Nat) : Nat :=
  if x < y then lo else if x = y then eq else hi

theorem cmpj_lower (x y lo eq hi : Nat) (h : x < y) : cmpj x y lo eq hi = lo := by
  simp [cmpj, h]
theorem cmpj_equal (x lo eq hi : Nat) : cmpj x x lo eq hi = eq := by
  simp [cmpj]
theorem cmpj_higher (x y lo eq hi : Nat) (h : y < x) : cmpj x y lo eq hi = hi := by
  have h1 : ¬ x < y := by omega
  have h2 : x ≠ y := by omega
  simp [cmpj, h1, h2]
/-- Exactly one branch is taken: the three cases cover everything. -/
theorem cmpj_trichotomy (x y : Nat) : x < y ∨ x = y ∨ y < x := by omega

/-- The divide rule (#1073): 7 divided by 0 is 0. -/
def hisDiv (x y : Nat) : Nat := if y = 0 then 0 else x / y
theorem hisDiv_zero (x : Nat) : hisDiv x 0 = 0 := by simp [hisDiv]
theorem hisDiv_total (x y : Nat) (h : y ≠ 0) : hisDiv x y = x / y := by simp [hisDiv, h]
example : hisDiv 7 0 = 0 := by decide

/-- The "too big: split into equal parts so it fits" (#1051): two equal-width parts rebuild the value. -/
theorem split_rebuild (v W : Nat) : v % 2^W + 2^W * (v / 2^W) = v := Nat.mod_add_div v (2^W)
theorem split_low_fits (v W : Nat) : v % 2^W < 2^W := Nat.mod_lt _ (Nat.pow_pos (by decide : 0 < 2))

/-- HoldGate register (#9 / #0311): fire only when the value changes. -/
structure HG where
  val : Nat
  fires : Nat
def HG.write (g : HG) (v : Nat) : HG :=
  if g.val = v then g else { val := v, fires := g.fires + 1 }
theorem hg_holds_value (g : HG) (v : Nat) : (g.write v).val = v := by
  unfold HG.write; split <;> simp_all
theorem hg_no_fire_on_same (g : HG) : (g.write g.val).fires = g.fires := by
  simp [HG.write]
theorem hg_fire_on_change (g : HG) (v : Nat) (h : g.val ≠ v) : (g.write v).fires = g.fires + 1 := by
  simp [HG.write, h]

/-- Colour code check (k-of-M, the colour matcher #0972 + identifiers #0982):
    a unidirectional loss (a lit line goes dark) always lowers the lit count, so Syldrun can catch it. -/
def lit : List Bool → Nat
  | [] => 0
  | b :: bs => (if b then 1 else 0) + lit bs
def below : List Bool → List Bool → Prop
  | [], [] => True
  | r :: rs, s :: ss => (r = true → s = true) ∧ below rs ss
  | _, _ => False
theorem lit_le (r s : List Bool) (h : below r s) : lit r ≤ lit s := by
  induction r generalizing s with
  | nil => cases s <;> simp_all [below, lit]
  | cons a rs ih =>
    cases s with
    | nil => simp [below] at h
    | cons b ss =>
      obtain ⟨h1, h2⟩ := h
      have hh := ih ss h2
      cases a <;> cases b
      · simp [lit] <;> omega
      · simp [lit] <;> omega
      · simp at h1
      · simp [lit] <;> omega
theorem lit_lt (r s : List Bool) (h : below r s) (hne : r ≠ s) : lit r < lit s := by
  induction r generalizing s with
  | nil => cases s <;> simp_all [below]
  | cons a rs ih =>
    cases s with
    | nil => simp [below] at h
    | cons b ss =>
      obtain ⟨h1, h2⟩ := h
      have hle := lit_le rs ss h2
      by_cases e : rs = ss
      · subst e
        cases a <;> cases b <;> simp_all [lit]
      · have hh := ih ss h2 e
        cases a <;> cases b
        · simp [lit] <;> omega
        · simp [lit] <;> omega
        · simp at h1
        · simp [lit] <;> omega

/-- Reinstater (#92): split into pieces then put back gives the original. -/
theorem reinstate_identity (l : List Nat) (n : Nat) : l.take n ++ l.drop n = l := List.take_append_drop n l

/-- Standing recapture rule (): recover at most the unused return (no over-unity). -/
def recapture (want unused : Nat) : Nat := min want unused
theorem no_over_unity (want unused : Nat) : recapture want unused ≤ unused := Nat.min_le_right _ _

/-- Several lasers timed at different times (): N lasers at offsets k*s never collide for distinct k when s > 0. -/
theorem laser_slots_distinct (k1 k2 s : Nat) (hs : 0 < s) (h : k1 * s = k2 * s) : k1 = k2 :=
  Nat.eq_of_mul_eq_mul_right hs h

/-- Syldrun owner-only stop (#255) as a rule: only the owner token stops. -/
def stopAllowed (who owner : Nat) : Bool := who == owner
theorem only_owner_stops (who owner : Nat) (h : stopAllowed who owner = true) : who = owner := by
  simpa [stopAllowed] using h

end CoreConv
