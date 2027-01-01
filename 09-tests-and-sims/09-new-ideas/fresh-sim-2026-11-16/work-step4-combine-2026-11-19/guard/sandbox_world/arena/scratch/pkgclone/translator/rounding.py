""" rounding rule: "".

The vendor side gets the rounded total (vendor-style float32, round-half-to-even, same operation order as the vendor chain).
The side keeps the whole difference d as an exact integer count of the smallest unit 2^-F, so  exact = vendor_total + d  with nothing lost.
Per-step rounding errors are caught exactly with Knuth's TwoSum (error-free transformation; published algorithm, Knuth TAOCP vol 2; see SOURCES-AND-LICENSES.md).
Also: round-half-to-even helper (), zero-and-restamp (). No Nvidia hardware: numpy float32 is the vendor-style STAND-IN.
CLOSED : division, overflow policy and conversion between formats follow /// words (see convert_format).
Original code except the published TwoSum algorithm.
"""
from __future__ import annotations
from dataclasses import dataclass
from fractions import Fraction
import math
import numpy as np
from ..common import todo

f32 = np.float32

def two_sum(a, b):
    """Knuth TwoSum in float32: returns (s, err) with s = fl(a+b) and s + err == a + b exactly."""
    a, b = f32(a), f32(b)
    s = f32(a + b)
    bb = f32(s - a)
    err = f32(f32(a - f32(s - bb)) + f32(b - bb))
    return s, err

# smallest magnitude that rounds to infinity in float32 (ties to even): 2^128 - 2^103
_F32_OVERFLOW_AT = Fraction(2) ** 128 - Fraction(2) ** 103

def round_half_even_f32(x: Fraction | float | int) -> np.float32:
    """Correctly rounded float32 of an exact rational, ties to even (the same rule numpy float32 arithmetic uses)."""
    fx = Fraction(x)
    if fx == 0:
        return f32(0.0)
    if abs(fx) >= _F32_OVERFLOW_AT:
        raise OverflowError("beyond float32 range: split it first (never clamp silently)")     # hardening: the old code returned the largest float32 here
    a = float(fx)                                   # float64 (itself rounded, only a starting guess)
    c = f32(a)
    # examine the neighbours exactly and choose the nearest, ties to the one with an even mantissa
    with np.errstate(over="ignore"):
        cands = {c, np.nextafter(c, f32(np.inf)), np.nextafter(c, f32(-np.inf))}
    cands = [v for v in cands if np.isfinite(v)]
    best = min(cands, key=lambda v: (abs(Fraction(float(v)) - fx), 0 if (int(np.array(v, dtype=np.float32).view(np.uint32)) & 1) == 0 else 1))
    return best

def to_units(x, F: int) -> int:
    """Exact integer value of a float32 in units of 2^-F (F large enough that the result is whole)."""
    v = math.ldexp(float(x), F)
    iv = int(v)
    if iv != v:
        raise ValueError("F too small for this value")
    return iv

def unit_exponent(values) -> int:
    """Smallest F such that every float32 in values is a whole multiple of 2^-F."""
    F = 0
    for x in np.asarray(values, dtype=np.float32).ravel:
        x = float(x)
        if x == 0.0:
            continue
        m, e = math.frexp(x)                         # x = m * 2^e, m has 24 significant bits in float32
        # lowest set bit of the 24-bit integer mantissa
        mi = int(m * (1 << 24))
        tz = (mi & -mi).bit_length - 1
        F = max(F, -(e - 24 + tz))
    return max(F, 0)

@dataclass(frozen=True)
class Totaled:
    vendor: np.float32          # what the vendor side gets: the rounded total, vendor-style
    diff: int                   # the whole difference, exact integer in units of 2^-F:  exact = vendor + diff*2^-F
    F: int
    @property
    def exact(self) -> Fraction:
        return Fraction(float(self.vendor)) + Fraction(self.diff, 1 << self.F)
    def diff_bits(self) -> int:
        return int(abs(self.diff)).bit_length + 1    # +1 sign bit

def sum_totaled(values, F: int | None = None) -> Totaled:
    """Sequential float32 sum in the given order (vendor-style RNE chain). Every step's rounding error is caught exactly and totalled."""
    v = np.asarray(values, dtype=np.float32).ravel
    # step errors of float32 sums are multiples of 2^-149 (smallest float32 subnormal), so 149 is always a safe unit
    F = max(unit_exponent(v), 149) if F is None else F
    s = f32(0.0)
    tot = 0
    for x in v:
        s, err = two_sum(s, x)
        tot += to_units(err, F)
    return Totaled(s, tot, F)

def exact_sum_units(values, F: int) -> int:
    return sum(to_units(x, F) for x in np.asarray(values, dtype=np.float32).ravel)

def muladd_totaled(a, b, c) -> Totaled:
    """Unfused vendor-style multiply-add: p = fl(a*b), s = fl(p + c). Both roundings are totalled into the whole difference."""
    a, b, c = f32(a), f32(b), f32(c)
    p = f32(a * b)
    e1 = Fraction(float(a)) * Fraction(float(b)) - Fraction(float(p))      # exact (float64 product of two float32 is exact, Fraction is exact anyway)
    s, e2 = two_sum(p, c)
    F = 300
    d = e1 + Fraction(float(e2))
    di = d * (1 << F)
    assert di.denominator == 1
    return Totaled(s, int(di), F)

def mul_totaled(a, b) -> Totaled:
    a, b = f32(a), f32(b)
    p = f32(a * b)
    d = Fraction(float(a)) * Fraction(float(b)) - Fraction(float(p))
    F = 300
    di = d * (1 << F)
    assert di.denominator == 1
    return Totaled(p, int(di), F)

