# PRIVATE FIRST-ORDER BENCHMARK: 4-MODALITY PHYSICAL TELEMETRY + BIDIRECTIONAL SQUARED-COUNT EXPONENT-JUMP SCALING (-)
Generated 2026-12-27 16:11:13 PT. STRICTLY PRIVATE (mode 600). First-order modeled pointers, NOT silicon-measured. NO 100.000% claim.

## 1. Per-Modality Physical Telemetry (Speed, Single-Modality Coverage, Blind Spots)
| Modality | Response Window | Worst / Mid / Best Catch (%) | Primary Coverage | Blind Spots |
|---|---|---|---|---|
| Heat / Thermal Integration | 1 ms - 2 s | 62.0% / 76.0% / 86.0% | Sustained hidden compute, unauthorized total bit-volume dissipation, thermal-dissipating implants, cooling/voltage drift | Sub-ms single-packet bursts, ultra-low-duty stealth exfiltration below ambient thermal noise floor (+/-0.15-0.5 C) |
| Energy-Frequency (Power-Rail / Switching Harmonic Spectrum) | 10 ns - 50 us | 74.0% / 85.0% / 93.0% | Wrong-sized bit bursts, unauthorized instruction mixes, clock/voltage anomalies, stuck-lane switching shifts | Purely passive optical fiber/crystal taps or attenuation that do not perturb electrical switching rails |
| EM Waves (Near-Field / RF Emission Spectrum) | 5 ns - 10 us | 68.0% / 81.0% / 90.0% | Spoofed hardware modules, rogue RF/wireless transmitters, unauthorized bus transitions, unshielded physical-layer anomalies | Heavily shielded enclosures or matched-impedance passive taps with negligible radiated near-field delta |
| Multi-Color / Multi-Wavelength WDM Laser & Optical Tap Telemetry | 0.5 ns - 50 ns | 78.0% / 89.0% / 95.5% | Optical fiber/crystal tapping, wrong-sized optical payloads, color-lane spoofing, per-wavelength OSNR/power/color-bin parity drift | Purely electrical on-die logic bugs or arithmetic corruption that do not alter optical lane power or wavelength parity |

## 2. False-Positive Control (Temp-Normalized + Signed-Kernel Archive Calibration)
- Uncalibrated single-modality FPR: worst 8.0%, middle 4.2%, best 2.5%
- Calibrated 4-modality corroborated FPR: worst 0.14%, middle 0.035%, best 0.008%

## 3. Updated Containment vs Bundle 10 Baseline (NO 100.000% Claim)
| Case | Overall | 4-Mod Overall | Overall Residual Cut | Write/Corrupt | 4-Mod Write/Corrupt | Write Residual Cut |
|---|---|---|---|---|---|---|
| worst | 99.8498% | 99.9043% | -36.3% | 99.8847% | 99.9323% | -41.3% |
| middle | 99.9489% | 99.9777% | -56.4% | 99.9597% | 99.9848% | -62.1% |
| best | 99.9869% | 99.9965% | -73.6% | 99.9889% | 99.9975% | -77.8% |

## 4. NCC Closed-Loop Runtime Reliability & Scheduler Impact
| Case | SDC / Stuck-Lane Catch | Wasted Training Cut | Thermal Throttle Loss Cut | Sustained Perf/Watt Lift | Failover |
|---|---|---|---|---|---|
| worst | 84.0% | -75.0% | -42.0% | +6.5% | 2 cycles |
| middle | 93.0% | -86.5% | -64.0% | +11.8% | 2 cycles |
| best | 97.5% | -94.0% | -81.0% | +18.4% | 2 cycles |

## 5. Bidirectional Power-of-2 / Squared-Count Exponent-Jump Scaling + HoldGate Alignment
| Target Jump | Decimal Order | Linear Steps | Coarse 2^10 Steps | Repeated-Squaring Ops | Step Reduction vs Linear |
|---|---|---|---|---|---|
| 2^(+/-10) | ~10^(+/-3.0) | 10 | 1 | 4 | 2.5x |
| 2^(+/-32) | ~10^(+/-9.6) | 32 | 5 | 5 | 6.4x |
| 2^(+/-64) | ~10^(+/-19.3) | 64 | 8 | 6 | 10.67x |
| 2^(+/-256) | ~10^(+/-77.1) | 256 | 27 | 8 | 32.0x |
| 2^(+/-1024) | ~10^(+/-308.3) | 1024 | 104 | 10 | 102.4x |

- Numerical check (5000 trials, HoldGate guard span=64b): Multiplication exact=100.0%; Cross-scale addition within 64b guard span (3824 trials) exact=100.0%; beyond 64b span (1176 trials) requires multi-word residual bucket or bounded sticky-bit rounding.

## 6. Honest Residual Gaps
- Ultra-low-duty stealth hardware implants operating below thermal/EM/power sensor SNR
- Authorized insider readouts whose bit-volume and kernel signature match signed archive profiles
- Calibration-library poisoning or un-updated baselines after legitimate firmware/kernel upgrades
- Cross-scale additions with |e_a - e_b| > HoldGate guard-bucket width require multi-word residual storage or bounded sticky-bit rounding