"""Failsafe pieces for Syldrun, added in the weekly learn-and-improve pass of Sun Nov 29 2026. Original code, stdlib + numpy only. 100% the project.

Every piece is tagged to the words. Working settings the code needed (prefer="new", check=True, return-to-main only by explicit undo) are IMPLEMENTATION
OPTIONS, not the choices; they are listed for the owner as sealed choices 1-3 in syldrun-weekly/sealed/OPTIONAL-DESIGN-SUGGESTIONS-WEEKLY-2026-11-29.md. Software stand-ins only: no GPU, no real machine, no field rates. Unknown numbers are needs_sim.

1. OldNewSelector —  (Nov 27 2026, verbatim): "."
   Modes kept as options ( "Things with options always keep all choices";  ""):
   'old' (vendor-style CPU stand-in), 'new' (the pure backend stand-in), 'both' (run both at once). The mode must be chosen; there is no silent default.
   In 'both', the cross-check is itself an option (check=True / False): with it on, a single correctly-rounded op (add, mul) whose two answers differ is never sent
   (failsafe: core rule "always send/receive correct values with failsafes"); sums are reported, not refused, because sequential float32 order legitimately
   differs, versus the whole-sum-rounded-once answer (). Which answer is returned in 'both' is also an option ('new' or 'old').
2. RerouteGroup —  (Nov 26 2026, verbatim): ""
   A failed unit is never used; work moves to a healthy spare; with no healthy unit left the group stops (safe stop) instead of sending a value. Each reroute is logged and can be undone
   ( / #302 "It always asks before and or makes all undoable"). Spare counts and failure rates: needs_sim.
3. TwoPathShutoff — the picks #175 "Stored-energy trip for analog Switchoff" and #176 "Two mechanical shutoff paths" (card , Nov 26 2026: "Yes to all, #170–#177"),
   default on ALL printers and build equipment, all tiers (). Logic model only: either path alone stops; the stored-energy trip works with no outside power; running
   needs both paths healthy. Owner-code values and any sealed Switchoff detail are NOT here (named only). Trip timing and spring energy: needs_sim.
4. OwnInventoryGate — the adopted picks #240 and #245 (, Nov 27 2026; adopted as the, counsel inventorship flag kept): a bait / flush / quarantine command naming a target
   that is not in the register is refused (own systems only; core rule "never cheat, steal or lie"), and a black-hole or quarantine command is armed only with the owner
   verifier PLUS the inventory check. Here the owner verifier is the existing ask-first approval token (askfirst.Approver) as a stand-in for the PPA-15 owner-only layer (named only).
"""
from __future__ import annotations
import numpy as np
from .backend import CpuStandIn, PureBackend
from .askfirst import Approver, ApprovalToken


class ValueMismatch(Exception):
    """Failsafe: old and new disagreed on a single correctly rounded op; nothing was sent."""


class SafeStop(Exception):
    """Failsafe: no healthy unit or path is left; the work stopped instead of sending a value."""


# ---------------------------------------------------------------- 1. old / new / both ()
class OldNewSelector:
    MODES = ("old", "new", "both")

    def __init__(self, mode: str, check: bool = True, prefer: str = "new"):
        if mode not in self.MODES:
            raise ValueError(f"mode must be chosen from {self.MODES} (: )")
        if prefer not in ("new", "old"):
            raise ValueError("prefer must be 'new' or 'old'")
        self.mode, self.check, self.prefer = mode, bool(check), prefer
        self.old, self.new = CpuStandIn, PureBackend
        self.sent = 0
        self.refused = 0
        self.sum_order_differences = 0     # reported, not a fault (order of rounding)
        self.last = None

    def set_mode(self, mode: str):
        """Switch at run time ( 'choose when')."""
        if mode not in self.MODES:
            raise ValueError(f"mode must be one of {self.MODES}")
        self.mode = mode

    def _run(self, op: str, *args):
        if self.mode == "old":
            out = getattr(self.old, op)(*args)
            self.last = dict(op=op, mode="old")
        elif self.mode == "new":
            out = getattr(self.new, op)(*args)
            self.last = dict(op=op, mode="new")
        else:
            o, n = getattr(self.old, op)(*args), getattr(self.new, op)(*args)
            same = bool(np.array_equal(np.asarray(o, np.float32), np.asarray(n, np.float32), equal_nan=True))
            self.last = dict(op=op, mode="both", old=o, new=n, agree=same)
            if self.check and not same:
                if op in ("add", "mul"):
                    self.refused += 1
                    raise ValueMismatch(f"{op}: old and new disagree; value not sent (failsafe)")
                self.sum_order_differences += 1
            out = n if self.prefer == "new" else o
        self.sent += 1
        return out

    def add(self, a, b):
        return self._run("add", a, b)

    def mul(self, a, b):
        return self._run("mul", a, b)

    def sum_sequential(self, x):
        return self._run("sum_sequential", x)


