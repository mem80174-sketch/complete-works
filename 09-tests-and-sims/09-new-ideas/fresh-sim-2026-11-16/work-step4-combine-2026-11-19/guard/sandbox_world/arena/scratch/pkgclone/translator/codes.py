"""The exact codes (12:48 to 12:51 PM, 18 Nov): primes, 1s and 0s, odds/evens, alphabet, Braille, Roman numerals, tally lines, dots.

Each instruction ID k = 1..N (position in the fixed order; the most common instruction gets the smallest ID) is written as a word.
A word is returned in its native symbols (string) and as wire slots (tuple of 0/1). Framing (where a word ends) is the transport's job.
Original code. No third-party code.
"""
from __future__ import annotations
from math import ceil, log2
from ..common import todo

class DecodeError(ValueError):
    pass

# ---------------- primes ----------------
_PR = [2]
def _grow(limit):
    global _PR
    sieve = bytearray([1]) * (limit + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(limit ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = bytearray(len(sieve[i * i::i]))
    _PR = [i for i, v in enumerate(sieve) if v]
def nth_prime(k: int) -> int:
    if k < 1:
        raise ValueError("ID must be >= 1")
    limit = max(1000, 2 * len(_PR) * 8)
    while len(_PR) < k:
        limit = max(limit * 2, 1000)
        _grow(limit)
    return _PR[k - 1]
PRIME_LOOKUP_MAX = 10 ** 9                  # hardening: a damaged or hostile word must not make the sieve grow without bound
def prime_index(p: int) -> int:
    if p > PRIME_LOOKUP_MAX:
        raise DecodeError(f"{p} is beyond the prime table limit")
    while _PR[-1] < p:
        _grow(_PR[-1] * 2)
    import bisect
    i = bisect.bisect_left(_PR, p)
    if i >= len(_PR) or _PR[i] != p:
        raise DecodeError(f"{p} is not prime")
    return i + 1

# ---------------- helpers ----------------
_ZERO_ONE = frozenset((0, 1))
_B01 = bytes.maketrans(b"\x00\x01", b"01")
def _bits(n: int, width: int | None = None):
    s = bin(n)[2:]
    if width:
        s = s.zfill(width)
    return tuple(map(int, s))
_TAB = {}
def _tab(width):
    """All 2**width bit tuples, most significant first (tiny tables for the 3, 4, 5 and 6-slot symbols)."""
    t = _TAB.get(width)
    if t is None:
        t = _TAB[width] = tuple(_bits(i, width) for i in range(1 << width))
    return t
def _from_bits(b):
    """Slots (each 0 or 1) -> integer. Anything else is refused (a damaged wire value must never turn into a different number silently)."""
    b = bytes(b) if isinstance(b, (tuple, list)) else bytes(tuple(b))
    if b.translate(None, b"\x00\x01"):
        raise DecodeError("slot value is not 0 or 1")
    return int(b.translate(_B01), 2) if b else 0
def _bijective(k: int, base: int):
    """k>=1 -> digits 1..base (bijective numeration), most significant first."""
    out = []
    while k > 0:
        k, r = divmod(k - 1, base)
        out.append(r + 1)
    return out[::-1]
def _from_bijective(digs, base):
    n = 0
    for d in digs:
        if not 1 <= d <= base:
            raise DecodeError("digit out of range")
        n = n * base + d
    return n

ROMAN = [(1000, "M"), (900, "CM"), (500, "D"), (400, "CD"), (100, "C"), (90, "XC"), (50, "L"), (40, "XL"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]
def _roman(n):
    s = ""
    for v, r in ROMAN:
        while n >= v:
            s += r
            n -= v
    return s
def _unroman(s):
    vals = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
    tot = 0
    bad = [ch for ch in s if ch not in vals]
    if bad:
        raise DecodeError(f"bad Roman symbol {bad[0]!r}")          # check every symbol first (the look-ahead below must never meet an unknown one)
    for i, ch in enumerate(s):
        v = vals[ch]
        tot += -v if i + 1 < len(s) and vals[s[i + 1]] > v else v
    if _roman(tot) != s:
        raise DecodeError("non-canonical Roman numeral")
    return tot

ROMAN_SYMS = "IVXLCDM"            # 9 symbols -> 4 slots each when the thousands bracket is used
def roman_encode(k):
    if k < 4000:
        return _roman(k)
    if k >= 4000 * 1000:
        raise ValueError("Roman code supports IDs below 4,000,000")
    hi, lo = divmod(k, 1000)
    return "(" + _roman(hi) + ")" + (_roman(lo) if lo else "")
def roman_decode(s):
    if s.startswith("("):
        j = s.index(")")
        return _unroman(s[1:j]) * 1000 + (_unroman(s[j + 1:]) if s[j + 1:] else 0)
    return _unroman(s)

# ---------------- the codebook ----------------
class CodeBook:
    """name in: binary, oddeven, prime, alphabet, braille, roman, tally, dots. n = number of IDs in the list (needed for fixed-width codes)."""
    NAMES = ("binary", "oddeven", "prime", "alphabet", "braille", "roman", "tally", "dots")

    def __init__(self, name: str, n: int):
        if name not in self.NAMES:
            raise ValueError(f"unknown code {name!r}; choose from {self.NAMES}")
        self.name, self.n = name, int(n)
        self._slot_cache = {}
        self.width = max(1, ceil(log2(max(self.n, 2))))
        if name == "roman" and self.n >= 4_000_000:
            raise ValueError("Roman code supports fewer than 4,000,000 IDs")

    # native symbols
    def _max_prime(self) -> int:
        m = self.__dict__.get("_mp")
        if m is None:
            m = self._mp = nth_prime(self.n)
        return m

    def encode(self, k: int):
        if not 1 <= k <= self.n:
            raise ValueError(f"ID {k} outside 1..{self.n}")
        nm = self.name
        if nm == "binary":
            return "".join(map(str, _bits(k - 1, self.width)))
        if nm == "oddeven":                      # parity of k-1, then of each successive halving (least significant first): O = odd, E = even
            x, out = k - 1, []
            for _ in range(self.width):
                out.append("O" if x & 1 else "E")
                x >>= 1
            return "".join(out)
        if nm == "prime":
            return str(nth_prime(k))
        if nm == "alphabet":
            return "".join(chr(64 + d) for d in _bijective(k, 26))
        if nm == "braille":                      # 6-dot cells, 63 non-blank patterns (Unicode U+2801..U+283F)
            return "".join(chr(0x2800 + d) for d in _bijective(k, 63))
        if nm == "roman":
            return roman_encode(k)
        if nm == "tally":                        # marks '|', a gap ' ' after every group of five, closing gap
            groups, rest = divmod(k, 5)
            return " ".join(["|||||"] * groups + (["|" * rest] if rest else [])) + " "
        if nm == "dots":
            return "." * k + " "
        raise AssertionError

    def decode(self, word: str) -> int:
        nm = self.name
        try:
            if nm == "binary":
                if len(word) != self.width or set(word) - set("01"):
                    raise DecodeError("bad binary word")
                k = int(word, 2) + 1
            elif nm == "oddeven":
                if len(word) != self.width or set(word) - set("OE"):
                    raise DecodeError("bad odd/even word")
                x = 0
                for i, ch in enumerate(word):
                    x |= (1 if ch == "O" else 0) << i
                k = x + 1
            elif nm == "prime":
                p = int(word)
                if p < 2 or p > self._max_prime:
                    raise DecodeError(f"{p} is not a prime in this list")      # refused before any table growth
                k = prime_index(p)
            elif nm == "alphabet":
                k = _from_bijective([ord(c) - 64 for c in word], 26)
            elif nm == "braille":
                k = _from_bijective([ord(c) - 0x2800 for c in word], 63)
            elif nm == "roman":
                k = roman_decode(word)
            elif nm == "tally":
                if not word.endswith(" "):
                    raise DecodeError("tally word needs its closing gap")
                k = word.count("|")
                if k == 0 or self.encode(k) != word:
                    raise DecodeError("non-canonical tally")
            elif nm == "dots":
                if not word.endswith(" "):
                    raise DecodeError("dots word needs its end marker")
                k = word.count(".")
                if k == 0 or word != "." * k + " ":
                    raise DecodeError("non-canonical dots")
        except (ValueError, IndexError, KeyError) as e:
            if isinstance(e, DecodeError):
                raise
            raise DecodeError(str(e))
        if not 1 <= k <= self.n:
            raise DecodeError(f"decoded ID {k} outside 1..{self.n}")
        return k

    # wire slots (0/1)
    def slots(self, k: int):
        cache = self._slot_cache
        r = cache.get(k)
        if r is not None:
            return r
        r = self._slots(k)
        if len(cache) < 65536 and len(r) <= 256:   # bounded in count and size: a pure function of k, so a hit is always the same tuple
            cache[k] = r
        return r

    def _slots(self, k: int):
        nm = self.name
        if nm == "dots":                                  # unary words: build the slots directly (same slots as the word's '.' / ' ')
            if not 1 <= k <= self.n:
                raise ValueError(f"ID {k} outside 1..{self.n}")
            return (1,) * k + (0,)
        if nm == "tally":
            if not 1 <= k <= self.n:
                raise ValueError(f"ID {k} outside 1..{self.n}")
            g, r = divmod(k, 5)
            return (1, 1, 1, 1, 1, 0) * g + ((1,) * r + (0,) if r else)
        w = self.encode(k)
        if nm in ("binary",):
            return tuple(map(int, w))
        if nm == "oddeven":
            return tuple(1 if c == "O" else 0 for c in w)
        if nm == "prime":
            return _bits(int(w))
        if nm == "alphabet":
            t = _tab(5)
            return tuple(b for c in w for b in t[ord(c) - 64])
        if nm == "braille":
            t = _tab(6)
            return tuple(b for c in w for b in t[ord(c) - 0x2800])
        if nm == "roman":
            t = _tab(4 if k >= 4000 else 3)
            return tuple(b for c in w for b in t[ROMAN_SYMS.index(c)])
        if nm == "tally":
            return tuple(1 if c == "|" else 0 for c in w)
        if nm == "dots":
            return tuple(1 if c == "." else 0 for c in w)
        raise AssertionError

    def from_slots(self, slots) -> int:
        slots = tuple(slots)
        if not set(slots) <= _ZERO_ONE:
            raise DecodeError("slot value is not 0 or 1")        # hardening: never read a damaged value as a number
        slots = tuple(map(int, slots))
        nm = self.name
        if nm in ("tally", "dots"):                       # unary: count the marks, then require the one canonical slot pattern for that count
            k = sum(slots)
            if not 1 <= k <= self.n:
                raise DecodeError(f"decoded ID {k} outside 1..{self.n}")
            if slots != self._slots(k):
                raise DecodeError(f"non-canonical {nm} word")
            return k
        try:
            if nm == "binary":
                return self.decode("".join(map(str, slots)))
            if nm == "oddeven":
                return self.decode("".join("O" if s else "E" for s in slots))
            if nm == "prime":
                return self.decode(str(_from_bits(slots)))
            if nm == "alphabet":
                if len(slots) % 5:
                    raise DecodeError("alphabet word must be a multiple of 5 slots")
                return self.decode("".join(chr(64 + _from_bits(slots[i:i + 5])) for i in range(0, len(slots), 5)))
            if nm == "braille":
                if len(slots) % 6:
                    raise DecodeError("Braille word must be a multiple of 6 slots")
                return self.decode("".join(chr(0x2800 + _from_bits(slots[i:i + 6])) for i in range(0, len(slots), 6)))
            if nm == "roman":
                for width in (3, 4):
                    if len(slots) % width == 0:
                        try:
                            s = "".join(ROMAN_SYMS[_from_bits(slots[i:i + width])] for i in range(0, len(slots), width))
                            return self.decode(s)
                        except (IndexError, DecodeError):
                            continue
                raise DecodeError("bad Roman slots")
            if nm == "tally":
                return self.decode("".join("|" if s else " " for s in slots))
            if nm == "dots":
                return self.decode("".join("." if s else " " for s in slots))
        except DecodeError:
            raise
        except Exception as e:  # defensive: corrupted wire words must give DecodeError, not crashes
            raise DecodeError(str(e))
        raise AssertionError

    def max_slots(self) -> int:
        return max(len(self.slots(k)) for k in (1, self.n, max(1, self.n // 2)))

def all_codebooks(n):
    return [CodeBook(nm, n) for nm in CodeBook.NAMES if not (nm == "roman" and n >= 4_000_000)]

# ---------------- stub: the command list ----------------
def instruction_list(usage=None):
    """The per-instruction command list (CLOSED  from , , ,  words; see swstack/commands.py): the classes named, most used first."""
    from ..commands import instruction_list as _il
    return _il(usage)
