# DIGITAL TWINS (open code)

Credit: the project, with the AI assistant review (project-tooling).

**A digital twin validates sensitivity and the analysis pipeline. It cannot prove new physics.** Every extra term is HYPOTHETICAL and has a coupling dial eps (0 = standard physics).

## Run
```
python -m venv venv && . venv/bin/activate && pip install -r requirements.txt
python twins.py --twin all --mc 20 --seed 4460     # about 2-3 minutes; writes twin-results/
python twins.py --twin dark_port --eps 0.001       # one twin, your own injected eps
python quantum_layer.py                            # quantum floors and controls (twin only)
```
Pinned dependencies are in `requirements.txt` (tested with Python 3.13.5). Default seed 4460. Monte Carlo seeds are derived from it, so a rerun reproduces the numbers.

## What each twin contains
Known physics, a realistic noise model (thermal, ADC/camera, vibration, air drafts, run-to-run drift), the same analysis statistic the real bench uses (Welch t on run means, or a one-sample t on per-run estimates; dark port: per-segment nuisance fit plus a matched filter with a calibration pattern that must be recovered), eps-dial injection, a null example, an injected example, a power curve and the minimum detectable eps at 80% power with 10 runs per arm and alpha 0.0125.

## Current floors (seed 4460, 20 Monte Carlo trials per eps)
| twin | tier | min detectable eps | false-alarm rate at eps=0 | existing limits |
|---|---|---|---|---|
| oil_lever | 1 | 0.0353 | 0.05 | No published limit on a still-point-only damping term (unknown). Standard viscometry of PDMS agrees with table |
| smoke_piv | 1 | 0.0533 | 0.00 | No published limit (unknown). Standard streaming theory (Rayleigh/Eckart) predicts dependence on time-averaged |
| dark_port | 1 | 0.000353 | 0.00 | Generic term; no specific published limit (unknown). The point of this twin is the dark-vs-bright sensitivity  |
| orientation_flip | 1 | 0.0173 | 0.00 | A composition-independent extra force along g is just a change of the droplet's effective weight; Eot-Wash tor |
| thermal_floor | 1 | 0.286 | 0.00 | FDT holds to high precision in passive equilibrium systems (optical-tweezer calibrations use it routinely; Ber |
| echo_box | 2 | 0.1 | 0.00 | Linear acoustics is reciprocal; no published limit on this parameterization (unknown). |
| node_trap | 2 | 7.5e-07 | 0.00 | Unknown as a specific term; it acts like an anomalous imaginary magnetic susceptibility of PDMS, and liquid su |
| holo_hitmap | 2 | 0.126 | 0.00 | No published limit (unknown). |

Dark port vs bright port: 7.6 dB gain on this grid. Leak drift caps it below the null depth.

See `BENCH-CHALLENGE.md` to build the real rig and try to beat these floors.

## More twin tools
`python quantum_layer.py` (floors, CHSH control, Sun templates, signaling dial, double null, ABBA) | `python leak_ledger.py` | `python whatif_classifier.py` | `python sidereal.py` | `python rig_network.py` | `python blind_salt.py salt|analyze|unseal` | `python lockin_dummy.py` | `python material_swap.py`
