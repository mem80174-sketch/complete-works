# OBSERVER COUNT AND TOPOLOGY, AND THE LEARNING LAYER ON ALL INVENTIONS (step 4b), 2026-11-20 09:05 (America/Los_Angeles)

project: .: .: "Apply to all inventions including [the private run]". HONEST LIMITS: stand-in plants and traffic (A); every coefficient is assumed. 'Static' = tuned at the factory then conditions drift; 'learned' = N parallel observers / probes per pass over 8 passes. A learning layer helps only where there is something to tune that drifts or varies; where it does not, the report says so.

## 1. How many observers (Syldrun content observers, real text, inert synthetic attacks)

Topologies: CLONES (same type, different data), DIVERSE (bigram / local-trigram / word-pair / length-entropy types cycled), HIERARCHY (one main + specialised sub observers). Modes: SHARDED (traffic split, accepted lines shared through central storage), QUORUM (every observer judges every line, learned by all only on majority agreement), REPLICATED (everyone reads everything, no sharing). 6 learning passes; threshold from benign calibration at 2% FPR (max of observer scores).

**worst** (final-pass catch at fixed 2% calibration; false alarms; mean miss-overlap between observers; compute relative to 1 observer)

| Topology | Mode | N | catch pass 0 | catch pass 6 | false alarms | miss-overlap | passes to 90% of gain | wall-clock lines (sum) | compute x |
|---|---|---|---|---|---|---|---|---|---|
| clones | sharded | 1 | 37% | 37% | 4.2% | 1.00 | no gain | 1,524 | 1.0 |
| clones | sharded | 3 | 37% | 35% | 3.8% | 0.96 | no gain | 508 | 1.2 |
| clones | sharded | 10 | 37% | 36% | 3.2% | 0.99 | no gain | 152 | 1.7 |
| clones | sharded | 20 | 37% | 36% | 3.0% | 0.99 | no gain | 76 | 2.6 |
| clones | quorum | 1 | 37% | 38% | 4.4% | 1.00 | 3 | 1,524 | 1.0 |
| clones | quorum | 3 | 37% | 36% | 3.4% | 0.98 | no gain | 1,524 | 3.0 |
| clones | quorum | 10 | 37% | 36% | 3.8% | 0.98 | no gain | 1,524 | 10.0 |
| clones | quorum | 20 | 37% | 37% | 3.4% | 0.99 | no gain | 1,524 | 20.0 |
| clones | replicated | 1 | 37% | 37% | 4.2% | 1.00 | no gain | 1,524 | 1.0 |
| clones | replicated | 3 | 37% | 37% | 3.4% | 0.97 | no gain | 1,524 | 3.0 |
| clones | replicated | 10 | 37% | 36% | 3.8% | 0.98 | no gain | 1,524 | 10.0 |
| clones | replicated | 20 | 37% | 37% | 3.8% | 0.98 | no gain | 1,524 | 20.0 |
| diverse | sharded | 1 | 37% | 37% | 4.2% | 1.00 | no gain | 1,524 | 1.0 |
| diverse | sharded | 3 | 35% | 31% | 2.6% | 0.77 | no gain | 508 | 1.2 |
| diverse | sharded | 10 | 35% | 31% | 4.2% | 0.81 | no gain | 152 | 1.8 |
| diverse | sharded | 20 | 35% | 31% | 4.2% | 0.83 | no gain | 76 | 2.7 |
| diverse | quorum | 1 | 37% | 38% | 4.4% | 1.00 | 3 | 1,524 | 1.0 |
| diverse | quorum | 3 | 35% | 31% | 4.4% | 0.76 | no gain | 1,524 | 3.0 |
| diverse | quorum | 10 | 35% | 32% | 3.6% | 0.83 | no gain | 1,524 | 10.0 |
| diverse | quorum | 20 | 35% | 32% | 4.0% | 0.84 | no gain | 1,524 | 20.0 |
| diverse | replicated | 1 | 37% | 37% | 4.2% | 1.00 | no gain | 1,524 | 1.0 |
| diverse | replicated | 3 | 35% | 37% | 4.2% | 0.73 | 3 | 1,524 | 3.0 |
| diverse | replicated | 10 | 35% | 36% | 3.6% | 0.80 | 5 | 1,524 | 10.0 |
| diverse | replicated | 20 | 35% | 35% | 3.6% | 0.82 | no gain | 1,524 | 20.0 |
| hierarchy | sharded | 1 | 37% | 37% | 4.2% | 1.00 | no gain | 1,524 | 1.0 |
| hierarchy | sharded | 3 | 35% | 31% | 2.6% | 0.77 | no gain | 508 | 1.2 |
| hierarchy | sharded | 10 | 34% | 31% | 3.8% | 0.82 | no gain | 152 | 1.8 |
| hierarchy | sharded | 20 | 34% | 31% | 3.8% | 0.82 | no gain | 76 | 2.7 |
| hierarchy | quorum | 1 | 37% | 38% | 4.4% | 1.00 | 3 | 1,524 | 1.0 |
| hierarchy | quorum | 3 | 35% | 31% | 4.4% | 0.76 | no gain | 1,524 | 3.0 |
| hierarchy | quorum | 10 | 34% | 31% | 3.8% | 0.82 | no gain | 1,524 | 10.0 |
| hierarchy | quorum | 20 | 34% | 31% | 3.8% | 0.82 | no gain | 1,524 | 20.0 |
| hierarchy | replicated | 1 | 37% | 37% | 4.2% | 1.00 | no gain | 1,524 | 1.0 |
| hierarchy | replicated | 3 | 35% | 37% | 4.2% | 0.73 | 3 | 1,524 | 3.0 |
| hierarchy | replicated | 10 | 34% | 36% | 4.0% | 0.81 | 5 | 1,524 | 10.0 |
| hierarchy | replicated | 20 | 34% | 36% | 4.0% | 0.82 | 5 | 1,524 | 20.0 |

