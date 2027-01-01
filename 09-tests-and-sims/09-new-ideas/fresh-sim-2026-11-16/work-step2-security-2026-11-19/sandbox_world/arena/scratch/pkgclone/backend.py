"""Backends. No Nvidia hardware exists here: the vendor side is a numpy float32 CPU STAND-IN (vendor-style: float32, round-half-to-even, sequential order).
The pure side: PureBackend (software stand-in built from the words, closed )."""
from __future__ import annotations
import numpy as np

class CpuStandIn:
    name = "CPU stand-in (numpy float32); NOT Nvidia hardware, NOT the chip"
    def add(self, a, b):
        return (np.asarray(a, np.float32) + np.asarray(b, np.float32)).astype(np.float32)
    def mul(self, a, b):
        return (np.asarray(a, np.float32) * np.asarray(b, np.float32)).astype(np.float32)
    def sum_sequential(self, x):
        s = np.float32(0)
        for v in np.asarray(x, np.float32).ravel:
            s = np.float32(s + v)
        return s
    def sum_pairwise(self, x):
        p = np.asarray(x, np.float32).ravel.copy
        while len(p) > 1:
            if len(p) % 2:
                p = np.append(p, np.float32(0))
            p = (p[0::2] + p[1::2]).astype(np.float32)
        return p[0] if len(p) else np.float32(0)

class PureBackend:
    """The pure (floor-up) version as a software stand-in (CLOSED  from , , ,  words): every operation is done whole (exact), rounded ONCE at the end the correct way for the
    vendor side (half to even) while the side keeps the whole difference ( ""); every call also passes the six layers, each running all
    the checks (layers.all_checks_chain, /), and a faulty item is bounced back (never silently computed). Same method names as CpuStandIn, so the two can be swapped."""
    name = "the pure version (software stand-in: exact, rounded once, layer-filtered)"
    def __init__(self, check_layers: bool = True):
        self.check_layers = bool(check_layers)
        from .layers import all_checks_chain
        self._chain = all_checks_chain if check_layers else None
    def _gate(self, faults=):
        if self._chain is not None:
            ok, layer = self._chain.run({"faults": tuple(faults)}, "both")
            if not ok:
                raise ValueError(f"bounced back by layer {layer.name}")
    @staticmethod
    def _fx(x):
        from fractions import Fraction
        return Fraction(float(np.float32(x)))
    def add(self, a, b, faults=):
        from .translator.rounding import round_half_even_f32
        self._gate(faults)
        a, b = np.asarray(a, np.float32), np.asarray(b, np.float32)
        return np.vectorize(lambda x, y: round_half_even_f32(self._fx(x) + self._fx(y)), otypes=[np.float32])(a, b) if a.ndim or b.ndim else round_half_even_f32(self._fx(a) + self._fx(b))
    def mul(self, a, b, faults=):
        from .translator.rounding import round_half_even_f32
        self._gate(faults)
        a, b = np.asarray(a, np.float32), np.asarray(b, np.float32)
        return np.vectorize(lambda x, y: round_half_even_f32(self._fx(x) * self._fx(y)), otypes=[np.float32])(a, b) if a.ndim or b.ndim else round_half_even_f32(self._fx(a) * self._fx(b))
    def exact_sum(self, x):
        from fractions import Fraction
        return sum((self._fx(v) for v in np.asarray(x, np.float32).ravel), Fraction(0))
    def sum_sequential(self, x, faults=):
        from .translator.rounding import round_half_even_f32
        self._gate(faults)
        return round_half_even_f32(self.exact_sum(x))
    sum_pairwise = sum_sequential                    # whole sum rounded once: the order cannot change the answer
