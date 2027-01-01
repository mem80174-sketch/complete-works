"""Shielding of the words on the wire, built from the words (CLOSES stub item 5, ). Original code, stdlib only (hashlib blake2b keyed hash). STAND-IN crypto: it shows the flow and its
overheads; it is not a vetted cipher and must be replaced by reviewed cryptography before any real use.

The words (verbatim):
   (12:06 PM): "."
   (12:12 PM): "...."
Reading (flagged): the wire word is (1) encased with a keyed stream (the cipher / enigma-style: a short indicator sent in the clear picks the message setting), (2) shuffled and swapped by a keyed permutation,
(3) given feigned slots (decoys) at keyed positions; the far side reverses all three and keeps only what it needs. Single-bit damage stays single-bit damage after unwrap, so the domino and mahjong checks still catch it.
Lost bits (None) stay lost. Wrong key or damaged indicator: the word comes back wrong or empty, the check fails and the return fire resends (never silently accepted)."""
from __future__ import annotations
import hashlib

NONCE_BITS = 16                    # (A) indicator size: 32 bits cost 12 give-ups per 1000 in the worst stress (bar 10), 16 bits cost 5.7 (no shield 4.2): measured
DECOY_EVERY = 8                     # (A) one feigned slot per 8 real slots, plus one; modeled stand-in

def _stream(key: bytes, nonce: tuple, label: bytes, nbytes: int) -> bytes:
    seed = bytes(1 if b else 0 for b in nonce)
    out = b""; ctr = 0
    while len(out) < nbytes:
        out += hashlib.blake2b(seed + label + ctr.to_bytes(4, "big"), key=key[:64], digest_size=64).digest; ctr += 1
    return out[:nbytes]

def _decoys(n: int) -> int:
    return n // DECOY_EVERY + 1

class CipherShield:
    """wrap(slots) / unwrap(wire); same interface as pipeline.Shield. The key is bytes (kept by the side and the sealed DMZ); the indicator is derived from a per-instance counter so runs are reproducible
    for a given key. Slot values must be 0/1 (or None for a lost bit on unwrap)."""
    name = "cipher-encased, shuffled and swapped, feigned (stand-in crypto)"
    def __init__(self, key: bytes | str | tuple, decoy: bool = True):
        if isinstance(key, str): key = key.encode
        elif not isinstance(key, (bytes, bytearray)): key = repr(tuple(key)).encode
        if not key:
            raise ValueError("the shield needs a non-empty key")
        self._key = hashlib.blake2b(bytes(key), digest_size=32).digest
        self.decoy = bool(decoy); self._ctr = 0
    # -- helpers
    def _nonce(self) -> tuple:
        raw = hashlib.blake2b(self._ctr.to_bytes(8, "big"), key=self._key, digest_size=NONCE_BITS // 8).digest; self._ctr += 1
        return tuple((raw[i // 8] >> (i % 8)) & 1 for i in range(NONCE_BITS))
    def _perm(self, nonce, length):
        st = _stream(self._key, nonce, b"perm", 4 * length); p = list(range(length))
        for i in range(length - 1, 0, -1):                                   # keyed Fisher-Yates (the shuffle and swap)
            j = int.from_bytes(st[4 * i:4 * i + 4], "big") % (i + 1); p[i], p[j] = p[j], p[i]
        return p
    @staticmethod
    def _bits(raw: bytes, n: int):
        return [(raw[i // 8] >> (i % 8)) & 1 for i in range(n)]
    def wrap(self, slots):
        slots = tuple(slots)
        for s in slots:
            if isinstance(s, bool) or not isinstance(s, int) or s not in (0, 1):
                raise ValueError(f"the shield carries only 0/1 slots, got {s!r}")
        n = len(slots); d = _decoys(n) if self.decoy else 0
        nonce = self._nonce
        ks = self._bits(_stream(self._key, nonce, b"enc", (n + d + 7) // 8), n + d)
        base = [int(s) ^ ks[i] for i, s in enumerate(slots)] + [ks[n + i] ^ ((i * 5 + nonce[i % NONCE_BITS]) & 1) for i in range(d)]   # encased real slots, then feigned slots
        perm = self._perm(nonce, n + d)
        return nonce + tuple(base[perm[i]] for i in range(n + d))
    def _n_from_len(self, total: int) -> int:
        body = total - NONCE_BITS
        if body < 0:
            raise ValueError("wire word shorter than the indicator")
        if not self.decoy:
            return body
        for n in range(body, -1, -1):
            if n + _decoys(n) == body:
                return n
        raise ValueError("wire word length does not fit any slot count")
    def unwrap(self, wire):
        wire = tuple(wire)
        n = self._n_from_len(len(wire)); d = _decoys(n) if self.decoy else 0
        nonce, body = wire[:NONCE_BITS], wire[NONCE_BITS:]
        if any(b is None for b in nonce):                                       # indicator lost: nothing can be recovered, report the lost bits
            return tuple([None] * n)
        ks = self._bits(_stream(self._key, nonce, b"enc", (n + d + 7) // 8), n + d)
        perm = self._perm(nonce, n + d)
        base = [None] * (n + d)
        for i in range(n + d):
            base[perm[i]] = body[i]
        return tuple(None if base[i] is None else (base[i] ^ ks[i]) for i in range(n))

def shield_for_keys(keys) -> CipherShield:
    """The shield used with a DMZ session: keyed from the keys that opened it (stand-in)."""
    mat = b"".join(repr((getattr(k, "name", ""), tuple(getattr(k, "teeth",)))).encode for k in keys)
    return CipherShield(mat or b"direct")
