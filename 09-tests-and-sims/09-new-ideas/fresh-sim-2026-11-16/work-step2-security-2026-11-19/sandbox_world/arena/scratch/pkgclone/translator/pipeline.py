"""The translator pipeline: the winning setup wired end to end on the CPU stand-in.

vendor instruction name --registry--> ID --the code--> word (+ domino/mahjong check) --DMZ (2- or 3-key mesh) --> channel with latch-deskew timing -->
decode --> veins routing (8 branches) with HoldGate + TwinPath --> handler --> arithmetic with the  totaled-rounding rule -->
data crosses the one-way wipe-to-placeholder relay (the side takes over only after the wipe).
Modes: 'dmz' (default, the winner) and 'direct' (item 19: bypass the DMZ, for side-by-side comparison; no key mesh, no wipe).
CLOSED (): handlers by class (commands.py), shielding (shield.py), division/overflow/conversion (rounding.py, overflow.py).
"""
from __future__ import annotations
from dataclasses import dataclass, field
import random
import numpy as np
from ..registry import InstructionRegistry
from .codes import CodeBook, DecodeError
from .routing import Router
from .checks import CHECKS
from .dmz import Dmz, DmzDenied, open_session, MeshRule
from .relay import OneWayRelay, direct_pass
from . import timing
from .shield import CipherShield, shield_for_keys

class TranslationFailed(RuntimeError):
    pass

class Shield:
    """The protective shielding of words on the wire. This base is the 'direct' no-shield pass (NOT protection, used only for direct mode and comparisons).
    CLOSED (): the real shield is shield.CipherShield (/ cipher-encase, shuffle/swap, feigned steps); a DMZ-mode Translator uses it by default (keyed from its DMZ keys)."""
    name = "none (direct mode, not protection)"
    def wrap(self, slots):
        return tuple(slots)
    def unwrap(self, slots):
        return tuple(slots)

class IdealChannel:
    def send(self, slots):
        return tuple(slots)

class TimingChannel:
    """Sends slots through the long/short path latch-deskew model; bits that miss the latch window come back as None. sigma_scale > 1 stresses it."""
    def __init__(self, case: str, rng: random.Random, latch: bool = True, sigma_scale: float = 1.0):
        self.case, self.rng, self.latch, self.sigma_scale = case, rng, latch, sigma_scale
    def send(self, slots):
        return tuple(timing.transmit_word(list(slots), self.case, self.rng, self.latch, sigma_scale=self.sigma_scale))

class FlipChannel:
    """Silent bit flips with probability p per slot (to test the domino/mahjong checks)."""
    def __init__(self, p: float, rng: random.Random):
        self.p, self.rng = p, rng
    def send(self, slots):
        return tuple((1 - s) if self.rng.random < self.p else s for s in slots)

def _pack_check(kind, check):
    if kind == "none" or check is None:
        return
    if kind == "domino":
        return tuple(b for a, bb in check for v in (a, bb) for b in ((v >> 2) & 1, (v >> 1) & 1, v & 1))
    if kind == "mahjong":
        return tuple(b for v in check for b in ((v >> 3) & 1, (v >> 2) & 1, (v >> 1) & 1, v & 1))
    raise ValueError(kind)

def _unpack_check(kind, slots):
    if kind == "none":
        return None
    if any(s is None for s in slots):
        raise DecodeError("missing check slot")
    if kind == "domino":
        if len(slots) % 6:
            raise DecodeError("bad domino check length")
        v = [slots[i] * 4 + slots[i + 1] * 2 + slots[i + 2] for i in range(0, len(slots), 3)]
        return tuple((v[i], v[i + 1]) for i in range(0, len(v), 2))
    if kind == "mahjong":
        if len(slots) % 4:
            raise DecodeError("bad mahjong check length")
        return tuple(slots[i] * 8 + slots[i + 1] * 4 + slots[i + 2] * 2 + slots[i + 3] for i in range(0, len(slots), 4))

@dataclass
class Outcome:
    op: str
    instr_id: int
    attempts: int
    path: str                      # held / short / long
    value: object
    relay_log: list = field(default_factory=list)
    mode: str = "dmz"