**mid** (final-pass catch at fixed 2% calibration; false alarms; mean miss-overlap between observers; compute relative to 1 observer)

| Topology | Mode | N | catch pass 0 | catch pass 6 | false alarms | miss-overlap | passes to 90% of gain | wall-clock lines (sum) | compute x |
|---|---|---|---|---|---|---|---|---|---|
| clones | sharded | 1 | 51% | 50% | 3.4% | 1.00 | no gain | 1,512 | 1.0 |
| clones | sharded | 3 | 50% | 50% | 4.0% | 0.98 | no gain | 504 | 1.2 |
| clones | sharded | 10 | 49% | 50% | 4.0% | 0.98 | 1 | 151 | 1.7 |
| clones | sharded | 20 | 49% | 50% | 4.2% | 0.98 | 1 | 76 | 2.5 |
| clones | quorum | 1 | 51% | 50% | 3.8% | 1.00 | no gain | 1,512 | 1.0 |
| clones | quorum | 3 | 50% | 49% | 3.4% | 0.97 | no gain | 1,512 | 3.0 |
| clones | quorum | 10 | 49% | 48% | 3.4% | 0.98 | no gain | 1,512 | 10.0 |
| clones | quorum | 20 | 49% | 48% | 3.4% | 0.98 | no gain | 1,512 | 20.0 |
| clones | replicated | 1 | 51% | 50% | 3.4% | 1.00 | no gain | 1,512 | 1.0 |
| clones | replicated | 3 | 50% | 48% | 3.4% | 0.98 | no gain | 1,512 | 3.0 |
| clones | replicated | 10 | 49% | 48% | 3.8% | 0.99 | no gain | 1,512 | 10.0 |
| clones | replicated | 20 | 49% | 48% | 3.4% | 0.98 | no gain | 1,512 | 20.0 |
| diverse | sharded | 1 | 51% | 50% | 3.4% | 1.00 | no gain | 1,512 | 1.0 |
| diverse | sharded | 3 | 46% | 37% | 3.0% | 0.70 | no gain | 504 | 1.2 |
| diverse | sharded | 10 | 47% | 41% | 3.4% | 0.75 | no gain | 151 | 1.8 |
| diverse | sharded | 20 | 47% | 41% | 3.6% | 0.77 | no gain | 76 | 2.7 |
| diverse | quorum | 1 | 51% | 50% | 3.8% | 1.00 | no gain | 1,512 | 1.0 |
| diverse | quorum | 3 | 46% | 48% | 4.2% | 0.61 | 1 | 1,512 | 3.0 |
| diverse | quorum | 10 | 47% | 49% | 3.6% | 0.71 | 4 | 1,512 | 10.0 |
| diverse | quorum | 20 | 47% | 49% | 4.0% | 0.74 | 5 | 1,512 | 20.0 |
| diverse | replicated | 1 | 51% | 50% | 3.4% | 1.00 | no gain | 1,512 | 1.0 |
| diverse | replicated | 3 | 46% | 50% | 3.4% | 0.62 | 1 | 1,512 | 3.0 |
| diverse | replicated | 10 | 47% | 47% | 2.8% | 0.71 | no gain | 1,512 | 10.0 |
| diverse | replicated | 20 | 47% | 48% | 3.0% | 0.74 | 1 | 1,512 | 20.0 |
| hierarchy | sharded | 1 | 51% | 50% | 3.4% | 1.00 | no gain | 1,512 | 1.0 |
| hierarchy | sharded | 3 | 46% | 37% | 3.0% | 0.70 | no gain | 504 | 1.2 |
| hierarchy | sharded | 10 | 45% | 41% | 4.0% | 0.75 | no gain | 151 | 1.8 |
| hierarchy | sharded | 20 | 45% | 41% | 3.4% | 0.77 | no gain | 76 | 2.6 |
| hierarchy | quorum | 1 | 51% | 50% | 3.8% | 1.00 | no gain | 1,512 | 1.0 |
| hierarchy | quorum | 3 | 46% | 48% | 4.2% | 0.61 | 1 | 1,512 | 3.0 |
| hierarchy | quorum | 10 | 45% | 42% | 3.4% | 0.75 | no gain | 1,512 | 10.0 |
| hierarchy | quorum | 20 | 45% | 42% | 3.0% | 0.76 | no gain | 1,512 | 20.0 |
| hierarchy | replicated | 1 | 51% | 50% | 3.4% | 1.00 | no gain | 1,512 | 1.0 |
| hierarchy | replicated | 3 | 46% | 50% | 3.4% | 0.62 | 1 | 1,512 | 3.0 |
| hierarchy | replicated | 10 | 45% | 47% | 3.2% | 0.74 | 1 | 1,512 | 10.0 |
| hierarchy | replicated | 20 | 45% | 47% | 3.2% | 0.76 | 1 | 1,512 | 20.0 |

