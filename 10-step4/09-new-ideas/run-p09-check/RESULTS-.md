# P09 check — latch / HoldGate / latch-gate method (–)

 (America/Los_Angeles). Fresh read. Start checksums: protected **54/54**, packets **132/132**. Backups in `backups/`. Nothing filed or edited in claims, drafts, or the answers log. Test numbers are **model / ASSUMED** unless marked OPEN. This report does **not** choose an answer for the owner or treat optional design choices as the ideas.

The words this turn:
-: 
-: 
-: 

P09 card (still the problem, not an answer): a stack of latches for gates that hold back water, seal, or release; magnetic latches with pins and sensors at several heights already exist. What would make the system different? A gate must not open in an unsafe state, and it should be something the owner could point to on a drawing.

## 1. What the latch method is (the words vs filed vs optional)

These are related but not one single device. Labels stay on the source.

**A. Self-moving mechanical latches / levers / flaps** — **the-words** (metal or any materials as latches or levers that flap or touch; maybe help power, speed, efficiency, fewer moving parts; with flint and other materials); (different material combos, linings, polarization, reverse, diodes); ("…"); item 2 (better shapes or interlocks); ("."); (new designs, shapes, strips and combos).

**Filed** in PPA-17 (64/206,028) claims **75–84**, FIG. 42–43, spec 10.14: a bistable latch that stays in each of two states without holding energy and changes state when moved by recaptured heat, light, fluid flow, or contact; functions include releasing a store, striking a spark, gating light, reversing a path, or opening a coolant bypass; switching pulse only; delivers no more energy than it receives. Claim 76: multi-material layers setting a snap temperature. Claim 77: linings. Later claims: polarizer, spark, pocket release, closed contact with no diode drop, flexure replacing pin/spring/clip, exhaust-only piezo flap. Vent flaps of claims **133–137** are these same latches. Types named in the spec: snap-through, bimetal or shape-memory, flexure, magnetic detent, flow flap, ratchet.

**B. HoldGate / hold-until-change** — **the-words** (two and/or one extra holdgate or latch); – (more/stacked/rotating/modified holdgates at the inner door;; best shapes and combos); (holdgates at clog points for a quick store then release); (two, as a sensor with the tongue device). Early card answers (logged with -era text): "Latch do all 3"; "[card@1721, card@1764]"; "Latch: all three placements as versions."

**Filed:** PPA-17 [0018] defines Hold-until-change (also called a HoldGate) as a storage element that holds a value until a different value arrives and fires only on a change, and points to incorporated **PPA-FS-A (64/205,038)**. That is a **memory / path** element, not a flood-gate body. treated GPU HoldGate placements (receiving end / both ends / receiving end + hub tile) as this family.

**C. Flood / empty / seal and sequenced doors** — **filed** PPA-FS-G (64/205,090) claims a port system to flood, empty, and seal (claim language around a port system; no "latch ladder" wording in the extract). PPA-FS-B has an inner door or gate at a throat (claim 6). PPA-2/3 concern ice/hull flooding, not this latch stack. PPA-4, 5, 6 mention "latch-coordinated laser gating" and "flood-gate or gravity-driven" only as later-methods lists, not as a worked latch design.

**D. Vehicle interlocks (different setting)** — **filed** PPA-1 (64/204,907): drive-inhibit latch; stowage latches; independent interlock channels; hard-wired emergency stop that removes deployment power; drive-inhibit released only when each stowage latch reports secured (claims 1–3 and related). Closest filed *hardware* fail-safe, but it is a service-vehicle bay, not a flood/seal/release computing gate.

**E. Unfiled PN-4 family F6 "latch ladder"** — **optional-written** draft (parts 3101–3104: first latch, diverse second latch, sensors, **release inhibit relay**). Model: P(fail to seal) 5% → 2.5e-4. Mapped (draft only) to PPA-4, FS-B, FS-D, FS-F, FS-G, PPA-15, 16, 17. The fourth part (hard-wired release inhibit, *without* passing through the control layer) is an **optional design choice**; noted "yes to all" at. That is acceptance of an option, not a statement that the owner invented it. Inventorship is for counsel. It is **not** the same rule as (Syldrun plus a standard power cut).

