"""the  answer to overflow and exceptions (3:00 PM 18 Nov 2026), as software. Original code, stdlib + numpy only.

The words (verbatim): "."

Implemented (the words):  split_equal (too big), identity_op (by 0 or 1), nonnumber (not a number -> one of the codes), grow_small (too small).
Later answers tested in this file (verbatim, the spelling):
   (4:00 PM 18 Nov 2026): "LCD for 1" — lowest common denominator for the split-limit card.
   (4:02 PM 18 Nov 2026): "" — grow card.
   (4:03 PM 18 Nov 2026): ""
   (4:26 PM): "";  (4:30 PM): ""
   (4:31 PM): "."
   (5:20 PM): "" — every single code and combo of up to 3 of the codes tested for the divide-by-zero word (nonnum.py); the best wins.
   (5:00 PM): "" — pad only to the next slot; spread or one side by case (card 1 CLOSED).

CLOSED  (the words, no TODO left):
  MAX_PARTS      no cap:  'splits into equal parts so it fits' sets no limit; the number of parts is whatever makes each part fit
  OPTIMAL_EXP    legacy; 'optimal size' = the destination bit size (), see grow_to_bit_size
  (closed) divide by zero:  (4:31 PM): "." = the non-number code (DIV0_HIS_CODE); it is now the default.
  (closed) card 2:  confirmed the bit-size reading; card 1:  literal LCD with the pad as vendor-side rounding (pad extent: closed by  below).
Tested in tests/test_all.py (TestOverflow, TestLcdSplit, TestGrowBitSize, TestDivZero) and work-allinv-2026-11-18/lcd_grow_div0_check.py (worst/middle/best). All figures modeled.
"""
from __future__ import annotations
from dataclasses import dataclass
from fractions import Fraction
import math
import numpy as np
from ..common import todo
from .codes import CodeBook
from .nonnum import NonNumberCode
from .rounding import round_half_even_f32

F32_MAX = Fraction(float(np.finfo(np.float32).max))
MAX_PARTS: int | None = None            # no limit ( words set none)
OPTIMAL_EXP = 0                         # legacy stand-in for the older grow_small path; 'optimal size' = the destination bit width is CONFIRMED (): use grow_to_bit_size
NONNUMBER_KINDS = ("quiet NaN", "signalling NaN", "+infinity", "-infinity", "divide by zero", "too big", "too small", "invalid")
NONNUMBER_CODE = "dots"                 # : noted ''; all 129 candidates tested (nonnum.py), dots wins worst + middle case (modeled)

@dataclass(frozen=True)
class Split:
    parts: int
    part: Fraction           # each of the `parts` equal parts (fits the format)
    remainder: Fraction      # the whole difference: parts*part + remainder == value, exactly
    def rebuild(self) -> Fraction:
        return self.parts * self.part + self.remainder

def split_equal(value, limit: Fraction = F32_MAX, max_parts: int | None = None) -> Split:
    """Too big for the format: split into equal parts so each fits; the leftover stays whole ( rule), nothing is rounded away."""
    v = Fraction(value)
    if limit <= 0:
        raise ValueError("limit must be positive")
    k = max(1, math.ceil(abs(v) / limit))
    mp = MAX_PARTS if max_parts is None else max_parts
    if mp is not None and k > mp:
        raise todo(f"too big needs {k} equal parts; the limit on the number of parts is not given (max_parts={mp})")
    part = Fraction(float(round_half_even_f32(v / k)))
    if abs(part) > limit:                       # rounding pushed one part over the top: use one more part
        k += 1
        part = Fraction(float(round_half_even_f32(v / k)))
    return Split(k, part, v - k * part)

@dataclass(frozen=True)
class Scaled:
    value: np.float32        # the grown value, held in the format
    shift: int               # it was multiplied by 2**shift (exact, a power of two)
    diff: Fraction           # whole difference of the grown value
    def rebuild(self) -> Fraction:
        return (Fraction(float(self.value)) + self.diff) / Fraction(2) ** self.shift

