# Own power unit + plug-in source, applied to everything (idea,  "apply to everything")

PRIVATE.. Lean run. Nothing filed, sent or paid. NOT in PPA-17; staged as a PPA-18 candidate.

**The idea (the):** like extension cords and power boxes that have their own power unit and also plug into a wall source, give every invention its own local power unit while it can still plug into an outside source. **Public base:** power strips and UPS units with built-in batteries, and battery-backed devices. **Ownership label:** combo WITH PUBLIC PIECES.

## First-order physics (public formulas; device values OPEN)

- **Ride-through time:** t = E_store × η / P_load. All three values are OPEN per item.
- **Store sizing:** E_store = P_load × t_needed / η. The mass follows from the specific energy of the chosen store (cell or chemistry choice OPEN).
- **Worst / mid / best:**
  - worst: no gain where the source never dips, and the store adds weight, cost, heat and failure modes;
  - mid: the store covers short dips and peaks, so the outside feed can be sized nearer average than peak;
  - best: an item runs unplugged between docks or charge points, or keeps safe-stop and state through a full outage.
  All values OPEN until a real load and store are picked.
- **No energy is created.** The local store only shifts energy in time. Each charge-discharge cycle loses some energy, and the round-trip efficiency is OPEN per store.

## Self-overlap (already the, already on record or filed)

- #12 rack backup light sources (FS-G)
- #26 battery like on the HBM
- #55 conduit / charger box that stores and boosts
- #56 small power cube, a shared buffer
- #86 stores as a source
The new part is applying "own unit + plug-in" as a rule to every item, and pairing it with the control layer's timing.

## Where it helps: 180 of 266 rows matched at least one fit area

The keyword match is broad (180 rows hit at least one fit area). The top 10 below were picked by judgment from those matches, weighing their existing tier tags; this is not a score.

Top 10, picked by the parent from the matched rows and the tier tags (see OWNPOWER-FITS.json for all matches):

| # | Row | Item | Fit | Why (first order) | Tags (cited) |
|---|---|---|---|---|---|
| 1 | #265 | SUPERUNIT: the rack board piece (#11 base / interposer / package boar… | ride-through, safe stop | each superunit cell or board keeps a local store and also plugs into the rack feed, so it rides through dips and can be swapped while powered | FAST SUPPLY MAX MAXPROFIT · PARTNER-ABLE |
| 2 | #264 | All-in-one super cable, or most or some in one: a new cable connected… | per-segment power | stores at segments or ports of the super cable feed emitters and links locally; one cut does not drop the whole run | SUPPLY MAX MAXPROFIT OPTIONS · PARTNER-ABLE |
| 3 | #3 | Co-located power island and modular compute campus (working name: Wel… | peak-shave | campus blocks size the grid tie for average load while local stores cover peaks; extends the existing curtailable tie | SUPPLY UPPER MAX MAXPROFIT · PARTNER-ABLE |
| 4 | #40 | Control layer coordinating paths, stores, recycle, cooling, and dispa… | safe stop | the control layer and its stop path run on their own store when outside power is cut (pairs with #107 and the owner stop) | CHEAP FAST UPPER MAXPROFIT OPTIONS · LICENSE-ONLY |
| 5 | #10 | Pulsed or change-only light source used with the latch, with later pu… | per-segment power, ride-through | pulsed or change-only light sources draw short bursts from a local store and refill it slowly from the feed | SUPPLY UPPER MAX MAXPROFIT OPTIONS · PARTNER-ABLE |
| 6 | #9 | Hold-until-change storage latch, including later clog-point placements | ride-through | the hold-until-change latch keeps its held state through a supply dip | SUPPLY UPPER MAX MAXPROFIT OPTIONS · PARTNER-ABLE |
| 7 | #1 | Self-propelled service and care vehicle with interlocked deployable w… | off-grid/mobile | vehicle and work bay run unplugged and plug in at base (shore-power style); regen braking refills the store | SUPPLY MAX M-GATED · PARTNER-ABLE |
| 8 | #4 | Orbital solar compute blocks and rechargeable energy-return packs (wo… | off-grid/mobile | orbital blocks already carry stores; energy-return packs are the plug-in side | SUPPLY MAX M-GATED · PARTNER-ABLE |
| 9 | #12 | Rack power, cooling, and backup light sources; alternate pillar emitt… | ride-through (self-overlap) | already the: rack backup light sources; the new rule extends it to every rack part | FAST SUPPLY MID UPPER MAXPROFIT OPTIONS · PARTNER-ABLE |
| 10 | #261 | A stripped path architecture with no store and no store-feed, just pa… | per-segment power (tension) | the stripped path has no store by design; small own-power units at endpoints only would keep it stripped. project to decide | SUPPLY UPPER MAXPROFIT OPTIONS · PARTNER-ABLE |
## Also applies to the new PPA-17 items (no change to the PPA-17 files)

