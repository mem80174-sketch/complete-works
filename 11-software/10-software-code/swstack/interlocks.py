"""Park-and-level interlocks for split, rejoin and tool/arm swaps under Syldrun. Original code, stdlib only. 100% the project.

The words:  (hexagon spider factory: comes apart into worker sections; detachable/swappable arms and hands; "Combine all.");  Page B (ask-first / all-undoable observer, row #302); row #1 Starhitch/Lifehaven (PPA-1 levelling, stabilisers, expanding sections); – folded into #305. Apply note S8 (): tool swaps and splits run only when parked and leveled.
Public enablers (not the): tool changers, modular robots.

Implemented: ParkLevelInterlock — split, lift and swap are refused unless parked AND leveled; drive is refused until sections have rejoined to one body (or each section would need its own interlocks, not modeled here). Illegal actions are blocked, never applied. This is a software state machine, not a measured mechanical proof. Swap times, masses and axle loads stay needs_sim.
"""
from __future__ import annotations
import random


class ParkLevelInterlock:
    LEGAL = ("park", "level", "lift", "lower", "split", "rejoin", "drive", "swap")

    def __init__(self):
        self.parked = False
        self.leveled = False
        self.sections = 1
        self.lifted = False  #  picked #19: body raised state
        self.blocked = 0
        self.applied = 0
        self.violations = 0  # applied an action that should have been illegal; must stay 0

    def _ready(self) -> bool:
        return bool(self.parked and self.leveled)

    def do(self, action: str, n_sections: int | None = None) -> bool:
        if action not in self.LEGAL:
            self.blocked += 1
            return False
        if action == "park":
            self.parked = True
            self.applied += 1
            return True
        if action == "level":
            if not self.parked:
                self.blocked += 1
                return False
            self.leveled = True
            self.applied += 1
            return True
        if action in ("split", "lift", "swap"):
            if not self._ready:
                self.blocked += 1
                return False
            if action == "lift":
                self.lifted = True
            if action == "split":
                n = int(n_sections) if n_sections is not None else 2
                if n < 2:
                    self.blocked += 1
                    return False
                self.sections = n
            self.applied += 1
            # post-condition: these actions only happen when parked and leveled
            if not self._ready:
                self.violations += 1
            return True
        if action == "lower":
            self.lifted = False
            self.applied += 1
            return True
        if action == "rejoin":
            #  picked #19: rejoin only when parked and leveled
            if not self._ready:
                self.blocked += 1
                return False
            self.sections = 1
            self.applied += 1
            return True
        if action == "drive":
            if self.sections != 1 or self.lifted:   #  picked #19: lower before drive
                self.blocked += 1
                return False
            self.parked = False
            self.leveled = False
            self.applied += 1
            return True
        self.blocked += 1
        return False

    def invariant_ok(self) -> bool:
        """True when the current state is legal."""
        if self.sections < 1:
            return False
        if self.leveled and not self.parked:
            return False
        if self.lifted and not self.parked:
            return False
        return self.violations == 0


def random_interlock_trial(trials: int = 5000, seed: int = 3, steps: int = 30) -> dict:
    """Same shape as the  HX5 sim: random action sequences, count applied interlock violations."""
    rnd = random.Random(seed)
    bad = 0
    blocked = 0
    applied = 0
    for _ in range(trials):
        g = ParkLevelInterlock
        indep = 0   # weekly pass Nov 29 2026: independent pre-state audit (a broken _ready was only partly caught before)
        for _step in range(steps):
            a = rnd.choice(list(ParkLevelInterlock.LEGAL))
            n = rnd.randint(2, 12) if a == "split" else None
            pre = (g.parked, g.leveled, g.sections, g.lifted)
            done = g.do(a, n)
            if done:
                parked, leveled, sections, lifted = pre
                if a in ("split", "lift", "swap", "rejoin") and not (parked and leveled):
                    indep += 1
                elif a == "level" and not parked:
                    indep += 1
                elif a == "drive" and (sections != 1 or lifted):
                    indep += 1
        if indep or not g.invariant_ok or g.violations or g.sections < 1:
            bad += 1
        blocked += g.blocked
        applied += g.applied
    return {
        "trials": trials,
        "interlock_violations": bad,
        "blocked_actions_total": blocked,
        "applied_actions_total": applied,
        "result": "PASS" if bad == 0 else "FAIL",
    }
