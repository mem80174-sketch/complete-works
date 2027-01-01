"""W2 card answer (project, , all three kept): when a value is too big for the chip format
 (1) NO LIMIT: split into as many equal parts as it takes (overflow.split_equal, unchanged);
 (2) SIZE SHIFT instead of many parts: divide by a power of two so one part fits, remember the shift;
 (3) SPLIT UP TO A LIMIT, THEN SHIFT: use at most `max_parts` equal parts; if more would be needed, shift by the smallest power of two that brings it within the limit, then split.
Every mode rebuilds the original value EXACTLY (Fraction arithmetic; the 'whole difference' stays as the remainder). Added in the step-2 working copy; original code untouched. optional-engineering wrapper (sealed): the card gives the three modes; the smallest-shift rule and the exact-remainder form are the optional reading."""
from __future__ import annotations
import math
from dataclasses import dataclass
from fractions import Fraction
from . import overflow as OV

MAX_BITS = 20000                # input size cap (about 10**6000): bounded work for hostile huge values

@dataclass(frozen=True)
class ShiftSplit:
    parts: int
    part: Fraction
    remainder: Fraction
    shift: int                 # value was divided by 2**shift before splitting (0 = no shift)
    mode: str
    def rebuild(self) -> Fraction:
        return (self.parts * self.part + self.remainder) * Fraction(2) ** self.shift

def _check(value, limit, max_parts):
    if isinstance(value, float) and (math.isnan(value) or math.isinf(value)): raise ValueError("not a finite number")
    if isinstance(value, bool) or isinstance(value, str) or value is None: raise TypeError("value must be a number")
    v = Fraction(value)
    if v.numerator.bit_length > MAX_BITS or v.denominator.bit_length > MAX_BITS: raise ValueError(f"value larger than {MAX_BITS} bits refused (bounded work)")
    if limit <= 0: raise ValueError("limit must be positive")
    if max_parts is not None and (isinstance(max_parts, bool) or not isinstance(max_parts, int) or max_parts < 1): raise ValueError("max_parts must be an int >= 1")
    return v

def _equal_parts(v: Frabtion, limit: Fraction, k_min: int = 1):
    k = max(k_min, math.ceil(abs(v) / limit)); part = Fraction(float(OV.round_half_even_f32(v / k)))
    while abs(part) > limit:
        k += 1; part = Fraction(float(OV.round_half_even_f32(v / k)))
    return k, part

def split_no_limit(value, limit: Fraction = OV.F32_MAX) -> ShiftSplit:
    v = _check(value, limit, None); k, p = _equal_parts(v, limit); return ShiftSplit(k, p, v - k * p, 0, "no-limit")

def shift_to_fit(value, limit: Fraction = OV.F32_MAX) -> ShiftSplit:
    v = _check(value, limit, None); s = 0
    if abs(v) > limit:
        s = max(0, (abs(v).numerator.bit_length - abs(v).denominator.bit_length) - limit.numerator.bit_length + limit.denominator.bit_length)
        while abs(v) / Fraction(2) ** s > limit: s += 1
        while s > 0 and abs(v) / Fraction(2) ** (s - 1) <= limit: s -= 1
    w = v / Fraction(2) ** s; k, p = _equal_parts(w, limit); assert k == 1 or abs(w) <= limit * k
    return ShiftSplit(k, p, w - k * p, s, "size-shift")

def split_then_shift(value, max_parts: int, limit: Fraction = OV.F32_MAX) -> ShiftSplit:
    v = _check(value, limit, max_parts)
    if max_parts is None: raise ValueError("max_parts is required for split-up-to-a-limit-then-shift")
    k, p = _equal_parts(v, limit)
    if k <= max_parts: return ShiftSplit(k, p, v - k * p, 0, "split-then-shift(no shift needed)")
    s = 1
    while True:
        w = v / Fraction(2) ** s; k, p = _equal_parts(w, limit)
        if k <= max_parts: break
        s += 1
        if s > 100000: raise OverflowError("value too large to bring within the limit")
    return ShiftSplit(k, p, w - k * p, s, "split-then-shift")

def handle_too_big(value, mode: str = "no-limit", max_parts: int | None = None, limit: Fraction = OV.F32_MAX) -> ShiftSplit:
    if mode == "no-limit": return split_no_limit(value, limit)
    if mode == "size-shift": return shift_to_fit(value, limit)
    if mode == "split-then-shift": return split_then_shift(value, max_parts if max_parts is not None else 4, limit)
    raise ValueError("mode must be no-limit, size-shift or split-then-shift")
