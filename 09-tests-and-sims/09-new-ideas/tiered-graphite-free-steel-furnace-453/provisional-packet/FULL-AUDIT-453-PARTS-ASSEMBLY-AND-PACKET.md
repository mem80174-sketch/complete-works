# FULL AUDIT - #453 v2 - Parts & Assembly + Patent Packet (UNFILED)

Private. Independent audit prepared, for the project.
Scope: `09-tests-and-sims/09-new-ideas/tiered-graphite-free-steel-furnace-453/provisional-packet`.
Requested by and ("Parts n assembly etc").

**Status: READ-ONLY AUDIT. None of the 4 PDFs was edited. Nothing signed, filed, uploaded, paid, or sent.**
Every check below was redone from the files themselves (pdfinfo, pypdf field/appearance inspection, pdftotext, rendered PNGs viewed directly, pixel margin measurement, SHA-256). The earlier `FILING-PACKET-AUDIT-453.md` was not relied on.

---

## PART A - Patent-Packet Compliance

| # | Check | Result | Evidence |
|---|---|---|---|
| A1 | Exact title match | **PASS** | Spec PDF p1, SB/15A title box, SB/16 title field all read exactly `TIERED GRAPHITE-FREE STEEL RECOVERY FURNACE AND CLOSED-LOOP MILL REFINERY`. Drawings PDF metadata title = `DRAWINGS - ` + same title. |
| A2 | Sheet counts | **PASS** | Spec 15, Drawings 10, SB/15A 2, SB/16 3 = **30 sheets** < 100, so $0 size fee and $65 micro-entity fee. All US Letter (612 x 792 pt), none encrypted. |
| A3 | SB/16 stated counts match PDFs | **PASS** | SB/16 "Specification Number of Pages" = 15 (actual 15); "Drawings Number of Sheets" = 10 (actual 10); Drawings and Specification boxes checked; Total fee 65.00. |
| A4 | Inventor / residence | **PASS** | SB/15A First Named Inventor and Name = `the project`. SB/16 = `project A.` / `project`, residence `California`. |
| A5 | Customer Number + correspondence | **PASS** | SB/16 "address corresponding to Customer Number" checked, `REDACTED_CUSTOMER_NUMBER`; , US; tel [REDACTED]. |
| A6 | Email | **PASS** | SB/16 email field = `email-placeholder@example.invalid` (matches #451 and #452 SB/16). |
| A7 | Micro entity | **PASS** | SB/16 Micro Entity box checked, Small Entity unchecked. SB/15A is itself the micro-entity (gross income) certification; its "more than one inventor" box is correctly unchecked (sole inventor). |
| A8 | Signature + date blank | **PASS** | SB/15A Signature and Date fields empty (appearance streams empty). SB/16 signature and DATE fields empty. Verified in field data and visually. |
| A9 | Other SB/16 entries | **PASS** | Govt-interest "No" checked; printed name the project; telephone [REDACTED]. |
| A10 | Visual spot-check of renders | **PASS** | Viewed SB/15A p1, SB/16 p1-p3, all 10 drawing sheets, spec p1, plus 200-300 dpi crops of SB/15A title and drawing sheets 3, 6, 10. SB/15A title is printed in small type but legible (it is page text, not a filled form field; renders correctly). |
| A11 | Reference numerals, drawings vs spec | **PASS** | 79 distinct numerals on the drawings (100-264). Every one appears in the specification (MD and PDF). No spec-only reference numerals; the other 3-digit numbers in the spec are values (e.g., 105 t, 127 s, 137.5 deg, temperatures, kWh). |
| A12 | Drawing margins (37 CFR 1.84) | **PASS** | Content margins: left >= 0.99 in, right >= 0.65 in, bottom >= 0.69 in, top content >= 1.26 in (sheet number "n/10" sits at 0.67 in, inside the top margin as customary). |
| A13 | Spec format | **PASS** | Paragraphs [0001]-[0068] consecutive; 33 claims (1-25 system, 26-28 apparatus, 29-33 method); abstract 134 words; centered page numbers; side/top margins >= 1.0 in. |
| A14 | Leak scan: Syldrun, DOB (July 18 / 1985 / 07/18), nuclear, Step 4, message IDs | **PASS** | 0 hits in text, form-field values, and metadata of all 4 PDFs. ("sealed" hits are only "sealed molten-salt" / "sealed collection".) |
| A15 | Internal invention numbers | **PASS with note** | `ROW-453-STEEL-FURNACE-V2` appears as the docket number on spec PDF p1 and in the SB/16 docket field. This matches the established docket style on #451 (`ROW-451-COAL-REFINERY-V3`) and #452 (`ROW-452-CATCHER-V2-MOON-MARS`), and a docket number is optional. No other #453/#392/#451/#383 references. Optional: blank the docket or rename it if project prefers no numbers at all. |
| A16 | Permissions | **PASS** | Folder `provisional-packet` 700; every file inside 600. |
| A17 | SHA256SUMS.txt | **PASS** | `sha256sum -c` OK for all 4 PDFs. |

**Part A verdict: PASS.** No compliance defect blocks signing. One optional cosmetic note (A15 docket number).

---

## PART B - Parts & Assembly Engineering Audit

Reviewed as a senior metallurgical/mechanical plant engineer asking: could a builder understand how this machine is physically put together, sealed, tilted, relined, and made safe?

### B1. Parts / subsystem map

| # | Subsystem | Verdict | Notes |
|---|---|---|---|
| 1 | Cold shred / eddy-current / XRF-optical / briquette line + molasses binder | **PASS** (minor detail) | Train 104, shredder 106, eddy-current 116, XRF/optical 118, shake/air/magnet/spin 108-114, briquetting 122, cold bin 124, binder 262 all named and connected (FIG. 1, FIG. 9). Minor: no binder dosing/metering or briquette curing/drying step stated. |
| 2 | Tier 2 Al liquation + isolated NaCl-KCl flux + Tier 3 Cu liquation + ultrasonic / pulsed-EM de-wetting | **MINOR / REAL (see B2-6)** | Zones 162/164, flux 264, pulsed-EM coil 186, cooled ceramic waveguide 184 described. Isolation is stated as a goal ("sealed collection and drainage") but the sealing hardware is not described. |
| 3 | Hot-steel hoist/skip/ram 172 (flipped) vs stepped-lateral transfer | **MINOR GAP** | Named "refractory-lined hot-steel hoist, skip, or ram" with lift energy. No detail on bucket/ram materials beyond "refractory-lined", no jam clearing, no transfer lock between zones. |
| 4 | Stationary gas-tight outer shell 132 + coils 138 + Mobius busbars 196 + cooling | **MINOR GAP** | Shell, coils, busbars, heat shield 140 named. Cooling manifolds not named as parts; coil cooling water mentioned only as recovered heat ([0053]). Busbar penetrations through the gas-tight shell not shown. |
| 5 | Nested spherical-bottom crucible 134 + hex tiles 210 + thermal-breathing 204 + self-heal glaze 206 + non-wetting 208 + foil 202 | **PASS** | Lining stack clearly defined and drawn (FIG. 8A). |
| 6 | External cooled hydrostatic 142 / EM 144 tilt bearings + fail-safe catcher lock 146 + stabilizer 148 | **REAL GAP (see B2-1)** | Bearings and lock are named and sized, but the mechanical link from the hot inner crucible out to the cold bearings is not shown or described. FIG. 3 draws the bearing boxes outside the shell with only a short stub line to the shell wall. |
| 7 | Two-sided double-tilted lock-and-pour 150/152, lips 154/156, chambers 158/160, inert-gas push 180/182 | **MINOR GAP** | Mechanism described. Heated slag/copper launders and heated spout lips are not specified; no launder numeral exists. |
| 8 | Twin shared-bus crucibles 134/135, inverter 188, buffer 242, bus 250 | **REAL GAP (see B2-7)** | Sharing is described and claim 14 adds a controller. The high-current changeover device is not specified; FIG. 6 shows an unlabeled "INVERTER SWITCH" whose dashed lines run to the catcher locks, not to the coils. |
| 9 | Dry spinning-cup / fluidized sand-clay granulator 228, medium 230, classifier 256, heat path 232 | **PASS** | Well defined (FIG. 7). |
| 10 | Sealed 300-600 C molten-salt store 234, ORC 238, TEG 240, baghouse 222 / Zn-Fe 224, CO2 mineralization 226, ZLD 236, bypass damper 246, battery buffer 242 | **PASS** (minor) | All present in spec and FIG. 7. Minor: FIG. 7 draws the bypass damper 246 hanging off the baghouse outlet rather than as a side branch off the off-gas duct. |

### B2. Critical interface and assembly stress checks (ranked by importance)

1. **Trunnion / bearing pass-through and gas-tight seal - REAL PARTS/ASSEMBLY GAP.**
   The spec says the bearings are "mounted on the cool outer side of the heat shield 140" ([0038]) but never says what carries the 150 t crucible load from inside the hot shell to those bearings. The words trunnion, bellows, and labyrinth appear 0 times. FIG. 3 shows no shaft from crucible 134 to bearings 142/144, and the catcher lock 146 and stabilizer 148 are drawn tied to the outer shell, not to the crucible. As drawn, a builder cannot see how the crucible is held, tilted, or kept sealed.
   **1-line fix:** Add a pair of hollow, water-cooled trunnion shafts fixed to the inner crucible's support cradle, passing through the shell wall inside insulated sleeves, each sealed by a flexible metal bellows plus a rotary labyrinth/gas seal, ending in the cooled hydrostatic/EM bearing housings outside; show them on FIG. 3.

2. **Water-cooled coil vs molten-steel steam-explosion safety - REAL PARTS/ASSEMBLY GAP.**
   "leak", "steam", "explosion", "run-out", "emergency", "interlock" appear 0 times. Only a fail-open bypass damper 246 for furnace draft is specified ([0052]). Standard induction practice needs coil-water leak detection, ground/earth-leakage monitoring of the lining, an emergency run-out pit sized for a full heat, and power-trip interlocks.
   **1-line fix:** Add a paragraph and claim: coil cooling-water flow/conductivity leak detection, crucible ground-leak (lining wear) electrodes, an emergency run-out pit under each crucible sized for the full bath plus slag, and automatic power trip / tilt-to-safe interlocks.

3. **Refractory relining and maintenance access - REAL PARTS/ASSEMBLY GAP.**
   "relining", "maintenance", "clamshell", "flange" appear 0 times; induction linings wear out after a limited number of heats and must be replaced.
   **1-line fix:** Specify a bolted split (clamshell) flange or removable top lid on the stationary outer shell, plus lifting lugs/cradle, so the nested inner crucible can be lifted out and swapped as a unit (with a spare relined crucible ready).

4. **Gas-tight charging and tapping penetrations - REAL PARTS/ASSEMBLY GAP.**
   The shell is repeatedly called "gas-tight", but nothing describes how stripped steel/briquettes enter it or how liquid steel, slag, and copper leave it without breaking the inert atmosphere. No charging lock, door, tap hole, or launder penetration is specified.
   **1-line fix:** Add a double-door inert-gas charging lock on top of the shell and sealed, heated tap/launder penetrations (with slide gates) for steel, slag, and copper outlets.

5. **Differential thermal expansion - REAL PARTS/ASSEMBLY GAP (moderate).**
   Only the refractory "thermal-breathing layer 204" addresses expansion ([0051]). There is no clearance, slip joint, or expansion allowance between the hot inner crucible/cradle and the cool shell, trunnions, or bearings, and no statement of how the coil air gap stays constant as the crucible grows ~1.5-2%.
   **1-line fix:** Add radial expansion clearance around the inner crucible, sliding/expansion joints at one trunnion (fixed + floating bearing), and note that the spherical bottom keeps the coil gap within tolerance across expansion.

6. **Isolated Tier 2 salt-flux vapor/fume seal - REAL PARTS/ASSEMBLY GAP (moderate).**
   [0065] and claim 23 say chloride is "kept strictly isolated inside Tier 2 by sealed collection and drainage", but no hardware is named for salt vapor/fume, which will travel with the gas stream toward Tier 3/4 and the off-gas.
   **1-line fix:** Specify a sealed Tier 2 chamber with its own dedicated exhaust to a chloride condenser/scrubber and separate salt/aluminum drain pot, with gas-lock baffles or pressure zoning between Tier 2 and Tier 3/4.

7. **Twin-crucible high-current switching - REAL PARTS/ASSEMBLY GAP (moderate).**
   [0045] only says "Switching the inverter output between the crucibles"; no switch type or rating. FIG. 6 "INVERTER SWITCH" is unnumbered and its dashed lines connect to the catcher locks 146 instead of the coil circuits.
   **1-line fix:** Specify water-cooled high-current changeover disconnect switches (or a dual-output inverter) with break-before-make interlocks, give it a reference numeral, and redraw FIG. 6 so the switch feeds each crucible's coils.

8. **Hot-steel hoist/skip/ram and spout freeze-up - MINOR GAP.**
   Hoist 172 is "refractory-lined" only; no jam-clearing, no heated lips/launders on slag or copper pours 154/156.
   **1-line fix:** Name heat-resistant alloy or refractory-lined skip/ram with a poker/clean-out port, and induction- or burner-heated slag/copper pour lips and short heated launders.

9. **Cooling manifolds, busbar and power-lead penetrations - MINOR GAP.**
   **1-line fix:** Add one sentence naming water-cooled coil manifolds and sealed, insulated busbar/power-lead penetrations through the outer shell wall.

10. **Cold-line binder detail - MINOR GAP.**
    **1-line fix:** Add molasses/sugar binder dosing (spray/metering) and optional low-temperature drying before charging.

11. **Drawing clarity - MINOR GAP.**
    FIG. 7 bypass damper 246 is drawn off the baghouse outlet; FIG. 5C "Mobius busbar" is drawn as a flat figure-eight rather than a half-twist band.
    **1-line fix:** Move 246 to a side branch on the off-gas duct; optionally redraw 196 as a twisted band.

### B3. What passed solidly
- Process flow and zoning (cold pre-sort, Al/Cu liquation, induction melt, non-graphite slag heater) are clear and consistent across spec, claims, and drawings.
- Normal / flipped + forced down-draft / stepped-lateral orientations are clearly laid out (FIG. 2A-2C).
- Lining stack, vessel shapes, coil spacing, Mobius conductors, dry sand/clay granulation, molten-salt store, ORC/TEG, baghouse, CO2 mineralization, ZLD, and battery buffer are concretely defined.
- Fail-safe catcher lock concept and the honest statement that passive diamagnetic levitation is not relied on at full scale.
- Reference numerals are fully consistent (79/79).

### B4. Parts & Assembly verdict
**Buildable as a concept, but not yet fully assembled on paper.** Seven REAL parts/assembly gaps (items 1-7), the most important being the missing trunnion/seal pass-through, water-coil steam-explosion safety, relining access, and charging/tapping penetrations. None of these requires changing the invention; each is a short clarifying paragraph plus small drawing additions, and adding them before filing gives the provisional better support for later claims.

**Recommendation:** If project wants, patch items 1-7 (and optionally 8-11) into the spec and drawings before signing. The 30-sheet packet has plenty of room under 100 sheets. No PDFs were changed in this audit.