class Translator:
    def __init__(self, registry: InstructionRegistry, code: str = "binary", mode: str = "dmz", keys=None, mesh_rule: MeshRule | None = None,
                 mesh_threshold: int | None = None, channel=None, retries: int = 2, check: str = "domino", faults=None, short_n: int | None = None,
                 holdgate: bool = True, twinpath: bool = True, shield: Shield | None = None, relay_data: bool = True, observer=None):
        if mode not in ("dmz", "direct"):
            raise ValueError("mode is 'dmz' or 'direct'")
        if check not in CHECKS:
            raise ValueError(f"check must be one of {tuple(CHECKS)}")
        self.reg, self.mode, self.retries, self.check = registry, mode, retries, check
        self.n = len(registry)
        self.book = CodeBook(code, self.n)
        kw = {} if short_n is None else {"short_n": short_n}
        self.router = Router(self.n, faults, holdgate=holdgate, twinpath=twinpath, **kw)
        self.channel = channel or IdealChannel
        self.shield = shield or Shield      # a DMZ session below replaces this default with the cipher shield
        self.relay_data = relay_data
        self.observer = observer              # : an optional read-only observer; it sees which ids are used (counts only) and never sits on the live path
        self.dmz: Dmz | None = None
        if mode == "dmz":
            if not keys:
                raise DmzDenied("DMZ mode needs keys (1 to 6, chosen by MeshKeyPolicy)")
            self.dmz = open_session(keys, mesh_rule, mesh_threshold, allow_single=len(keys) == 1)          # raises DmzDenied if the keys do not mesh
            if shield is None:
                self.shield = shield_for_keys(keys)

    # ---- one instruction word over the wire ----
    def _deliver(self, instr_id: int):
        slots = self.book.slots(instr_id)
        chk_fn, chk_ok = CHECKS[self.check]
        chk = _pack_check(self.check, chk_fn(slots))
        wire = self.shield.wrap(slots + chk)
        got = self.shield.unwrap(self.channel.send(wire))
        if any(s is None for s in got):
            raise DecodeError("a bit missed the latch window")
        data, cs = got[:len(slots)], got[len(slots):]
        if self.check != "none" and not chk_ok(data, _unpack_check(self.check, cs)):
            raise DecodeError("placement check failed")
        return self.book.from_slots(data)

    def resolve(self, op_name: str):
        """Name -> ID -> word -> wire -> decode -> route. Returns (id, attempts, path). Retries (return fire) up to self.retries times."""
        k = self.reg.id_of(op_name)
        last = "no attempt"
        for attempt in range(1, self.retries + 2):
            try:
                got_id = self._deliver(k)
            except DecodeError as e:
                last = f"word: {e}"
                continue
            before = (self.router.stats.held, self.router.stats.short)
            res = self.router.lookup(got_id)
            if not res.ok:
                last = f"route lost at level {res.failed_at}"
                continue
            if res.leaf != got_id - 1:
                raise AssertionError("router resolved to the wrong slot")   # a wrong-instruction match is never acceptable
            path = "held" if self.router.stats.held > before[0] else ("short" if self.router.stats.short > before[1] else "long")
            if self.observer is not None:
                self.observer.observe(f"id{got_id}")
            return got_id, attempt, path
        raise TranslationFailed(f"{op_name}: all {self.retries + 1} attempts failed (last: {last})")

    def prewarm(self, pool, top: int | None = None) -> int:
        """: use what the observers taught the brains in earlier runs (pool.learned, fed one way by the observer): shadows for the most used ids are made before the first lookup.
        Only ids inside this registry are used; `top` caps how many (most used first). Returns shadows made (0 when the short path is a fixed table)."""
        learned = getattr(pool, "learned", None) or {}
        ids = []
        for k, n in learned.items:
            if isinstance(k, str) and k.startswith("id") and k[2:].isdigit and 1 <= int(k[2:]) <= self.n:
                ids.append((-n, int(k[2:])))
        ids = [i for _, i in sorted(ids)][:top]
        twin = self.router.twin
        return twin.prewarm(ids) if hasattr(twin, "prewarm") else 0

    # ---- move the data across the relay ----
    def _cross(self, args: dict):
        if not self.relay_data:
            return args, []
        out, log = {}, []
        for key, val in args.items:
            if isinstance(val, np.ndarray) or isinstance(val, (np.floating, float)):
                arr = np.asarray(val, dtype=np.float32)
                cuda_buf = bytearray(arr.tobytes)
                if self.mode == "dmz":
                    relay = OneWayRelay
                    data = relay.handoff(cuda_buf, lambda dmz_copy: dmz_copy)     # the side matches the words inside the zone, then takes over the placeholder
                    log.append(list(relay.log))
                    assert all(b == 0 for b in cuda_buf), "previous CUDA copy was not erased"
                else:
                    data = direct_pass(cuda_buf)
                    log.append(["direct"])
                back = np.frombuffer(data, dtype=np.float32).copy
                out[key] = back if isinstance(val, np.ndarray) else back[0]
            else:
                out[key] = val
        return out, log

    def run(self, op_name: str, **args) -> Outcome:
        k, attempts, path = self.resolve(op_name)
        data, log = self._cross(args)
        handler = self.reg.handler_for(k)             # its own handler, else its class handler, else passed on as apps ()
        return Outcome(op_name, k, attempts, path, handler(data), log, self.mode)
