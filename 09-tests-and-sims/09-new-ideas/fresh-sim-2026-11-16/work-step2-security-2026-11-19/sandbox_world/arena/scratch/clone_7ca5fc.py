"""Shared constants. Every table here is a STAND-IN (A) unless the comment says it is the saved model."""
from __future__ import annotations

CASES = ("worst", "middle", "best")          # every test and every simulation uses all three

class TodoDesign(NotImplementedError):
    """Raised by stubs. The item is open and only project can decide it (the inventive gap)."""

def todo(what: str) -> "TodoDesign":
    return TodoDesign(f"TODO(project): {what}")

# ---- STAND-IN parameters per case (assumptions (A) copied from the translator model; not measured, not the) ----
HOP_FAIL = {"worst": 0.04, "middle": 0.01, "best": 0.001}            # (A) chance a vein link is down
N_INSTR = {"worst": 20000, "middle": 2000, "best": 300}              # (A) size of the instruction list used in tests
# timing lane model: UI ps, jitter ps, fabrication length error (fraction), thermal swing!K  (A) ; 0.349 UI skew budget and 5 ps/mm are the saved lane model
TIMING = {"worst": dict(UI=100.0, jit=20.0, eps=1e-3, dT=10.0),
          "middle": dict(UI=50.0, jit=8.0, eps=3e-4, dT=2.0),
          "best": dict(UI=20.0, jit=2.0, eps=1e-4, dT=0.5)}
SKEW_BUDGET_UI = 0.349                                               # the saved lane model
PS_PER_MM = 5.0                                                      # the saved lane model (glass n=1.5)
LATCH_CLOCK_UI = 8                                                   # (A) latch clock period in UI
# relay model (A): wipe, takeover, separate erase times (ns); chance one bit survives one erase pass; neighbour disturbance
RELAY = {"worst": dict(wipe=5.0, take=2.0, erase=2.0, p_surv=1e-3),
         "middle": dict(wipe=1.0, take=0.5, erase=0.5, p_surv=1e-6),
         "best": dict(wipe=0.1, take=0.05, erase=0.05, p_surv=1e-9)}
