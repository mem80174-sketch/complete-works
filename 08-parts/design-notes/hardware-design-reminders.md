# Hardware design reminders (private, the inventions)

## — back-powering through ESD diodes
Source: CircuitShepherd "6 circuits that shouldn't work, but do" (https://x.com/CircuitShepherd/status/2129629041032351952), circuit 3.
If one section of a board is powered off while a signal into it is still high, the chip powers itself through its input protection (ESD) diode and runs half-alive (example: 3.3 V in gives about 2.7 V on the rail).
For the multi-side pad power feed: each side's incoming signals must be cut or blocked (or the inputs made power-off tolerant) whenever that side's power is off. Ordinary engineering practice, not a filing item.

## — the idea: optical HoldGate (private, not filed)
the words: rework HoldGate for light; prism tech catches light; prism lets light enter but not exit; internal angles feed the bouncing light into a new gate shaped like a pretzel ribbon (or best option) that puts the light into a knot; diodes to trap pieces of the light so it stays hooked but not diminished; holds the knotted light.
Physics notes: a passive prism cannot be enter-only (reciprocity); one-way needs a non-reciprocal part (magneto-optic isolator) plus a loop. Any held light leaks or is absorbed over time; holding it with an electron absorbs the photon. A pretzel-shaped guide gives light a knotted path, not a knotted particle; does not produce particle masses.
Engineering version worth a later prior-art check: one-way entry + knotted/folded on-chip loop as a light holder (optical buffer / delay memory) gated by a HoldGate-style release, tied to PN-9A prism-out / reverse-prism-in edge. Known prior art to compare: ring resonators, fiber loop buffers, magneto-optic isolators, stopped light in doped crystals. No packet unless project names it.