def grow_small(value, optimal_exp: int | None = None) -> Scaled:
    """Too small for the format: increase to the optimal size by a power-of-two shift, remembering the shift (nothing flushed to zero)."""
    v = Fraction(value)
    if v == 0:
        return Scaled(np.float32(0.0), 0, Fraction(0))
    target = OPTIMAL_EXP if optimal_exp is None else optimal_exp
    e = (abs(v).numerator.bit_length - abs(v).denominator.bit_length)     # floor(log2|v|) up to +-1
    while Fraction(2) ** e > abs(v): e -= 1
    while Fraction(2) ** (e + 1) <= abs(v): e += 1
    shift = target - e
    g = v * Fraction(2) ** shift
    r = round_half_even_f32(g)
    return Scaled(r, shift, g - Fraction(float(r)))

class NotANumber:
    """A not-a-number result, named by one of the codes (letters, colours, primes, odds/evens, Braille ...)."""
    def __init__(self, kind: str, code: str = NONNUMBER_CODE):
        if kind not in NONNUMBER_KINDS:
            raise ValueError(f"kind must be one of {NONNUMBER_KINDS}")
        self.kind = kind
        self.index = NONNUMBER_KINDS.index(kind) + 1
        self.word = NonNumberCode(code, len(NONNUMBER_KINDS)).encode(self.index)      # a single code name or a combo like "prime+tally" ()
        self.code = code
    def __repr__(self):
        return f"NotANumber({self.kind!r}, {self.code}={self.word})"
    def __eq__(self, o):
        return isinstance(o, NotANumber) and (self.kind, self.code) == (o.kind, o.code)
    def __hash__(self):
        return hash((self.kind, self.code))

def nonnumber(kind: str, code: str = NONNUMBER_CODE) -> NotANumber:
    return NotANumber(kind, code)

def _norm(v):
    """numpy floats become Python floats; everything else is left alone."""
    return float(v) if isinstance(v, np.floating) else v

def identity_op(op: str, x, y):
    """The 'by 0 or 1' cases, exact. Returns the answer, or None when this is not an identity case (use the normal exact path).
    x/0 is read as not a number (my reading; the words list 'divides ... by 0' and say a non-number uses the codes)."""
    X, Y = _norm(x), _norm(y)
    def num(v): return None if isinstance(v, NotANumber) else v
    if isinstance(X, NotANumber): return X
    if isinstance(Y, NotANumber): return Y
    if any(isinstance(v, float) and math.isnan(v) for v in (X, Y)): return nonnumber("quiet NaN")
    if any(isinstance(v, float) and math.isinf(v) for v in (X, Y)):
        if op == "mul" and (Fraction(X) == 0 if not math.isinf(X) else False or Fraction(Y) == 0 if not math.isinf(Y) else False): return nonnumber("invalid")
        return nonnumber("+infinity" if (X if math.isinf(X) else Y) > 0 else "-infinity")
    a, b = Fraction(X), Fraction(Y)
    if op == "add" and b == 0: return a
    if op == "add" and a == 0: return b
    if op == "sub" and b == 0: return a
    if op == "sub" and a == b: return Fraction(0)
    if op == "mul" and (a == 0 or b == 0): return Fraction(0)
    if op == "mul" and b == 1: return a
    if op == "mul" and a == 1: return b
    if op == "div":
        if b == 0: return nonnumber("invalid" if a == 0 else "divide by zero")
        if b == 1: return a
        if a == 0: return Fraction(0)
    return None


# ----------  LCD split (bit widths) and  /  ----------
# LCD strictly = lowest common denominator = least common multiple of the denominators (here, the two widths).
# A second plain reading (FLAGGED AS A READING, not a new idea): "lowest common denominator" as the largest
# equal chunk that evenly divides both widths, i.e. gcd. The 64-into-16 = 4 parts example holds under both
# when the slot width divides the value width. The readings diverge when the widths are not multiples.

READING_LCD_LCM = "lcd_lcm"                 # literal LCD = LCM of the two widths
READING_COMMON_DIVISOR = "common_divisor"   # FLAGGED READING: largest chunk that divides both = GCD

