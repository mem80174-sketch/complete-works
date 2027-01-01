# QUEUED FOR MILITARY PROVISIONAL PACKET - Space Force / Military Catcher v2 Hardened High-Cycle Hub (former "Tier M" of #452)

- **Status:** PRIVATE QUEUE BRIEF. NOT FILED. Nothing signed, filed, or paid. Fold into the separate military / Space Force provisional packet when that packet is built.
- **Queued:**, per project: "?" and the selection "[card@31736]".
- **Source packet:** #452 Catcher v2 planetary provisional (civilian/commercial only after the split). Pre-split copies are.
- **Inventor:** the project (California). Sole inventor.
- **Handling:** Keep private. Do not include in any civilian/commercial/NASA/SpaceX outreach or in the #452 upload PDFs. Syldrun stays out.

---

## 1. Why it was separated

project chose to keep #452 100% civilian and commercial (NASA, SpaceX, and heavy commercial-civil hubs) and to carry the Space Force / military version of the hardened high-cycle hub in the military packet instead. After the split, the same hardware is still fully described in #452 under the civilian name **Tier H - Heavy Commercial-Civil High-Cadence Hub (620)**, so no engineering coverage is lost for civilian, NASA, or SpaceX licensing. This brief keeps the defense framing and the original Tier M wording for the military packet.

## 2. Original Tier M definition (verbatim from the pre-split #452 specification)

[Chat quote omitted]

Original Claim 20 wording (pre-split): "...selectable among a civil baseline tier, a hardened military high-cycle return-launch tier including a Trip-1 snap-on ground hexpad, a commercial immediate-deployment tier..., and a commercial full-upgrade tier..."

Original hexpad rule, [0031] (pre-split): "An optional snap-on ceramic/basalt hexpad kit 122 (~2.6 t) is omitted on Trip 1 (except Military Tier M) and deployed for 5+ flight Lunar vacuum bases (suppressing high-velocity dust ejecta) and high-cycle Mars full-thrust return-launch hubs."

Original drawing labels (pre-split): FIG. 6 block "620 TIER M - MILITARY (HARDENED HUB)"; FIG. 7B banner "MIL M: 48.36/44.76 t"; FIG. 7A block "702 EXISTING-BOT MEDIC (C / M / P-NOW)".

## 3. Defense / Space Force hardened-hub specification

