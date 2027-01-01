# Pass, addendum 20 

## 
A remark about thinking things up that "real dudes came up with." Not an item. Nothing tonight is a discovery.

##: hex lock weave = meta-mat hex weave (the, not a card)
Files: HEX-WEAVE-.json, HEX-WEAVE-POINTS-.jsonl.

Recorded as the: the hex lock weave is the meta-mat hex weave, a metamaterial woven in a hex pattern that locks or interlocks. This resolves the open item from (log ~13878).

Geometry, lock style and materials come from the earlier words (hex, hollow hex, comb, lattice, interlocking layers, meteorite interlock). Pitch starts at a relay choice of 5.82 cm (not a number provided) and is run through the full step set.

Wired into the hyperid vortex pressure container (as the wall/liner), the 5.82 branch, and tonight's hidden-sector branches.

Sweep: 26,432 points, 105,728 trials, z threshold 6.89, 0 survivors. No cell hits 5.82 MHz, 7.83 Hz or 528 Hz within 5%. A 5.82 MHz cell would need a pitch of about 25 m, which this sweep does not reach (largest pitch 8.31 m).

Removed from the card-eligible list.

##: NOISE (bury or expose)
Use NOISE--r2.json. The r1 file is kept; it wrongly compared a periodogram power ratio (12.3) to a Gaussian z threshold (6.5).

- **Nothing discarded.** Every residual is kept for the shadow map.
- **Closest point (z 4.78):** history-inputs, force channel, block 0.14 t, magnet 7.14 T, counter-current on. Its 3 neighbours average |z| 1.10. It is an isolated noise tail, not a cluster.
- **Timing windows and periodogram:** no window mean is large. The periodogram peak (power/mean 12.3) has global p 0.035, below the 5-sigma threshold of 23.4. 0 survivors.
- **Stochastic resonance (PUBLIC: Benzi 1981, Gammaitoni 1998):** detectability of a weak subthreshold drive does rise at a finite noise level (best step +0.07, sigma 1.07). That is the known effect, not a hidden-sector detection.
- **Anti-frequency / anti-light (PUBLIC: Lueg / ANC; optical dark port):** phase-inverted cancellation removes a deterministic line down to shot noise. In-phase boosts it. Neither changes Poisson signals.
- **Bury vs expose:** bury helps recoil, qubit and nu-e branches (muons drop). Expose helps emission-as-signal, moonlight and timing-window branches. Neither is always better.

## /: SHADOW MAP
Files: SHADOW-MAP-.json, SHADOW-MAP-RESIDUALS-.jsonl (every residual kept).

PUBLIC precedents: Neptune from Uranus's residuals; the neutrino from missing beta-decay energy (Pauli 1930); dark matter from rotation curves.

- 15,796 points, 63,184 residuals, all kept.
- 325 cross-branch pairs plus window-class and hemisphere tests, 342 trials, z threshold 6.03, 0 survivors.
- Closest outline: 7-step core with the shadow-family/helix branch, cosine 0.91, z 4.10 (below threshold).

## /: puzzle gap (negative space)
File: PUZZLE-GAP-.json.

Every listed known-physics piece is placed first and subtracted (flux 1/r², day/night, SM rates, tides, moonlight, Earth-rotation spin term, Le Sage budget, the per-setting twin, anti-line cancellation, SR method curve, muon/radiogenic backgrounds, Zeeman/Stark/Casimir/FSS, Kolmogorov -5/3).

**Shape of the leftover, even though it is not significant:**
- A shallow, broad dent, not a sharp missing piece.
- The three branches with the largest mean leftover (all still << 1 sigma of a mean) are night/Moon, capsule core, and the 7-step core. Night/Moon leans slightly negative in every channel (~ -0.1 to -0.01).
- The single deepest point is still the history-inputs force point (z 4.78), isolated.
- Step classes and counter-current are flat (mean |z| 1.42 to 1.51).
- The timing window with the largest class-mean leftover is the Dec 21 solstice night (low-E nu-flux mean 0.30 on 14 hours). Still a fraction of a sigma.
- Sign patterns sit near 50/50. The outline does not favor one hand, one window, or one hidden-sector branch.

0 survivors (threshold z 5.67). The "unseen" region is consistent with empty.
