# SCIENCE-LAYER PREREG ADDENDUM 6: lock-in format, dummy rig, material swap, sidereal and network rules 

Frozen before any bench data exist. Hypotheses unchanged: primary P-DARK; secondaries KICK-VS-HISS, ORIENTATION, SONG-LOCKED STREAMING (still 3).

1. **Run format.** Every stimulus runs as a 13.0 s ON/OFF square lock-in (6.5 s on, 6.5 s off), at least 1920 s per condition. The estimate is the demodulated amplitude from a least-squares fit with offset and linear drift. A 31-chip m-sequence (1 s chips, polynomial x^5+x^3+1) is run once per session as a robustness check. If the two disagree by more than 3 combined sigma, the session is flagged for an environmental line and not used for claims.
2. **Dummy rig.** An undriven, co-located twin tray is recorded in every session. The analysis subtracts the dummy channel with a gain fitted on OFF half-cycles only. Crosstalk kappa is measured at the start of each session (drive on, dummy tray empty of droplets) and the estimate is divided by (1 - kappa). Both raw and dummy-subtracted results are reported.
3. **Material swap.** Exploratory. Report the per-material conventional fit (Faraday threshold, Gor'kov sag ratio) and the composition eta with its error. No claim is made at |eta| > 0 unless it exceeds 5 sigma in two bead pairs AND survives re-weighing and re-sizing of the beads; even then it is reported as a systematic until replicated.
4. **Sidereal.** No sidereal claim from less than 183 days of data. A sidereal amplitude must exceed the anti-sidereal control by 5 sigma (Farley & Storey).
5. **Network.** Network claims need at least 3 rigs in coincidence, a consistent direction-of-arrival fit, and a global threshold that includes direction and time trials (twin: z = 4.75 for 1e4 trials). Locations are rounded to 1 deg.