@dataclass(frozen=True)
class WidthSplit:
    reading: str
    value_width: int
    slot_width: int
    chunk_width: int
    parts: int
    padded_bits: int
    def fits(self) -> bool:
        return self.chunk_width <= self.slot_width and self.chunk_width > 0
    def exact(self) -> bool:
        return self.padded_bits == 0 and self.parts * self.chunk_width == self.value_width
    def total_bits(self) -> int:
        return self.parts * self.chunk_width
    def rebuild_width(self) -> int:
        return self.total_bits - self.padded_bits

def _gcd(a: int, b: int) -> int:
    return math.gcd(int(a), int(b))

def _lcm(a: int, b: int) -> int:
    a, b = int(a), int(b)
    if a <= 0 or b <= 0:
        raise ValueError("widths must be positive")
    return math.lcm(a, b)

def split_lcd(value_width: int, slot_width: int, reading: str = READING_LCD_LCM) -> WidthSplit:
    """Too-big value, split by  LCD rule on the two widths. Already-fitting values (value_width <= slot_width) stay 1 part."""
    v, s = int(value_width), int(slot_width)
    if v <= 0 or s <= 0:
        raise ValueError("widths must be positive")
    if v <= s:
        return WidthSplit(reading, v, s, v, 1, 0)
    if reading == READING_LCD_LCM:
        L = _lcm(v, s)
        return WidthSplit(reading, v, s, s, L // s, L - v)
    if reading == READING_COMMON_DIVISOR:
        g = _gcd(v, s)
        return WidthSplit(reading, v, s, g, v // g, 0)
    raise ValueError(f"unknown LCD reading {reading!r}")

def split_lcd_bits(bits: int, slot_width: int, reading: str = READING_LCD_LCM) -> tuple[WidthSplit, list[int], int]:
    """Split an integer bit-pattern into equal chunks under the LCD reading; returns (plan, parts, padding_field). Rebuild is exact."""
    if bits < 0:
        raise ValueError("bits must be non-negative")
    v = bits.bit_length or (1 if bits == 0 else 0)
    # For 0, bit_length is 0; treat as already fitting a 1-bit value of 0
    if bits == 0:
        plan = WidthSplit(reading, 1, int(slot_width), 1, 1, 0) if int(slot_width) >= 1 else None
        if plan is None:
            raise ValueError("widths must be positive")
        return plan, [0], 0
    plan = split_lcd(v, slot_width, reading)
    total = plan.total_bits
    field = bits << plan.padded_bits          # padding, if any, is low zeros (literal LCM reading only)
    mask = (1 << plan.chunk_width) - 1
    parts = []
    tmp = field
    for _ in range(plan.parts):
        parts.append(tmp & mask)
        tmp >>= plan.chunk_width
    parts.reverse                            # most-significant chunk first
    return plan, parts, field

def rebuild_lcd_bits(plan: WidthSplit, parts: list[int]) -> int:
    field = 0
    for p in parts:
        field = (field << plan.chunk_width) | int(p)
    if plan.padded_bits:
        field >>= plan.padded_bits
    return field

# ---------- : "" ----------
# Read as: literal LCD (LCM) split; the padding that makes the parts line up is vendor-side rounding, like  rule: the vendor side gets the
# padded (rounded) parts and the side keeps the whole difference (the pad count, a whole number), so exact = vendor field minus the kept difference.
# CLOSED by  (""): the pad goes only to the next whole slot (never to the common multiple), and it is added on
# one side of the split or spread across the parts, whichever tests better for the case (hybrid, `choose_pad_mode`). 'lcm' stays only as the comparison case.
# Read as: (a) slot_spread = next slot, pad spread one bit at a time across the parts; (b) slot_one = next slot, all pad on one part (the last / low side).
# The two readings of 'one side' are a flagged reading; the numbers pick per case.
PAD_TO_LCM = "lcm"
PAD_TO_SLOT = "slot"          # = PAD_SLOT_ONE: next slot, all pad on one part (kept name from )
PAD_SLOT_ONE = PAD_TO_SLOT
PAD_SLOT_SPREAD = "slot_spread"
PAD_AUTO = "auto"
ROUND_Q = {"worst": 0.5, "middle": 0.1, "best": 0.0}   # (A) chance the vendor rounding changes the low bit of a part

@dataclass(frozen=True)
class VendorRounded:
    plan: WidthSplit
    pad_mode: str
    vendor_parts: tuple          # what the vendor side receives: equal parts, padded
    kept_difference: int         # the side keeps this whole number: the pad bits
    value_width: int
    pads: tuple =             # : pad bits per part (low end of each part) when the pad is spread; empty otherwise

    def vendor_bits_sent(self) -> int:
        return self.plan.total_bits
    def overhead_bits(self) -> int:
        return self.kept_difference

def choose_pad_mode(bits: int, slot_width: int, q: float = 0.1) -> str:
    """ hybrid: spread the pad over the parts when that absorbs the vendor's rounding in enough more parts to matter (more than 0.1% of the bits sent),
    otherwise keep it on one side (cheaper to split and rebuild). q = chance the vendor rounding changes a part's low bit (A)."""
    v = max(int(bits).bit_length, 1); s = int(slot_width)
    if v <= s:
        return PAD_SLOT_ONE
    n = -(-v // s); pad = n * s - v
    absorbed_gain = q * (min(pad, n) - (1 if pad else 0))          # parts whose rounding lands in pad, spread minus one-side
    return PAD_SLOT_SPREAD if absorbed_gain > 0.001 * n * s else PAD_SLOT_ONE

def vendor_round_split(bits: int, slot_width: int, pad_mode: str = PAD_AUTO, q: float = 0.1) -> VendorRounded:
    """Too-big bit pattern: split into equal slot-wide parts; the padding goes to the vendor as rounding and the side keeps the whole difference.
    pad_mode: 'auto' (hybrid,  default), 'slot' (one side), 'slot_spread', or 'lcm' (the literal common multiple, comparison only)."""
    s = int(slot_width)
    if s <= 0 or bits < 0:
        raise ValueError("slot width must be positive and bits non-negative")
    v = max(bits.bit_length, 1)
    if pad_mode == PAD_AUTO:
        pad_mode = choose_pad_mode(bits, s, q)
    if v <= s:
        plan = WidthSplit(READING_LCD_LCM, v, s, v, 1, 0)
        return VendorRounded(plan, pad_mode, (bits,), 0, v)
    if pad_mode == PAD_TO_LCM:
        plan = split_lcd(v, s, READING_LCD_LCM)
    elif pad_mode in (PAD_TO_SLOT, PAD_SLOT_SPREAD):
        parts_n = -(-v // s)
        plan = WidthSplit(READING_LCD_LCM, v, s, s, parts_n, parts_n * s - v)
    else:
        raise ValueError(f"unknown pad mode {pad_mode!r}")
    if pad_mode == PAD_SLOT_SPREAD:
        n, pad = plan.parts, plan.padded_bits
        pads = tuple(pad // n + (1 if i < pad % n else 0) for i in range(n))
        txt = format(bits, "b").zfill(v); parts = []; pos = 0
        for i in range(n):
            d = s - pads[i]
            parts.append(int(txt[pos:pos + d] or "0", 2) << pads[i]); pos += d
        return VendorRounded(plan, pad_mode, tuple(parts), plan.padded_bits, v, pads)
    field = bits << plan.padded_bits
    total = plan.total_bits
    txt = format(field, "b").zfill(total)            # linear-time slicing (big widths)
    w = plan.chunk_width
    parts = [int(txt[i * w:(i + 1) * w], 2) for i in range(plan.parts)]
    return VendorRounded(plan, pad_mode, tuple(parts), plan.padded_bits, v)

def vendor_rounded_rebuild(vr: VendorRounded) -> int:
    """The side: join the vendor's padded parts and take the kept difference back in whole. Exact."""
    w = vr.plan.chunk_width
    if vr.pads:
        fm, mk = {}, {}                                  # one format spec and one mask per distinct data width (pads differ by at most one slot)
        pieces = []
        for p, pd in zip(vr.vendor_parts, vr.pads):
            d = w - pd
            if d > 0:
                f = fm.get(d)
                if f is None:
                    f = fm[d] = f"0{d}b"; mk[d] = (1 << d) - 1
                pieces.append(format((int(p) >> pd) & mk[d], f))      # the mask keeps only the data bits, as the old [-d:] slice did
        return int("".join(pieces) or "0", 2)
    f = f"0{w}b"
    field = int("".join([format(int(p), f) for p in vr.vendor_parts]), 2)
    return field >> vr.kept_difference

def expected_rounding_difference_bits(vr: VendorRounded, q: float) -> float:
    """Modeled (A): the vendor's rounding changes the low bit of a part with chance q. If that low bit is pad it costs nothing; if it is data, the side keeps one difference bit."""
    n = vr.plan.parts
    if vr.pads:
        padded_parts = sum(1 for x in vr.pads if x > 0)
    else:
        padded_parts = 1 if vr.kept_difference and vr.pad_mode != PAD_TO_LCM else (0 if not vr.kept_difference else 0)
        if vr.pad_mode == PAD_TO_LCM:
            padded_parts = vr.kept_difference // vr.plan.chunk_width     # whole slots of pure pad
    return q * max(0, n - padded_parts)

def magnitude_bits(value) -> int:
    """How many bits the magnitude occupies: floor(log2|v|)+1, or 0 for zero."""
    v = Fraction(value)
    if v == 0:
        return 0
    a = abs(v)
    e = a.numerator.bit_length - a.denominator.bit_length
    while Fraction(2) ** e > a:
        e -= 1
    while Fraction(2) ** (e + 1) <= a:
        e += 1
    return e + 1

def grow_to_bit_size(value, bit_size: int) -> Scaled:
    """: too small, grow to the correct bit size. Tested as the destination bit width (a reading of the words).
    A power-of-two shift plus the whole difference; zero stays zero. Values already at or above that width are unchanged (diff kept if rounded)."""
    v = Fraction(value)
    w = int(bit_size)
    if w <= 0:
        raise ValueError("bit_size must be positive")
    if v == 0:
        return Scaled(np.float32(0.0), 0, Fraction(0))
    mb = magnitude_bits(v)
    shift = 0 if mb >= w else (w - mb)
    g = v * Fraction(2) ** shift
    # If the grown value does not fit float32, keep it exact in .diff (value is a stand-in 0).
    if abs(g) > F32_MAX:
        return Scaled(np.float32(0.0), shift, g)
    r = round_half_even_f32(g)
    return Scaled(r, shift, g - Fraction(float(r)))

# : the pick is the non-number code (DIV0_HIS_CODE, default). The others stay for comparison runs only.
DIV0_BASELINE = "zero"                      # comparison only now:  opening words, 7 / 0 is 0 (superseded by  pick)
DIV0_HIS_ONE = "one"                        # comparison:  "by 0 or 1"
DIV0_HIS_CODE = "his_code"                  # the PICK ():  not-a-number via one of the codes (0% silent-wrong, lowest spread in the test)
DIV0_IEEE_INF = "ieee_inf"                  # comparison only: today's usual signed infinity
DIV0_IEEE_NAN = "ieee_nan"                  # comparison only: today's NaN
DIV0_TRAP = "trap"                          # comparison only: today's trap / error flag

class DivZeroTrap(Exception):
    """Comparison-only stand-in for a trap or error flag on divide by zero."""

def div_by_zero(numerator, policy: str = DIV0_HIS_CODE, code: str = NONNUMBER_CODE):
    """x / 0 under a named policy. Default is  pick: the non-number code. Other policies are comparisons only."""
    n = _norm(numerator)
    if isinstance(n, NotANumber):
        return n
    nan = isinstance(n, float) and math.isnan(n)
    inf = isinstance(n, float) and math.isinf(n)
    a = None if (nan or inf) else Fraction(n)
    if policy == DIV0_BASELINE:
        return Fraction(0)
    if policy == DIV0_HIS_ONE:
        return Fraction(1)
    if policy == DIV0_HIS_CODE:
        if nan:
            return nonnumber("quiet NaN", code)
        kind = "invalid" if a == 0 else "divide by zero"
        return nonnumber(kind, code)
    if policy == DIV0_IEEE_INF:
        if nan or a == 0:
            return math.nan
        if inf:
            return math.copysign(math.inf, n)
        return math.copysign(math.inf, float(a))
    if policy == DIV0_IEEE_NAN:
        return math.nan
    if policy == DIV0_TRAP:
        raise DivZeroTrap("divide by zero")
    raise ValueError(f"unknown div-by-zero policy {policy!r}")
