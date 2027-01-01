"""the  layer priority (3:15 PM 18 Nov 2026). Original code, stdlib only.

The words (verbatim): ""
The numbers are the parent's example stack of the public CUDA layout: 1 apps, 2 libraries, 3 language, 4 compiler, 5 runtime/driver, 6 hardware floor.
Implemented: the order (most important first) as a resource/scheduling priority, and an OPTIONAL quick-dump layer (off by default: noted 'if beneficial';
the test in work-allinv-2026-11-18/layers_check.py shows it removes inline save stalls of 11.9% / 4.8% / 0.6% worst/middle/best; its lane size and speed are STAND-INS (A)).
CLOSED (, from the words): every layer runs all the named checks (see all_checks); the lowest layer follows the order and runs when the layers above are idle ( 'Always reroute idles and extra
energy appropriately'); the words give no jump-the-queue rule, so none is added (the starvation under load is measured and reported: language waits 38 time units, max 267, in the worst case). No extra layer beyond the optional quick-dump.
"""
from __future__ import annotations
from enum import IntEnum
from dataclasses import dataclass, field
import heapq

class Layer(IntEnum):
    APPS = 1
    LIBRARIES = 2
    LANGUAGE = 3
    COMPILER = 4
    RUNTIME_DRIVER = 5
    HARDWARE_FLOOR = 6

PRIORITY = (Layer.RUNTIME_DRIVER, Layer.HARDWARE_FLOOR, Layer.COMPILER, Layer.APPS, Layer.LIBRARIES, Layer.LANGUAGE)   # the 5 6 4 1 2 3, most important first
_RANK = {l: i for i, l in enumerate(PRIORITY)}

def rank(layer: Layer) -> int:
    """0 = most important."""
    return _RANK[Layer(layer)]

def order_jobs(jobs, layer_of=lambda j: j[0]):
    """Stable sort of jobs by the layer priority (arrival order kept inside a layer). No aging: the words give none, so none is added (closed )."""
    return sorted(jobs, key=lambda j: rank(layer_of(j)))

class PriorityQueue:
    def __init__(self):
        self._h, self._n = [], 0
    def push(self, layer: Layer, job):
        heapq.heappush(self._h, (rank(layer), self._n, job)); self._n += 1
    def pop(self):
        return heapq.heappop(self._h)[2]
    def __len__(self):
        return len(self._h)

@dataclass
class QuickDump:
    """Optional quick-dump layer (STAND-IN lane): a state save goes to a fast buffer instead of holding a unit; the buffer drains on its own lane."""
    capacity: int = 3
    speedup: float = 4.0
    _lane: list = field(default_factory=list)
    def save(self, now: float, cost: float) -> float:
        """Returns the time the unit is held for this save."""
        self._lane = [t for t in self._lane if t > now]
        if len(self._lane) < self.capacity:
            self._lane.append(now + cost)
            return cost / self.speedup
        return cost

# ----  (3:20 PM): " 😀"  (verbatim) ----
@dataclass
class LayerFilter:
    """One layer acting as a filter: it checks, and blocks (or passes on) before the next layer. WHAT each layer checks: all of the named checks (CLOSED ); the caller may still supply
    `check(item) -> bool` (True = pass). Tested numbers (work-allinv-2026-11-18/layers_filter.py): the same check in every layer adds no catch; different checks per layer do."""
    layer: Layer
    check: object = None
    blocked: int = 0
    passed: int = 0
    def apply(self, item) -> bool:
        if self.check is None:                  # CLOSED (): a layer with no special check runs ALL the named checks (see all_checks below)
            self.check = all_checks_check
        ok = bool(self.check(item))
        if ok: self.passed += 1
        else: self.blocked += 1
        return ok

#  (4:11 PM 18 Nov 2026, verbatim): ""
# Read as: the layer filters work in both directions (down the priority order, and up the reverse), checking speed, accuracy, encryption, safety, privacy and hack-break-proof.
# CLOSED (): every layer runs ALL six named checks, in an order tailored per task (/); see all_checks below. The six named checks are tested themselves. Stand-in detectors look for a named fault flag (A), they are not a new idea.
NAMED_FILTERS = ("speed", "accuracy", "encryption", "safety", "privacy", "hack_break_proof")
# Stand-in overhead units per named check (A), used only to report cost. Not the numbers.
NAMED_OVERHEAD = {"speed": 1.0, "accuracy": 1.0, "encryption": 3.0, "safety": 2.0, "privacy": 2.0, "hack_break_proof": 3.0}

def named_check(kind: str):
    """Stand-in check (A): an item fails this filter when its 'faults' list includes this kind."""
    if kind not in NAMED_FILTERS:
        raise ValueError(f"unknown named filter {kind!r}")
    def check(item) -> bool:
        if isinstance(item, dict):
            faults = item.get("faults",)
        else:
            faults = getattr(item, "faults",)
        return kind not in faults
    return check