No new sim was built: the power-cut vs bistable-hold point is already in L1. A Syldrun-to-flood-gate interlock was not specified in enough detail to model without inventing a design.

## 2. Tests (worst / mid / best; ASSUMED / model)

| Test | What was measured | Worst / mid / best | What it shows about faster / more efficient / less loss | Source |
|---|---|---|---|---|
| L1 bistable latch vs held solenoid, 1 h | Energy, N switches, hold 0.2/0.5/1 W ASSUMED, E_sw=1 J ASSUMED | N=10: 10 J vs 720 J / N=100: 100 vs 1800 / N=1000: 1000 vs 3600 (latch still lower) | Less hold energy (switches only). Cutting power does **not** move a bistable latch; it **stays** in its last state. | RESULTS-.md |
| L2–L3 exhaust flap | Power from waste flow | 0.048 / 0.81 / 11.2 mW; net **negative** in fan supply flow | Small sensor power only; not a bulk win | |
| L7 flexure parts | Pin hinge (4 parts) vs one-piece | 4→1 / 4→1 / 4→1 (life OPEN) | Fewer parts | |
| L9 closed latch vs series diode | Bus voltage drop | 12 V Si **5.8%** / Schottky **2.5%**; 48 V Si **1.5%** / Schottky **0.6%** | Closed contact latch: **zero forward drop** — this is the "less loss" number | / |
| Sausage-neck shapes, sizes, mats, strips, big+small | Figure of merit; fail-to-seal | FoM **0.095 / 0.107 / 0.476**. Best shape: **bistable snap-gate**. Strips: space winner (**13%** of a segment vs **50%** for a ball) but 8 strips **5.7%** fail-to-seal and flow cost K 0.6. Big+small pilot-operated: seal winner **0.5%** fail (ASSUMED) but **47%** of the segment. Diverse-shape pair + 2-of-3: **0.35%** vs same-shape pair **0.73%** vs single **5.0%**. | Shapes/strips/combos change space, flow, and seal rate. Diversity beats a single latch in the model. | RESULTS-.md |
| Latch ladder | P(fail to seal) | Mid **2.5e-4** (worst **5.0e-4**, best **5.1e-5**), set by a common-cause term; single latch ~**5%**. I2: beta 1% ASSUMED on last stage → **5.10e-05** (x4.9); dropping the strip stage barely changes reliability (**2.67e-04**, +6%) and saves space. | Lower fail-to-seal in the model if diversity is real; extra same-type stages add almost nothing. Beta is ASSUMED. |, I2, FILED-18 |
| HoldGate placements | Capture energy; guardband | All three placements: **50 / 80 / 95%** capture (toggle rate ASSUMED). Receiving end + hub tile: guardband cut **0 / 3 / 6%**, **N+1** latches vs **2N** for both ends. | The preferred placement wins in the model; both-ends kept for two-way lanes. | RESULTS-.md |
| Pair scores (model percentiles) | Combine ranks | e.g. INV010 × HoldGate **99.8th**; core latch × wall switches **98.6th** | Ranking only, not a lab proof | |

Faster / more efficient / less loss, as modeled: zero hold power vs a solenoid (L1); zero contact drop vs a diode (L9); fewer parts (L7); lower modeled fail-to-seal with diverse stages; hub-tile placement uses fewer latches. None of this is a bench result.

## 3. Does this support “isn't used today” / a strong standout?

**Not as a blanket statement.** This run found (and earlier free screens already named) public latch, pilot, magnetic, sensor, and voting art. What the models support is a *possible combination-level* difference in *the* settings (computing core, chamber neck, heat/light/flow-moved bistable uses), with honest NEAR overlap on a flood/seal/release *stack* of magnetic/pin/sensor latches. Counsel has to judge claim scope. Gaps in this free screen are listed in §4.