**best** (final-pass catch at fixed 2% calibration; false alarms; mean miss-overlap between observers; compute relative to 1 observer)

| Topology | Mode | N | catch pass 0 | catch pass 6 | false alarms | miss-overlap | passes to 90% of gain | wall-clock lines (sum) | compute x |
|---|---|---|---|---|---|---|---|---|---|
| clones | sharded | 1 | 56% | 56% | 4.2% | 1.00 | no gain | 1,524 | 1.0 |
| clones | sharded | 3 | 56% | 55% | 4.0% | 1.00 | no gain | 508 | 1.2 |
| clones | sharded | 10 | 56% | 55% | 3.6% | 1.00 | no gain | 152 | 1.7 |
| clones | sharded | 20 | 55% | 55% | 4.0% | 0.99 | no gain | 76 | 2.5 |
| clones | quorum | 1 | 56% | 55% | 4.0% | 1.00 | no gain | 1,524 | 1.0 |
| clones | quorum | 3 | 56% | 54% | 3.0% | 0.97 | no gain | 1,524 | 3.0 |
| clones | quorum | 10 | 56% | 54% | 3.6% | 0.98 | no gain | 1,524 | 10.0 |
| clones | quorum | 20 | 55% | 54% | 3.8% | 0.98 | no gain | 1,524 | 20.0 |
| clones | replicated | 1 | 56% | 56% | 4.2% | 1.00 | no gain | 1,524 | 1.0 |
| clones | replicated | 3 | 56% | 54% | 3.6% | 0.90 | no gain | 1,524 | 3.0 |
| clones | replicated | 10 | 56% | 54% | 4.0% | 0.96 | no gain | 1,524 | 10.0 |
| clones | replicated | 20 | 55% | 54% | 3.6% | 0.96 | no gain | 1,524 | 20.0 |
| diverse | sharded | 1 | 56% | 56% | 4.2% | 1.00 | no gain | 1,524 | 1.0 |
| diverse | sharded | 3 | 54% | 43% | 2.6% | 0.73 | no gain | 508 | 1.2 |
| diverse | sharded | 10 | 53% | 48% | 3.6% | 0.74 | no gain | 152 | 1.8 |
| diverse | sharded | 20 | 53% | 48% | 3.6% | 0.75 | no gain | 76 | 2.6 |
| diverse | quorum | 1 | 56% | 55% | 4.0% | 1.00 | no gain | 1,524 | 1.0 |
| diverse | quorum | 3 | 54% | 48% | 4.0% | 0.67 | no gain | 1,524 | 3.0 |
| diverse | quorum | 10 | 53% | 48% | 3.6% | 0.75 | no gain | 1,524 | 10.0 |
| diverse | quorum | 20 | 53% | 48% | 4.2% | 0.77 | no gain | 1,524 | 20.0 |
| diverse | replicated | 1 | 56% | 56% | 4.2% | 1.00 | no gain | 1,524 | 1.0 |
| diverse | replicated | 3 | 54% | 55% | 3.4% | 0.60 | 1 | 1,524 | 3.0 |
| diverse | replicated | 10 | 53% | 54% | 3.2% | 0.69 | no gain | 1,524 | 10.0 |
| diverse | replicated | 20 | 53% | 54% | 3.4% | 0.72 | 1 | 1,524 | 20.0 |
| hierarchy | sharded | 1 | 56% | 56% | 4.2% | 1.00 | no gain | 1,524 | 1.0 |
| hierarchy | sharded | 3 | 54% | 43% | 2.6% | 0.73 | no gain | 508 | 1.2 |
| hierarchy | sharded | 10 | 52% | 48% | 3.4% | 0.74 | no gain | 152 | 1.8 |
| hierarchy | sharded | 20 | 52% | 47% | 3.8% | 0.75 | no gain | 76 | 2.6 |
| hierarchy | quorum | 1 | 56% | 55% | 4.0% | 1.00 | no gain | 1,524 | 1.0 |
| hierarchy | quorum | 3 | 54% | 48% | 4.0% | 0.67 | no gain | 1,524 | 3.0 |
| hierarchy | quorum | 10 | 52% | 48% | 2.8% | 0.75 | no gain | 1,524 | 10.0 |
| hierarchy | quorum | 20 | 52% | 48% | 2.8% | 0.75 | no gain | 1,524 | 20.0 |
| hierarchy | replicated | 1 | 56% | 56% | 4.2% | 1.00 | no gain | 1,524 | 1.0 |
| hierarchy | replicated | 3 | 54% | 55% | 3.4% | 0.60 | 1 | 1,524 | 3.0 |
| hierarchy | replicated | 10 | 52% | 54% | 3.2% | 0.72 | 1 | 1,524 | 10.0 |
| hierarchy | replicated | 20 | 52% | 54% | 3.2% | 0.73 | 1 | 1,524 | 20.0 |

