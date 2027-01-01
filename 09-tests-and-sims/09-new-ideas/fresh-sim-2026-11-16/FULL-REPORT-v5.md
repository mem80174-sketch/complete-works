# FULL-REPORT-v5 — 17 Nov 2026, after (PRIVATE)

America/Los_Angeles. Work started from the pre-v5 backup. **Nothing was filed, sent, published, bought, paid, or contacted.** Not legal, tax, export-control, or investment advice. Legal inventorship is for counsel to confirm. Every performance number below is a stored model figure, not a new simulation and not a lab measurement. Assumptions already marked **(A)** stay **(A)**.

project’s words (verbatim, also in `IDEA-PRISM-OPTICAL-STACK.md` and `DECISIONS-ROUND-2026-11-17.md` §D3):

[Chat quote omitted]

The numbering maps to the v4 report: **1 = alphabet/shapes, 3 = gate timing, 5 = coolant drive, 6 = gravity/flood-gate.** Pre-backup: `*pre-v5-20261117-121433`. Work copy is `CLAIMS-DRAFT-v5.md` (copied from v4; v1–v4 were not overwritten; v4 md5 still `0b646ecfbcf8887f06efd1f6e5776d4a`).

---

## 1. Symbols (v4 item 1) — claims **153–155**

The genus is extended from letters/characters (119–121, 138–140) to **all keyboard and typographic symbols**: punctuation, currency signs, card suits, geometric glyphs, and typographic or Unicode symbols generally. The examples the owner typed (*); ♤ ◇ £ ₩ ~ { }) are species in claim 155, not a closed list. Claims 153 (paths) and 154 (tower / pillar / planform) carry the genus so as not to write a multiple dependent. **FIG. 37** added. These are claim/licence species, not new factory SKUs.

## 2. Gate timing (v4 item 3) — claims **156–158**; claim 21 unchanged

“#3 do all keep mine” adopts every **shutter and cycler form**: all shutter speeds, lengths, sizes and shapes; the phoropter-like cycler in **mechanical, MEMS, and electro-optic** forms; and combinations with the earlier timing (claim 145). New claims 156–158. FIG. 33 already shows the cycler/shutters; no new timing figure was required.

**Claim 21 is not rewritten as the.** “Do all” reasonably covers the v4 gate-timing variants in question. It does not reasonably supply the specific one-window-early rule, which was never in the words. Claim 21 stays an implementation alternate / inventorship class (c) for that rule only. The other timing options remain the (117–118, 143–145, 156–158).

## 3. Hybrid coolant pump (v4 item 5) — claims **159–161**

requested for a pump that uses **heat plus regular electrical power**, using the power the design already saves, if there is space, given the speeds. Claim 159 is that hybrid pump, including electrical power saved by gating or by holding a value until it changes. Claim 160 lists thermoelectric, thermoacoustic, thermosiphon-assist, and vapor/bubble drives as **implementation species of the direction** (counsel confirms). Claim 161 places the pump at the package, base, tray, or rack CDU, with only a micro-assist in a hollow core if space permits. **FIG. 38** added.

### Space

The coolant core is **2.75 mm** wide (c20) or **3.6 mm** (c30), and **11–14 mm** long — already in the specification. That channel cannot hold a rack-module CDU pump. A full hybrid pump belongs at the **package, base, tray, or CDU**. An in-tower micro-assist is only a side option if a tiny pump fits leftover hollow space (the earlier “room to spare”). No micro-pump millimetre that “fits” was invented.

### Power saved vs pump power (existing models only)

From `prism-concept/verification/gating_results.json` (Section 23.15 packages, 24 models; no new run):

| Traffic | Gen-2 (2035) laser saved | Gen-2 package-power % | Gen-1 (today) laser saved | Gen-1 package-power % |
|---|---:|---:|---:|---:|
| 10% bursty | **171.6–292.8 W** | **48.9–50.8%** | **34.5–76.0 W** | **23.2–25.7%** |
| 50% bursty | **85.1–145.2 W** | **24.2–25.2%** | **17.1–37.7 W** | **11.5–12.7%** |
| 10% iid / random | **5.3–9.0 W** | **1.5–1.6%** | (same file: ~0–0.8%) | ~0–0.8% |
| 100% | 0 | 0 | 0 | 0 |

In-stack heat saved remains small (e.g. Gen-2 Premium P at 10% bursty: **10.7 W** instack, vs 292.8 W laser). Those percentages apply to the Section 23.15 packages (hundreds of watts, laser a large share). They are **not** 49% of the later Gen-2 Best T4 wall figure.

