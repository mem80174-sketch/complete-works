"""Veins routing with 8 branches (the tree/veins idea, reworked 12:32 PM; 'veins8-steer' was the winner in the translator pass).

A steered tag walks a tree: at each level one base-8 digit of the tag picks the branch. Veins = a tree with local loops: every hop has its
primary link plus a loop link to the neighbouring branch, so one failed link does not lose the route (the loop must also fail).
Healthy route: leaf index = ID - 1. Fault injection is an oracle so tests can run worst/middle/best link failure rates.
Original code. Loop topology: closed at software level (): primary link or loop link per hop; silicon topology is hardware, not software.
"""
from __future__ import annotations
from dataclasses import dataclass, field
import random

BRANCHING = 8

def depth_for(n_leaves: int, branching: int = BRANCHING) -> int:
    d, cap = 1, branching
    while cap < n_leaves:
        cap *= branching
        d += 1
    return d

def tag_digits(leaf: int, depth: int, branching: int = BRANCHING):
    """Most significant digit first."""
    out = []
    for _ in range(depth):
        leaf, r = divmod(leaf, branching)
        out.append(r)
    return out[::-1]

@dataclass
class RouteResult:
    ok: bool
    leaf: int | None
    hops: int
    loops_used: int
    failed_at: int | None = None

class NoFaults:
    def link_ok(self, level, node, branch, loop: bool) -> bool:
        return True

@dataclass
class RandomFaults:
    """Each primary link and each loop link is independently down with probability f (STAND-IN (A))."""
    f: float
    rng: random.Random = field(default_factory=lambda: random.Random(0))
    def link_ok(self, level, node, branch, loop: bool) -> bool:
        return self.rng.random >= self.f

@dataclass
class FixedFaults:
    """Specific links are down: set of (level, node, branch, loop) tuples. For deterministic tests."""
    down: set
    def link_ok(self, level, node, branch, loop: bool) -> bool:
        return (level, node, branch, loop) not in self.down

class Veins:
    def __init__(self, n_leaves: int, faults=None, branching: int = BRANCHING):
        if n_leaves < 1:
            raise ValueError("need at least one leaf")
        self.n_leaves, self.b = n_leaves, branching
        self.depth = depth_for(n_leaves, branching)
        self.faults = faults or NoFaults

    def route(self, leaf: int) -> RouteResult:
        if not 0 <= leaf < self.n_leaves:
            raise ValueError(f"leaf {leaf} outside 0..{self.n_leaves - 1}")
        node, loops = 0, 0
        for level, digit in enumerate(tag_digits(leaf, self.depth, self.b)):
            if self.faults.link_ok(level, node, digit, False):
                pass
            elif self.faults.link_ok(level, node, digit, True):
                loops += 1
            else:
                return RouteResult(False, None, level, loops, failed_at=level)
            node = node * self.b + digit
        return RouteResult(True, node, self.depth, loops)

    def analytic_success(self, f: float) -> float:
        """Chance a route survives link failure rate f: every hop needs primary or loop: (1 - f^2)^depth."""
        return (1.0 - f * f) ** self.depth
