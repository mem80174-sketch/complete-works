"""Non-number words from the codes, alone or in combination (, 5:20 PM 18 Nov 2026).

The words (verbatim): "" (card 3: what a not-a-number result, such as divide by zero, is called).
The earlier words (): "."

A *spec* is one code name or several joined with '+', e.g. "prime", "tally+prime". Code names: the eight in codes.py (binary, oddeven, prime, alphabet,
braille, roman, tally, dots) plus "colour" (the colours idea: an 8-colour wheel, 3 slots per colour). A combo sends one word per code in parallel lanes;
decoding needs every lane to decode and all lanes to agree on the same kind (a disagreement is reported as an error, never as a guess).
Software behaviour only. Original code, stdlib only. The pick of the winner (its numbers) is in SOFTWARE-OPTIMAL-AMOUNTS and work-final-2026-11-18/nonnum__check.py.
"""
from __future__ import annotations
import itertools
from .codes import CodeBook, DecodeError

COLOURS = ("red", "orange", "yellow", "green", "blue", "indigo", "violet", "white")      # 8 wheel colours (stand-in order); 3 slots each

def _bits3(i): return ((i >> 2) & 1, (i >> 1) & 1, i & 1)

class ColourCode:
    """The colours idea as a code for up to 8 kinds."""
    name = "colour"
    def __init__(self, n):
        if n > len(COLOURS): raise ValueError("colour code supports up to 8 kinds")
        self.n = n
    def encode(self, k):
        if not 1 <= k <= self.n: raise ValueError(f"ID {k} outside 1..{self.n}")
        return COLOURS[k - 1]
    def decode(self, word):
        if word not in COLOURS[:self.n]: raise DecodeError(f"not a colour of the wheel: {word!r}")
        return COLOURS.index(word) + 1
    def slots(self, k): return _bits3(k - 1)
    def from_slots(self, slots):
        slots = tuple(int(s) for s in slots)
        if len(slots) != 3: raise DecodeError("colour word is 3 slots")
        k = slots[0] * 4 + slots[1] * 2 + slots[2] + 1
        if k > self.n: raise DecodeError("colour outside the kinds in use")
        return k

CODE_NAMES = CodeBook.NAMES + ("colour",)

def _book(name, n):
    if name == "colour": return ColourCode(n)
    return CodeBook(name, n)

def parse_spec(spec: str):
    parts = spec.split("+")
    if not parts or any(p not in CODE_NAMES for p in parts):
        raise ValueError(f"unknown code in {spec!r}; names: {CODE_NAMES}")
    if len(set(parts)) != len(parts):
        raise ValueError("a code may appear once in a combo")
    return parts

class NonNumberCode:
    def __init__(self, spec: str, n_kinds: int):
        self.spec, self.n = spec, int(n_kinds)
        self.books = [_book(p, self.n) for p in parse_spec(spec)]
    def words(self, k: int) -> tuple:
        return tuple(b.encode(k) for b in self.books)
    def encode(self, k: int) -> str:
        return "/".join(self.words(k))
    def lanes(self, k: int) -> tuple:
        """Wire slots, one tuple per lane."""
        return tuple(tuple(b.slots(k)) for b in self.books)
    def wire_slots(self, k: int) -> int:
        return sum(len(l) for l in self.lanes(k))
    def decode_lanes(self, lanes) -> int:
        """Decode received slot lanes; every lane must decode and agree, else DecodeError."""
        if len(lanes) != len(self.books): raise DecodeError("lane count")
        ids = {b.from_slots(l) for b, l in zip(self.books, lanes)}
        if len(ids) != 1: raise DecodeError("lanes disagree")
        return ids.pop
    def decode(self, word: str) -> int:
        ws = word.split("/")
        if len(ws) != len(self.books): raise DecodeError("lane count")
        ids = {b.decode(w) for b, w in zip(self.books, ws)}
        if len(ids) != 1: raise DecodeError("words disagree")
        return ids.pop

def all_specs(max_codes: int = 3):
    """Every single code and every combination of up to max_codes codes (order inside a combo does not matter)."""
    for r in range(1, max_codes + 1):
        for c in itertools.combinations(CODE_NAMES, r):
            yield "+".join(c)