### Best observer count and topology per tier (mid case; most catch at <= 4% false alarms within the compute cap)

| Tier | compute cap (x of 1 observer) | Best choice | catch | false alarms |
|---|---|---|---|---|
| lite | 1.2 | 1 observer(s), clones, sharded | 50% | 3.4% |
| budget | 2 | 1 observer(s), clones, sharded | 50% | 3.4% |
| good | 4 | 1 observer(s), clones, sharded | 50% | 3.4% |
| better | 10 | 1 observer(s), clones, sharded | 50% | 3.4% |
| best / max | 30 | 1 observer(s), clones, sharded | 50% | 3.4% |

**Findings (honest).**
- More observers did NOT raise catch in this model: the single main observer is as good as any group at about the same false alarms, and the learning passes themselves gave no gain or a small loss (the lines an observer learns include mimic attacks, the same finding as the earlier learning test).
- **Clones are redundant** (miss-overlap 0.97-1.0) so extra copies only add cost. **Different observer types behave differently**: miss-overlap 0.6-0.77, far below the 0.95 found for diverse brains, so the observers do see different things; but combining them by max or mean raises the benign maximum as much as it raises catch, so the gain does not show at a fixed false-alarm budget. A trained combiner would be the missing piece, and it needs labels, which the never-cheat rule forbids for threshold setting.
- **Quorum admission is what extra observers are good for:** it stops learning from poisoned lines (catch stays at about its starting level instead of dropping 10-13 points as in sharded diverse mode), at N x compute.
- **Learning faster:** sharded mode gives N times fewer lines per observer per pass (wall-clock), at about the same total compute, but since the learning itself gives no gain here, 'faster' has nothing to speed up. Where learning does pay (below), more observers help with diminishing returns.

