# Pass, addendum 18 

## 
A remark: "making science news". It is not an item. Nothing tonight is a discovery. Every search returned 0 survivors on simulated data, and the known-physics bounds hold.

##: full sweep of every branch
Files: SWEEP-ALL-.json and SWEEP-ALL-POINTS-.jsonl.

**What was swept**
- Tonight's branches: 26 branch families with 69 numeric settings.
- Step set applied to every setting:
  - additive ±7, ±0.7, ±0.07, ±0.007
  - ×/÷ 7, 0.7, 0.07, 0.007
  - negative (sign flip)
  - below zero (kept)
  - counter-current (on every one-at-a-time point)
- A 512-point Latin hypercube cross per branch.

**Result**
- 15,796 points × 4 channels = 63,184 trials.
- Global 5σ threshold: local z 6.82.
- Survivors: 0.
- Top near miss: z 4.78 (history-inputs branch). It is noise. Its full settings vector is recorded.

**Earlier items**
The earlier "everything period" sweep (SWEEP7-ODDITY-.json) covered the item pool with the same step set:
- 2,814 items and 4,595 components
- 25,104 points
- 0 survivors
- 38 known-physics hits

**Non-physical values**
Negative or zero sizes, masses, counts and concentrations are kept, flagged, and read as reversed or anti (the negatives).

##: double helix
Files: DOUBLE-HELIX-.json and DOUBLE-HELIX-POINTS-.jsonl.

**Recorded as the**
- A DOUBLE helix: two intertwined paths on one axis that never meet.
- One strand normal, one reversed.
- Analogs: DNA (antiparallel strands) and the Chambord staircase (the attribution to Leonardo is tradition only).

**Still the-OPEN:** pitch, radius, and strand spacing.

**Relay base values** (taken from existing settings; these are not the words)
- Radius 5 cm.
- Pitch 5.82 cm.
- Strands half a turn apart.

**Sweep**
- Full step set on each dimension.
- Both handedness options × N/S × matched/flipped.
- Full R × P × s cross.
- 6,696 points; 26,784 trials; z threshold 6.70; 0 survivors.
- The strands never meet at any point in the sweep.

**Known physics**
- Opposite currents in the two strands make a counter-wound (bifilar) coil, so the axial fields cancel.
- The strand-length resonance is about c divided by the length of one turn. At 5 cm radius that is about 0.95 GHz.
- 5.82 MHz would need a radius of about 8.2 m. That is outside the sweep: the largest radius, 7.1 m (÷0.007), gives 6.7 MHz.
- None of the 5.82 MHz, 7.83 Hz or 528 Hz lines are hit within 1%.
