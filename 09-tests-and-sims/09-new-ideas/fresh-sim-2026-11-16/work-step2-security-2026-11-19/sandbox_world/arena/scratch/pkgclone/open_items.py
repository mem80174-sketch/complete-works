"""The design items that were open, now built from the words only (CLOSED ; item numbers are those of STUBS-AWAITING-project.md). Original code, stdlib only. Stand-in crypto and stand-in amounts are labeled (A).

OS-B  what the coder sees               -> coder_view / open_room   ( words)
OS-C  which jobs go to the brain        -> JobRouter, job_goes_to_brain   (: "")
OS-D  tier locks (see tiers.verify_unlock) -> UnlockServer in tiers.py (: "?")
OS-E  what runs where at each tier      -> hybrid_split, run_on_tier   (: "")
"""
from __future__ import annotations
from collections import deque
from dataclasses import dataclass, field
import hashlib
import math

# ---------------------------------------------------------------- OS-B: what the coder sees
#  (12:06 PM): "."
# Reading (flagged): the coder gets the vendor-side (public) parts as they are; every pure-side part is encased (translator/shield.py), its sections shuffled together with feigned rooms, and kept in a locked room that
# only the side can open. A wrong key or a damaged room is refused, never opened wrong.
def _bits(data: bytes):
    return [(b >> i) & 1 for b in data for i in range(8)]