## 4. Deep free claim-by-claim screen (not an FTO opinion; unpublished applications not visible)

| Document | Link | What it covers (short) | Overlap / gap |
|---|---|---|---|
| US 2026/0297998 A1 | https://patents.justia.com/patent/20260297998 | Magnetic gate latch; spring-biased pins; magnets on a rod; **plural pin mechanisms along the height of a gate**, each with a strike plate; redundancy if the gate is out of plumb | Directly matches the P09 card's "magnetic latches with pins at several heights." This is why the draft called F6 **NEAR**. |
| US 8,319,589 B2 | https://patents.google.com/patent/US8319589B2/en | Magnetic latching solenoid with position sensors (named in the / screen; full claim text not re-parsed line-by-line in this run) | Sensors + magnetic latching already exist. |
| US 7,049,914 | https://www.freepatentsonline.com/7049914.html | Half-latch / full-latch Hall sensing (same prior screens) | Latch-state sensing is public. |
| US 5,967,697 | https://www.freepatentsonline.com/5967697.html | Flood-gate safety device (same prior screens) | Flood-gate safety as a class is public. |
| US 8,291,707 B2 | https://thepatentplace.com/iplibrary/patent-grant/8291707/ | Multi-stage **fuel check valve** (pilot + main) for a gas-turbine injector, not a fence/flood gate | Pilot-then-main staging is public in valves; field is fuel injectors. |
| US 6,474,362 B1 | https://www.freepatentsonline.com/6474362.html | Pilot-operated **latching hydroseal valve**; stays open after pilot is vented; can close if supply pressure fails | Latching valves that hold without a continuous pilot are public. Power/pressure loss can change state (unlike a bistable that stays put). |
| US 9,080,682 B2 | (Fluid Automation; SMA-actuated pilot-controlled latching valve) | Shape-memory alloy moves pilot seals of a latching valve | Heat-moved / SMA latching valves are public. |
| US 10,598,741 B2 / US 2018/0259595 A1 | sensor-on-latch art | Magnet + reed/Hall sensor distinguishes latched vs unlatched | Sensorized magnetic latches are public. |
| US 11,585,132 | https://patents.us/US11585132 | Magnetic safety (pool) gate latch, various heights | Magnetic safety gate latches are sold/patented. |
| US 8,465,063 B1 | https://patents.google.com/patent/US8465063B1 | Double-slot gate latch (livestock) | Multi-point gate latching is public. |
| US 6,822,478; US 7,443,218; US 9,876,488; US 7,631,209 | named in | Data-driven / clock-gating HoldGate-like digital holds | Hold-until-change *as gating logic* is anticipated; kept only a hub-tile + power/cooling signal as combination-only. |
| CN 119042370; CN 120871572 | named in screen | 2-of-3 / diverse 2oo3 voting | Voting redundancy is public. This run did not re-open the Chinese full text (gap). |
| US 2014/0183392 | named in | Primary / secondary / tertiary seals | Multi-seal stacks are public. Full text not re-opened here (gap). |

**What was found:** multi-height magnetic pin latches, magnetic latching with sensors, flood-gate safety devices, pilot-operated latching valves, SMA/heat-actuated latching valves, 2-of-3 voting, and digital hold-until-change gating all exist.

**What was not found in this free pass:** a single patent that clearly recites *the whole combination* (heat/light/flow-moved bistable latch in a computing system, with the sausage-neck strip / big-small / diverse-shape stack, *and* a flood/empty/seal port network). similarly said no one patent read on all six combined families; assembly in a carrier neck was "not found." That is a thin web screen, not a clearance search.

## 5. — Syldrun and standard power cutoff (unsafe-state)

**The words (hedged):** "I'd imagine" Syldrun handles safety, plus the standard "flipping off power" people do.