## 2. The learning layer on every invention 

Which inventions have something a learning layer can tune, and which do not:

| Invention / area | Learning layer meaningful? | What it learns |
|---|---|---|
| Optical memory / HBM / prism, TwinPath, HoldGate | yes | which items get the short path or fast tier (popularity routing); bandwidth boost vs thermal headroom |
| CPU / core, GPU, racks, base board, power delivery | yes | boost and slow-down points against temperature; idle routing |
| Qubits / quantum compute, sensors | yes | drift rate, so the recalibration interval; more observers = more measurement channels |
| Rocket engine, throat, nozzle, counter-agent timing, reentry guidance | partly | throttle / burst timing against wall temperature and sensors; the geometry itself is fixed |
| PPA-1..6 (service vehicle, pykrete ice modules, hulls) | partly | cold-store dispatch and thermal management; passive hull shapes do not learn |
| Materials as materials (pastes, aerogel, films, BAs spreaders), insulation, radiator film | **no** | passive; nothing to tune at run time. The learning layer applies to their manufacturing process (private catalog) |
| Nature-shape stacking, curved / angled, rigid / non-rigid | **no** (design-time) | fixed geometry; a design-time optimiser is the swarm / cross sweeps already done |
| Syldrun and all brains | yes | the observer learning above |

### 2a. Boost / slow-down points learned against temperature (speed, bits per joule, heat), static factory tuning vs learned (N = 3 observers, 8 passes) vs always-boost

**worst**

| Plant | speed static / learned / always-boost (work served) | energy per work static / learned | peak temperature static / learned (1.0 = limit) | limit violations static / learned / always-boost |
|---|---|---|---|---|
| CPU / core | 0.852 / 0.919 / 0.809 | 0.971 / 0.984 | 1.00 / 0.97 | 12.3% / 2.2% / 25.8% |
| GPU | 0.827 / 0.912 / 0.783 | 0.980 / 0.992 | 1.01 / 0.97 | 18.3% / 5.6% / 32.1% |
| rack / base board / power delivery | 0.927 / 0.927 / 0.919 | 1.009 / 1.020 | 1.00 / 0.88 | 4.2% / 8.5% / 9.0% |
| optical memory / HBM / prism (bandwidth boost) | 0.926 / 0.960 / 0.926 | 1.016 / 1.018 | 1.01 / 0.91 | 12.9% / 9.3% / 12.9% |
| rocket engine / throat (throttle vs wall temperature) | 0.771 / 0.824 / 0.772 | 0.987 / 0.987 | 1.03 / 0.94 | 22.1% / 10.7% / 22.9% |
| PPA cold-store / service vehicle thermal management | 0.942 / 0.944 / 0.968 | 1.006 / 1.010 | 0.93 / 0.81 | 0.0% / 0.0% / 0.0% |
| reentry vehicle thermal margin (guidance) | 0.785 / 0.858 / 0.775 | 0.919 / 0.929 | 1.03 / 0.95 | 23.1% / 7.4% / 29.0% |

**mid**

