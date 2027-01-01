CONFIDENTIAL - TRADE SECRET OF the project

# Private Lifecycle and Root-of-Trust Specification (Dec 11, 2026)

Task ref-item. Prepared Friday, Dec 11, 2026 (America/Los_Angeles). Closes private gap audit items P1-2 (root of trust, signed firmware, measured boot), P1-3 (key lifecycle), P2-1 (decommissioning) and P2-2 (environmental envelopes) for the active private systems: Syldrun V4-plus (including the Dec 11 site addendum in SYLDRUN-V4-CEILING-DEC11/V4-PLUS-ADDENDUM-NOTES-DEC11.md), the 5-layer stress design, the vaulted 056 heat-spreading seed, and the PRIVATE-DEEP, PRIVATE-MAX and PRIVATE-NARROWING lines. All values are design targets [TARGET] drawn from public standards; none is a measured result. A prototype must confirm each one.

Standing rules carried over: hardware-first, air-gapped where the design calls for it (063-style one-way light entry, hands-on service only), and life safety always overrides security (no lock, zeroization or moving room may trap a person).

## (a) Hardware root of trust, immutable signed firmware and measured boot

### a1. Root-of-trust part
- Each controller board carries one discrete root-of-trust device: a TPM 2.0 class chip or a secure element validated to FIPS 140-3 Level 3 (physical tamper response) or Common Criteria EAL5+ (for example an AVA_VAN.5 smart-card class part). Two vendors are qualified per board so one supply loss does not stop builds.
- The immutable boot ROM (mask ROM or one-time-programmable fuses) holds only the first-stage verifier and the hash of the platform root public key. It is never field-updatable.
- Device identity: a unique key pair born inside the root-of-trust device at manufacture (private key never leaves the part), with an identity certificate signed by the offline manufacturing CA.

### a2. Signed firmware
- Every image (boot loader, controller firmware, FPGA bitstream, sensor-hub code, optical-gate microcode) is signed with ECDSA P-384 or ML-DSA-65 (FIPS 204), or both in a hybrid signature during the transition to post-quantum algorithms. Hash: SHA-384 or SHA-512.
- Firmware resiliency follows NIST SP 800-193 (protect, detect, recover) and the BIOS update guidance in NIST SP 800-147: only authenticated updates, no bypass path, no debug unlock in fielded units (JTAG and SWD fused off or locked behind a challenge that needs two custodians).
- Anti-rollback: a monotonic counter in the root-of-trust device or in OTP fuses; an image whose security version is below the counter is refused.
- Dual image (A/B) slots: an update writes the idle slot, verifies it, then switches on the next boot. If the new image fails its health check N times in a row (N = 3 [TARGET]), the unit returns to the last known-good slot. A third read-only golden recovery image sits in write-protected flash.
- Air-gapped units take updates only through the one-way optical entry, as a signed bundle checked by two custodians before load; no network path exists.

### a3. Measured boot and attestation
- Each boot stage hashes the next stage before handing over control and extends the hash into a platform configuration register (PCR) of the root-of-trust device. Configuration files, FPGA bitstreams and the sensor threshold tables are measured as well.
- Sealed secrets (storage keys, tamper-log keys) are bound to the expected PCR values, so a changed image cannot unseal them.
- Attestation: on request, the unit returns a signed quote of its PCR values and its event log. For air-gapped units the quote is read through the one-way optical exit or on the service panel and checked against the golden values kept in the vault.
- A failed measurement puts the unit in a safe state (outputs off, gates closed, life-safety exits powered) and logs the event; it never silently continues.

## (b) Key generation, split-custody rotation and tamper-triggered zeroization

### b1. Key generation
- Keys are generated only inside a FIPS 140-3 validated module (root-of-trust device or hardware security module) using a DRBG per NIST SP 800-90A seeded by an entropy source assessed per SP 800-90B.
- Key types and strengths: AES-256 for data at rest and link encryption; ECDH P-384 or ML-KEM-768 (FIPS 203) for key agreement; signing keys as in a2. Key classes and cryptoperiods follow NIST SP 800-57 Part 1.

### b2. Key hierarchy and split custody
- Offline root key (manufacturing CA and firmware signing root): kept in an offline HSM in the vault; activation needs k-of-n custodians (3-of-5 [TARGET]) using Shamir secret sharing or the HSM's own quorum feature. No single person, including any one guard or worker on a 1-week shuffled shift, can activate it.
- Intermediate signing keys: rotated every 12 months [TARGET] or at once after any suspected exposure.
- Device and session keys: device storage keys rotated every 90 days [TARGET]; link and session keys per session or every 24 hours, whichever comes first.
- Custodian shares are held on separate tamper-evident tokens in separate locations; no two shares travel the same route (same rule as the non-crossing double-helix paths of the site addendum). Custodian rotation follows the shift-shuffle rule, with share re-splitting when a custodian leaves.
- Key ceremonies are scripted, video logged, and signed by all custodians present; the log is hashed into the vault manifest.

### b3. Tamper-triggered zeroization
Zeroization triggers (any one is enough):
1. Enclosure opened or tamper mesh broken (active mesh, continuity checked at random intervals using the 2-up / 1-down golden-ratio and logistic timing from the V4-plus notes).
2. Light inside a sealed enclosure (reverse-prism funnel to one fast detector).
3. Supply voltage or clock outside the alarm band (glitch and fault-injection signatures from the size-band filters).
4. Temperature outside the alarm band (cold-boot and heat attacks), see section (d).
5. Shock or vibration above the alarm band without a matching site seismic record.
6. Repeated failed authentication (5 tries [TARGET]) or failed measured boot of the key-holding stage.