class FilterChain:
    """Layers in the priority order (or a given order) as a chain of filters. run returns (passed, layer_that_blocked or None).
    direction: 'down' = the top-down priority, 'up' = the reverse, 'both' = down then up ( all directions)."""
    def __init__(self, filters, order=PRIORITY):
        by = {f.layer: f for f in filters}
        self.filters = [by[l] for l in order if l in by]
        self.overhead = 0.0
    def _seq(self, direction: str):
        if direction == "up":
            return list(reversed(self.filters))
        return self.filters
    def run(self, item, direction: str = "down"):
        if direction == "both":
            ok, layer = self.run(item, "down")
            if not ok:
                return ok, layer
            return self.run(item, "up")
        for f in self._seq(direction):
            # stand-in cost: if the filter was built from a named check, charge that kind's units; else 1
            kind = getattr(f, "named_kind", None)
            if getattr(f, "composite_order", None) is not None:        # every-layer filter: charges only the checks it actually ran
                ok = f.apply(item); self.overhead += f.last_cost
                if not ok:
                    return False, f.layer
                continue
            self.overhead += NAMED_OVERHEAD.get(kind, 1.0)
            if not f.apply(item):
                return False, f.layer
        return True, None

def named_filter_chain(kinds=NAMED_FILTERS, layers=None) -> FilterChain:
    """One named check per supplied layer, in the priority order, wrapping only as many layers as there are kinds (no invented assignment beyond pairing in order for the test harness)."""
    layers = list(layers) if layers is not None else list(PRIORITY)
    fs = []
    for i, kind in enumerate(kinds):
        if i >= len(layers):
            break
        f = LayerFilter(layers[i], named_check(kind))
        f.named_kind = kind
        fs.append(f)
    return FilterChain(fs)



# ----  (4:05 PM 18 Nov 2026): "" (verbatim) ----
# Read as: wait is triggered by the priority ordering of commands (: "reason and weigh tasks. Sort in priority order";
# the brief already read 'orioer' as 'priority'). Compare and jump are in memory.py ().
# A lower-priority command waits while a higher-priority command is ready. The existing PriorityQueue is the scheduler.
# A plain barrier wait (everyone in a group waits for the last arrival) is a comparison only, not design rule.

@dataclass(frozen=True)
class WaitCmd:
    name: object
    layer: Layer
    arrival: float
    duration: float
    group: int | None = None

@dataclass
class WaitRun:
    kind: str
    starts: dict
    finishes: dict
    stalls: dict
    deadlock: bool
    makespan: float
    def mean_stall(self) -> float:
        return (sum(self.stalls.values) / len(self.stalls)) if self.stalls else 0.0
    def max_stall(self) -> float:
        return max(self.stalls.values) if self.stalls else 0.0

def schedule_priority_wait(cmds, n_servers: int = 1, horizon: float | None = None) -> WaitRun:
    """ wait: a free server takes the highest-priority ready command (existing PriorityQueue). No group barrier."""
    if n_servers < 1:
        raise ValueError("n_servers must be positive")
    pending = sorted(cmds, key=lambda c: c.arrival)
    q = PriorityQueue
    i = 0
    n = len(pending)
    free = [0.0] * n_servers
    starts, finishes, stalls = {}, {}, {}
    clock = 0.0
    steps = 0
    while len(starts) < n:
        steps += 1
        if steps > n * 16 + 16:
            return WaitRun("priority", starts, finishes, stalls, True, float("inf"))
        next_arr = pending[i].arrival if i < n else None
        next_free = min(free)
        if len(q):
            clock = max(clock, next_free)
        elif next_arr is None:
            break
        else:
            clock = max(clock, next_arr, next_free)
        if horizon is not None and clock > horizon:
            return WaitRun("priority", starts, finishes, stalls, True, float("inf"))
        while i < n and pending[i].arrival <= clock:
            q.push(pending[i].layer, pending[i]); i += 1
        ready_servers = [k for k, t0 in enumerate(free) if t0 <= clock]
        if not len(q) or not ready_servers:
            if i < n and (not len(q) or min(free) > clock):
                nxt = pending[i].arrival if not len(q) else min(free)
                if len(q):
                    clock = min(free)
                else:
                    clock = pending[i].arrival
                continue
            if not len(q) and i >= n:
                break
            clock = min(free)
            continue
        s = ready_servers[0]
        cmd = q.pop
        start = clock
        starts[id(cmd)] = start
        stalls[id(cmd)] = start - cmd.arrival
        fin = start + cmd.duration
        finishes[id(cmd)] = fin
        free[s] = fin
    return WaitRun("priority", starts, finishes, stalls, len(starts) < n, max(finishes.values) if finishes else 0.0)