| Plant | speed static / learned / always-boost (work served) | energy per work static / learned | peak temperature static / learned (1.0 = limit) | limit violations static / learned / always-boost |
|---|---|---|---|---|
| CPU / core | 0.922 / 0.949 / 0.872 | 0.977 / 1.002 | 1.00 / 0.98 | 2.9% / 2.9% / 18.8% |
| GPU | 0.911 / 0.957 / 0.860 | 0.985 / 0.999 | 1.00 / 0.99 | 6.7% / 1.0% / 22.9% |
| rack / base board / power delivery | 0.975 / 0.978 / 0.977 | 1.007 / 1.013 | 0.98 / 0.91 | 0.0% / 2.2% / 2.3% |
| optical memory / HBM / prism (bandwidth boost) | 0.990 / 1.004 / 0.990 | 1.021 / 1.023 | 1.01 / 0.94 | 6.2% / 4.9% / 6.2% |
| rocket engine / throat (throttle vs wall temperature) | 0.838 / 0.872 / 0.838 | 0.991 / 0.993 | 1.01 / 0.98 | 13.3% / 8.7% / 14.2% |
| PPA cold-store / service vehicle thermal management | 0.965 / 0.968 / 0.968 | 1.009 / 1.009 | 0.86 / 0.79 | 0.0% / 0.0% / 0.0% |
| reentry vehicle thermal margin (guidance) | 0.852 / 0.902 / 0.842 | 0.941 / 0.947 | 1.02 / 0.98 | 13.3% / 3.3% / 20.0% |

**best**

| Plant | speed static / learned / always-boost (work served) | energy per work static / learned | peak temperature static / learned (1.0 = limit) | limit violations static / learned / always-boost |
|---|---|---|---|---|
| CPU / core | 0.949 / 0.969 / 0.928 | 0.983 / 1.014 | 0.93 / 0.98 | 0.0% / 1.9% / 12.7% |
| GPU | 0.966 / 0.979 / 0.922 | 0.992 / 1.008 | 0.98 / 0.98 | 0.0% / 0.3% / 16.2% |
| rack / base board / power delivery | 0.997 / 0.997 / 0.997 | 1.011 / 1.011 | 0.93 / 0.90 | 0.0% / 0.0% / 0.0% |
| optical memory / HBM / prism (bandwidth boost) | 1.037 / 1.040 / 1.037 | 1.026 / 1.026 | 1.00 / 0.97 | 1.5% / 1.2% / 1.5% |
| rocket engine / throat (throttle vs wall temperature) | 0.901 / 0.909 / 0.895 | 0.990 / 0.990 | 1.00 / 0.98 | 2.7% / 0.0% / 7.1% |
| PPA cold-store / service vehicle thermal management | 0.968 / 0.968 / 0.968 | 1.009 / 1.009 | 0.77 / 0.74 | 0.0% / 0.0% / 0.0% |
| reentry vehicle thermal margin (guidance) | 0.912 / 0.930 / 0.891 | 0.958 / 0.972 | 1.00 / 1.00 | 4.8% / 4.5% / 13.5% |

Reading: gains are real but modest, mostly in speed (a few %) and fewer limit violations, with energy per work about unchanged; always-boost loses on violations. **Where learning did not beat static** (honest): see tests below (rack / base board mid and worst, CPU best), where the factory tuning was already near the best the plant allows.

### 2b. More observers, faster and better (CPU / core, mid case): speed vs passes

| Observers N | pass 1 | pass 2 | pass 4 | pass 8 |
|---|---|---|---|---|
| 1 | 0.953 | 0.968 | 0.898 | 0.878 |
| 2 | 0.958 | 0.969 | 0.934 | 0.908 |
| 3 | 0.973 | 0.899 | 0.877 | 0.949 |
| 5 | 0.963 | 0.942 | 0.910 | 0.912 |
| 10 | 0.915 | 0.931 | 0.914 | 0.946 |
| 20 | 0.910 | 0.915 | 0.938 | 0.945 |

### 2c. Popularity routing (memory, short-path assignment, fast tier): hit rate; energy per access; latency

| Case | static | learned N=1 | N=3 | N=10 | N=20 (pass 8) | ceiling (knows true popularity) | energy per access static / N=3 | latency static / N=3 |
|---|---|---|---|---|---|---|---|---|
| worst | 5% | 59% | 64% | 66% | 67% | 72% | 7.65 / 3.49 | 9.54 / 4.20 |
| mid | 19% | 62% | 66% | 69% | 68% | 72% | 6.65 / 3.36 | 8.26 / 4.04 |
| best | 12% | 62% | 68% | 71% | 71% | 72% | 7.16 / 3.23 | 8.92 / 3.87 |

Reading: this is where the learning layer pays most (popularity drifts, static allocation goes stale: hit rate 5-19% static vs 59-71% learned); more observers (samples) help with diminishing returns, N = 3 to 10 captures most of it.

### 2d. Recalibration interval (qubits, sensors): error and cost

