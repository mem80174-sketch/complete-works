# Syldrun CUDA Dedicated Step 4 Hybrid-Upgrade Results (Open Tier)

Status: Internal engineering and IP strategy analysis. Nothing filed, signed, paid, published, or uploaded.
Strict Vault Boundary: Open outward-facing architecture ONLY. Deep sealed Syldrun CUDA and security internals remain strictly inside 04-trade-secrets/trade-secrets-private.

## 1. Full Two-Way Re-Combine Summary
- Total open items combined: 723 (717 base open items + 6 open Syldrun CUDA architecture items)
- Total two-way pairs evaluated: 261003 (522006 directed evaluations, 0 skipped)
- New pairs involving Syldrun CUDA open items: 4317
- Hub-fair top10_concentration: 0.27427385892116185 (old) to 0.10428769017980637 (hub-fair)
- Hub-fair max single-item share: 0.5656984785615491 (old) to 0.15214384508990317 (hub-fair; 40% dominance flag: False)

## 2. Six Open Syldrun CUDA Architecture Items Added
- SYLCUDA-HYB-01: Syldrun Hybrid Legacy-to-Native Parallel GPU Compute Runtime Selector (dual-path or native handoff) (earliest: /, 2026-11-21)
- SYLCUDA-DMZ-02: Syldrun Zero-Persistence DMZ Staging Boundary & One-Way Wipe-to-Placeholder Relay (earliest: /, 2026-11-27)
- SYLCUDA-TIER-03: Syldrun Tiered Native-Runtime Capability Unlock & Per-Unit Keyed Box Architecture (Entry/Mid/Top) (earliest: /, 2026-11-27)
- SYLCUDA-TAMP-04: Syldrun Hardware-Tamper-Bound Native Compute Runtime (Potting + Detector + Key Zeroization) (earliest: /, 2026-12-14)
- SYLCUDA-EDGE-05: Syldrun Unified Edge/Console/Dock/Handheld/Rack Native Parallel Compute Scheduler (earliest: /, 2026-12-17)
- SYLCUDA-DEF-06: Syldrun Outward Defensive Control Interface (Checker-Builder, HoldGate, Two-Way Verification, Observer) (earliest: /, 2026-11-21)

## 3. Dedicated First-Order Physics & Math Hybrid Simulations (SIM-HYB-17 through SIM-HYB-21)

### SIM-HYB-17 - Syldrun Native GPU Compute Runtime + 4-Mode KV Pool + Photonic LightGate + Mandatory Tamper
- Items combined: SYLCUDA-HYB-01, SYLCUDA-TAMP-04, MYSTERIUM-4MOD-001, JX-PPA-044, JX-PPA-048, HTAMP1
- Metric: Effective node compute-feed throughput (strictly bounded below 3.20 TB/s physical store-feed door) (TB/s)
- Worst / Middle / Best [MODELED]: 2.20032 / 2.612736 / 2.97864 TB/s
- Physical bound & losses deducted: Bounded below 3.20 TB/s physical store-feed door and silicon switching floor; raw utilization 0.720/0.840/0.945 minus 4.5%/2.8%/1.5% mandatory tamper+key-check overhead; zero invented TB/s
- Verification test passed: True

### SIM-HYB-18A - Syldrun Hybrid Legacy-to-Native DMZ Handoff + Encrypted Staging + Tiered Unlocks (Throughput)
- Items combined: SYLCUDA-HYB-01, SYLCUDA-DMZ-02, SYLCUDA-TIER-03, HTAMP1
- Metric: Effective kernel throughput multiplier vs legacy parallel GPU compute API path (after DMZ crypto+wipe overhead) (x legacy path)
- Worst / Middle / Best [MODELED]: 1.1392 / 1.4985000000000002 / 1.9482 x legacy path
- Physical bound & losses deducted: Raw dispatch speedup (1.280x/1.620x/2.040x) reduced by encrypted DMZ staging and deterministic buffer-wipe overhead (11.0%/7.5%/4.5%); bounded by ALU/memory roof
- Verification test passed: True