- **Core A light-decoded core (PPA-17):** ride-through, per-segment power. timed sources and hold-until-change registers keep state on a local store.
- **Converter Z converter body (PPA-17):** ride-through, harvest buffer. lane warm-up and feedback run on a local store; recaptured heat charges it, capped at the unused remainder.
- **Energy combos :** harvest buffer. phase-change store, thermoelectric and radiative outputs feed a local electric or thermal store, then the outlet feed.

The full list of all matched rows is in OWNPOWER-FITS.json. Prior art: UPS and battery backup, battery-backed power strips, and per-node backup are public. A claim would rely on the combinations (per-segment stores in the chambered cable, per-unit stores in the superunit timed by the control layer, and so on). Counsel should check before any PPA-18.

## Sims (first order, public values; worst / mid / best; loads OPEN)

Ride-through per kg of store per kW of load: t = e × 3600 × η / 1000 s. (A) marks a scan bracket of public typical cell values, not measured data.

| Store | Specific energy (Wh/kg) (A) | Round-trip η (A) | Ride-through, min per kg per kW |
|---|---|---|---|
| Supercapacitor | 3 / 5 / 10 | 0.90 / 0.95 / 0.98 | 0.16 / 0.29 / 0.59 |
| Lead-acid | 25 / 35 / 45 | 0.70 / 0.80 / 0.85 | 1.05 / 1.68 / 2.29 |
| LFP Li-ion | 90 / 130 / 160 | 0.88 / 0.92 / 0.95 | 4.75 / 7.18 / 9.12 |
| NMC Li-ion | 150 / 220 / 270 | 0.88 / 0.92 / 0.95 | 7.92 / 12.14 / 15.39 |

- **Mass to carry 1 kW for 4 minutes on NMC:** 0.51 / 0.33 / 0.26 kg of cells (cells only; pack overhead OPEN).
- **Cross-check against a public spec:** the Open Compute Open Rack V3 BBU requires at least 3 kW for at least 4 minutes from an 11S6P pack of 18650 cells (at least 1.5 Ah, 3.6 V nominal). That pack holds 356 Wh against the 200 Wh needed, a margin of 1.78×, so this arithmetic is consistent with an industry spec.
- **Reading:** supercapacitors cover sub-second to seconds-long dips (pulsed sources, latch hold, safe-stop). Li-ion covers minutes (rack and superunit ride-through, peak shaving). Hours-long or unplugged running (vehicles, orbital, campus) needs much larger stores, sized per load (OPEN).
- **Checks (5/5 pass):**
  1. units (Wh/kg × s/h ÷ W = s/kg);
  2. independent re-derivation (220 × 0.92 × 3.6 = 728.6 s);
  3. the OCP spec cross-check;
  4. conservation (delivered = stored × η, never more than stored);
  5. no invented loads (all OPEN).

## Prior art (generic search terms only; no claim text or secrets used)

| Area | References | Overlap | Claim-around |
|---|---|---|---|
| Rack-level battery backup | US 8,384,244 (Microsoft, rack power unit with battery packs to the DC bus); US 9,141,164 (Dell, rack BBU element charging from and discharging to the busbar); US 2017/0047772 (Schneider, distributed UPS in the rack); OCP Open Rack v2/V3 BBU specs | VERY HIGH for a battery per rack | Do not claim a battery in a rack. Claim per-segment stores in the chambered cable, per-cell stores in the superunit, and store-timed release under the control layer together with the recapture cap. |
| Plug-in devices with built-in batteries | US 9,660,463 (power strip with a battery cavity); US 12,738,762 (power adaptor and outlet with battery backup); US 5,648,712 | VERY HIGH | Public base only, as noted. |
| Memory backup power | US 2017/0123476 (DIMM-form-factor backup battery for NVDIMM) | HIGH for memory ride-through | Claim only the latch-hold with fire-on-change at very low power, as a dependent. |
| Vehicles with plug-in plus onboard storage | US 2020/0031238 (EV battery as backup via EVSE) | VERY HIGH | Dependent only, on the carriers. |

**Bottom line:** the base concept is public everywhere. Patent value, if any, is only in the specific placements (per-segment stores in the chambered super cable, per-cell stores in the superunit, emitter-local stores for pulsed sources, and the control layer timing charge and release against a ledger that caps recapture at the unused remainder). Expect narrow claims. Counsel should decide whether a PPA-18 is worth $65.

## PPA-18 staging note
SUPERSEDED: merged into PPA-17 (10.11, FIG. 37–38, claims 51–57). No separate PPA-18.
