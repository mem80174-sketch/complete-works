"""Placement checks folded into the transport: domino end-match chain and mahjong set-completion (the two cheapest in the translator pass).

Payload = the word's slots read as an integer. These are redundancy checks that catch any single-digit damage in the word or in the check itself.
  * domino: payload written in base 7 (pips 0..6); tiles (a, b) are chained so each tile's first end equals the previous tile's second end.
  * mahjong: payload cut into 3-bit tiles (ranks 0..7 of a 0..8 suit), grouped in 3s; a group is complete when its tiles plus one completing tile (0..8) sum to 0 mod 9.
    Any single damaged slot changes a tile by 1, 2 or 4, which is never 0 mod 9, so it is always caught.
Tile rules: closed at software level (): the rules above implement the described domino and mahjong checks and catch every single-slot damage in the tests; the hardware form is hardware, not software.
Original code.
"""
from __future__ import annotations

_B01 = bytes.maketrans(b"\x00\x01", b"01")
def _to_int(slots):
    """Slots as an integer with a leading 1 (keeps leading zeros). Any truthy slot counts as 1 (as before)."""
    return int(b"1" + bytes(map(bool, slots)).translate(_B01), 2)

_CHUNK = {}
def _chunk(base):
    """(digits per big chunk k, base**k, digits per table entry m, base**m, table of the m-digit strings 0 .. base**m - 1). A chunk fits in 62 bits."""
    c = _CHUNK.get(base)
    if c is None:
        m = 1
        while base ** (m + 1) <= 4096:
            m += 1
        k = m
        while base ** (k + m) < (1 << 62):
            k += m
        tab = []
        for x in range(base ** m):
            ds = []
            for _ in range(m):
                x, d = divmod(x, base)
                ds.append(d)
            tab.append(tuple(reversed(ds)))
        c = _CHUNK[base] = (k, base ** k, m, base ** m, tab)
    return c
def _digits(n, base):
    """Digits of n in the given base, most significant first ([0] for 0). Works on chunks of about 62 bits and a small digit table, so a long word needs far fewer divisions."""
    if n == 0:
        return [0]
    if n < (1 << 36):                              # short word (the common case): plain division beats the chunk machinery
        out = []
        while n:
            n, d = divmod(n, base)
            out.append(d)
        out.reverse
        return out
    k, big, m, bm, tab = _chunk(base)
    chunks = []
    while n:
        n, r = divmod(n, big)
        chunks.append(r)
    out = []
    first = True
    for r in reversed(chunks):
        parts = []
        for _ in range(k // m):
            r, d = divmod(r, bm)
            parts.append(tab[d])
        ds = [x for t in reversed(parts) for x in t]
        if first:
            j = 0
            while j < len(ds) - 1 and ds[j] == 0:
                j += 1
            ds = ds[j:]
            first = False
        out.extend(ds)
    return out

# ---- domino ----
def domino_tiles(slots):
    d = _digits(_to_int(slots), 7)
    return tuple(zip([0] + d, d))                # (previous digit, digit); the first tile starts from 0
def domino_check(slots, tiles) -> bool:
    """True if the tiles form an unbroken chain AND spell the same payload. The rebuilt tiles are always an unbroken chain of digits 0..6 starting from 0,
    so equality with them is exactly 'chain, in range and same payload' (a malformed tile list is simply False, never an error)."""
    try:
        return tuple(tiles) == domino_tiles(slots)
    except TypeError:
        return False

# ---- mahjong ----
def _tiles3(slots):
    """Slots in chunks of 3 bits -> tile ranks 0..7 (a suit has ranks 0..8); padded with zero slots; tiles padded to groups of 3."""
    s = [1 if x else 0 for x in slots]
    while len(s) % 3:
        s.append(0)
    t = [s[i] * 4 + s[i + 1] * 2 + s[i + 2] for i in range(0, len(s), 3)]
    while len(t) % 3:
        t.append(0)
    return t
def mahjong_completion(slots):
    s = [1 if x else 0 for x in slots]
    if not s:
        return
    s.extend([0] * (-len(s) % 9))                # 3 slots per tile, 3 tiles per group: pad to whole groups of 9 slots
    cols = [s[c::9] for c in range(9)]
    return tuple(-(4 * a + 2 * b + c + 4 * d + 2 * e + f + 4 * g + 2 * h + i) % 9 for a, b, c, d, e, f, g, h, i in zip(*cols))
def mahjong_check(slots, completion) -> bool:
    return tuple(completion) == mahjong_completion(slots)

CHECKS = {
    "none": (lambda slots: None, lambda slots, chk: True),
    "domino": (domino_tiles, domino_check),
    "mahjong": (mahjong_completion, mahjong_check),
}