On the preferred T4 12-site package (**15,286.3 TB/s at 83.54 kW**): latch gating saves **18–23% of link energy** (0.16 vs 0.207 pJ/b ceiling; 0.22 vs 0.267 Gen-1), not 49% of 83.54 kW. Facility pump intensity already on file is **25 kW of pumps per MW of IT heat (A)** → **≈ 2.09 kW** allocated to an 83.54 kW package. The stored CDU flow of **≈ 160 L/min** is for the earlier **111.36 kW** wall case (`physics_recheck_8.md`). The same water arithmetic at ΔT 10 K and cp 4,180 J/kg·K on **83.54 kW** is **≈ 2.00 kg/s ≈ 120 L/min**. No new ΔP or pump-efficiency was invented, so no new hydraulic watt figure is stated.

**Rank.** Saved laser power on the 23.15 Gen-2 packages (about 170–293 W at 10% bursty, 85–145 W at 50%) can help drive or assist a **small package-level or micro pump**. It does **not** replace a **~2 kW-class** facility / CDU allocation for a T4 module, and a short core-height thermosiphon remains physics-limited (already bounded). Heat assist plus regular electrical power — including saved gating power, and the already-described MHD / magnetic-bearing or ordinary pump — is the practical drive. That is why the hybrid pump is claimed and ranked as a cooling *option* at the package or CDU, not as a substitute for the rack loop, and not as a new TB/s.

## 4. Flood-gate everywhere it fits (v4 item 6) — claims **162–164**

Applied to optical-path setup, blocking, or reconfiguration; **cooling valves / flow control**; **shielding**; and **environmental adaptation**, including space/vacuum, underwater/underground, and hot, temperate, or cold Earth climates (claim 163). Claim 164 combines those uses with the activity signal and/or the hybrid pump. **FIG. 39** added (use FIG. 28 and FIG. 36 with it).

**Speed remains physics-limited:** free-fall over 1 mm is about **14 ms**, on the order of **10^8** unit intervals at 8 Gb/s (UI = 125 ps). Mechanical cyclers and fluid shutters are in the same millisecond class (a published fluidic shutter is ~100 ms). **Not a per-bit TwinPath selector.** Nuclear / reactor uses stay in the separate filing and were not added here.

## 5. Combination sweep and SKU ladder

Axes (methods, named widths, shape genus, materials genus, switch genus, endpoint species, pump type, flood-gate use, environment, C/M/P, Gen-1/2, US/allies/global, component-to-turnkey level, cheapest/mid/best cadence): **7,776,000** theoretical labels. After dropping feature axes that are embodiments rather than factory SKUs: **32,400**. After dominated / unsellable rules (per-bit flood-gate, 0 µm pitch as a product, nautilus as unqualified best, undated Gen-3/4 SKUs, nuclear, unpicked product choices, exploding every symbol or climate into a part number): **kept 178 distinct base offerings and 542 geo-applied.** **Pruned: 7,775,822. New distinct factory SKUs this pass: 0.** JSON: `results/combo_sweep_v5_2026_11_17.json`.

**Why 178 / 542 maximizes money.** Buyers license fields and buy a compact ladder. Multiplying every glyph, material, shutter form, and flood-gate use into factory SKUs would create millions of unsellable part numbers and would not increase likely licence or product revenue. The new features are claimed and licensed as options inside the existing catalogue (174 × 3 fulfillment + 12 IP territories + 8 NDA TS packages = 542). Filing remains a 3-step US / allies / global sequence, not extra products.

| Ladder | SKU | Performance (stored) | First unit | Price / margin / cost |
|---|---|---|---|---|
| **Max best** | Gen-2 Best T4 Private, 12-site, 20 µm | 15,286.3 TB/s at 83.54 kW; rack **16.8×** | **2029-05** | US+allies 1 MW rack COGS **$10.47–10.97 M** (A). **Sale price and margin are not forecast** (no invented ASP). Licence neighbourhood 1–2% typical semiconductor, 3.5–4.5% hardware/know-how; 4.5–5% is the ambitious target. |
| **Middle** | Gen-2 In-between / cost-cap T4, and the Military field | **11.5×**, **$145–152 / TB/s** (US+allies, A) | **2028-08** | Already the mid cadence. |
| **Cheapest / fastest to manufacture** | Gen-2 Cheapest/fastest, bridge base (B0opt) | Best T4 **8,887.2 TB/s**, **8.7×**, yield **87.8%** (A) | **2028-05** | First hardware SKU. Fastest *cash* is still a **licence after filing**, not this factory date. |

**Second-method check (top picks, no new sim):** 7 × 14,597.7 / 1,000 × 1.0133 ÷ (1,400/227) = **16.7887 → 16.8**. Pitch: 20 µm 15,286.3 vs 30 µm 14,754.2, already stored. Gating percentages re-read from `gating_results.json` as in the table above. Nature-screen seed **1116107** was not rerun.

