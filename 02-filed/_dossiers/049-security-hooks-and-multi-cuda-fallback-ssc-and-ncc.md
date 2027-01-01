# 049 Security hooks and multi-CUDA fallback (SSC and NCC)

## Versions retained

- Nov 18: tiered CUDA and pure hybrids with encryption, a DMZ, mesh keys and cut-off on interference (to).
- Nov 18 to 19: rerouted shadows, interceptors, mazes and separate safety compute with backups (to).
- Nov 30: hardware gating of anything that wants to link.
- Dec 22 to 24: Collatz security and slot remapping.
- Dec 27: security hooks, the GEM silicon hybrid and the multi-CUDA fallback (to).
- Dec 27: the non-secret Syldrun security CUDA (SSC) beside the new CUDA code (NCC), with downstream tracing, clones, shadows and bots (to).

## Latest complete design

Purpose: give the CUDA work a full security side and give Syldrun a safe fallback that is always available.

The design: all of the security concepts are built into the new code. Syldrun runs native CUDA as well as the replacement, and keeps extra independent CUDA planes cut off from both, as many as needed for coverage. Tracing covers upstream and downstream, and clones, shadows and bots are left behind. A GEM and silicon hybrid, or GEM with the new materials, replaces ordinary silicon and can harden or soften. Later additions are the three-tier interconnect, the crystal wrap and path-cut, temp-cloud undo, four-way sensing and sealed backups with color control. The owner counts the egg-pod building security and contract layers as part of the whole stack.

Filed form: Part VI (NCC) has entry and exit markers, upstream-heavy tracing, decoy doors, a Collatz state gate, slot remapping, a morphing-exit enforcer, HoldGate quarantine and a register scrubber, plus a native and translated CUDA bridge with N cut-off fallback planes. Part VII (SSC) repeats this under the Syldrun control layer with two-way tracing, a formally verified fail-closed policy and owner-perimeter clones, shadows and bots.

Tiers: Tier C, M and P each have three options in both parts (T/60.txt:1118-1137, 1927-1975).

Works with: Syldrun containment and Switchoff, the CUDA replacement, Security hardware, the Learning security observer, GEM and the rest of this filing's compute hardware.

## What is in the filed text

- Filing of 12/27/2026 (64/235,581), T/60.txt:861-966: Part VI security stack and the CUDA bridge with N-plane fallback.
- Filing of 12/27/2026 (64/235,581), T/60.txt:967-1022: Gem-silicon substrates and adaptive-stiffness packages.
- Filing of 12/27/2026 (64/235,581), T/60.txt:1109-1137: Part VI combinations and tiers.
- Filing of 12/27/2026 (64/235,581), T/60.txt:1669-1979: Part VII non-secret Syldrun security CUDA, later additions and tiers.
- Filing of 12/27/2026 (64/235,581), T/60.txt:2499-2621: Parts, assembly, materials and tiers for Parts VI and VII.
- Filing of 12/27/2026 (64/235,581), T/60.txt:2975-3040: Claims 57 to 69.
- Filing of 12/27/2026 (64/235,581), T/60.txt:3059-3181: Claims 72 to 91.
- Filing of 11/23/2026 (64/205,094), T/14.txt:53-60: Earlier tiered CUDA and native unlock.
- Filing of 11/23/2026 (64/205,101), T/15.txt:658-670: Earlier interceptors, DMZ and mesh keys.
- Filing of 11/23/2026 (64/205,101), T/15.txt:705-728: Earlier separate safety compute with backups.
- Filing of 12/21/2026 (64/225,565), T/50.txt:2112-2157: Security hardware.
- Filing of 12/19/2026 (64/224,720), T/42.txt:318-362: GEM, the gel energy matter.


## Missing or altered

