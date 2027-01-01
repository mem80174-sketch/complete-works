# RESULTS- — spider-printed factories, HBM shapes, Switchoff physical route

PRIVATE. For the project only. NOT A FILING. Nothing was filed, sent or paid.

**When:** (America/Los_Angeles)  
**The words (verbatim):**
-,: "?"
-,: 
-,: 
-,: 
-,: "You don't remember switchoff?"
-,: "."

Order of work: existing pieces were pulled in first (#301/#305/#318 spiders and hive, #324 carrier, #116 tower dispenser, #153 container-as-rack, #7/#11/#50/#72 HBM and honeycomb stacks, #33 keys/locks/gears, #65/#73 kill coverage, Switchoff , Syldrun safety #40/#42/#107, sealed making/thinning methods named only). Then new items, then the combine, then sims and tests. Tiers are listed C, M, P (C least, P best).

## Lean answers

**Yes, spider 3D printing of factories and machinery is plausible — for the building and for custom frames, racks and jigs, not for precision tools.** Mid-case, about **45%** of a light-industrial building's mass is realistically printable (worst 25%, best 60%). Process tools stay almost entirely bought (mid ~3% printable). A printed shell can host about ISO 7 with bought HVAC; ISO 3–4 semiconductor process tools are not printable.

**Speed first, then cost :** do **not** print everything. Pour simple slabs and buy standard steel — those are faster than printing or WAAM-ing the whole frame. Print complex walls, custom bases and racks. Use the hive, split spiders and carrier. A "print everything" plan is **slower** than ordinary construction (mid ~28 months vs 18).

Months to a **building-ready** 10,000 m² hall (first-order, not a bid):

| Plan | Worst | Mid | Best |
|---|---:|---:|---:|
| Conventional | 24 | 18 | 12 |
| Print-everything (fails speed) | 36 | 28 | 20 |
| C speed-first | 15 | 11 | 8 |
| **M speed-first (headline)** | 10 | **6.5** | 4.5 |
| P first site | 8 | 5 | 3.5 |
| P later site (fleet already exists) | 6 | 3.5 | 2.5 |

First production is often limited by **bought-tool lead time** (mid ~8 months), not by the shell. The first site may **cost more** because of printer capex; later sites can be cheaper if the fleet is reused (M later mid ~$24M building vs first ~$34M; conventional mid ~$27M). is right: the owner needs a building, a company and money first.

**HBM / memory shapes — what I think:** do **not** use balls or spheres. A sphere has the least surface for its volume (worst cooling), packs at most about 74%, and TSV/bonding has no practical path. Wafers are flat. Curved dies need thinning, and even then a faceted capsule is the honest P-only path, not a tight ball. The largest real win is **interleaved cooling channels** (mid thermal rise ~**0.45** of a solid flat stack). A hex *footprint* of still-flat dies is a modest packing/interconnect win and fits the #72 honeycomb racks.

Best shape by tier:
- **C:** stay with today's flat rectangular stack and edge/base cooling. Optional later hex footprint if dicing cost is acceptable. No balls.
- **M:** flat or hex footprint **plus interleaved cooling channels**. Optional modest step/pyramid for heat, accepting lower top bandwidth.
- **P:** only if the thinning methods work: a **faceted capsule** or curved-carrier of thinned *planar* dies, plus dense internal channels, packed as hex modules in #72 racks. Not spheres. Thinning recipes stay named only (trade secret).

**Claims / filings:** do not amend already-filed packets (they stay read-only). New spider-print factory method belongs on the **held PPA-19** as an expansion of #301/#305, with a prior-art search (construction printers, WAAM, swarm robotics) and a continuity check against filed **PPA-6 Swiftforge** (modular fab-shell park — related, already filed). New package *shapes* may also go in PPA-19 or a later packaging filing, after a prior-art search; the thinning/making methods should stay **sealed**. Switchoff already exists; the analog key/gear path is a **build-later physical route of Switchoff**, not a new name. File at most a high-level independent mechanical stop with the factory safety story; keep keying sealed; put **no codes** and preferably not the name Switchoff in claim text. counsel questions were added.

**Switchoff analog failsafe (tested):** existing Switchoff (owner-only, any screen device, unlock-plus-digit path, dead-man timer, sandbox test) is strong while electronics are up (mid ~99% trip success if kept tested). Today, if electronics, network or software have already failed, trip success is about **0 / 2 / 15%** (worst/mid/best) — that gap is why required the analog route. After a proof-tested in-house key/gear route is built:

| Electronics already dead | Worst | Mid | Best |
|---|---:|---:|---:|
| Today (analog not built) | 0% | 2% | 15% |
| C (single channel, annual test) | 85% | 95% | 99% |
| M (dual channel, quarterly test) | 97% | 99.5% | 99.9% |
| P (stored-energy fail-safe, monthly test) | 99.5% | 99.95% | 99.99% |

This is a plan, not something to build this week . Mechanical routes can seize if untested. No codes are in any file.

** (CUDA translator questions):** the translator itself was already treated as good. The exact wording of was **never saved**. The on-box record has conflicting optional paraphrases, not the words.: the owner is not sure those were the missing questions. See §5.

## 1. Spider swarm 3D printing of factories and machinery

**Existing pieces used:** #301 self-building factory, #305 hexagon spider (split, rejoin, tool swap), #318 space/shapes family, #324 giant carrier, #116 tower dispenser, #153 container-as-rack, hive/motherload sims (large_builder_88, small_climber_88, motherload_hive_88), Syldrun control, #285 inspection, speed-first.

**Public state of the art (PUBLIC, not the):** construction printers (ICON, COBOD and similar) already print building walls; WAAM/DED already prints large metal parts at roughly 2–10 kg/h per head; swarm/mobile printing exists in research (Minibuilders, TERMES-style). None of that prints a cleanroom process line.

**Printable vs not:**
- Print well: complex walls and forms (less formwork), custom machine bases and odd joints, racks, mezzanines, ducts, tanks, guards, jigs, remote-site work where a gantry will not fit.
- Pour or buy when faster or more precise: simple slabs (a pour beats printing a slab), standard steel frames, motors, bearings, spindles, gearboxes, PLCs, sensors, optics, certified vacuum and process tools, anything like EUV/lithography or CMP.

**Build time / cost** — see the table above. 1,000 t of *on-site printable* work on the M swarm is mid **574 hours** (~24 days continuous) vs about **1,389 hours** for one mid gantry. Climbers win on irregular or already-standing sites; a large gantry can still match or beat a small swarm on a flat open slab.

## 2. HBM / memory shapes (if the thinning methods work)

Metrics are relative to a flat rectangular 8-high stack = 1.0. Lower is better for interconnect length and thermal rise; higher is better for packing and manufacturability. Mid values:

| Shape | Interconnect | Thermal rise | Packing | Yield / mfg | Still planar? |
|---|---:|---:|---:|---:|---|
| Flat rectangle (today, PUBLIC) | 1.00 | 1.00 | 1.00 | 1.00 | yes |
| Hex prism footprint (flat dies) | 0.90 | 0.97 | 1.05 | 0.78 | yes |
| Stepped pyramid | 0.95 | 0.82 | 0.62 | 0.75 | yes |
| **Interleaved cooling channels** | 1.05 | **0.45** | 0.93 | 0.68 | yes |
| Faceted capsule (P, if thinning works) | 0.92 | 0.70 | 0.85 | 0.22 | no |
| Cylinder wrap | 1.05 | 0.75 | 0.80 | 0.15 | no |
| Sphere / ball | 1.40 | **1.35** | 0.74 | 0.03 | no |

Honesty: lithography, TSV and bonding are built for flat wafers. Thinning can allow centimetre-scale bends (first-order stress ~ E t / 2R), not tight millimetre balls. The making/thinning recipes are named only and were not put in this report.

## 3. Claims / filings and sealed vs open

Filed packets were checksum-verified unchanged (read-only). Nothing was drafted as claims.

| New piece | Recommendation | Why |
|---|---|---|
| Spider-swarm additive construction of factory shells, custom frames, racks, some machinery | **PPA-19 (held)** as an expansion of #301/#305 | Not in filed text as this method. Related to filed PPA-6 Swiftforge (modular fab-shell park) — counsel should check overlap/continuity. Prior art: construction AM, WAAM, swarm construction robotics (flagged PUBLIC). |
| HBM/memory outline shapes and internal cooling channels | **PPA-19 or a later packaging filing**, after prior-art search | Filed optical-stack / packaging claims may already cover some stack ideas (#7, #11). Microfluidic 3D-stack cooling and hex packages are public research. |
| The thinning / making methods | **Stay sealed / trade secret** | Already the / sealed manufacturing note and #315/#296–#299 family. Filing would publish them. |
| Switchoff (existing) | Already in Syldrun safety drafts; do not re-file as new | Named. Name preferably stays out of claim text (existing counsel note). |
| Analog key/gear physical route of Switchoff | **High-level independent mechanical stop** may add PPA-19 safety value with #301/#305; **keying and mechanism details stay sealed** | The words: not new, build later . No codes in filings. counsel: secrecy-order risk on autonomous-factory kill? |
| Syldrun CUDA translator | **Stay trade secret** | Already sealed. does not say it was bad. |

## 4. Switchoff physical route (build later)

Pulled in first: Switchoff; owner-only kill and dead-man design (20 Nov 2026); #33 keys, locks, gears; #65 C3 kill-switch energy; #73 D7 duress coverage; Syldrun safety layers #40/#42/#107; sandbox test/confirm. and: this is not a new named product. It is a later in-house analog route of Switchoff, once on record a building, a company and money.: the failsafe was tested in sim (switchoff_analog_route_322). No codes, digits or secrets are in these files.

## 5. What the record says about 

**The CUDA translator was already treated as good.** Problem cards were closed on 21 Nov 2026 from the design (/). A recorded match-rate figure from 18 Nov 2026 belongs to the translator / key-mesh path, not to a finding that it was broken. Nothing in the record says was a complaint that it was bad.

**The exact words for were never saved.** still has only a relay note: "the questions about the Syldrun CUDA translator, the improved version — SEALED TRADE SECRET, named only." Nearby messages from 25 Nov were later recovered verbatim (is only ; – are the public-benchmark exchange). was not among the recoveries.

**Optional paraphrases conflict, so they are not the words:**
- The relay note calls the questions about the CUDA translator (sealed).
- The spider addendum wording fix (ADDENDUM-SPIDER-.md) later said "the fab idea itself is in."
- The sealed manufacturing note groups **/** together: keep the making methods **and** the Syldrun CUDA translator as trade secrets, and the contract-fab idea (named only).

The most honest reading: 's exact text is still missing. It sits next to a strategy talk about sealing the translator and about a contract fab, which then agrees to. It does **not** show that the translator needed a technical fix. is right to doubt the paraphrase.

## 6. Combine, tests, coverage

- Combine both ways: **1,633 items**, **2,665,056 pairs**, **0 skipped**. Hub-fair scorer: top-10 concentration 0.442 → **0.204**. #317 is still the top hub at **44.7%** of top-10 lists (flag: still a bit above ~40%, because that row is broad).
- New knobs in the combine: HSPYPRINT1, HHBMSHAPE1, HSPEEDFAB1, HSWOFF1 (already present, de-duplicated), HSWOFFPHYS1, plus PUBLIC enablers for construction printing, WAAM, swarm print, planar HBM, microfluidic cooling, flexible silicon, mechanical e-stops, hex packages.
- New pairs that surfaced for the print/speed knobs include #153 / rack-cassette, hex tiling, packing, and PICK112 (all-purpose spider heads).
- Library: **277 registered sims**; 276 re-ran clean. One pre-existing miss, `LIB-_sectors_92`, fails when called with no arguments (underscore name; the all-functions test already skips `_` names). **Not introduced by this run.** This run's new keys are all served: **needs_sim 0**.
- Unit tests: **27 tests, OK**, including T23 for these sims. No over-unity.

## 7. New sealed choices (not the until selection open) — #170 to #177

See `supermax-step4-/sealed/OPTIONAL-DESIGN-SUGGESTIONS-.md`. Short list:

- **#170** Hex-footprint, still-flat memory modules packed in the #72 honeycomb racks (not spheres).
- **#171** Interleaved cooling channels as the first "shape" change.
- **#172** Optional stepped/pyramidal stack for heat, accepting lower top bandwidth.
- **#173** P-only faceted capsule of thinned planar dies, only if the thinning methods work — never true spheres.
- **#174** Speed-first build rule: pour or prefab simple high-volume work when that is faster; print complex/custom; WAAM custom metal only; always buy precision tools; reuse the fleet so later sites get cheaper.
- **#175** Stored-energy (spring or counterweight) fail-safe so the analog Switchoff route still trips with zero electrical power.
- **#176** Dual independent mechanical channels (power, and feedstock/motion) on the analog Switchoff route.
- **#177** When the owner opens PPA-19: file a high-level independent mechanical stop and the spider-print factory method; keep Switchoff keying and the thinning/making recipes as trade secrets; no codes, and preferably not the name Switchoff, in claim text.

the directions in this run (not choices): spider-printed factories as a question to test; redesign of HBM away from flat blocks if thinning works; speed first then cost; analog key/gear as a later physical route of Switchoff; test that failsafe.

## 8. Checksums and snapshot

Start checksums: filed packets unchanged (ppa-17 10/10, ppa-18 9/9, 10-filing-packet 30/30, protected tree 124/124, filed tree 275/275). End checksums and snapshot are in this folder. Nothing filed, sent or paid.


---

## ERRATA — picks #170–#177 are now the 

Section 7 said these were "not the until selection open." Card, ". All eight are the. They are knobs PICK170–PICK177. ("N best combos n outcomes. And ok") is in the addendum: `picks-/ADDENDUM-.md`. Nothing in the original sim numbers was changed. Nothing filed. No codes recorded.


## ERRATA — #179 picked for C only 

#178 and #179 were listed as unpicked sealed choices.: "For C. Yes" — #179 is the for C only. See picks-/ADDENDUM-.md. #178 remains unpicked. Nothing filed.

## ERRATA — #178 picked, both (a)/(b) switchable 

Earlier errata said #178 remains unpicked.: "." #178 is the. Both variants stay switchable: (a) analog Switchoff on every printer (3D printers plus normal build equipment); (b) only on bigger/riskier ones. See picks-/ADDENDUM-.md. Nothing filed. No codes recorded.