## 6. Downstream updates

- **PRODUCT-LADDER.md §13** — sweep counts and the three-tier ladder; 178 / 542 unchanged.
- **FINANCIALS.md** — live fees now **$7,520 / $7,880**. Envelopes A/B/C unchanged in class. No new COGS or royalty invented.
- **MARKET-MAP.md §14** — buyer map, sourced demand (Yole, LightCounting, TrendForce), and US/allies/global posture unchanged. New features add licence breadth inside existing cooling and environment lines, not new ASPs.
- **BANKROLL-PRICING.md** — +$520 vs v4 does not change which routes cover which tier. $65 provisional first; eval/option for cheapest; funded one-field demo exclusive for in-between / pay-all.
- **Drawings** — FIG. 37–39; FIG. 1–36 not redrawn. Combined `drawings/DRAWINGS-V5-ADDENDUM.pdf`. Index updated. Formal 1.84 and a single *n*/39 rebase remain for a draftsperson.
- **PRIOR-ART-SEARCH-2026-11-17.md** addendum — free keywords only; no claim text pasted; HTTP 200 links only (US4935621A, not the 503 form). No must-fix claim amendment.

## 7. Prior-art notes for the new items (short)

- **Symbols:** US3544192A (letter-shaped optics) plus signage waveguides US20030049007A1, US6550952, US6024476. Risk medium-high if the claim is a bare symbol-shaped guide; lower as a species of this memory-tower path/pillar/planform.
- **Hybrid pump:** US6917522, US9983641B2, US11209215B2, US20070289313A1, US12648120B2 / US20240334662A1. Heat-plus-electric and bubble/thermosiphon assists are a known cooling class. Risk medium-high if bare; lower when the electrical part is *the* saved gating/hold power in this package, with the main pump at the package or CDU.
- **Flood-gate uses:** already US4121884A, US6072924A, US4384761A; plus US4935621A, US6389189, US3708219A. Fluid/gravity valves and liquid optical switches are known, and published fluid shutters are ~100 ms. Risk medium as a generic fluid switch; lower as a slow setup / cooling-valve / shield / climate use here, not per-bit, and not nuclear.

Highest-priority professional reads before a utility are unchanged (stacked-memory optical set, US 2026/0299193 A1, optical-latch set), plus a lawyer-directed read of the hybrid-pump and letter/signage sets for these new dependents. This is not an FTO.

## 8. Claims, fees, check, snapshot

- **14 independent, 165 total** (claims 153–165 added). Independents 1–14 stay floorless. No multiple dependents. No “about” in claim text. No nuclear subject matter.
- Micro-entity electronic office fees: **$7,520** (14/165) = $400 + 11×$120 + 145×$40; or **$7,880** if 17 independents. Issue $258 and maintenance $2,894 are later and not in the go-now total.
- Stringent check: `STRINGENT-CHECK-v5-2026-11-17.md`.
- Snapshot: sha256 `7b04ab440d7a7b9a8123cb88f3d2fb0ed9e886e11b194e391241c6a7a596ac87`. Runtime: about 10 minutes (backup through).

## 9. Questions for project (not decided here)

1. Does the owner want the named hybrid-drive species (thermoelectric, thermoacoustic, thermosiphon-assist, vapor/bubble) adopted in the words, or left as implementation options of “heat plus regular power”?
2. Carried from v4: does the owner want a **taller external heat-driven loop**, or is package/CDU hybrid assist enough?
3. Claim 21’s one-window-early rule is still not the unless that specific rule is stated later. No other leftover timing question is opened by “do all.”
4. No extra named symbol is needed for the genus the owner already directed; only ask if required a particular glyph called out besides the examples the owner typed.
5. Open product choices remain unpicked (named GPU, fabric keep/shrink/drop as a single pick, G2 < 2,048-bit preferred width, 1,440 W-cap 1-tower as a named SKU, T2 hook-up). Fee path P0–P5 and counsel booking stay paused.

## 10. Attribution and standing rules

Elements in claims 153–165 trace to the 12:13 words or to choices the owner adopted. Named pump mechanisms and MEMS/EO device classes are labelled as implementations of the direction. Combinations of only the stated or adopted elements are the combinations. Nothing in this report is a filing, an offer, a sale, or a contact. Original-6 PPA/NP drafts were not edited. `base_v6.py` was not edited. Usage / speed / solo / efficiency: one worker; no new physics sims; stored models reused.

v5 claims md5: `b323de18a05a18864a330affa4e9303c`. v4 left frozen at `0b646ecfbcf8887f06efd1f6e5776d4a`.