**What Syldrun files actually describe** (unfiled **SYLDRUN-PROVISIONAL-DRAFT-2026-11-20.md**, not found in the filed PPA-2 extract; PPA-2 is the ice/thermosyphon filing): a software (and, where needed, software-plus-human-side-hardware) **AI containment** system. Layered stop controls: internal self-kill on human command, layers across components, and a human-operated killswitch on the outside. A 100% guaranteed external kill is a **design goal**, not claimed as already achieved. Owner-only **Switchoff** / dead-man / duress (–; codes **named only**, not repeated here). One-way "gates" in that draft are **containment entry paths for marked bad software**, not flood/seal water or coolant gates. The draft itself lists a "human-side power cutoff" as an **illustrative implementation example**, and says such examples "are not themselves named as the specific algorithms unless the owner described them."

**Tests:** Switchoff stand-in tests (abstract intents; no real wipe; not a live unit). No registered sim was found that ties Syldrun to a flood/seal/release **latch-gate** unsafe-state interlock.

**Standard power cut / LOTO (public norm, not the invention):** OSHA 29 CFR 1910.147 requires a physical **energy-isolating device** (breaker, disconnect, line valve, block, or similar) that can be locked in a safe position, then verification and relief of stored energy. Push buttons, selector switches, and **control-circuit relays are not** energy-isolating devices (OSHA interpretation 2003-07-15). Link: https://www.osha.gov/laws-regs/regulations/standardnumber/1910/1910.147

**Conflict / gap (problem, not an answer):** L1 and PPA-17 claim 75 say the bistable latch **holds without power**. Flipping power off, by itself, **leaves the latch in its last state**. That is the opposite of a solenoid that drops on power loss. So "standard power off" does not, on the present tests, move a flood/seal gate to a known safe position unless some other fail-safe (spring, gravity, stored energy, a mechanical isolator) is defined. Syldrun, as written, is a software containment and owner-kill system; a software command is also not, by itself, an OSHA energy-isolating device. the analysis F6 relay was defined as **hard-wired and not through the control layer** — which is a different path than "Syldrun handles it." one pointed unsafe-state rule has not yet been selected.

**Closest filed hardware:** PPA-1 hard-wired emergency stop and "release the inhibit only when every stowage latch reports secured." Different setting.

Sealed notes: Switchoff name, owner/duress codes, and nuclear/secret media — **named only**.

## 6. PROBLEMS still open for the card (not answers)

1. **Unsafe-state rule is not finished.** is hedged ("I'd imagine"). The files do not show Syldrun actually interlocking a flood/seal/release gate. Power-off does not automatically safe a zero-hold bistable latch (L1). Fail-safe direction (fail closed, fail open, or stay put) is not chosen. How this sits next to the earlier acceptance of the analysis hard-wired relay is unreconciled.
2. **Drawing-pointable distinguishing part is not finished.** "Designs, shapes, strips and combos" is a class. The tests have several different winners (snap-gate for overall figure of merit; strips for space; big+small for seal; diverse pair + 2-of-3 for fail rate). The card asked for something the owner could point to on a drawing that makes the stack different from ordinary multi-height magnetic/pin/sensor latches.
3. **"Isn't used on things today" is not supported** by the patents in §4 (especially US 2026/0297998 A1). A standout, if any, would have to be a stated combination or part, not the bare idea of stacked or magnetic latches.
4. Common-cause **beta** and the **5%** single-latch rate are ASSUMED; no bench test.
5. Latch-ladder *numbers and forms* are often **NEW MATTER** on the draft-mapped filings (FILED-18); PPA-17 already has the bistable latch claims; FS-G has flood/empty/seal ports without a latch ladder in the extract.

Sources: words master (-era latch cards, –, –, –); filed extracts PPA-1, FS-A, FS-B, FS-G, PPA-17; RESULTS,; FILED-18; unfiled PPA-21 and MAP (optional F6 labeled as such); SYLDRUN-PROVISIONAL-DRAFT-2026-11-20.md; SYLDRUN-SWITCHOFF--; OSHA 1910.147; patents listed above.
