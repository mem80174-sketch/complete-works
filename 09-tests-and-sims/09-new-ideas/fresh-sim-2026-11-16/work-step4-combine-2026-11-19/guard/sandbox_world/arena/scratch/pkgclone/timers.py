""": "".
Expiry timers (shadows, temp clouds, temporary shadow brains) are set at the moment they are made, by a TimerDecider:
  main    the main brain's proposal alone (cheapest);
  vote    all 3 brains propose; if they agree that is the timer; else the two that agree outvote the third; if no two agree, the middle value wins (outvotes both extremes);
  hybrid  the main brain decides low-sensitivity items; sensitive items (its own estimate at or above `sens_line`) go to the vote;
  auto    per case, by the measured outvote rate: vote when brains are being outvoted often (worst case), hybrid in between, main when calm (best case). Every `audit_every`-th
          decision is also voted so the rate can be measured while in main mode.
A timer is always clamped to [min_ttl, max_ttl] (never open-ended). A brain that raises or returns junk is treated as missing; with no valid proposal the SHORTEST timer is used (expire early is safe).
Each brain is a callable f(info) -> (ttl, sensitivity_estimate). CLOSED by : the timer length is not a fixed number; it is decided at run time by the main brain or by all 3 (min_ttl and max_ttl are stand-in safety bounds)."""
from __future__ import annotations
import math

MODES = ("main", "vote", "hybrid", "auto")

class TimerDecider:
    def __init__(self, brains, mode: str = "auto", min_ttl: int = 1, max_ttl: int = 10 ** 6, tol: float = 0.0, audit_every: int = 20,
                 risk_hi: float = 0.30, risk_mid: float = 0.03, sens_line: float = 1.0, window: int = 100):
        if mode not in MODES:
            raise ValueError(f"mode must be one of {MODES}")
        if len(brains) != 3:
            raise ValueError("three brains are needed (the layout)")
        self.brains, self.mode, self.min_ttl, self.max_ttl, self.tol = list(brains), mode, int(min_ttl), int(max_ttl), tol
        self.audit_every, self.risk_hi, self.risk_mid, self.sens_line, self.window = audit_every, risk_hi, risk_mid, sens_line, window
        self.decisions = 0; self.cost = 0.0; self.votes = 0; self.outvoted = 0; self.disagreed = 0
        self._recent: list[int] = []         # 1 when a voted decision had an outvoted brain
        self.last: dict = {}
    # ----- helpers
    def _ask(self, i, info):
        try:
            ttl, sens = self.brains[i](info)
            ttl = float(ttl)
            if not (ttl > 0) or math.isnan(ttl):
                return None
            return ttl, float(sens)
        except Exception:
            return None
    def _same(self, a, b) -> bool:
        return abs(a - b) <= self.tol * max(a, b)
    def _vote(self, props):
        """props: list of valid ttls (1..3). Returns (ttl, agreed, outvoted_count)."""
        v = sorted(props)
        if len(v) == 1:
            return v[0], True, 0
        if all(self._same(v[0], x) for x in v):
            return v[len(v) // 2], True, 0
        if len(v) == 2:
            return v[0], False, 1                       # two brains that disagree: take the SHORTER timer (safe)
        for a, b in ((v[0], v[1]), (v[1], v[2]), (v[0], v[2])):
            if self._same(a, b):
                return (a + b) / 2.0 if self.tol else a, False, 1
        return v[1], False, 2                           # no two agree: the middle value outvotes both extremes
    def _clamp(self, ttl):
        return int(min(self.max_ttl, max(self.min_ttl, round(ttl))))
    def outvote_rate(self) -> float:
        return sum(self._recent) / len(self._recent) if self._recent else 0.0
    def mode_in_force(self) -> str:
        if self.mode != "auto":
            return self.mode
        r = self.outvote_rate
        return "vote" if r >= self.risk_hi else ("hybrid" if r >= self.risk_mid else "main")
    # ----- the decision
    def decide(self, kind: str, info=None) -> int:
        self.decisions += 1
        mode = self.mode_in_force; audit = self.mode == "auto" and mode != "vote" and self.audit_every and self.decisions % self.audit_every == 0
        first = self._ask(0, info); used = mode; props = None
        if mode == "main" and not audit and first is not None:
            ttl = first[0]; self.cost += 1.0
        elif mode == "hybrid" and not audit and first is not None and first[1] < self.sens_line:
            ttl = first[0]; self.cost += 1.0; used = "main"
        else:
            got = [first] + [self._ask(i, info) for i in (1, 2)]
            props = [g[0] for g in got if g is not None]; self.cost += 3.0
            if not props:
                self.last = dict(kind=kind, mode_used="safe-min", proposals=[], agreed=False); return self.min_ttl
            ttl, agreed, out = self._vote(props); self.votes += 1; self.outvoted += out > 0
            if not agreed:
                self.disagreed += 1; self.cost += 1.0
            self._recent.append(1 if out > 0 else 0); self._recent = self._recent[-self.window:]
            used = "vote" if mode in ("vote", "auto") or audit else "vote(sensitive)"
            self.last = dict(kind=kind, mode_used=used, proposals=props, agreed=agreed, outvoted=out)
            return self._clamp(ttl)
        self.last = dict(kind=kind, mode_used=used, proposals=[first[0]], agreed=True, outvoted=0)
        return self._clamp(ttl)