def _bytes(bits) -> bytes:
    return bytes(sum(bits[8 * k + i] << i for i in range(8)) for k in range(len(bits) // 8))

@dataclass(frozen=True)
class CoderView:
    visible: dict           # vendor-side parts: name -> payload slots, as they are
    rooms: tuple            # locked rooms of the pure side (shuffled, with feigned rooms): ((opaque id, wire slots, tag), ...)
    def names(self):
        return tuple(self.visible)

def _tag(key: bytes, wire) -> str:
    return hashlib.blake2b(bytes(0 if b is None else b for b in wire), key=hashlib.blake2b(key, digest_size=32).digest, digest_size=8).hexdigest

def coder_view(parts: dict, key: bytes | str, feigned_every: int = 4) -> CoderView:
    """parts: {name: {"side": "vendor" | "pure", "payload": tuple of 0/1 slots}}. Returns what a coder gets."""
    from .translator.shield import CipherShield
    if isinstance(key, str): key = key.encode
    if not key:
        raise ValueError("coder_view needs a non-empty key")
    shield = CipherShield(key); visible, rooms = {}, []
    for name in sorted(parts):
        p = parts[name]
        if p["side"] not in ("vendor", "pure"):
            raise ValueError(f"part {name!r}: side is 'vendor' or 'pure'")
        payload = tuple(p["payload"])
        if p["side"] == "vendor":
            visible[name] = payload
            continue
        nm = name.encode
        if len(nm) > 255:
            raise ValueError("part name longer than 255 bytes")
        wire = shield.wrap(tuple(_bits(bytes([len(nm)]) + nm)) + payload)
        rooms.append((hashlib.blake2b(nm, key=hashlib.blake2b(key, digest_size=32).digest, digest_size=6).hexdigest, wire, _tag(key, wire)))
    for i in range(len(rooms) // max(1, feigned_every) + (1 if rooms else 0)):             # feigned rooms: look like rooms, hold nothing real
        wire = shield.wrap(tuple(_bits(hashlib.blake2b(b"feign%d" % i, key=hashlib.blake2b(key, digest_size=32).digest, digest_size=16).digest)))
        rooms.append((hashlib.blake2b(b"feign%d" % i, digest_size=6).hexdigest, wire, hashlib.blake2b(b"no%d" % i, digest_size=8).hexdigest))
    order = sorted(range(len(rooms)), key=lambda i: hashlib.blake2b(bytes([i]) + key, digest_size=4).digest)             # sections mixed up (keyed shuffle)
    return CoderView(visible, tuple(rooms[i] for i in order))

def open_room(view: CoderView, key: bytes | str) -> dict:
    """The side opens the locked rooms. Wrong key or damage: PermissionError (nothing is returned)."""
    from .translator.shield import CipherShield
    if isinstance(key, str): key = key.encode
    shield = CipherShield(key); out = {}
    for rid, wire, tag in view.rooms:
        if tag != _tag(key, wire):
            continue                                                               # a feigned room (or someone else's): skipped
        bits = shield.unwrap(wire)
        if any(b is None for b in bits):
            raise PermissionError("room damaged")
        n = _bytes(bits[:8])[0]; name = _bytes(bits[8:8 + 8 * n]).decode
        out[name] = tuple(bits[8 + 8 * n:])
    if view.rooms and not out:
        raise PermissionError("this key opens no room")
    return out

# ---------------------------------------------------------------- OS-C: which jobs go to the brain
# : "."
# : "" -> plus and times are both built; 'auto' follows whichever has ranked the true work of recent jobs better. A big job (score in the top third of recent scores) goes to the brain.
# Strength and duration 'beforehand': declared by the caller, else the observer-style running mean of the same task class (/).
def job_score(strength: float, duration: float, mode: str = "times") -> float:
    if mode not in ("plus", "times"):
        raise ValueError("mode is 'plus' or 'times'")
    s, d = float(strength), float(duration)
    if not (math.isfinite(s) and math.isfinite(d)) or s < 0 or d < 0:
        raise ValueError("strength and duration must be finite and not negative")
    return s + d if mode == "plus" else s * d

class JobRouter:
    BIG_SHARE = 1 / 3          # (A) share of recent jobs treated as big: modeled stand-in
    def __init__(self, mode: str = "auto", window: int = 200, min_history: int = 20):
        if mode not in ("plus", "times", "auto"):
            raise ValueError("mode is 'plus', 'times' or 'auto'")
        self.mode, self.min_history = mode, int(min_history)
        self._scores = {"plus": deque(maxlen=window), "times": deque(maxlen=window)}
        self._work = deque(maxlen=window); self._est: dict = {}
    def estimate(self, task_class, strength=None, duration=None):
        """Strength and duration known beforehand: the declared pair, else the running mean seen for this task class; None when neither exists."""
        if strength is not None and duration is not None:
            return float(strength), float(duration)
        e = self._est.get(task_class)
        return None if e is None else (e[0] / e[2], e[1] / e[2])
    def current_mode(self) -> str:
        if self.mode != "auto":
            return self.mode
        if len(self._work) < self.min_history:
            return "times"
        return max(("times", "plus"), key=lambda m: self._agreement(m))
    def _agreement(self, m: str) -> float:
        sc, w = list(self._scores[m]), list(self._work); ok = tot = 0
        for i in range(0, len(w) - 1, 2):                       # pairs of consecutive jobs: does the score rank them as the true work does
            if w[i] != w[i + 1]:
                tot += 1; ok += ((sc[i] > sc[i + 1]) == (w[i] > w[i + 1]))
        return ok / tot if tot else 0.5
    def route(self, strength=None, duration=None, task_class=None) -> str:
        """'brain' for a big job, else 'box' (stays in its own box). A job with no known strength/duration stays in its box (nothing is guessed)."""
        est = self.estimate(task_class, strength, duration)
        if est is None:
            return "box"
        m = self.current_mode; sc = job_score(*est, mode=m)
        hist = sorted(self._scores[m])
        if len(hist) < self.min_history:
            return "box"
        cut = hist[min(len(hist) - 1, int(len(hist) * (1 - self.BIG_SHARE)))]
        return "brain" if sc >= cut else "box"
    def record(self, strength: float, duration: float, true_work: float, task_class=None):
        """After the job ran: remember its real work so the router learns which of plus/times ranks it (and the class mean)."""
        for m in ("plus", "times"):
            self._scores[m].append(job_score(strength, duration, m))
        self._work.append(float(true_work))
        if task_class is not None:
            e = self._est.setdefault(task_class, [0.0, 0.0, 0]); e[0] += float(strength); e[1] += float(duration); e[2] += 1

def job_goes_to_brain(strength, duration, router: JobRouter | None = None, task_class=None) -> bool:
    """True when the job is big enough to go through the brain. Uses the given router (learns over time) or a fresh one (cold start: stays in its box)."""
    return (router or JobRouter).route(strength, duration, task_class) == "brain"

# ---------------------------------------------------------------- OS-E: what runs where at each tier
# : "." : "".
# Reading (flagged): every hybrid holds all CUDA and all pure; a program starts on CUDA; the unlock (tiers.verify_unlock) enables the pure side, and the share that moves to pure rises with the tier: S1..S10 -> n/10 of the parts
# (A: stand-in share, the words give no numbers), most important layer first (the 5 6 4 1 2 3). The full new CUDA tiers (S8-S10) run all pure. Without the unlock every part stays on CUDA.
def pure_share(tid) -> float:
    from .tiers import tier
    return tier(tid).n / 10.0

def hybrid_split(tid, parts, unlocked: bool = False) -> dict:
    """parts: list of dicts {name, layer (1-6)}. Returns {name: 'cuda' | 'pure'}; most important layer (the priority) first goes pure."""
    from .layers import Layer, rank
    from .tiers import tier
    t = tier(tid); names = [p["name"] for p in parts]
    if len(set(names)) != len(names):
        raise ValueError("part names must be unique")
    need = t.n >= 4
    if need and not unlocked:
        return {n: "cuda" for n in names}
    k = len(parts) if t.n >= 8 else math.ceil(pure_share(tid) * len(parts) - 1e-9)
    ranked = sorted(parts, key=lambda p: (rank(Layer(int(p["layer"]))), p["name"]))
    pure = {p["name"] for p in ranked[:k]}
    return {n: ("pure" if n in pure else "cuda") for n in names}

@dataclass
class TierRun:
    tid: str
    placement: dict
    results: dict
    unlocked: bool

def run_on_tier(tid, program, unlocked: bool = False) -> TierRun:
    """program: list of {name, layer, cuda: callable, pure: callable}. Each part runs where hybrid_split puts it; both versions exist in every hybrid, so a part never lacks its side."""
    place = hybrid_split(tid, [{"name": p["name"], "layer": p["layer"]} for p in program], unlocked)
    res = {p["name"]: p[place[p["name"]]] for p in program}
    from .tiers import tier
    return TierRun(tier(tid).id, place, res, unlocked)