### SIM-HYB-18B - Syldrun Zero-Persistence DMZ Staging Boundary + One-Way Wipe-to-Placeholder Containment
- Items combined: SYLCUDA-DMZ-02, SYLCUDA-TIER-03, SYLCUDA-DEF-06, HTAMP1
- Metric: Zero-persistence staging containment fraction against cross-boundary state recovery (sub-unity) (containment fraction (<1.0))
- Worst / Middle / Best [MODELED]: 0.9997 / 0.9999616 / 0.9999964 containment fraction (<1.0)
- Physical bound & losses deducted: Strictly sub-unity; models residual side-channel/timing leakage floor across DMZ staging, deterministic overwrite, and isolated key box rotation
- Verification test passed: True

### SIM-HYB-19 - Syldrun Native Compute Runtime + Console/Dock/Handheld/Display + Flagship Data-Center Hybrid
- Items combined: SYLCUDA-HYB-01, SYLCUDA-EDGE-05, SYLCUDA-TAMP-04, MYSTERIUM-HX6-002A, MYSTERIUM-HX6-002B, MYSTERIUM-4MOD-001, JX-PPA-050, JX-PPA-042
- Metric: End-to-end effective compute work-per-watt multiplier across Entry/Mid/Top tiers vs conventional baseline (x baseline work/W)
- Worst / Middle / Best [MODELED]: 1.636576153846154 / 2.145594012474012 / 2.6262562499999995 x baseline work/W
- Physical bound & losses deducted: Entry (Worst) / Mid (Middle) / Top (Best) tiers combining PUE (1.20/1.11/1.05 vs 1.58), native+4-mode utilization, minus 6.0%/4.0%/2.5% potting+DMZ overhead
- Verification test passed: True

### SIM-HYB-20 - NEW COMBO: Syldrun Native Compute Runtime + #385 Multi-Sensor AI Vision + Air-Gap Optical Gate + Defensive Checker-Builder
- Items combined: SYLCUDA-HYB-01, SYLCUDA-DEF-06, JX-PPA-062, NEW-VIS-3EYE, JX-PPA-063, HTAMP1
- Metric: End-to-end verified multi-modal perception throughput multiplier (with 4 safeguards + optical one-way gate + checker-builder) (x raw stream)
- Worst / Middle / Best [MODELED]: 3.4586112 / 10.780808400000003 / 27.021534 x raw stream
- Physical bound & losses deducted: Bounded by Nyquist refresh floor, 42.5-78.4 dB optical reverse isolation, and 5%-12% separate checker-builder verification overhead
- Verification test passed: True

### SIM-HYB-21 - NEW COMBO: Syldrun Native Compute Scheduler + Earth-Sheltered Chaotic Cooling + Waste-Heat Recapture + Hybrid Pulse Energy Store
- Items combined: SYLCUDA-EDGE-05, SYLCUDA-HYB-01, JX-PPA-050, JX-PPA-042, JX-PPA-053, JX-PPA-041, HRECAP1
- Metric: Peak facility grid-draw reduction via burst-aligned scheduling + sub-unity pulse storage + earth-sheltered PUE (% peak grid reduction)
- Worst / Middle / Best [MODELED]: 18.073883333333338 / 33.79548828828828 / 50.60333714285715 % peak grid reduction
- Physical bound & losses deducted: Strictly sub-unity storage (0.742/0.836/0.904) and Carnot-bounded thermal recapture (0.133136 at 338 K/293 K); converter and pump losses deducted
- Verification test passed: True

## 4. Top 15 New Cross-Track Syldrun CUDA Combinations

