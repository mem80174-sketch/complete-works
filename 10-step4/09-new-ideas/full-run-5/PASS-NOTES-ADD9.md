# Pass, addendum 9 

##: two-level branch
Log line 14024. The word "neurtons" most likely means neutrinos.

### (a) Micro level
- **Baseline.** Atomic ground states are stationary and need no driver.
- **Interaction rates.**
  - A solar neutrino hits a given electron about once per 5e25 years.
  - It hits a heavy nucleus (CEvNS) about once per 5e20 years.
- **Clock bound.** Optical clocks see no annual change. Solar neutrino flux swings 6.7% over the year, so any coupling to that flux is below 1.5e-16 per 100% flux change.
- **Night flux.** Earth absorbs only about 7e-10 of the flux at night, so night flux equals day flux.
- **The stack.** One metre of lead changes the flux by about 7e-17.

### (b) Outer pathway
- Kept separate from (a).
- Covered by the existing pathway, shelled-vacuum, mist, rejection and orbit-scan modules.

##: the driver is optional
The micro level is reframed as an optional add-on coupling, eps, on top of self-sustaining ground states. File: TWO-LEVEL--r2.json.

**Today's bounds on eps:**
- Clocks: below 1.5e-16.
- Hydrogen 1S-2S: below 6e-14.
- Decay rates: below 1.5e-4.

**Can any setting amplify it? (known physics)**
- Resonance: no. The flux is incoherent.
- Density: no. The per-atom effect does not change.
- Anti-phase: no. It only lowers readout noise.
- Orbital window: x1.067 at most.
- Granite bait: x1.001 at most.

**Search across settings**
- 1,920 combinations tested: resonance × density × anti-phase × orbit × stone × sign × temperature.
- Each combination needs local z 6.3 to pass the look-elsewhere correction.
- Survivors: 0, on simulated data with no add-on.
- With day-averaged clocks at 1e-18, a combination would have to switch on a shift of at least 6.3e-18 to be seen.

**File note:** the r1 file is kept. Its day/night field was a placeholder number and is superseded by r2.
