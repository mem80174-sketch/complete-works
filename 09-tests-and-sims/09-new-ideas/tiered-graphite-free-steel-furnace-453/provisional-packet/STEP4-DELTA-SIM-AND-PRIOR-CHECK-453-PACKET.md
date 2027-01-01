# Step 4 Delta-Sim and Quick Prior-Patent Check - #453 Provisional Packet Additions

Private. Wed Dec 23, 2026 (PT). Triggered by the ("If those need step4 hit it rq"), covering the upgrades and the temperature-matched multi-medium cascade. First-order pointer simulation only, not proof. Nothing filed, sent, or paid.
Script:. Data: STEP4-DELTA-SIM-453-PACKET.json. Anchors taken from step4/SIM-RESULTS-453-V2.json (v2 net primary 552.9 / 476.8 / 439.8 kWh/t; slag 100 / 120 / 130 kg/t; v2 slag heat already captured 5.5 / 13.2 / 21.4 kWh_th/t; recovered Cu 0.85 / 2.44 / 4.68 kg/t; Al 0.51 / 2.28 / 5.62 kg/t).

## Delta-sim (worst / mid / best)

| Addition | Result | Honest verdict |
|---|---|---|
| Cold eddy-current + XRF/optical pre-sort | Upper bound on heat avoided if every recovered kg of Cu and Al were loose and removed cold: **0.29 / 1.07 / 2.40 kWh/t** | Small energy effect. Main benefit is Cu/Al yield and lower furnace load. Loose fraction unknown (needs_test). |
| Twin nested crucibles on shared inverter + battery/cap bus | Energy per tonne unchanged. If one crucible melts 70 / 78 / 85% of its cycle (assumption), twin operation at ~95% duty raises throughput per inverter by up to **35.7 / 21.8 / 11.8%** | Utilization / CapEx-per-tonne benefit, not kWh/t. Duty shares are assumptions. |
| Dry slag granulation with silica sand / calcined clay | Slag sensible heat 1,550 -> 250 C: **39.7 / 47.7 / 51.6 kWh_th/t**. Assumed capture 50 / 65 / 80%: **19.9 / 31.0 / 41.3 kWh_th/t**. Incremental over v2: **14.4 / 17.8 / 19.9 kWh_th/t**, or **1.44 / 2.67 / 3.98 kWh_e/t** if sent to the ORC (10 / 15 / 20%) | Net primary after credit **551.5 / 474.1 / 435.8 kWh/t**, all above the 381.2 kWh/t floor. Capture fractions are assumptions. |
| Tier 1 sugar/molasses binder | Not quantified (binder dose per tonne not defined) | Qualitative: sulfur-free binder; pyrolysis char gives mild FeO reduction. Sugar caramelizes/pyrolyzes from ~160-200 C, so only below ~300 C. needs_test. |
| Tier 2 isolated NaCl-KCl cover flux | NaCl-KCl equimolar eutectic melts ~657 C, liquid across 660-750 C | Fits Tier 2. Chloride must stay isolated from steel and cement slag. Yield gain needs_test. |
| Sealed 300-600 C molten-salt store | Buffers recuperated heat between cycles | Storage/timing benefit; no new energy created. |
| Salt at 1,550 C slag | NaCl boils ~1,413-1,465 C | Excluded from direct slag contact. |

Energy conservation: every case stays above the 381.2 kWh/t theoretical floor. Zero over-unity. Zero Syldrun content.

## Quick prior-patent check (screen only, not a freedom-to-operate opinion)

| Addition | References found | Overlap |
|---|---|---|
| Cold eddy-current pre-sort | EP 0 579 966 A1 (eddy-current separation of non-magnetic metals) | Individual sorter known |
| XRF/optical sensor sorting | US 12,496,617 (X-ray separator for sorting metals from recycled material); US 12,508,628 B2; US 12,403,505 B2 (alloy sorting) | Sensor sorting known |
| Twin furnaces, one power supply | US 4,695,316 (multiple induction furnace system using single power supply, 1987) | Shared-supply twin furnaces known; nested-shell crucibles on shared bus with alternating melt/decant is the combination |
| Dry slag granulation + heat recovery | CN 103,924,012 B (metallurgical slag dry granulation waste-heat recovery device and method); EP 2 747 919 (slag granulation device) | Dry granulation with heat recovery known; sand/clay medium plus cementitious co-ingredient use is the combination |
| Salt flux for aluminum | US 4,752,328 (spent salt flux recycling); US 4,501,614 (flux in recovery of aluminum) | NaCl-KCl aluminum flux known |
| Molasses/organic briquette binder | US 2,417,493 A (metallurgical briquette and method of making same) | Briquette binders known |
| Molten-salt storage for steel waste heat | ASME ES2024 V001T11A002 (molten salt thermal storage for iron and steel waste heat) - non-patent literature | Storage concept known |

Conclusion: each added piece exists individually in public art. Candidate white space remains the integrated combination: cold pre-sort + tiered liquation with isolated Tier 2 flux + nested twin crucibles + dry sand/clay slag granulation + tier-matched media cascade inside one closed-loop graphite-free mill. Some listings were confirmed only from search listings; a full search is still advised before any non-provisional filing.
