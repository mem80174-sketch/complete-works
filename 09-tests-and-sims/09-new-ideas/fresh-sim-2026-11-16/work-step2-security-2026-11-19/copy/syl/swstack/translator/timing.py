"""Latch-deskew timing with long/short paths (the 12 Nov 6:47/6:53/7:27/8:07 PM and 16 Nov 5:25 PM long-path/short-path ideas; ).

A value is split into bits; each bit rides the short or the long path (TwinPath style: common/early bits short). Each bit is given an assigned launch
delay so that, whichever path it takes, it arrives at its own slot time. A latch with a clock window (+- TCLK/2 UI) reads the bits in assigned order,
which removes the skew. Without the latch the tolerance is only the 0.349 UI skew budget.
All timing numbers are STAND-INS (A) from common.TIMING except the saved 0.349 UI budget and 5 ps/mm. numpy only.
Original code.
"""
from __future__ import annotations
from dataclasses import dataclass
from math import sqrt
import random
from ..common import TIMING, SKEW_BUDGET_UI, LATCH_CLOCK_UI, PS_PER_MM

@dataclass(frozen=True)
class PathPlan:
    short_ps: float          # delay of the short path
    long_ps: float           # delay of the long path
    UI: float                # slot time

    def delay(self, is_long: bool) -> float:
        return self.long_ps if is_long else self.short_ps

def plan_for(case: str, long_extra_mm: float = 20.0) -> PathPlan:
    t = TIMING[case]
    return PathPlan(short_ps=0.0, long_ps=long_extra_mm * PS_PER_MM, UI=t["UI"])

def assign_delays(is_long, plan: PathPlan):
    """Assigned launch delay per bit: the short-path bits wait out the difference so every bit's arrival = its slot time + a common offset."""
    dmax = max(plan.long_ps, plan.short_ps)
    return [dmax - plan.delay(l) for l in is_long]

def sigma_total_ps(case: str, nbits: int = 32) -> float:
    t = TIMING[case]
    dmax = nbits * t["UI"]
    sig_skew = t["eps"] * dmax + 1e-5 * t["dT"] * dmax        # fabrication length error plus thermal change (A)
    return sqrt(t["jit"] ** 2 + sig_skew ** 2)

class LatchDeskew:
    """Reads bits into their assigned slots inside a +-clock/2 window. Bits that land outside the window are flagged (None)."""
    def __init__(self, UI: float, clock_ui: int = LATCH_CLOCK_UI):
        self.UI, self.window = UI, clock_ui * UI / 2.0
    def read(self, arrivals):
        """arrivals: list of (slot_index, arrival_time_ps, nominal_time_ps, bit). Returns list of bits by slot, None where out of window."""
        n = len(arrivals)
        out = [None] * n
        for slot, t, nominal, bit in arrivals:
            if abs(t - nominal) <= self.window:
                out[slot] = bit
        return out

class NoLatch:
    """Control: tolerance is only the saved skew budget (0.349 UI)."""
    def __init__(self, UI: float):
        self.UI, self.window = UI, SKEW_BUDGET_UI * UI
    read = LatchDeskew.read

def transmit_word(bits, case: str, rng: random.Random, latch: bool = True, is_long=None, sigma_scale: float = 1.0):
    """Send a word of bits over the path model. Returns (received_bits_or_None, nominal_arrival_order_ok).

    Arrival = slot*UI + common offset + Gaussian error (sigma from the case). Misarrived bits come back as None (flagged, not silently flipped)."""
    plan = plan_for(case)
    n = len(bits)
    if is_long is None:
        is_long = [i % 4 == 3 for i in range(n)]            # (A) which bits ride the long path; the real split is the TwinPath assignment
    launch = assign_delays(is_long, plan)
    sig = sigma_total_ps(case, n) * sigma_scale
    reader = LatchDeskew(plan.UI) if latch else NoLatch(plan.UI)
    window, UI, off, gauss = reader.window, plan.UI, max(plan.long_ps, plan.short_ps), rng.gauss
    delay = plan.delay
    # same arithmetic and the same random draws in the same order as before (one gauss per bit), without building the arrival tuples
    return [b if abs((i * UI + launch[i] + delay(is_long[i]) + gauss(0.0, sig)) - (i * UI + off)) <= window else None for i, b in enumerate(bits)]

def without_assigned_delays(bits, case: str, rng: random.Random, latch: bool = True, is_long=None, sigma_scale: float = 1.0):
    """Control: launch all bits at their slot times with no assigned delays - long-path bits arrive late."""
    plan = plan_for(case)
    n = len(bits)
    if is_long is None:
        is_long = [i % 4 == 3 for i in range(n)]
    sig = sigma_total_ps(case, n) * sigma_scale
    arrivals = []
    for i, b in enumerate(bits):
        nominal = i * plan.UI
        actual = nominal + plan.delay(is_long[i]) + rng.gauss(0.0, sig)
        arrivals.append((i, actual, nominal, b))
    reader = LatchDeskew(plan.UI) if latch else NoLatch(plan.UI)
    return reader.read(arrivals)