| Rank | Item A | Item B | Hub-Fair Score |
|---:|---|---|---:|
| 1 | NEW-SYL-BURN - Air-Gapped Vault Burn-In (1 Week to 1 Month) + 3x Vetted US Hard | SYLCUDA-DEF-06 - Syldrun Outward Defensive Control Interface (Checker-Builder, Ho | 1.6591256822482316 |
| 2 | PKT-JX-062 - JX-PPA-062 #385 AI Vision (Multi-Sensor + 4 Required Safeguards) | SYLCUDA-DEF-06 - Syldrun Outward Defensive Control Interface (Checker-Builder, Ho | 1.6524285100155855 |
| 3 | ROW#87 - Syldrun / AI self-contained areas: dedicated ARCHIVE, LIBRARY, a | SYLCUDA-DMZ-02 - Syldrun Zero-Persistence DMZ Staging Boundary & One-Way Wipe-to- | 1.630319647395571 |
| 4 | NEW-SYL-AUTH - Multi-Factor Screen Lock Passkey + Email + Separate Phones (| SYLCUDA-DEF-06 - Syldrun Outward Defensive Control Interface (Checker-Builder, Ho | 1.6171768362547683 |
| 5 | NEW-SYL-AUTH - Multi-Factor Screen Lock Passkey + Email + Separate Phones (| SYLCUDA-DMZ-02 - Syldrun Zero-Persistence DMZ Staging Boundary & One-Way Wipe-to- | 1.5967633872340845 |
| 6 | PKT-JX-062 - JX-PPA-062 #385 AI Vision (Multi-Sensor + 4 Required Safeguards) | SYLCUDA-DMZ-02 - Syldrun Zero-Persistence DMZ Staging Boundary & One-Way Wipe-to- | 1.594277052438506 |
| 7 | NEW-SYL-BURN - Air-Gapped Vault Burn-In (1 Week to 1 Month) + 3x Vetted US Hard | SYLCUDA-TIER-03 - Syldrun Tiered Native-Runtime Capability Unlock & Per-Unit Keyed | 1.5822929326926887 |
| 8 | PKT-TAMP-001 - MYSTERIUM-TAMP-001 Mandatory Potting + Key-Erase Tamper Protecti | SYLCUDA-DEF-06 - Syldrun Outward Defensive Control Interface (Checker-Builder, Ho | 1.573243635676275 |
| 9 | HTAMP1 - Mandatory Tamper Protection (potting + key-erase tamper detector | SYLCUDA-TAMP-04 - Syldrun Hardware-Tamper-Bound Native Compute Runtime (Potting +  | 1.5715805926682713 |
| 10 | NEW-SYL-BURN - Air-Gapped Vault Burn-In (1 Week to 1 Month) + 3x Vetted US Hard | SYLCUDA-DMZ-02 - Syldrun Zero-Persistence DMZ Staging Boundary & One-Way Wipe-to- | 1.5562735815869064 |
| 11 | PKT-TAMP-001 - MYSTERIUM-TAMP-001 Mandatory Potting + Key-Erase Tamper Protecti | SYLCUDA-TAMP-04 - Syldrun Hardware-Tamper-Bound Native Compute Runtime (Potting +  | 1.5393963826101789 |
| 12 | NEW-SYL-AUTH - Multi-Factor Screen Lock Passkey + Email + Separate Phones (| SYLCUDA-TIER-03 - Syldrun Tiered Native-Runtime Capability Unlock & Per-Unit Keyed | 1.538014441014922 |
| 13 | ROW#87 - Syldrun / AI self-contained areas: dedicated ARCHIVE, LIBRARY, a | SYLCUDA-DEF-06 - Syldrun Outward Defensive Control Interface (Checker-Builder, Ho | 1.5329736443660953 |
| 14 | FILED-23 - PPA-FS-E Full-Stack Security Fabric E (Nov 24) | SYLCUDA-TIER-03 - Syldrun Tiered Native-Runtime Capability Unlock & Per-Unit Keyed | 1.530522235643871 |
| 15 | NEW-SYL-2WAY - Mandatory Two-Way Verification on All Syldrun Endpoints  | SYLCUDA-TIER-03 - Syldrun Tiered Native-Runtime Capability Unlock & Per-Unit Keyed | 1.530522235643871 |
