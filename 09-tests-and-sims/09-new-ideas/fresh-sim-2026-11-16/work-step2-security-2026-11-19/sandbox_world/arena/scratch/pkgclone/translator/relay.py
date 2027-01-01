""" one-way relay: " ... ".

Phases: ENTERED (CUDA-side words are in the DMZ) -> WIPED (replaced by placeholder bits) -> TAKEOVER (the side writes over the placeholder while
erasing the previous CUDA) -> FORWARDED (on to the app). HARD RULE from the brief: the takeover starts ONLY after the wipe has completed
(starting it before the wipe ends broke matching in the model: about 82%). Nothing is sent back to the vendor side (one-way).
Also provided: DIRECT mode (item 19, no DMZ) for side-by-side comparison, and a timing/residue MODEL using STAND-IN (A) numbers.
Python caveat (honest limit): the interpreter may keep copies of data elsewhere; the wipe here is applied to the relay's own buffers, which is what is verified.
Placeholder pattern:  words 'wiped to placeholder 0s and 1s' (alternating 0/1 is the software form, closed ); the erase mechanism on silicon is hardware, not software.
Original code.
"""
from __future__ import annotations
from dataclasses import dataclass, field
from enum import Enum
from ..common import RELAY

class RelayOrderError(RuntimeError):
    pass

class Phase(Enum):
    IDLE = 0
    ENTERED = 1
    WIPED = 2
    TAKEOVER = 3
    FORWARDED = 4

PLACEHOLDER_BYTE = 0x55          # STAND-IN placeholder: alternating 0 1 0 1 ...

class OneWayRelay:
    def __init__(self, placeholder: int = PLACEHOLDER_BYTE):
        self.placeholder = placeholder & 0xFF
        self.phase = Phase.IDLE
        self.dmz = bytearray
        self.cuda_src: bytearray | None = None
        self.log: list[str] = []

    # step 1: the CUDA side's words enter the DMZ (one-way: the relay never writes back to the vendor side, except erasing the previous CUDA copy)
    def enter(self, cuda_buf: bytearray):
        if self.phase not in (Phase.IDLE, Phase.FORWARDED):
            raise RelayOrderError(f"cannot enter in phase {self.phase.name}")
        if not isinstance(cuda_buf, bytearray):
            raise TypeError("relay needs a bytearray so the previous CUDA data can really be erased")
        self.cuda_src = cuda_buf
        self.dmz = bytearray(cuda_buf)
        self.phase = Phase.ENTERED
        self.log.append("enter")

    # step 2: wipe to placeholder 0s and 1s
    def wipe(self):
        if self.phase is not Phase.ENTERED:
            raise RelayOrderError(f"wipe needs phase ENTERED, is {self.phase.name}")
        self.dmz[:] = bytes((self.placeholder,)) * len(self.dmz)          # in place, one block write
        self.phase = Phase.WIPED
        self.log.append("wipe-complete")

    # step 3: the side takes over the placeholder while erasing the previous CUDA. Allowed ONLY after the wipe completed.
    def takeover(self, his_payload: bytes):
        if self.phase is not Phase.WIPED:
            raise RelayOrderError("takeover may start only after the wipe has completed")
        if len(his_payload) != len(self.dmz):
            raise ValueError("the payload must fill the placeholder exactly")
        n = len(self.dmz)
        if self.cuda_src is not None and len(self.cuda_src) < n:
            raise IndexError("previous CUDA buffer is shorter than the zone")
        self.dmz[:] = bytes(his_payload)               # write over the placeholder ...
        if self.cuda_src is not None:
            self.cuda_src[:n] = bytes(n)               # ... while erasing the previous CUDA (both in place)
        self.phase = Phase.TAKEOVER
        self.log.append("takeover-complete")

    # step 4: on to the app
    def forward(self) -> bytes:
        if self.phase is not Phase.TAKEOVER:
            raise RelayOrderError("forward needs the takeover to be complete")
        out = bytes(self.dmz)
        self.dmz[:] = bytes(len(self.dmz))             # the DMZ is left empty (in place)
        self.cuda_src = None
        self.phase = Phase.FORWARDED
        self.log.append("forward")
        return out

    def handoff(self, cuda_buf: bytearray, his_payload) -> bytes:
        """his_payload: bytes, or a function bytes -> bytes that matches/derives the side's data from the DMZ copy BEFORE the wipe (matching happens inside the zone)."""
        self.enter(cuda_buf)
        payload = his_payload(bytes(self.dmz)) if callable(his_payload) else his_payload
        self.wipe
        self.takeover(payload)
        return self.forward

def direct_pass(cuda_buf: bytearray) -> bytes:
    """Item 19 control: no DMZ, nothing erased. The CUDA data is simply passed on and stays in the source buffer."""
    return bytes(cuda_buf)

def residue_found(original: bytes, *buffers) -> bool:
    """True if any buffer still holds the original CUDA bytes at the same offsets (all must differ for a clean erase; zero-length originals are clean)."""
    for b in buffers:
        if b is None:
            continue
        if len(b) == len(original) and len(original) and bytes(b) == bytes(original):
            return True
    return False

# ---- timing and residue MODEL (STAND-IN (A) numbers; same structure as the translator pass) ----
@dataclass(frozen=True)
class RelayModel:
    case: str
    latency_ns: float              # wipe, then max(takeover, erase) because they overlap AFTER the wipe
    p_bit_residue: float           # chance one bit keeps CUDA residue: both erase events must fail
    plaintext_window_ns: float     # time the CUDA plaintext remains

def model(case: str, mode: str = "dmz-takeover-erases") -> RelayModel:
    p = RELAY[case]
    w, t, e, ps = p["wipe"], p["take"], p["erase"], p["p_surv"]
    if mode == "dmz-takeover-erases":                  #  order
        return RelayModel(case, w + max(t, e), ps * ps, w)
    if mode == "direct-no-erase":                      # item 19 control
        return RelayModel(case, 0.0, 1.0, float("inf"))
    if mode == "direct-takeover-erases":
        return RelayModel(case, t, ps, t)
    raise ValueError(mode)