| Case | static error / availability / cost | learned N=1 | learned N=3 | learned N=20 (pass 8) |
|---|---|---|---|---|
| worst | 2.21 / 62% / 5.52 | 1.60 / 39% / 4.12 | 1.37 / 39% / 3.45 | 1.27 / 39% / 3.17 |
| mid | 1.79 / 54% / 4.08 | 1.54 / 42% / 3.77 | 1.31 / 42% / 3.10 | 1.20 / 42% / 2.82 |
| best | 1.60 / 50% / 3.56 | 1.50 / 44% / 3.49 | 1.25 / 44% / 2.83 | 1.14 / 44% / 2.54 |

Reading: learning the drift rate shortens the interval (lower error, lower availability) and lowers total cost; more measurement channels cut the estimation error. Lower availability is the price, not a defect.

### 2e. Batch processes (run-to-run optimisation with N parallel chambers)

Process results for materials TS-M01–TS-M10 and the BAs growth process are in the private trade-secrets catalog only; a private-catalog item improved yield with learning, see the private file. Nothing method-level is stated here.

### 2f. Summary of what 'speed, bits and everything' translates to

Speed: boost points (a few % more work served). Bits per joule: hit rate and routing (energy per access falls with hit rate, latency too). Heat: slow-down points keep peak temperature under the limit with fewer violations. Availability and error: calibration interval. Yield: process learning. Passive materials and fixed shapes: nothing to learn at run time.

## 3. Tests

- PASS: thermal worst CPU / core: learned after 8 passes (N=3) at least as good as static
- PASS: thermal worst GPU: learned after 8 passes (N=3) at least as good as static
- FAIL (reported, not hidden): thermal worst rack / base board : learned after 8 passes (N=3) at least as good as static
- PASS: thermal worst optical memory / H: learned after 8 passes (N=3) at least as good as static
- PASS: thermal worst rocket engine / th: learned after 8 passes (N=3) at least as good as static
- PASS: thermal worst PPA cold-store / s: learned after 8 passes (N=3) at least as good as static
- PASS: thermal worst reentry vehicle th: learned after 8 passes (N=3) at least as good as static
- PASS: popularity worst: learned hit rate >= static
- PASS: popularity worst: oracle is the ceiling
- PASS: calibration worst: learned cost <= static cost (N=3, pass 8)
- PASS: process worst: learned yield >= static (N=3, pass 8)
- PASS: thermal mid CPU / core: learned after 8 passes (N=3) at least as good as static
- PASS: thermal mid GPU: learned after 8 passes (N=3) at least as good as static
- FAIL (reported, not hidden): thermal mid rack / base board : learned after 8 passes (N=3) at least as good as static
- PASS: thermal mid optical memory / H: learned after 8 passes (N=3) at least as good as static
- PASS: thermal mid rocket engine / th: learned after 8 passes (N=3) at least as good as static
- PASS: thermal mid PPA cold-store / s: learned after 8 passes (N=3) at least as good as static
- PASS: thermal mid reentry vehicle th: learned after 8 passes (N=3) at least as good as static
- PASS: popularity mid: learned hit rate >= static
- PASS: popularity mid: oracle is the ceiling
- PASS: calibration mid: learned cost <= static cost (N=3, pass 8)
- PASS: process mid: learned yield >= static (N=3, pass 8)
- FAIL (reported, not hidden): thermal best CPU / core: learned after 8 passes (N=3) at least as good as static
- PASS: thermal best GPU: learned after 8 passes (N=3) at least as good as static
- PASS: thermal best rack / base board : learned after 8 passes (N=3) at least as good as static
- PASS: thermal best optical memory / H: learned after 8 passes (N=3) at least as good as static
- PASS: thermal best rocket engine / th: learned after 8 passes (N=3) at least as good as static
- PASS: thermal best PPA cold-store / s: learned after 8 passes (N=3) at least as good as static
- PASS: thermal best reentry vehicle th: learned after 8 passes (N=3) at least as good as static
- PASS: popularity best: learned hit rate >= static
- PASS: popularity best: oracle is the ceiling
- PASS: calibration best: learned cost <= static cost (N=3, pass 8)
- PASS: process best: learned yield >= static (N=3, pass 8)