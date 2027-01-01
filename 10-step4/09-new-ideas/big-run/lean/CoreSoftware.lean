/-! CUDA / core software logic — big run . Lean 4 core only.
    Proves index/guard/vote/key logic of the CUDA-translator, key-mesh and shielded-volley
    software (abstract). Not floating point, not GPU timing. 100% the project. PRIVATE. -/
namespace CoreSW

/-- Global thread index = block * blockDim + thread. -/
def gidx (b t bd : Nat) : Nat := b * bd + t

theorem decode_block (b t bd : Nat) (h : t < bd) : gidx b t bd / bd = b := by
  have hpos : 0 < bd := by omega
  unfold gidx
  rw [Nat.add_comm, Nat.add_mul_div_right _ _ hpos, Nat.div_eq_of_lt h, Nat.zero_add]

theorem decode_thread (b t bd : Nat) (h : t < bd) : gidx b t bd % bd = t := by
  unfold gidx
  rw [Nat.add_comm, Nat.add_mul_mod_self_right, Nat.mod_eq_of_lt h]

/-- Two different (block, thread) pairs never write the same slot (no races from indexing). -/
theorem gidx_injective (b1 t1 b2 t2 bd : Nat) (h1 : t1 < bd) (h2 : t2 < bd)
    (h : gidx b1 t1 bd = gidx b2 t2 bd) : b1 = b2 ∧ t1 = t2 := by
  constructor
  · rw [← decode_block b1 t1 bd h1, ← decode_block b2 t2 bd h2, h]
  · rw [← decode_thread b1 t1 bd h1, ← decode_thread b2 t2 bd h2, h]

/-- Grid sizing ceil(n / bd) blocks always covers all n elements. -/
theorem grid_covers (n bd : Nat) (hpos : 0 < bd) : n ≤ bd * ((n + bd - 1) / bd) + (bd - 1) := by
  have h1 := Nat.div_add_mod (n + bd - 1) bd
  have h2 := Nat.mod_lt (n + bd - 1) hpos
  generalize bd * ((n + bd - 1) / bd) = P at h1 ⊢
  omega

theorem grid_covers_exact (n bd : Nat) (hpos : 0 < bd) : n ≤ bd * ((n + bd - 1) / bd) := by
  have h1 := Nat.div_add_mod (n + bd - 1) bd
  have h2 := Nat.mod_lt (n + bd - 1) hpos
  generalize bd * ((n + bd - 1) / bd) = P at h1 ⊢
  omega

/-- Bounds guard: a guarded read never touches an index ≥ n. -/
def guardedRead (arr : List Nat) (i : Nat) : Option Nat := if i < arr.length then arr[i]? else none
theorem guard_none_out_of_range (arr : List Nat) (i : Nat) (h : arr.length ≤ i) :
    guardedRead arr i = none := by
  simp [guardedRead]; omega

/-- Shielded volleys: majority of three copies masks any single faulty copy. -/
def maj (a b c : Bool) : Bool := (a && b) || (b && c) || (a && c)
theorem maj_mask_third (x y : Bool) : maj x x y = x := by cases x <;> cases y <;> rfl
theorem maj_mask_second (x y : Bool) : maj x y x = x := by cases x <;> cases y <;> rfl
theorem maj_mask_first (x y : Bool) : maj y x x = x := by cases x <;> cases y <;> rfl

/-- Key-mesh: XOR with the same key twice returns the original word (any width). -/
theorem keymesh_roundtrip {w : Nat} (a k : BitVec w) : (a ^^^ k) ^^^ k = a := by
  rw [BitVec.xor_assoc, BitVec.xor_self, BitVec.xor_zero]

theorem keymesh_bool (a k : Bool) : xor (xor a k) k = a := by cases a <;> cases k <;> rfl

/-- Translator mapping (abstract): a mapping applied then its inverse is the identity. -/
theorem translate_roundtrip {α β : Type} (f : α → β) (g : β → α) (h : ∀ x, g (f x) = x)
    (xs : List α) : (xs.map f).map g = xs := by
  induction xs with
  | nil => rfl
  | cons x xs ih => simp only [List.map_cons, h, ih]

/-- Translating a kernel list keeps its length (no dropped or duplicated kernels). -/
theorem translate_length {α β : Type} (f : α → β) (xs : List α) : (xs.map f).length = xs.length :=
  List.length_map ..

/-- Split jobs (SYL-S2 style, abstract): splitting work into parts preserves the total. -/
theorem split_preserves (a b : List Nat) : (a ++ b).sum = a.sum + b.sum := List.sum_append

end CoreSW