Zeroization behavior:
- Keys held in battery-backed SRAM or in the secure element are overwritten within 1 ms [TARGET] of a trigger; the tamper circuit runs from its own backup cell so it works with main power cut.
- Zeroization is verified by a read-back check where the part allows it, and the event, time and trigger code are written to an append-only, signed tamper log that holds no key material.
- Life safety: zeroization never locks doors, egg-room ports or the lift; the hardwired fire and power-loss exits stay powered and mechanical.
- After zeroization the unit stays in a safe state until re-keyed in a full custodian ceremony.

## (c) Safe decommissioning and end-of-life disposal

1. Authorization: two custodians sign a decommission order naming the unit serial, location and reason.
2. Key retirement: revoke the device certificate, mark its keys destroyed in the key inventory, and run a commanded zeroization of the root-of-trust device.
3. Media sanitization per NIST SP 800-88 Rev. 1: cryptographic erase of all encrypted storage, then purge (vendor sanitize command or block erase with verification) of flash and drives. Media that held sealed matter is then destroyed (shred or disintegrate, and incinerate where allowed), not reused.
4. Physical destruction of sealed parts: optical gate elements, prism stacks, FPGA and secure-element packages and any part whose shape itself carries a sealed design are crushed or ground so the internal layout cannot be rebuilt.
5. Chain of custody: each step logged with date, time, people present and photo; the transport between steps uses sealed, tamper-evident containers and two escorts who are not on the same shift rotation.
6. Certificate of destruction: one record per unit, hashed into the vault manifest; any outside destruction vendor signs an NDA and works under observation.
7. Hazardous parts (batteries, supercaps, coolants, heavy-metal parts) go to licensed recyclers after the sealed parts are removed and destroyed.
8. Site end-of-life (egg rooms, shafts): sensors and cabling removed and destroyed as above, shielding left in place or recycled as plain metal only after inspection shows no sealed parts remain.

## (d) Environmental and operating envelopes

Three bands per quantity: operating (full function), alarm (tamper logic treats as attack or fault; logs and may zeroize), and survival (no damage when unpowered). The alarm band sits outside the operating band with a margin, so normal weather and site noise never trip zeroization.

| Quantity | Operating band [TARGET] | Alarm band [TARGET] | Survival / storage [TARGET] | Test method (public standard) |
|---|---|---|---|---|
| Temperature, indoor sealed units | 0 to 50 C ambient (components rated -40 to 85 C industrial grade) | below -20 C or above 70 C at the board, or a change faster than 5 C per minute | -40 to 85 C unpowered | IEC 60068-2-1 (cold), IEC 60068-2-2 (dry heat), IEC 60068-2-14 (change of temperature) |
| Temperature, underground egg rooms | 15 to 30 C room air | outside 5 to 40 C | -20 to 60 C | as above, plus site HVAC log |
| Relative humidity | 10 to 85 percent, non-condensing | condensation sensor wet, or above 95 percent | 5 to 95 percent non-condensing | IEC 60068-2-78 (damp heat steady), IEC 60068-2-30 (cyclic) |
| Shock | 15 g, 11 ms half-sine, operating | above 30 g without a matching site seismic record | 50 g, 11 ms unpowered | IEC 60068-2-27; MIL-STD-810H Method 516.8 |
| Vibration | 0.5 g RMS, 5 to 500 Hz random | above 1.5 g RMS or a narrow-band line not in the site noise model | 2 g RMS, 5 to 500 Hz | IEC 60068-2-64 (random), IEC 60068-2-6 (sine); MIL-STD-810H Method 514.8 |
| Supply voltage | nominal plus or minus 5 percent | outside plus or minus 10 percent, or any glitch shorter than the size-band filter window | per part ratings | glitch library from the size-band filter design |
| ESD | IEC 61000-4-2 level 4: 8 kV contact, 15 kV air, no upset | any upset logged as a fault event | same | IEC 61000-4-2 |
| Radiated RF immunity | IEC 61000-4-3: 10 V/m, 80 MHz to 6 GHz, no upset | field above the site masking-noise model | same | IEC 61000-4-3 |
| Fast transients and surge | IEC 61000-4-4: 2 kV power lines; IEC 61000-4-5: 2 kV line to earth | any upset logged | same | IEC 61000-4-4, IEC 61000-4-5 |
| Emissions | CISPR 32 / FCC Part 15 Class A at the room boundary, and below the active masking-noise floor at the outer shell | emission rise above the stored baseline | n/a | CISPR 32; site TEMPEST-style survey |
| Magnetic field | below 100 uT static change at the unit | step change above 50 uT not matched by site sources | n/a | site magnetometer log |

Notes:
- The active chaos-keyed masking noise from the Dec 11 site addendum is part of the site noise model; tamper sensors subtract the known masking pattern before comparing to the alarm band.
- Each band and threshold is stored in a signed, measured threshold table (section a3), so changing it needs a signed update.
- Thermal and vibration logs feed the same append-only tamper log, so after any alarm a reviewer can tell weather or site work from an attack.

## Open items for the V4-plus expansion run
- Pick the two qualified root-of-trust parts per board and record their certificate numbers.
- Size the tamper backup cell for 10 years [TARGET] of mesh monitoring.
- Build a short failure-mode table per layer (failure, detection, safe state, recovery, who is told) for audit item P2-3.
- Decide retention for the two Nov 20, 2026 unredacted backup trees (audit item P3-4); project decides.
