"""Router = veins (8 branches, steered tag) + HoldGate + TwinPath, the winning matcher setup.

HoldGate (the 12 Nov 6:30 PM latch): holds the last lookup until the instruction changes, so a repeated instruction needs no new lookup.
TwinPath (the 12 Nov 6:47 PM): the more used value gets the shorter path. Here the fixed ID order IS the popularity order (smallest ID = most used),
so IDs 1..short_n take the short path (a direct, 1-hop table), the rest take the long path through the veins.
short_n is a STAND-IN (A) fixed size, kept for tests.  answer replaced it: by default (short_n=None) the short path is an unbounded
ShadowTwinPath (translator/shadows.py): every looked-up command gets a shadow, timers optional (their length is set at run time by the main brain or all 3, closed ).
Original code.
"""
from __future__ import annotations
from dataclasses import dataclass
from .veins import Veins, RouteResult
from .shadows import ShadowTwinPath

DEFAULT_SHORT_N = 16     # STAND-IN (A)

@dataclass
class Stats:
    lookups: int = 0
    held: int = 0           # HoldGate: lookups skipped because the instruction repeated
    short: int = 0
    long: int = 0
    hops: int = 0
    loops_used: int = 0
    failed: int = 0

class HoldGate:
    """Latch: holds a value until a different key arrives."""
    def __init__(self):
        self._key = None
        self._val = None
        self.open = False
    def hit(self, key) -> bool:
        return self.open and key == self._key
    def value(self):
        return self._val
    def latch(self, key, val):
        self._key, self._val, self.open = key, val, True
    def release(self):
        self.open = False
        self._key = self._val = None

class TwinPath:
    def __init__(self, short_n: int = DEFAULT_SHORT_N):
        self.short_n = short_n
    def is_short(self, instr_id: int) -> bool:
        return instr_id <= self.short_n

class Router:
    def __init__(self, n_instr: int, faults=None, short_n: int | None = None, holdgate: bool = True, twinpath: bool = True, shadow_ttl: int | None = None, shadow_return_after: int | None = None):
        self.n = n_instr
        self.veins = Veins(n_instr, faults)
        self.hold = HoldGate if holdgate else None
        self.twin = (TwinPath(short_n) if short_n is not None else ShadowTwinPath(shadow_ttl, shadow_return_after)) if twinpath else None
        self.stats = Stats

    def lookup(self, instr_id: int) -> RouteResult:
        """Resolve an ID to its slot (leaf = ID-1). Returns RouteResult; ok=False when the route is lost."""
        if not 1 <= instr_id <= self.n:
            raise ValueError(f"ID {instr_id} outside 1..{self.n}")
        s = self.stats
        s.lookups += 1
        if self.hold and self.hold.hit(instr_id):
            s.held += 1
            return self.hold.value
        if self.twin and self.twin.is_short(instr_id):
            s.short += 1
            s.hops += 1
            res = RouteResult(True, instr_id - 1, 1, 0)                    # short path: direct table, one hop
        else:
            s.long += 1
            res = self.veins.route(instr_id - 1)
            s.hops += res.hops
            s.loops_used += res.loops_used
            if res.ok and isinstance(self.twin, ShadowTwinPath):
                self.twin.learn(instr_id)
        if not res.ok:
            s.failed += 1
            if self.hold:
                self.hold.release
        elif self.hold:
            self.hold.latch(instr_id, res)
        return res