def add_totaled(a, b) -> Totaled:
    s, e = two_sum(a, b)
    F = 300
    return Totaled(s, to_units(e, F), F)

# ---------- : zero all values and restamp ----------
@dataclass(frozen=True)
class Restamped:
    wide_exact: Fraction        # the wide total after restamping the block sums (exact)
    rounded: np.float32         # rounded once at the end (round half to even)
    blocks: int
    block_size: int

def zero_restamp_sum(values, K: int) -> Restamped:
    """The float32 accumulator is zeroed every K adds; each block's sum is restamped into a wide (exact) total; rounded once at the end."""
    if K < 1:
        raise ValueError("K must be >= 1")
    v = np.asarray(values, dtype=np.float32).ravel
    wide = Fraction(0)
    blocks = 0
    for s0 in range(0, len(v), K):
        acc = f32(0.0)                                  # zeroed
        for x in v[s0:s0 + K]:
            acc = f32(acc + x)
        wide += Fraction(float(acc))                    # restamp into the wide total
        blocks += 1
    return Restamped(wide, round_half_even_f32(wide), blocks, K)

# ---------- division, overflow, conversion ( answer, see overflow.py) ----------
@dataclass(frozen=True)
class DivTotaled:
    vendor: np.float32          # what the vendor side gets: the rounded quotient
    diff: Fraction              # the whole difference (a rational: 1/3 is not a whole number of any 2^-F)
    @property
    def exact(self) -> Fraction:
        return Fraction(float(self.vendor)) + self.diff

def divide_totaled(a, b):
    """Division with  rule: vendor gets the rounded quotient (round half to even), the side keeps the whole difference (exact rational).
    By 1 or by 0 follows  (identity / not a number, see overflow.identity_op). Too big or too small: use overflow.split_equal / grow_small."""
    from .overflow import identity_op, NotANumber
    r = identity_op("div", a, b)
    if isinstance(r, NotANumber):
        return r
    q = Fraction(float(a) if isinstance(a, np.floating) else a) / Fraction(float(b) if isinstance(b, np.floating) else b) if r is None else r
    v = round_half_even_f32(q)
    return DivTotaled(v, q - Fraction(float(v)))

def overflow_policy(value, limit=None):
    """Too big: split into equal parts (). Too small: grow to optimal size. In range: unchanged. The open limits live in overflow.py."""
    from .overflow import split_equal, grow_small, F32_MAX
    v = Fraction(value)
    tiny = Fraction(2) ** -126
    if abs(v) > F32_MAX:
        return split_equal(v)
    if v != 0 and abs(v) < tiny:
        return grow_small(v)
    return v

@dataclass(frozen=True)
class Converted:
    """Result of convert_format. kind: 'exact' (fits, nothing lost), 'rounded' (fits; the vendor-rounded value plus the whole difference), 'split' (too big: equal parts),
    'grown' (too small: grown to the bit size), 'nonnumber' (the code). Every kind can be rebuilt EXACTLY with rebuild (except 'nonnumber', which names what happened)."""
    kind: str
    value: object                    # np.float32 for exact / rounded; a Split, a Scaled or a NotANumber for the other kinds
    difference: Fraction             # exact value minus the rounded value (zero unless 'rounded'); the side keeps it whole ()
    source: object                   # the exact input (Fraction) or None for a non-number
    def rebuild(self):
        if self.kind in ("exact", "rounded"):
            return Fraction(float(self.value)) + self.difference
        if self.kind == "split":
            return self.value.rebuild
        if self.kind == "grown":
            return self.value.rebuild
        return self.value                                   # the non-number itself

def convert_format(value, dest_bits: int | None = None, nonnumber_code: str | None = None) -> Converted:
    """Conversion into the vendor float32 format on the chip, from the words (all of it the, nothing added):
       (3:00 PM, verbatim): "."
       (4:30 PM): "" (with  "")  -> too small: grow to dest_bits.
       /  (4:33 PM): "[, ]"
        -> in range: the correct rounded value (ties to even) is returned and the side keeps the whole difference (); non-numbers are passed on as the code.
      : the non-number code is the best of all single codes and combos (nonnum.py; dots)."""
    from . import overflow as O
    code = nonnumber_code or O.NONNUMBER_CODE
    if isinstance(value, O.NotANumber):
        return Converted("nonnumber", value, Fraction(0), None)
    if isinstance(value, (float, np.floating)):
        fv = float(value)
        if math.isnan(fv):
            return Converted("nonnumber", O.nonnumber("quiet NaN", code), Fraction(0), None)
        if math.isinf(fv):
            return Converted("nonnumber", O.nonnumber("+infinity" if fv > 0 else "-infinity", code), Fraction(0), None)
    fx = Fraction(value)
    if fx == 0:
        return Converted("exact", f32(0.0), Fraction(0), fx)
    if abs(fx) >= _F32_OVERFLOW_AT:
        return Converted("split", O.split_equal(fx), Fraction(0), fx)            # too big for the format: equal parts so it fits
    r = round_half_even_f32(fx)
    if r == 0 or abs(fx) < Fraction(2) ** -149 / 2:                                # too small for the format (would flush to zero)
        bits = int(dest_bits) if dest_bits else 24
        return Converted("grown", O.grow_to_bit_size(fx, bits), Fraction(0), fx)
    diff = fx - Fraction(float(r))
    return Converted("exact" if diff == 0 else "rounded", r, diff, fx)
