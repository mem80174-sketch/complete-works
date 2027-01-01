CONFIDENTIAL - TRADE SECRET OF the project

# NUCLEAR: LEARNING / OBSERVER LAYER (PRIVATE, CONCEPTUAL ONLY), 2026-11-20 09:05 (America/Los_Angeles)

project: "Apply to all inventions including [the private run]". Stays only in 06-nuclear/nuclear-private. Balance of plant only: heat-to-power turn-down, thermal-store dispatch, heat-rejection margin, predictive monitoring. **Flagged for the lawyer and not modelled:** reactor core and its control, safety and protection systems (a learning layer must never sit in a safety function), fuel, criticality, weapons-relevant items. HONEST LIMITS: stand-in plants and traffic (A); every coefficient is assumed. 'Static' = tuned at the factory then conditions drift; 'learned' = N parallel observers / probes per pass over 8 passes. A learning layer helps only where there is something to tune that drifts or varies; where it does not, the report says so.

| Case | speed static / learned (N=3, 8 passes) | energy per work static / learned | peak temperature static / learned | violations |
|---|---|---|---|---|
| worst | 0.917 / 0.913 | 1.021 / 1.022 | 0.89 / 0.76 | 0.0% / 0.0% |
| mid | 0.924 / 0.924 | 1.019 / 1.019 | 0.79 / 0.72 | 0.0% / 0.0% |
| best | 0.924 / 0.924 | 1.019 / 1.019 | 0.70 / 0.68 | 0.0% / 0.0% |

Reading: the plant's thermal time constant is long and the model has no limit pressure, so the learning layer finds nothing to gain (no change in speed or energy; the plant just runs a little cooler). Honest result: for balance of plant, a learning layer is meaningful for dispatch and monitoring, not for tuning this conceptual plant. Observer count does not matter here.

Fibre sensing (the N3 idea) is the natural observer-learning application: anomaly baselines learned from the sensor stream, with the same Syldrun observer findings (learning gives no measured gain with the current guard; quorum protects against poisoning). Not modelled further.