Base platform (shared with #452 Catcher v2 core architecture):
- Orbitally self-deployed modular split-arch planetary vehicle catcher: 4-18 open mesh-weave lattice pods (~18.6 t Moon / ~24.3 t Mars baseline), landed pods autonomously lock into 2-half (2x135 deg) or 3-third outward-arched shells.
- Catch height 17-20 m above raw regolith; ground impingement blast pressure drop 15.6-27.7x on Mars and 26.9-41.4x on the Moon versus 2.5 m landing legs (16-41x overall).
- Open 7.1-10.5 m drive-out corridors; angled ~35 deg helical regolith augers (arch-spread safety factor 2.83-13.08 Mars / 5.24-26.12 Moon); +/- 0.4 m passive self-centering catch-lip bumpers; ~464 hexagonal ceramic TPS hot-spot tiles (~572 kg).
- Mode A independent unconnected self-supporting arc segments (primary, fault-tolerant) with optional Mode B tapered-pin/shear-latch connection that degrades gracefully to Mode A.

Hardened high-cycle hub additions (the military / Space Force tier):
- **Hardened high-cycle return-launch mount:** catcher structure massed up for repeated full-thrust return launches (catcher 26.8 t Mars / 20.6 t Moon versus 24.3 t / 18.6 t baseline; choices 1-2 allowance 1.7 t versus 1.5 t).
- **Trip-1 snap-on ceramic/basalt ground hexpad kit 122 (~2.6 t):** carried and deployed on Trip 1 (the only tier that deploys the hexpad on the first trip), for high-cycle return-launch pads and 5+ flight lunar vacuum bases; suppresses high-velocity dust ejecta.
- **Dual Trip-1 unloading (1.85 t):** arch cable-hoist elevator (10-20 t, 4.9-7.4 min cycle, 320-600 kg) plus 6-pod self-locking ACME screw-jack columns lowering the caught ship 10-12 m in low gravity and jacking it back up for return launch (150-200 t ship, 3.3-10.0 min, buckling SF 15.57-125.84, tipping SF 7.34-14.79).
- **Solar zero-boil-off (ZBO) orbital propellant depot** (>= 300 m^2 solar / HelioMesh array 402, 12-32 kW cryocoolers, 0% boil-off, 14-45 t/yr baseline, 80-220 t/yr with HelioMesh) for rapid refuel and turnaround.
- **Mars Orbit Rendezvous (MOR) return loop** with the ruggedized feedstock-harvester mini-lander shuttle (hydrolox, Isp >= 450 s; lunar polar-ice loop +3.73 to +8.95 t/cycle; Phobos/Deimos hopper +17.9 to +29.4 t/trip, 90-98% net return).
- **Ruggedized builder crew:** 8-12 ruggedized existing rovers/gantries with full modular loadouts (builders chassis 5.0 t + loadouts 2.11 t), 50/50 shift rotation.
- **1-3 hardened (armored) multi-arm medic/repair bots** with spares pallet (1.65 t allowance versus 1.45 t civil mid), 2-4 arms, 40-120 kg onboard tool/spares bay, mutual medic-to-medic repair.

## 4. High-cycle rapid-turnaround mission requirements

- Repeated catch, unload, reload, and return-launch cycles on the same mount without rebuilding pads: hardened mount plus Trip-1 hexpad.
- Fast cargo turnaround on Trip 1 with no ramp construction: dual hoist + screw-jack unloading.
- Propellant always available in orbit for quick return: solar ZBO depot (0% boil-off over 6-24+ month cycles) plus feedstock shuttle.
- High fleet availability across multi-hundred-sol campaigns: shift-rotating builders plus off-shift medic servicing (300-sol builder uptime 41.2% -> 96.8% mid / 99.0% best with medics; MTTR 1.5-4.5 h).
- Surface power: 50-75 kW roll-out Trip-1 solar array plus 240-600 kWh lunar-night storage.

## 5. Trip-1 mass figures (locked v5 manifest, sim_catcher_v5.sim_tier_manifests_v5_locked)

| Line item | Mars (t) | Moon (t) |
|---|---:|---:|
| Catcher (hardened high-cycle mount) | 26.8 | 20.6 |
| Choices 1-2 (angled augers + tie cables, catch-lip bumpers) | 1.7 | 1.7 |
| Trip-1 snap-on ceramic/basalt hexpad | 2.6 | 2.6 |
| Dual unloading (hoist + 6-pod screw-jacks) | 1.85 | 1.85 |
| Ruggedized builder chassis (8-12) | 5.0 | 5.0 |
| Builder modular loadouts | 2.11 | 2.11 |
| 1-3 hardened multi-arm medic/repair bots + spares | 1.65 | 1.65 |
| Habitat frame + soil probe | 2.85 | 2.85 |
| Roll-out Trip-1 solar | 3.8 | 3.8 |
| Lunar-night storage | - | 2.6 |
| **Trip-1 total** | **48.36** | **44.76** |
| **Spare of 100 t floor** | **51.64** | **55.24** |

Fits ONE 100 t Cargo Starship on both Mars and the Moon (verified: 48.36 / 44.76 re-added from line items on Dec 22, 2026).

Power figures carried with this tier: 50-75 kW Trip-1 roll-out solar (3.2-3.8 t) + 240-600 kWh lunar-night storage (1.8-3.0 t); medic off-shift draw 0.95-1.35 kW (1.8-2.2% of Trip-1 solar); orbital ZBO depot 12-32 kW cryocoolers.

## 6. Cross-reference for the military provisional packet

- Civilian counterpart (same hardware, civilian naming): #452 Tier H - Heavy Commercial-Civil High-Cadence Hub (620), `09-tests-and-sims/09-new-ideas/catcher-v2-planetary-ppa-452`.
- Step 4 v5 source data: (RESULTS-V5.md Section 4; step4/sim_catcher_v5.py `Tier_M_Military`).
- When the military packet is drafted: describe this tier as the Space Force / military hardened high-cycle hub, carry every line item above, run a real prior-patent search and prior-art screen for the military packet, and prepare PTO/SB/15A + PTO/SB/16 together for project to sign. Keep it out of civilian outreach.
- Reference numerals to reuse: 600 core architecture, 620 hardened hub tier, 122 snap-on hexpad, 202/204/206/208/210 arch hoist, 220/224 screw-jack columns, 400-412 ZBO depot, 420/430-434 feedstock shuttle.