- The GEM silicon hybrid was filed as crystalline gem, diamond, SiC and sapphire substrates (T/60.txt:967-1002). The GEM is gel energy matter. This is an optional variant. GEM is filed at T/42.txt:318-362, and the harden-or-soften behavior was moved to a separate polymer or alloy frame (T/60.txt:1004-1020).
- The egg-pod building security and contract layers named are not in this filing. They are held in the sealed private track (private/059) for the lawyer, and noted to include all Syldrun work minus secrets. required them counted in security audits.
- A request covered for all of the security concepts. Part VI carries a generic set assumed (not measured). The DMZ, mesh keys, interceptors and mazes (to) are filed at T/15.txt:658-670 but are not carried into Part VI.
- The multi-CUDA fallback and the slot remapping were recorded privately as trade secrets (03-unfiled/bundle-11-3d-conical-stack-2026-12-27/SYLDRUN-PRIVATE-NATIVE-CUDA-AND-MULTI-CUDA-FALLBACK-2026-12-27.md:4; 04-trade-secrets/vault-01-permanent-in-house/syldrun-security-notes-2026-12-24.md:5) and then filed in both Parts VI and VII. instruction is the likely basis.
- Downstream tracing was added to Part VII but not to Part VI (T/60.txt:887-890). Claim 78 and Tier C2 still say upstream-heavy (T/60.txt:3097-3098, 1935).
- The later SSC additions have no numerals and are absent from the Part VII parts list, assembly and tiers (T/60.txt:1927-1975, 2567-2621).
- T/60.txt:944 mislabels the conical entry as 1002 and the X-hub as 1004. This is an draft notes error.
- The detection and containment rates are assistant model inputs (03-unfiled/bundle-10-tensor-ceramic-overflow-2026-12-27/part6_sim/sim_part6_security_gem.py:21-27).

## Assumed values (not measured)

- Given value: None; the owner left the number of extra CUDA planes to Step 4.
- Assumed value: N = 2 to 6 fallback planes, trace densities, substrate thicknesses, stiffness figures and modeled detection rates.

## Parts, assembly and drawings

Filed parts, assembly, materials and tiers: T/60.txt:2499-2621. Drawings FIG. 14 to 18:. Private security audit: 03-unfiled/bundle-11-3d-conical-stack-2026-12-27/SECURITY-STACK-FULL-AUDIT-PRIVATE.md.

## Scope note

Read all 60 rows tagged to this entry in the source map, searched all rows for CUDA, security, fallback, backup and GEM, and checked ALL-tagged design changes. Quoted 48 design-relevant rows; the rest were scheduling, status, comparison, outreach or process chatter. Rows quoted from outside the entry's tags: (row 8389), (row 8753), (row 8754), (row 9281), (row 9411), (row 9416), (row 9417), (row 9418), (row 9441), (row 9445), (row 9451). Sealed Syldrun layers stay in private/059 and are only referenced here.

## Test inputs

- Intended purpose: Detect and contain intrusions on compute hardware and keep a clean runtime available.
- Metric that matters: Detection, false alarms, containment, failover time and overhead.
- Strongest real-world alternative: A hardware root of trust with canaries and N-way redundant failover.
- Versions to test separately: Part VI NCC stack; Part VII SSC stack; each fallback depth; the GEM silicon hybrid as intended it; the full stack with the sealed layers.
- Combinations from the full day-one set: All the security concepts, separate safety compute, hardware gating, the Crystal wrap and path-cut, Temp-cloud undo, Four-way sensing, Sealed backups, and the sealed building security and contracts in private/059. Included for the full day-one set in every run, including the engine, battery, fuel and energy tech and the reuse and healing tech, and for sealed and unfiled items to be included. Syldrun is the control layer required in every test.
- Earlier models: 03-unfiled/bundle-10-tensor-ceramic-overflow-2026-12-27/part6_sim/sim_part6_security_gem.py; 03-unfiled/bundle-11-3d-conical-stack-2026-12-27/step4/run_step4_part6_all_vs_all.py; 03-unfiled/bundle-11-3d-conical-stack-2026-12-27/sim_full_security_audit_.py; 09-tests-and-sims/fair-retest-2026-12-29/batch3-devices/tests/049_security/test.py