def schedule_barrier_wait(cmds, n_servers: int = 1, horizon: float | None = None, expected_groups: dict | None = None) -> WaitRun:
    """Comparison only: a plain barrier. Each group waits until every expected member has arrived, then commands may start."""
    if n_servers < 1:
        raise ValueError("n_servers must be positive")
    groups = {}
    for c in cmds:
        if c.group is not None:
            groups.setdefault(c.group, []).append(c)
    if expected_groups:
        have = {}
        for c in cmds:
            if c.group is not None:
                have[c.group] = have.get(c.group, 0) + 1
        for g, exp in expected_groups.items:
            if have.get(g, 0) < exp:
                return WaitRun("barrier", {}, {}, {}, True, float("inf"))
    released = []
    orig_arrival = {}
    for c in cmds:
        rel_t = c.arrival if c.group is None else max(m.arrival for m in groups[c.group])
        r = WaitCmd(c.name, c.layer, rel_t, c.duration, c.group)
        orig_arrival[id(r)] = c.arrival
        released.append(r)
    released.sort(key=lambda c: c.arrival)
    free = [0.0] * n_servers
    starts, finishes, stalls = {}, {}, {}
    for r in released:
        s = min(range(n_servers), key=lambda k: free[k])
        start = max(free[s], r.arrival)
        if horizon is not None and start > horizon:
            return WaitRun("barrier", starts, finishes, stalls, True, float("inf"))
        starts[id(r)] = start
        stalls[id(r)] = start - orig_arrival[id(r)]
        fin = start + r.duration
        finishes[id(r)] = fin
        free[s] = fin
    return WaitRun("barrier", starts, finishes, stalls, False, max(finishes.values) if finishes else 0.0)

# ----  (4:32 PM 18 Nov 2026, verbatim): "" ----
# Hybrid: the fixed order (the harness pairing of the six named checks with the layer order 5 6 4 1 2 3) is kept for the task types where an order tailored to the
# task's fault mix does not test better; the other task types get a tailored assignment. Picked by the numbers in work-allinv-2026-11-18/card6_hybrid_order_check.py
# (tailored only if it cuts worst-case expected filter overhead by more than 0.1 percent, still wins in at least 90 percent of mis-estimated fault mixes, and keeps 100 percent catch both ways).
# Fault mixes and overhead units are STAND-INS (A). Every layer runs all the checks in these orders (). None = the one fixed order.
FILTER_ORDER_BY_TASK = {
    'load': None,
    'store': None,
    'add': ('accuracy', 'speed', 'safety', 'hack_break_proof', 'encryption', 'privacy'),
    'subtract': ('accuracy', 'speed', 'safety', 'hack_break_proof', 'encryption', 'privacy'),
    'multiply': ('accuracy', 'speed', 'safety', 'hack_break_proof', 'encryption', 'privacy'),
    'divide': ('accuracy', 'safety', 'speed', 'hack_break_proof', 'encryption', 'privacy'),
    'convert': ('accuracy', 'speed', 'safety', 'hack_break_proof', 'privacy', 'encryption'),
    'wait': None,
    'compare': ('accuracy', 'speed', 'safety', 'hack_break_proof', 'privacy', 'encryption'),
    'jump': None,
}

def chain_for_task(task: str, every_layer: bool = True) -> "FilterChain":
    """Filter chain for a task type. every_layer=True (the settled mapping, ): all six layers run all six checks in the task's order (tailored, or the fixed order where that tested better).
    every_layer=False: the earlier one-check-per-layer pairing, kept for comparison runs. Unknown task types use the fixed order."""
    if every_layer:
        return all_checks_chain(task)
    order = FILTER_ORDER_BY_TASK.get(task)
    return named_filter_chain(kinds=order) if order else named_filter_chain


# ---- : every layer runs all the checks, tailored per task (CLOSES the layer-to-check mapping) ----
# The words (verbatim):  (3:20 PM) "";  (4:11 PM) "";  (4:32 PM) "". Relayed from  /  (verbatim as supplied): "", "Tailored to each task". Reading (flagged): each of the six layers runs ALL six named checks, in the order tailored to the task type (or the one fixed order
# where that tested better, FILTER_ORDER_BY_TASK); a failed check bounces the item back at once. Costs more per clean item than one check per layer (reported in the refined report), catches at least as much.
def all_checks_check(order=None):
    """check(item) -> True when the item passes every named check in this order (stops at the first failure)."""
    order = tuple(order or NAMED_FILTERS)
    checks = [(k, named_check(k)) for k in order]
    def check(item) -> bool:
        return all(c(item) for _, c in checks)
    check.order = order
    return check

class AllChecksFilter(LayerFilter):
    """One layer that runs all the named checks (in `order`) as its filter; records the units it actually spent (early exit on the first failed check)."""
    def __init__(self, layer, order=None):
        super.__init__(layer, None)
        self.composite_order = tuple(order or NAMED_FILTERS); self.last_cost = 0.0
        self._checks = [(k, named_check(k)) for k in self.composite_order]
    def apply(self, item) -> bool:
        cost = 0.0; ok = True
        for k, c in self._checks:
            cost += NAMED_OVERHEAD[k]
            if not c(item):
                ok = False; break
        self.last_cost = cost
        if ok: self.passed += 1
        else: self.blocked += 1
        return ok

def all_checks_chain(task: str | None = None) -> "FilterChain":
    """The settled mapping: every layer (the priority order 5 6 4 1 2 3) runs all six checks, in this task type's tailored order, or the fixed order where that applies better."""
    order = FILTER_ORDER_BY_TASK.get(task) if task else None
    return FilterChain([AllChecksFilter(l, order) for l in PRIORITY])