# ---------------------------------------------------------------- 2. reroute with redundancy ()
class RerouteGroup:
    def __init__(self, units: dict):
        """units: name -> callable(x). The first name is the primary; the rest are spares, in order."""
        if not units:
            raise ValueError("need at least one unit")
        self.units = dict(units)
        self.order = list(units)
        self.healthy = {u: True for u in self.order}
        self.active = self.order[0]
        self.log: list[tuple[str, str, str]] = []   # (from, to, reason) — undoable
        self.reroutes = 0
        self.safe_stops = 0
        self.bad_sends = 0                           # must stay 0

    def mark_failed(self, name: str, reason: str = "health check failed"):
        self.healthy[name] = False
        if name == self.active:
            self._reroute(reason)

    def _reroute(self, reason: str):
        for u in self.order:
            if self.healthy[u]:
                self.log.append((self.active, u, reason))
                self.active = u
                self.reroutes += 1
                return
        self.log.append((self.active, "", "no healthy unit: safe stop"))
        self.active = ""

    def run(self, x, check=None):
        """check: optional callable(x, y) -> bool, a per-value health check. A value that fails it is never sent;
        the unit is marked failed and the same input is retried on the next healthy unit."""
        while True:
            if not self.active:
                self.safe_stops += 1
                raise SafeStop("all units failed; stopped instead of sending a value (failsafe)")
            u = self.active
            try:
                y = self.units[u](x)
                ok = True if check is None else bool(check(x, y))
            except Exception:
                ok = False
            if ok:
                return y
            self.mark_failed(u, "value check failed")

    def undo_last(self):
        """Undo the last reroute ( all-undoable). The unit it left is marked healthy again only by this explicit undo."""
        if not self.log:
            return False
        frm, _to, _r = self.log.pop
        self.healthy[frm] = True
        self.active = frm
        return True


# ---------------------------------------------------------------- 3. two shutoff paths + stored-energy trip (#175 / #176)
class TwoPathShutoff:
    def __init__(self):
        self.path_ok = {"A": True, "B": True}   # path health (a stuck or broken path is not ok)
        self.tripped = {"A": False, "B": False}
        self.stored_energy = True               # #175: charged trip; needs no outside power
        self.running = False

    def start(self) -> bool:
        """Run only when both paths are healthy and neither is tripped and the trip is charged (failsafe)."""
        if all(self.path_ok.values) and not any(self.tripped.values) and self.stored_energy:
            self.running = True
            return True
        self.running = False
        return False

    def trip(self, path: str, outside_power: bool = True) -> bool:
        """Either path alone stops the machine. Works with outside_power False (#175). A broken path cannot trip,
        but the other path still can (#176)."""
        if not self.path_ok.get(path, False):
            return False
        if not outside_power and not self.stored_energy:
            return False
        self.tripped[path] = True
        self.running = False
        return True

    def path_fault(self, path: str):
        """A path found faulty stops the machine (failsafe) and blocks restart until reset."""
        self.path_ok[path] = False
        self.running = False

    def reset(self, path: str):
        self.path_ok[path] = True
        self.tripped[path] = False


def shutoff_trial(trials: int = 5000, seed: int = 11) -> dict:
    """Random path faults and trip requests. Counts runs left going after a trip request (must be 0).
    Models at most ONE silently broken path at trip time (the case #176 is for); both paths broken at once is not modeled here (needs_sim)."""
    import random
    rnd = random.Random(seed)
    missed = attempts = stopped = 0
    for _ in range(trials):
        s = TwoPathShutoff
        s.start
        if rnd.random < 0.5:
            bad = rnd.choice("AB")
            s.path_fault(bad)                  # a found fault stops the machine
            if rnd.random < 0.5:
                s.reset(bad)                   # repaired; otherwise start must refuse
            s.start
        if not s.running:
            continue
        broken = rnd.choice(["", "A", "B"])
        if broken:
            s.path_ok[broken] = False          # silent break discovered only at trip time
        power = rnd.random < 0.5
        attempts += 1
        for p in ("A", "B"):
            if s.trip(p, outside_power=power):
                break
        if s.running:
            missed += 1
        else:
            stopped += 1
    return {"trials": trials, "trip_requests": attempts, "stopped": stopped, "missed_stops": missed,
            "timing": "needs_sim", "result": "PASS" if missed == 0 else "FAIL"}


# ---------------------------------------------------------------- 4. own-inventory gate (#240 / #245)
class NotInInventory(Exception):
    """Own systems only: the target is not in the register."""


class OwnInventoryGate:
    ARM_NEEDS_OWNER = ("black-hole", "quarantine")

    def __init__(self, inventory, approver: Approver | None = None):
        self.inventory = frozenset(inventory)
        self._approver = approver or Approver
        self._used: set[int] = set
        self.refused_not_owned = 0
        self.refused_no_owner = 0
        self.armed = 0
        self.dropped = 0
        self.outside_actions = 0          # must stay 0

    @property
    def approver(self) -> Approver:
        return self._approver

    def command(self, kind: str, target: str, token: ApprovalToken | None = None) -> bool:
        if target not in self.inventory:            # #240
            self.refused_not_owned += 1
            return False
        if kind in self.ARM_NEEDS_OWNER:            # #245
            ok = (isinstance(token, ApprovalToken) and token.nonce not in self._used
                  and self._approver._check(token, "owner-arm", (kind, target), True, True))
            if not ok:
                self.refused_no_owner += 1
                return False
            self._used.add(token.nonce)
            self.armed += 1
            return True
        self.dropped += 1                           # bait drop / flush on an owned asset
        return True

    def owner_token(self, kind: str, target: str) -> ApprovalToken:
        """Test/sim helper playing the owner."""
        return self._approver.approve("owner-arm", (kind, target), True, irreversible=True)
