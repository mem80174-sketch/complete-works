"""the  answer to the short-path size (3:08 PM 18 Nov 2026), as software. Original code, stdlib only.

The words (verbatim): "."

Implemented: ShadowTwinPath = an unbounded shadow table on the short path (every command that has been looked up once has a shadow; a hit is a short-path
lookup, a miss goes the long way and is then shadowed). Optional timers: ttl (a shadow expires after that many lookups unused) and return_after (a command
looked up on the long path comes over to the short side only after that many long-path uses). Both default to None (off), because the 'if need be' sets no value.
The 'connected ... backdoor' is a SEALED internal link (SealedLink): keyed, encrypted, only the side holds the key; there is no open backdoor (keeps /).
SealedLink is a STAND-IN (A): a keyed HMAC-SHA256 stream, enough to test the flow; not production cryptography, and real strength is not claimed.
: timers are set by the main brain or by all 3 brains (swstack/timers.py, TimerDecider); timer lengths are decided at run time (closed, ). Tested in tests (TestShadows) and work-allinv-2026-11-18/twin_shadow.py.
"""
from __future__ import annotations
import hashlib, hmac, secrets

class LinkDenied(Exception):
    pass

def _xor(a: bytes, b: bytes) -> bytes:
    n = len(a)
    return (int.from_bytes(a, "big") ^ int.from_bytes(b[:n], "big")).to_bytes(n, "big") if n else b""

def _stream_for(key: bytes, nonce: bytes, n: int) -> bytes:
    out, c = [], 0
    for c in range((n + 31) // 32):
        out.append(hmac.new(key, nonce + c.to_bytes(4, "big"), hashlib.sha256).digest)
    return b"".join(out)[:n]

class SealedLink:
    """Sealed, encrypted, key-locked internal link (stand-in). seal then open_ with the same key; a wrong key or a flipped bit is refused.
    Hardening (refinement pass): keys are at least 16 bytes; an empty or short key is refused instead of silently using the link's own key; a blob too short
    to hold a nonce and tag is refused; the tag is always checked before anything is decrypted. The blob format is unchanged."""
    NONCE, TAG = 12, 16
    def __init__(self, key: bytes | None = None):
        if key is not None and (not isinstance(key, (bytes, bytearray)) or len(key) < 16):
            raise ValueError("a link key is at least 16 bytes")
        self._key = bytes(key) if key is not None else secrets.token_bytes(32)
        self.moves = 0
    def _stream(self, nonce: bytes, n: int) -> bytes:
        return _stream_for(self._key, nonce, n)
    def seal(self, data: bytes) -> bytes:
        nonce = secrets.token_bytes(self.NONCE)
        ct = _xor(bytes(data), self._stream(nonce, len(data)))
        tag = hmac.new(self._key, nonce + ct, hashlib.sha256).digest[:self.TAG]
        self.moves += 1
        return nonce + ct + tag
    def open_(self, blob: bytes, key: bytes | None = None) -> bytes:
        k = self._key if key is None else key
        if not isinstance(k, (bytes, bytearray)) or len(k) < 16:
            raise LinkDenied("sealed link: no usable key")
        if not isinstance(blob, (bytes, bytearray)) or len(blob) < self.NONCE + self.TAG:
            raise LinkDenied("sealed link: damaged (too short)")
        nonce, ct, tag = blob[:self.NONCE], blob[self.NONCE:-self.TAG], blob[-self.TAG:]
        want = hmac.new(k, nonce + ct, hashlib.sha256).digest[:self.TAG]
        if not hmac.compare_digest(tag, want):
            raise LinkDenied("sealed link: wrong key or damaged")
        return _xor(bytes(ct), _stream_for(k, nonce, len(ct)))

class ShadowTwinPath:
    def __init__(self, ttl: int | None = None, return_after: int | None = None, link: SealedLink | None = None, decider=None):
        self.ttl, self.return_after = ttl, return_after       # the 'small timers'; None = off. : a TimerDecider (main brain or all 3 by vote) can set each shadow's timer when it is made
        self.decider = decider; self._ttl_of: dict[int, int] = {}
        self.link = link or SealedLink
        self._last: dict[int, int] = {}                       # id -> last lookup time (shadow present)
        self._long_uses: dict[int, int] = {}
        self._t = 0
        self.transfers = 0
    def is_short(self, instr_id: int) -> bool:
        """True when the command has a live shadow on the short side (a hit)."""
        self._t += 1
        last = self._last.get(instr_id)
        ttl = self._ttl_of.get(instr_id, self.ttl)
        if last is not None and ttl is not None and self._t - last > ttl:
            del self._last[instr_id]; self._ttl_of.pop(instr_id, None); last = None
        if last is not None:
            self._last[instr_id] = self._t
            return True
        return False
    def learn(self, instr_id: int, info=None) -> None:
        """Called after a long-path lookup: bring a shadow to the short side over the sealed link (after return_after long uses, if set)."""
        n = self._long_uses.get(instr_id, 0) + 1
        self._long_uses[instr_id] = n
        if self.return_after is not None and n <= self.return_after:
            return
        blob = self.link.seal(instr_id.to_bytes(8, "big"))
        assert int.from_bytes(self.link.open_(blob), "big") == instr_id
        self._last[instr_id] = self._t
        if self.decider is not None:
            self._ttl_of[instr_id] = self.decider.decide("shadow", info if info is not None else {"id": instr_id})
        self.transfers += 1
    def prewarm(self, instr_ids, info=None) -> int:
        """: carry learned shadows over from earlier runs. Each id gets its shadow on the short side over the sealed link (as if it had just been learned) BEFORE its first lookup, so that lookup skips the long path.
        Ids already live are left alone. Returns how many shadows were made."""
        ids, seen = [], set
        for i in instr_ids:
            if isinstance(i, bool) or not isinstance(i, int) or i < 1 or i in self._last or i in seen:
                continue
            ids.append(i); seen.add(i)
        if not ids:
            return 0
        blob = self.link.seal(b"".join(i.to_bytes(8, "big") for i in ids))         # the carried list crosses the sealed link once, as one sealed block
        back = self.link.open_(blob)
        if back != b"".join(i.to_bytes(8, "big") for i in ids):
            raise AssertionError("sealed link returned a different id list")
        made = 0
        for i in ids:
            self._last[i] = self._t
            if self.decider is not None:
                self._ttl_of[i] = self.decider.decide("shadow", info if info is not None else {"id": i})
            self.transfers += 1; made += 1
        return made
    @property
    def entries(self) -> int:
        return len(self._last)
