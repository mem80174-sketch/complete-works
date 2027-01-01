# 054 Vault bridge

## Versions retained

- Nov 19 to Dec 11, related software and room versions: the sealed sanitized update space, separate expel channels, air-gapped virtual PCs and the air-gapped vault room (to).
- Dec 11, rotating version: a platform rises facing away from the ports and spins to point its drives at each point in turn.
- Dec 11, non-rotating version: the platform's quick connect bridges the external drives without rotating.
- Dec 20, filed version with interlocked shutters, a mutual-exclusion power cutout and the optional cam-driven shutter pin.

## Latest complete design

A physical transfer bridge inside the vault. A platform rises, by motor or by a manual quick crank, facing perpendicular to the ingress point and the other points. It carries two laser or optical external drives, which can also be plugged in or inserted. To transfer, it rotates to face the incoming point and receives. That point and the drive then close or turn off, and the platform rotates to the other point to deliver. A quick connect on the platform can instead bridge the external drives without rotating. Never more than one point is open at a time. The filed form adds interlocked shutters on both ports, a lead-screw lift, a hardware power cutout and an optional cam-driven pin that blocks both shutters from opening together even with no control power. The bridge sits in the air-gapped vault room with the burn-in chamber and analog key gear. Tiers: C, M and P are kept equal, and the rotating and non-rotating forms and both lift modes are options in each.

## What is in the filed text

- Filing of 12/21/2026 (64/225,565), T/50.txt:1902-1904: Summary mention.
- Filing of 12/21/2026 (64/225,565), T/50.txt:2057-2110: Part 4, overview, optional cam interlock, parts, assembly and earlier versions.
- Filing of 12/21/2026 (64/225,565), T/50.txt:2213-2214: Tier options.
- Filing of 12/21/2026 (64/225,565), T/50.txt:2267-2277: Cross-system hybrid with the security hardware.
- Filing of 12/21/2026 (64/225,565), T/50.txt:2302-2307: FIG. 9 interlock.
- Filing of 11/23/2026 (64/205,101), T/15.txt:131-132: Related sanitized update space.
- Filing of 11/23/2026 (64/205,101), T/15.txt:95-97: Related separate expel channels.


## Missing or altered

- The filing never says what carries the data. The two laser or optical external drives and the plug-in or inserted drive option have no numeral and no description in Part 4. The only mention of a carrier is the manual earlier version (T/50.txt:2107).
- The transfer sequence is not described. The Dec 11 model rises, receives, closes, wipes, passes through the perpendicular dead zone, sends, closes and lowers (04-trade-secrets/trade-secrets-private/VAULT-PHYSICAL-BRIDGE-DEC11/VAULT-PHYSICAL-BRIDGE-REPORT.md:46). The filing gives only the standby posture and the one-port rule (T/50.txt:2064-2069).
- The Dec 11 finding that both heads must share one face is absent (VAULT-PHYSICAL-BRIDGE-REPORT.md:98-107). The filing also offers a rapid multi-start lift without the ratchet or brake pawl that the model says it needs (VAULT-PHYSICAL-BRIDGE-REPORT.md:226).
- The non-rotating quick connect is named but its mechanism is not described. The model used a cam slide and couplers.
- The staged build chain from the Dec 11 report (VAULT-PHYSICAL-BRIDGE-REPORT.md:199-205) and the fail-closed logic proven in Lean are not filed. Part 4 has no per-tier build apart from the optional interlock.
- Numerals 1400 to 1412 are also the HelioMesh space aid unit in the same bundle (T/50.txt:1091-1109). The hybrid paragraph leaves a broken code, "-VAULT-SHUTTER-FAILSAFE" (T/50.txt:2275).
- The private claim calls for tamper protection 1700 to 1708 (03-unfiled/unfiled-sealed-nonsecret-2026-12-20/private-claims/PRIVATE-CLAIMS-MYSTERIUM-UNF-002.md:12), but 1700 in the bundle is the space tug (T/50.txt:411).
- The cam-driven pin was an optional suggestion accepted on Dec 20. It is labeled an optical interlock although it is mechanical (T/50.txt:2070).
- The bridge was sealed on Dec 11 and released by the Dec 20 instruction to prepare sealed items that can be reverse engineered.
- Prior art noted on Dec 20 includes US 11,687,478 B2 and US 12,055,764 B2 (03-unfiled/unfiled-sealed-nonsecret-2026-12-20/MYSTERIUM-UNF-002/05-MYSTERIUM-UNF-002-PRIOR-PATENT-AND-PRIOR-ART.md:13, 30).

## Assumed values (not measured)

- Given value: Two external drives; never more than one point open.
- Assumed value: The 90 degree standby angle, lead-screw sizes, masses, cycle times, fault probabilities and the Dec 17 risk-reduction factor of 12 to 95 times, which was typed in (04-trade-secrets/trade-secrets-private/STEP4-SEALED-HYBRIDS-2026-12-17/run_sealed_hybrids.py:149-152).

## Parts, assembly and drawings

Parts T/50.txt:2081-2088 and assembly T/50.txt:2090-2103. Drawings are pages 46 and 50 of.

## Scope note

Read all 10 rows tagged to this entry in the source map, searched all rows for vault, bridge and air gap, and checked ALL-tagged design changes. Quoted 18 design-relevant rows; the rest were scheduling, status, comparison, outreach or process chatter. Rows quoted from outside the entry's tags: (row 6219), (row 6230), (row 6233), (row 6252), (row 6293), (row 6299), (row 6318), (row 8093), card@30673 (row 8156). The vault room construction and crew rules belong with the sealed Syldrun layers (059) and the contract-factory strategy (173).

## Test inputs

- Intended purpose: Move data into or out of a protected vault without ever connecting both sides at once.
- Metric that matters: Whether both ports can ever be open or powered together, effective transfer rate per cycle, and leakage across the closed side.
- Strongest real-world alternative: A commercial one-way data diode and manual transfer on removable media.
- Versions to test separately: Rotating turret with optical drives; rotating turret with plug-in drives; non-rotating quick connect; motor and manual crank lift; with and without the cam-driven pin.
- Combinations from the full day-one set: the bridge was placed in the vault room beside the burn-in chamber and air gaps and wanted new hardware checked in the air-gap spaces. The filing joins it to the security hardware of dossier 055 (T/50.txt:2268-2273). Included for the full day-one set in every run, including the engine, battery, fuel and energy tech and the reuse and healing tech, and for sealed and unfiled items to be included. Syldrun is the control layer required in every test.
- Earlier models: 04-trade-secrets/trade-secrets-private/VAULT-PHYSICAL-BRIDGE-DEC11/sims/vault_bridge_sim.py; 04-trade-secrets/trade-secrets-private/VAULT-PHYSICAL-BRIDGE-DEC11/lean/VaultBridge.lean; 03-unfiled/unfiled-sealed-nonsecret-2026-12-20/step4/run_unfiled_nonsecret_step4.py; 09-tests-and-sims/fair-retest-2026-12-29/batch3-other/tests/54.py
