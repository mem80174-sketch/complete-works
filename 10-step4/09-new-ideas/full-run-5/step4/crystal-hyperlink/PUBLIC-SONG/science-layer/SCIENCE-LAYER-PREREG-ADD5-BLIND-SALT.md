# SCIENCE-LAYER PREREG ADDENDUM 5: BLIND SALTING 

Credit: the project, with the AI assistant review (project-tooling). Committed BEFORE the salted data were analyzed.

- Precedent: the LIGO/Virgo 2010 blind hardware injection ("Big Dog", GW100916), revealed only after the analysis was complete.
- `digital-twins/blind_salt.py salt` injected 0-3 fake what-if signals per session (20 sessions x 8 rigs) at random rigs and eps (0.5-5 x twin MDE). The sealed key `salt-key/SALT-KEY.json` (mode 600) has sha256 **1e7ff89366da87474f1034d8d8e99f2ac887d1c5e9b8cd9eb243fee6546bb8e6**.
- The analysis (`analyze`) runs the frozen per-rig tests (alpha 0.0125 per rig, plus family-corrected alpha 0.0125/8) without the key. Only then does `unseal` report recovery rate, false-positive rate and eps recovery accuracy.
- The same procedure applies to the real bench: a second person salts real data streams through the calibration speaker, and the key hash goes into a new addendum before analysis.
