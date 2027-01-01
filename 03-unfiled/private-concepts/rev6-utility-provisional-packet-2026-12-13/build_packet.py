#!/usr/bin/env python3
# Builds the Rev 6 utility provisional packet (spec DOCX + PDF, drawings PDF, cover sheet text).
# To change the Attorney Docket Number, edit DOCKET below and rerun: python3 build_packet.py
DOCKET = "MYSTERIUM-HX6-001"
import json, os, re, subprocess, sys
OUT = os.path.dirname(os.path.abspath(__file__))
SPEC = "/workspace/legal/private-concepts/rev6-hex-diamond-drawerfree-2026-12-12/console-hex-diamond-spec-rev6-2026-12-12.json"
SCH = "/workspace/legal/private-concepts/rev6-utility-schematics-2026-12-13"
d = json.load(open(SPEC))
dd = json.load(open(os.path.join(SCH, "rev6_derived_dimensions.json")))
m = d["modeled_results_rev6"]
ct = d["controller_trigger_and_handle_rev6_fig3_2026_12_13"]
TITLE = "Drawer-Free Upside-Down Hex Diamond Game Console Ecosystem With Center Hot Core Top-Exhaust Cooling, Removable Storage Cartridges, Separate Companion Dock, Split Morph Controller, Handheld Unit, and Forearm-Strap Swivel Holsters"
INVENTOR = "the project"
R = repr
USED = set()
def ref(s):
    def rp(mm):
        USED.add(mm.group(1)); return mm.group(1)
    return re.sub(r"\{(\d{2,3})\}", rp, s)

doc = []  # (kind, payload)
def H(t, lvl=1): doc.append(("h%d" % lvl, t))
def P(t): doc.append(("p", ref(t)))
def T(head, rows): doc.append(("t", (head, [[ref(str(c)) for c in r] for r in rows])))

# ---------------- front matter ----------------
doc.append(("title", TITLE))
doc.append(("center", "UNITED STATES PROVISIONAL PATENT APPLICATION"))
doc.append(("center", "Inventor: " + INVENTOR))
doc.append(("center", "Attorney Docket Number: " + DOCKET))
doc.append(("center", "Entity status: Micro Entity"))

H("TAG KEY")
P("Every number in this specification carries, or sits in a sentence or table that carries, one of these tags: [PUBLISHED] a value taken from a published standard, patent or datasheet; [MODELED] a result of the lumped thermal-acoustic network model (not CFD and not prototype data); [DERIVED] a value calculated from the drawn geometry or from other stated values; [ASSUMED] an engineering assumption to be checked on a bench; [NOMINAL] a broad design range given so that the disclosure supports variation. Values are reported as computed and are not rounded.")

H("FIELD")
P("The disclosure relates to home video game and computing consoles and their accessories, and more particularly to a drawer-free console housing in the shape of an upside-down hexagonal diamond with a center hot core and top exhaust cooling layout, removable solid-state storage cartridges, a separate companion screen dock case, a split and joinable (Morph) game controller with a reinforced pivoting trigger, a handheld companion screen unit, and forearm-strap swivel holsters with a universal quick-release latch.")

H("BACKGROUND")
P("Home consoles are commonly box-shaped or tower-shaped housings with one or two large fans. Many place intake and exhaust openings so that warm air can leave toward the player or toward a wall, and many devote internal height to drawers, trays or drive bays that limit the height available for heat sink fins. Storage expansion is usually done with proprietary cards or with internal drives that require opening the housing. Controllers are usually one-piece or, where detachable, slide onto a handheld body and are not shaped to the hand as a joined pair. Controller triggers are often thin parts hung from a small tab, which can crack under repeated or excessive force. Accessories that hold a device on the forearm are usually phone holders and do not dock a game controller half, a handheld or a keyboard half with a common latch.")
P("The embodiments below address these points with one integrated ecosystem in which each part is made from commercial, off-the-shelf class components and is designed to work with the others.")

H("PRIOR ART CONSIDERED")
P("The following references were located and each was opened live at the USPTO full-text image server on Dec 13, 2026 (HTTP 200, PDF); the title, number and assignee below were read from the first page of each patent [PUBLISHED]. They are cited only to show the general state of the art and to distinguish the combination disclosed here; nothing in this application asserts any of them as the work.")
PA = [
 ("Hexagonal or faceted electronic housings", "US 10,462,929 B1", "Cooling of a Compact Electronic Device", "Plume Design, Inc.", "10462929",
  "A compact six-sided device with a fan module, side intake and side exhaust through an air gap under a top cover. It does not disclose an upside-down hex diamond with an outward flare to a waist, a faceted crown carrying a top exhaust fan, a lowered vapor chamber under a full-height fin ring, or a game console ecosystem."),
 ("Hexagonal or faceted electronic housings", "US 12,575,040 B2", "Stackable Modular Electronic Device System and Associated Devices", "Benjamin K. Sharfi (applicant and inventor; no assignee listed)", "12575040",
  "Stackable hexagonal or rectangular extruded modules locked together in a honeycomb. It does not disclose a single console shell with flare, waist and crown, or the cooling, cartridge and controller features described here."),
 ("Console cooling, top exhaust", "US 10,178,797 B1", "Split Airflow Cooling Module", "Microsoft Technology Licensing, LLC", "10178797",
  "A blower and heat sink with airflow divided to separate outlets. It does not disclose Layout G (front 92 mm intake behind a chin louver, two 120 mm rear-facet exhausts, two 80 mm lower-side assist intakes and a 140 mm top exhaust with positive top flow in every mode) or the drawer-free fin stack."),
 ("Console cooling, top exhaust", "US 9,756,761 B2", "Electronic Apparatus", "Sony Corporation; Sony Interactive Entertainment Inc.", "9756761",
  "A cooling fan and an air-flow-path cover holding a heat sink, using a frame as a heat-radiating member. It does not disclose a central hexagonal hot-core board, a lowered vapor chamber, a full-base aluminum spreader over a cooled foot gap, or a hex diamond shell."),
 ("Vapor chamber cooling", "US 12,490,404 B2", "Centrifugal Fan Module", "Delta Electronics, Inc.", "12490404",
  "A centrifugal fan module with a vapor chamber and heat sink inside a housing with an outlet in the top cover. It does not disclose a console shell, a fin ring radius band, the stack order from base spreader to top fan, or the cartridge and controller ecosystem."),
 ("Removable storage cartridges", "US 11,520,311 B2", "High Performance Removable Storage Devices", "Microsoft Technology Licensing, LLC", "11520311",
  "A removable storage card slot with thermal management that biases the card against a heat-management surface. It does not disclose the 60 x 45 x 8 mm aluminum universal cartridge holding an M.2 2242-class drive that fits both the console bay and a companion screen edge slot, nor the separate write-protected save flash."),
 ("Removable storage cartridges", "US 9,772,662 B1", "Linear Push-Push Mechanism for Removable Storage Cartridge System", "Western Digital Technologies, Inc.", "9772662",
  "A push-push lock and eject mechanism for a removable SSD cartridge. It is cited for the general push-push eject function only; the cartridge, bay placement and console integration here differ."),
 ("Split or joinable controllers", "US 9,724,601 B2", "Game Controller", "Nintendo Co., Ltd.", "9724601",
  "A controller that slides onto a rail on a handheld main unit. It does not disclose two halves that join to each other at a magnetic morph seam with tapered pins and bayonet hooks through a reinforced squeeze-proof bridge, with inverted-V grips canted, raked and twisted to the hands."),
 ("Split or joinable controllers", "US 8,882,597 B2", "Hybrid Separable Motion Controller", "Sony Computer Entertainment America LLC", "8882597",
  "Two controller portions that join with magnets and can be used together or apart. It does not disclose the bridge, the lowered integrated thumb face, the eight-wedge button rings, the index trio of stepped bumpers and a reinforced trigger, or forearm holster docking."),
 ("Trigger travel stops", "US 10,446,344 B2", "Hair Trigger Travel Stop With On-Demand Switching", "Microsoft Technology Licensing, LLC", "10446344",
  "A controller trigger whose travel can be switched between a short stop and full travel. It does not disclose a normal-C or reverse-C trigger with a thick root hub, a steel pivot pin running through both grip side walls into bosses, a stiffening rib on the back spine and a fixed hard over-travel stop."),
 ("Forearm-mounted holders", "US 8,662,362 B1", "Apparatus and Method for Supporting and Operating an Electronic Device Upon a User's Forearm", "James W. Bastian and Thomas W. Bastian (applicants; no assignee listed)", "8662362",
  "A forearm-strapped holder for a phone. It does not disclose inside-forearm swivel-down and outside-forearm flip-back stow modes, or one ambidextrous quick-release latch that docks controller halves, a unified controller, a handheld, keyboard halves and a mouse."),
 ("Forearm-mounted holders", "US 9,526,321 B1", "Forearm Mounted Holster for Quick Access to Handheld Device", "Corey Nyako (applicant and inventor; no assignee listed)", "9526321",
  "A forearm holster for stowing and quickly releasing a handheld device. It does not disclose game controller docking, the brace lengths, the swivel modes or the shared dovetail latch."),
 ("Docks", "US 10,010,789 B2", "Information Processing System, Information Processing Device, Controller Device and Accessory", "Nintendo Co., Ltd.", "10010789",
  "A cradle that connects a handheld device for output to a television. The companion dock here is instead a separate matching case that stores and charges the companion screen beside the console, so the console needs no drawer, tray or hang-on bracket."),
]
T(["Area", "Number", "Title", "Assignee or applicant", "Verified link"], [[a, n, t, s, "https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/" + k] for a, n, t, s, k, _ in PA])
for a, n, t, s, k, dist in PA:
    P(n + " (" + t + "): " + dist)
P("The combination disclosed here, taken as a whole, differs from each reference above: a drawer-free upside-down hex diamond console whose freed underside height goes to a taller fin stack, Layout G airflow with a positive top exhaust, a universal storage cartridge shared by the console and a companion screen, a separate companion dock case, a split Morph controller with a reinforced trigger, and forearm-strap swivel holsters sharing one latch across devices.")

H("SUMMARY")
P("In one embodiment, a console housing {10} has a flat hexagonal base, outer flare facets rising at 8.0 deg outward to a girdle waist, and an inward faceted crown that closes to a flat top hexagon holding a 140 mm top exhaust fan {14}. A central hexagonal FR-4 hot-core board {22} carries the processor, graphics, regulators, power stage and storage, including a console internal NVMe drive of 2 TB [NOMINAL] in an M.2 site on the board, under a lowered central vapor chamber {18} and a fin ring {20}. An inverted-bowl internal ceiling {12} guides warm air up to the top fan. Because no internal drawer or tray is present, the underside height is used for taller fins. A full-base aluminum spreader {24} over a 6.0 mm under-base air gap {26} sheds regulator and power heat into incoming air. A front 92 mm intake fan {28} sits behind a chin louver {30} with a pop-out dust filter cartridge {32}; two rear 120 mm exhaust fans {36}, two lower-side 80 mm assist intakes {38} and a middle rear I/O bay {40} complete Layout G.")
P("The same shell is offered in three sizes: Flagship {60}, Sleek {62} and Compact {64}. A universal storage cartridge {90}, and an optional XL cartridge {92}, fit a flush dual-size cartridge bay {34}, which is built to the full XL size and has spring-loaded side walls that rest at a width slightly less than the width of the universal cartridge {90} and press on whichever cartridge is inserted. A separate companion dock case {80} stores the companion screen {200} and its charging pad {84}. A split Morph controller {100} joins at a reinforced bridge {104}, and each half has a lowered thumb face {108}, a thumbstick {110}, an index trio of bumpers {116}, {118} and a reinforced trigger {120}. A handheld {202} and forearm-strap holsters with a universal quick-release latch {220} complete the ecosystem.")

H("BRIEF DESCRIPTION OF THE DRAWINGS")
P("FIG. 1 is an internal cross-section and airflow view of the drawer-free upside-down hex diamond console, with a plan view of fan Layout G.")
P("FIG. 2 shows the three drawer-free sizes in outline, the rear view with the I/O bay, the separate companion screen dock case, the universal and XL storage cartridges, and Detail G, a two-state top view of the dual-size cartridge bay {34} with its funnel lead-in, showing the spring-loaded side walls with the universal cartridge {90} inserted and with the XL cartridge {92} inserted.")
P("FIG. 3 shows the Morph controller in orthographic views, unified and split, with Detail A (thumbstick section), Detail B (index trio and reinforced normal-C trigger, side), Detail C (frontstrap pockets), Detail D (reinforced bridge), Detail E (alternate reverse-C trigger) and Detail F (pivot pin section through both grip side walls).")
P("FIG. 4 shows the companion screen, the handheld unit, the forearm-strap swivel holsters in inside and outside mounting modes, mid-air split keyboard use, and the universal quick-release latch, and, in added edge views, the headset jacks and ports of the companion screen and the handheld, and the handheld with the Morph controller halves attached on its side rails.")

# ---------------- detailed description ----------------
H("DETAILED DESCRIPTION")
g = d["geometry"]; ss = dd["shell_sizes"]; vs = dd["vertical_stack_from_base_underside"]
H("1. Console shell and three sizes (FIG. 1, FIG. 2)", 2)
P("The outer shell {10} is an upside-down hexagonal diamond. Flagship {60}: base flat-to-flat " + R(g["base_F2F_mm"]) + " mm [DERIVED], height 150.0 mm, waist 50.0 mm above the base, flare 8.0 deg (flare facets " + R(ss["flagship_318p697x150"]["flare_facet_from_horizontal_deg"][0]) + " deg from horizontal [DERIVED]), waist flat-to-flat " + R(ss["flagship_318p697x150"]["waist_F2F_mm"]) + " mm [DERIVED], top flat-to-flat 191.218 mm, base corner-to-corner " + R(ss["flagship_318p697x150"]["base_corner_to_corner_mm"]) + " mm [DERIVED]. The top hexagon is rotated 30 deg so the crown breaks into 12 triangular facets at " + R(ss["flagship_318p697x150"]["crown_facet_from_horizontal_deg"][0]) + " and " + R(ss["flagship_318p697x150"]["crown_facet_from_horizontal_deg"][1]) + " deg from horizontal [DERIVED].")
P("Sleek {62}: the same base " + R(ss["sleek_318p697x140"]["base_F2F_mm"]) + " mm with height 140.0 mm, crown facets " + R(ss["sleek_318p697x140"]["crown_facet_from_horizontal_deg"][0]) + " and " + R(ss["sleek_318p697x140"]["crown_facet_from_horizontal_deg"][1]) + " deg [DERIVED], fin height " + R(ss["sleek_318p697x140"]["fin_h_mm"]) + " mm [DERIVED]. Compact {64}: a footprint range of 290-300 mm base flat-to-flat at 150.0 mm height [NOMINAL]; at 290 mm the base corner-to-corner is " + R(ss["compact_290x150"]["base_corner_to_corner_mm"]) + " mm and the crown facets are " + R(ss["compact_290x150"]["crown_facet_from_horizontal_deg"][0]) + " and " + R(ss["compact_290x150"]["crown_facet_from_horizontal_deg"][1]) + " deg [DERIVED]. The chin louver is the first part to bind as the footprint shrinks: " + d["modeled_results_rev6"]["variant_C_fan_geometry_limit_note"] + ".")
P("The front face is solid with no exhaust aimed at the player; vents are only on the rear, sides and top. Tool-free pop-out magnetic vent cartridges use keyed bosses with 8 x 4.0-5.0 N or 6 x 6.0 N magnets for 10-25 N net retention [NOMINAL]; a side vent cartridge of 120 x 50 mm sits on the front-left and front-right facets. Structural load-node ribs sit under predictable load points.")
H("2. Vertical stack and internal cooling parts (FIG. 1)", 2)
h = vs["H150"]
P("Datum z = 0 is the shell base underside; the feet {26} hold the floor at z = -6.0 mm, giving the 6.0 mm under-base air gap. Stack for the 150.0 mm shell [DERIVED]: full-base aluminum spreader {24} z " + R(h["full_base_aluminum_spreader_plate_mm"]) + " mm; hex FR-4 hot-core board {22} z " + R(h["hex_FR4_board_mm"]) + " mm; thermal pad z " + R(h["thermal_pad_mm"]) + " mm; lowered central vapor chamber {18} z " + R(h["central_vapor_chamber_mm"]) + " mm; fin stack {20} z " + R(h["fin_stack_mm"]) + " mm, fin height " + R(h["fin_height_mm"]) + " mm, fin ring radius 45-75 mm; top plenum under the inverted-bowl ceiling {12} z " + R(h["top_plenum_and_inverted_bowl_ceiling_mm"]) + " mm; top 140 mm fan {14} and 45 deg rear-pointing top louvers {16} in the zone z " + R(h["top_140_fan_plus_louvers_reserved_zone_mm"]) + " mm. The top fan frame depth of 25.0 mm and the 3.0 mm roof skin are [ASSUMED]. The top fan is shifted 5.0 mm rearward. For the 140.0 mm shell the fin stack is z " + R(vs["H140"]["fin_stack_mm"]) + " mm [DERIVED].")
fi = dd["front_92_intake_behind_chin_louver"]["flagship"]
P("The front 92 mm intake fan {28}, depth 25.0 mm and tilted 1.0 deg, stands behind the 140.0 x 44.0 mm chin louver {30} (z 4.0-48.0 mm) in a short intake pocket; the fan spans z 4.0-96.0 mm, so air entering the louver turns upward inside the pocket to reach the upper half of the fan face [DERIVED]. The gap from the fan top to the cartridge bay bottom is " + R(fi["fan_top_to_cartridge_bay_bottom_gap_mm"]) + " mm and from the fan back to the fin ring is " + R(fi["fan_back_to_fin_ring_front_gap_mm"]) + " mm [DERIVED]. The pop-out dust filter cartridge {32} slides into the chin louver. The flush cartridge bay {34}, a dual-size bay built to the full XL cartridge size and described in section 5, sits on the upper front face at slot z " + R(d["cartridge"]["slot_z_mm"]) + " mm, clamped thermally to a front spreader and walled off from the plenum.")
P("Layout G (FIG. 1 plan view): front, 92 mm intake {28}; front-left and front-right lower facets, 80 mm assist intakes {38}; rear-left facet {72} and rear-right facet {74}, 120 mm exhausts {36}; flat middle rear facet {70}, I/O bay {40}, {76}; top, 140 mm exhaust {14}. Positive top flow of at least +3.0 CFM is enforced in every mode. Internal streamwise micro-riblets on duct walls are aligned to the swirl helix at 71.99-73.71 deg, with a micro-ribbed acoustic liner; swirl and corner-vortex coefficients are [ASSUMED] and are to be checked with a smoke test. Active dust control uses positive internal pressure, a reverse-pulse fan purge on boot and shutdown, and a cyclonic lint pocket.")
H("3. Rear I/O bay (FIG. 2)", 2)
io = ["HDMI 2.1", "DisplayPort 2.1", "OCuLink tandem port", "USB4 port 1", "USB4 port 2", "2.5/10 GbE Ethernet", "unified accessory/legacy port 1", "unified accessory/legacy port 2", "unified accessory/legacy port 3", "All-in-One legacy converter dock port", "optical TOSLINK", "3.5 mm audio", "AC inlet"]
P("The full I/O bay panel {76} on the flat middle rear facet {70} carries, left to right: " + "; ".join("%s {%d}" % (n, 41 + i) for i, n in enumerate(io)) + ". The front strip carries the cartridge slot, two USB-C play-and-charge ports and the power button. The three unified ports accept optional converters for memory cards, physical game media and older wired audio-video hookups; converters use keyed shells, an ID resistor read first, rails off by default, gated level translators held at high impedance until the rail is good plus 10.0 ms, and a hardware write-block gate. A one-cable PC tandem link over OCuLink carries uncompressed 4K120 8-bit video at 23.888 Gbps, 37.9% of 63.015 Gbps [DERIVED]; the USB4 path needs compression.")
P("Legacy converter family. The three unified accessory/legacy ports {47}, {48} and {49} accept three optional legacy converters: a Universal Memory Card Converter, which reads and writes memory cards from older game systems; a Physical Game Reader Converter, which reads physical game media such as cartridges and discs that the user owns, so that the user can make and play a lawful backup copy of that user-owned media; and a Legacy Wire/AV Hookup converter, which connects an older game system to the console through its older wired audio-video hookup. An All-in-One Legacy Systems Converter Unit combines memory card reading, physical game reading and older-system pass-through with upscaling in one unit, and connects to the dedicated All-in-One legacy converter dock port {50}, or is ganged onto the three unified ports {47}, {48} and {49}. Converter safety: each converter has a keyed shell, an ID resistor that is read first, power rails that are off by default, gated level translators held at high impedance until the rail is good plus 10.0 ms, and a hardware write-block gate, so that an older device or card is not powered or written until it has been identified.")
P("Legacy archive and preservation. A One-Last-Boot Legacy Archive and Preservation Mode lets the user start an older game system or its media one last time through the converters and archive the games and saves that the user owns. Read-Only Museum Saves are archived saves kept read-only, for example on the write-protected (WP#) flash of a cartridge, so that they can be viewed but not changed. A Heirloom Trophy Collection keeps a user's earned trophies, achievements and milestone saves from older systems together as a collection that can be viewed and carried on a cartridge. Multi-stream upscaling lets the console upscale and show the video of 2-3 legacy systems at once [NOMINAL], for example side by side. The legacy features are used only with hardware and media that the user owns, and only for lawful backup, preservation and playback by that user.")
H("4. Separate companion dock case (FIG. 2)", 2)
P("The companion screen and its charging pad ship in a separate matching dock case {80} that sits beside the console. The case has a screen pocket {82} sized 270 x 190 x 12 mm, a charging pad {84} of 100 x 110 mm, and a pogo and USB-C tether {86}. The user opens the case and lifts the screen out; there is no drawer, rail, hang-on bracket or pop-out mechanism on the console. The 13.0 mm of underside height that a drawer would have used goes to taller fins. A Qi pad in the case ran at 29.73-39.20 C at 5-15 W in the earlier model [MODELED].")
H("5. Storage cartridges (FIG. 1, FIG. 2, FIG. 4)", 2)
P("The universal cartridge {90} has an aluminum shell of 60 x 45 x 8 mm. In the version that can be built today it holds an off-the-shelf M.2 2242 NVMe drive of 1-4 TB [NOMINAL]; a custom wide PCB inside the same shell holds 8-16 TB [NOMINAL]. It uses a push-push spring eject, a blind-mate contact set rated for 10,000 cycles [ASSUMED], an unmount-hold latch, and a separate write-protected (WP#) flash for read-only saves. The same cartridge fits the console bay {34} and the companion screen edge slot {204}. An optional XL cartridge {92} measures 68 x 88 x 13 mm and allows larger or multiple drives. Cartridges may be blank reusable storage or game media.")
P("Dual-size cartridge bay (FIG. 2, Detail G). The console cartridge bay {34} is built to the full size of the XL cartridge {92}, 68 x 88 x 13 mm, and has one shared back connector {99} at the back of the bay. The bay {34} has two spring-loaded side walls {94}, one on each side, pushed inward by side wall springs {96}. In the drawn orientation, which is the described embodiment, insertion is contact-edge-first: the contacts of both cartridges are on their 60 mm and 68 mm edges, so the universal cartridge {90} is inserted with its 60 mm contact edge leading and the XL cartridge {92} with its 68 mm contact edge leading, and the side walls {94} act across the 60 mm width of the universal cartridge {90} and the 68 mm width of the XL cartridge {92}; the insertion depth is 45 mm for the universal cartridge {90} and 88 mm for the XL cartridge {92}. This contact-edge-first orientation is the described embodiment and is not limiting; other insertion orientations are included where the bay and its connector are arranged for them. With no cartridge in the bay, the parallel locking portions of the side walls {94} rest at an opening of 59.0 mm [NOMINAL], which is slightly narrower than the 60 mm width of the universal cartridge {90}, so that the walls are preloaded against an inserted cartridge. When the XL cartridge {92} is pushed in, the sides of the XL cartridge {92} push the side walls {94} back, sliding outward, until they are 68 mm apart, and the cartridge locks in place. When the universal cartridge {90} is pushed in, the side walls {94} are already in place at their rest opening; the universal cartridge {90} slides in, pushes the side walls {94} back a little, from 59.0 mm to 60 mm, and locks, and the side walls {94} press against it with spring force that helps hold it locked. The XL cartridge {92} is held the same way, with greater wall travel. Each side wall {94} moves outward 0.5 mm for the universal cartridge {90} and 4.5 mm for the XL cartridge {92} [DERIVED]. A side wall lock {98} on each side wall {94} engages a notch or recess in the side of the inserted cartridge and holds it seated; the lock {98} releases when the cartridge is pushed again for push-push eject, or by the unmount-hold latch release.")
P("Funnel lead-in of the side walls. In plan view the two side walls {94} form a funnel: the opening is wide at the bay mouth, wide enough for the XL cartridge {92}, and each side wall {94} has a lead-in taper {95} that begins at the mouth and narrows inward early, then straightens into the parallel locking portion of the side wall {94} deeper in the bay, which grips and locks the cartridge. Because the taper begins at the mouth, it catches and centers both cartridge sizes sooner and more smoothly. Lead-in profiles were compared with a simple quasi-static model [MODELED]: straight tapers at 10, 15, 20, 25, 30 and 40 deg, tangent-arc flares, and two-stage angles; mouth opening 72.0 mm, rest opening of the parallel portions 59.0 mm, spring rate 2.0 N/mm per side wall and spring preload 1.5 N per side wall [ASSUMED], and friction coefficient mu 0.2 and 0.3 [ASSUMED]. At mu 0.2, the chosen tangent-arc lead-in with an 18.0 mm lead-in length, arc radius 28.173076923076923 mm and mouth angle 39.71042873864212 deg gave a peak insertion force of 1.3766302770934298 N for the universal cartridge {90} and 8.695549156410541 N for the XL cartridge {92}, a largest force change after first contact of 0.018325964029439312 N and 0.1930603892873517 N per 0.1 mm of travel, and a catch distance from the mouth of 12.720000000000589 mm for the universal cartridge {90} and 2.729999999999964 mm for the XL cartridge {92} [MODELED]. Straight tapers and two-stage angles with similar catch distances had higher peak forces and a force drop at each corner where the angle changes, for example a straight 30 deg taper with XL peak insertion force 18.448642937762678 N and a drop of 14.248642937762678 N at the transition to the parallel portion [MODELED]. The tangent arc meets the parallel locking portion with no change of angle, so the insertion force falls smoothly to the sliding friction of the parallel portion. The chosen lead-in taper {95} is therefore a tangent arc; other good options are included in a lead-in length of 18.0-30.0 mm, an arc radius of 28.173076923076923-72.48076923076923 mm and a mouth angle of 24.45024535147151-39.71042873864212 deg [NOMINAL], and a straight or two-stage taper may be used as an alternative.")
P("Height and connector datum. The universal cartridge {90} is 8 mm thick and the XL cartridge {92} is 13 mm thick. The bay floor is a common datum face: a spring-loaded top guide presses each inserted cartridge down onto the bay floor, so that both cartridge thicknesses seat on the same floor, and the shared back connector {99} and its contact set are positioned from that floor, so that both cartridges mate the same contact set. The top guide travel covers the 5 mm thickness difference [DERIVED], with a guide travel of 5.0-8.0 mm [NOMINAL]. The companion screen edge slot {204} and the handheld {202} take the universal cartridge {90} only, because the companion screen {200} is 12 mm thick and the handheld {202} is 9 mm thick, while the XL cartridge {92} is 13 mm thick; the XL cartridge {92} is used in the console bay {34} only.")
P("Built-in storage. The console has an internal NVMe drive of 2 TB [NOMINAL], with a range of 1-8 TB [NOMINAL], in an M.2 site on the center hot-core board {22}. The companion screen {200} and the handheld {202} each have an onboard M.2 2230 NVMe drive of 512 GB-2 TB [NOMINAL], with a range of 256 GB-4 TB [NOMINAL]. Built-in storage adds to the removable cartridges {90} and {92}, and games and saves can be kept on either.")
P("Cartridge-only console configuration. As an a la carte option, the console is offered in a cartridge-only configuration with no internal drive. The M.2 site on the center hot-core board {22} and its space are then free, and instead take an extra cooling module, such as an added heat sink or vapor chamber part, an extra fan, or another module that fits the same mount and connects to the same M.2/PCIe connector, for example an extra accessory module or a modem module. In this configuration the games, library and saves are kept on the universal cartridge {90} or the XL cartridge {92}, so the player can choose more cooling or another function in place of built-in storage.")
H("5A. Moving games and saves between machines", 2)
P("Physical carry. The universal cartridge {90} is hot-removable: its unmount-hold latch lets the user unmount the cartridge safely and remove it from the console bay {34} while the console is on, and the same cartridge plugs into the edge cartridge slot {204} of the companion screen {200} or of the handheld {202}. The game, the library entries and the saves travel on the cartridge, so carrying the cartridge carries the games and saves from one machine to another. The separate write-protected (WP#) flash holds read-only saves: saves stored there are read by each machine but are not overwritten by sync or copy, so a kept save, such as a finished-game or heirloom save, stays as it was written. Saves in the main cartridge storage are read and written under the sync rules below.")
P("Device-to-device sync and copy. The console, the companion screen {200} and the handheld {202} sync or copy games, library entries and saves between one another over Wi-Fi Direct, over Bluetooth for pairing, over a USB-C cable, over the pogo and USB-C tether {86} of the dock case {80}, or over OCuLink or USB4 where present. The sync is offline and needs no account. A transfer can resume after an interruption from the last verified block, and each transferred file is verified by a checksum, for example SHA-256 or CRC32 [NOMINAL]. When the same save exists on two machines with different content, the conflict is handled by keeping the save with the newest timestamp, or by asking the user to choose which save to keep [NOMINAL]; the user can also keep both copies. Because the XL cartridge {92} is used in the console bay {34} only, content stored on the XL cartridge {92} reaches the companion screen {200} and the handheld {202} by copy or sync over one of these links.")
P("Cartridge-to-cartridge copy. One universal cartridge {90} can be copied to another universal cartridge {90}. In one path, a universal cartridge {90} in the console bay {34} is copied to or from a universal cartridge {90} in the edge slot {204} of a companion screen {200} or handheld {202} connected to the console. In another path, the copy is made through a screen: a cartridge in the edge slot {204} is copied to the internal storage of the companion screen {200} or handheld {202}, and then to a second cartridge placed in the same slot {204}. The same checksum verification and save-conflict rules apply, and read-only saves on the WP# flash are copied only as read-only copies.")
P("Build chain for moving games and saves. Stage 1, buildable today: carry the universal cartridge {90} between the console and the screens, or copy files over a USB-C cable or a local Wi-Fi Direct link with checksums checked by ordinary file tools. Stage 2, intermediate upgrade: automatic sync over the dock tether {86} and USB-C, with resume and conflict prompts. Stage 3, most advanced version: automatic offline sync across all links, including OCuLink or USB4 where present, with cartridge-to-cartridge copy and the read-only WP# save rules.")

H("6. Morph controller (FIG. 3)", 2)
co = dd["controller_overall"]
P("The controller {100} has two halves that work apart (split mode) or joined (unified mode) through a reinforced squeeze-proof bridge {104} and a morph rail and seam {106}. The seam uses magnets with 4 tapered pins and 2 bayonet hooks. For long service life, the 4 tapered pins and their receiving bosses are steel-sleeved, the 2 bayonet hooks are steel, replaceable wear inserts line the contact faces of the morph rail and seam {106}, the seam magnets are N52 grade [NOMINAL], the seam is rated for 20,000 join/split cycles [ASSUMED] (an assumption to be checked by a bench cycle test), and the internal truss of the bridge {104} is fiber-filled. Overall size: width " + R(co["width_x_mm"]) + " mm, depth " + R(co["depth_y_mm"]) + " mm, height " + R(co["height_z_mm"]) + " mm [DERIVED]. Stick spacing is 86.0 mm, grip butt spacing 205.83 mm and open clearance under the bridge 67.15 mm [DERIVED]. Each half weighs 138 g [MODELED]. The bridge (Detail D) spans 133.51 mm between grip axes, is 19.0 mm high with a 30 pct end flare, 21.0 mm deep and bowed 9.0 mm forward at center, with an internal truss [DERIVED]. Each half of the Morph controller {100}, and the Tank one-piece controller, has wireless pad charging and wired USB-C charging, so that a controller can be charged on a charging pad or by a USB-C cable.")
P("Headset jack and charging of the controllers. The split Morph controller {100} and the Tank one-piece controller each have a 3.5 mm TRRS headset jack {152} for stereo headphones plus a microphone, so that a wired headset or earbuds with a microphone can be used. The controllers have no speakers; audio comes from the companion screen {200}, the handheld {202} or the console. On the Morph controller {100}, each half carries its own 3.5 mm TRRS headset jack {152}, so that in split mode each player holding a half has a headset jack, and in unified mode both jacks are available. Each Morph half, and the Tank controller, keeps its existing wireless pad charging, by a wireless charging receiver {156}, and its wired charging through a USB-C charging port {154}, so a controller can be charged on a pad or by a USB-C cable.")
P("Each hand grip {128} is set at an inverted-V: grip axis cant 25.0 deg inward at the top, rake 19.0 deg forward and twist 8.0 deg. The drawn handle toe-out seen in the front view is " + R(ct["handle_toe_out_drawn_front_view_deg"]["value"]) + " deg [DERIVED]. The lowered integrated thumb face {108} is tilted 25.0 deg inward and 16.0 deg toward the player. Each face carries an eight-wedge button ring {112} (button indices B1-B16), two utility buttons {114} (B17-B20), and a thumbstick {110}. A palm flange {124} forms a flared butt lip. Three frontstrap finger pockets {122} per grip (B27-B32) are spaced 17.0 mm (Detail C). The controller has 32 buttons and 2 sticks; the sticks do not click. Button indices B1-B32 on FIG. 3 are input labels, not reference numerals.")
P("Thumbstick (Detail A): a Christmas-tree thumbstick {110} has ribbed tiers {138} stepping from 18.4 mm down to 9.6 mm diameter and a height of 13.72 mm. It sits in a groove bore {132} of radius 13.1 mm and depth 7.5 mm, on a gimbal pivot {134} 5.0 mm below the face, above a crash-stop seat {136} with a 0.6 mm gap. A dust-shield skirt {126} flares out from the stick and acts as a pressure denier. The thumbstick housing is a rounded mound that blends into the thumb face {108} with a curved fillet and tucks under the flared skirt {126}, so no sharp edge or gap faces the thumb. Mound height ranges from flush with the face to slightly raised, 0.0-3.0 mm [NOMINAL]; fillet radius 1.0-6.0 mm [NOMINAL].")
P("Index trio (Detail B): a top bumper {116} tucked furthest inward and a second bumper {118} below it at mid-depth are stepped 3.121 mm and then 5.897 mm forward [DERIVED]. Bumpers and triggers curve down and back toward the handles, following the shoulder outline, so that their faces meet the finger along its natural arc rather than sitting flat and facing forward.")
P("Reinforced trigger (Detail B, Detail F): the trigger {120} is a normal-C trigger whose finger face curves toward the finger. It has a thick root and hub {140}, a steel pivot pin {142} that runs through both grip side walls and seats in a pivot boss {144} at each wall, a stiffening rib {146} along the back spine, and a hard over-travel stop {148} on the grip side behind the spine. Drawn values [DERIVED]: pin diameter " + R(ct["trigger_pivot_pin_diameter_mm"]["drawn"]) + " mm; root thickness " + R(ct["trigger_root_thickness_mm"]["drawn_normal_c"]) + " mm measured at the bottom of the hub; rib thickness " + R(ct["trigger_rib_thickness_mm"]["drawn"]) + " mm; stop clearance " + R(ct["trigger_stop_clearance_mm"]["drawn_normal_c"]) + " mm. Because the load passes through a thick root to a pin held in both walls, the trigger does not hang from a thin tab. Alternate (Detail E): a reverse-C trigger {150} carries the same root {140}, pin {142}, rib {146} and stop {148}; its drawn root thickness is " + R(ct["trigger_root_thickness_mm"]["drawn_reverse_c"]) + " mm and stop clearance " + R(ct["trigger_stop_clearance_mm"]["drawn_reverse_c"]) + " mm [DERIVED].")
H("7. Handheld and companion screen (FIG. 4)", 2)
P("The companion screen {200} measures 270 x 190 x 12 mm and is a second full system with an onboard M.2 2230 NVMe drive, its own edge cartridge slot {204} for the universal cartridge, offline library sync, and mouse and keyboard parity. A 180 mm sideways kickstand {208} and a 74 mm front stop foot {206} hold it upright. The handheld {202} is an 8.0 in, 190 x 125 x 9 mm unit with the same edge slot {204}; total handheld mass with controller halves is 0.900 kg [MODELED]. An optional commercial cellular or satellite transceiver with eSIM may be placed in the detachable display. Both screens are kept in the ecosystem: the companion screen {200} (270 x 190 x 12 mm), which serves players who have no television, and the 8.0 in handheld {202} (190 x 125 x 9 mm).")
P("Attachment of the Morph controller halves to the handheld. The handheld {202} has a side rail along each of its left and right sides, and each split controller half {100} slides onto one side rail and locks there, so the two halves flank the handheld {202} for handheld play. Each side rail and the mating rail on the controller half use the same seam hardware as the morph seam {106}: steel-sleeved tapered pins and bosses, steel bayonet hooks, replaceable wear inserts on the contact faces, and magnets of N52 grade [NOMINAL], so the attachment is made from the same commercial parts as the controller seam. The side rail has a length in a range of 60.0-120.0 mm and a dovetail angle in a range of 45.0-75.0 deg [NOMINAL], and the latched attachment is rated for 20,000 attach/detach cycles [ASSUMED] (an assumption to be checked by a bench cycle test). The split halves are released by a release on the half or on the handheld {202}. The halves can be attached to the handheld {202}, removed, and rejoined to each other at the morph seam {106} for unified play.")
P("Headset jack, ports and charging of the screens. The companion screen {200} and the handheld {202} each have a 3.5 mm TRRS headset jack {238} for stereo headphones plus a microphone, alongside the existing edge cartridge slot {204}. The companion screen {200} has 2 USB-C ports [NOMINAL]: a USB-C port {240} with power delivery and data, and an extra USB-C or USB-A port {242} for external drives and accessories, which its larger 270 x 190 mm size allows. The handheld {202} has 1 USB-C port {240} with power delivery and data [NOMINAL]. External drives, keyboards, mice and other accessories connect through these ports. Both screens keep wireless pad charging, by a wireless charging receiver {244}, and add wired USB-C charging, and one USB-C port {240} can charge the screen and carry data at the same time. The USB-C ports cover a broad range from today's common off-the-shelf parts up to the top published USB figures. Published figures [PUBLISHED]: the USB Power Delivery Revision 3.1 specification, announced by the USB Promoter Group on May 26, 2021, delivers up to 240 W over the USB Type-C cable and connector, where USB PD was previously limited to 100 W (USB-IF, https://www.usb.org/usb-charger-pd); USB 3.2 defines three transfer rates, 5 Gbps, 10 Gbps and 20 Gbps (USB-IF, https://www.usb.org/usb-32-0); USB4 Version 2.0, published October 18, 2022, enables 80 Gbps and supports existing 40 Gbps and 20 Gbps operation (USB-IF, https://www.usb.org/usb4). Accordingly the USB-C port power range is 15-240 W [NOMINAL] and the USB-C data range is 5-80 Gbps [NOMINAL]. The 3.5 mm TRRS headset jacks {152} and {238} use the 4-conductor 3.5 mm plug with the CTIA pinout order, left, right, ground, microphone [PUBLISHED] (a published 3.5 mm headset accessory specification, CTIA pinout: left, right, ground, microphone). In the build chain, Stage 1 uses common off-the-shelf USB-C ports and charging parts at the lower end of these ranges, and later stages may use ports up to the top published figures.")
P("Stereo speakers of the screens. The companion screen {200} and the handheld {202} each have built-in stereo speakers behind stereo speaker grilles {248}, 2 speakers per screen [NOMINAL], for game audio, video and speakerphone calls, in addition to the built-in earpiece speaker, the microphones and the proximity sensor. The microphones are used for talking and for voice during video calls. The controllers have no speakers; when a headset is not plugged into a controller jack {152}, controller audio comes from the stereo speakers or headset jack {238} of the companion screen {200}, the handheld {202}, or the console.")
H("8. Forearm-strap swivel holsters (FIG. 4)", 2)
P("Left and right holsters are mirror pairs. Each has an adjustable cuff strap {212} around the forearm {210} and an extended forearm brace {214}. In the inside-forearm mode the brace runs along the inner forearm and an inside-forearm swivel pivot {216} lets the docked device {222} swing down and away (swivel-down stow {224}). In the outside-forearm mode an outside-forearm flip-back hinge {218} swings the device back along the forearm (flip-back stow {226}). One universal quick-release latch {220} docks split controller halves, the unified controller, the handheld, split keyboard halves and a mouse. The latch has a latch body {228}, a dovetail rail {230}, a center release button {232}, ambidextrous release tabs {234} on left and right, and a spring and locking pawl {236}. Benefits include zero-drop retention when the grip is released, wrist and hand support for long sessions and accessibility play, hands-free stowage without unstrapping, and mid-air split keyboard typing without a table.")
H("9. Modes and offline-first operation", 2)
mo = d["modes"]
P("Whisper mode " + R(mo["whisper_dBA"]) + " dBA, Performance mode " + R(mo["performance_dBA"]) + " dBA and Overclock Boost mode " + R(mo["overclock_boost_dBA"]) + " dBA, with a hardware boost switch and boost fans at " + R(mo["boost_fan_speed_max_ratio"]) + " x nominal speed [MODELED targets]. Junction limit " + R(mo["Tj_limit_C"]) + " C and ambient " + R(mo["T_amb_C"]) + " C [ASSUMED]. The system boots and plays offline with no required account, keeps a local library, and supports local multiplayer by cord or local wireless.")

H("PHONE AND SATELLITE CONNECTIVITY")
P("The ecosystem optionally adds phone and satellite connectivity, using commercial, off-the-shelf parts and services only. This section describes how those parts are connected and selected; it does not describe any new radio or antenna design.")
P("In one embodiment, an optional commercial 5G and direct-to-cell satellite transceiver with an eSIM is placed in the detachable handheld display, which is the companion screen {200} or the handheld {202}. The transceiver lets the handheld display use a commercial cellular network and, where available, a direct-to-cell satellite service.")
P("The console, the companion screen {200} or the handheld {202} pairs with the user's smartphone over Bluetooth, Wi-Fi Direct, or a USB-C cable. Once paired, the smartphone can act as a hotspot that shares its internet connection with the paired device, as a second screen or remote for the console or handheld display, and as a voice and chat link for the players.")
P("The console reaches the internet through its Ethernet port {46} and through Wi-Fi, and either one can take a low-earth-orbit satellite internet terminal as an uplink. The terminal is connected to the Ethernet port {46} by cable, or it provides a Wi-Fi network that the console joins, so that the console uses the satellite terminal as its internet uplink when it is present.")
P("Automatic link failover selects an available connection in this order: wired, Wi-Fi, phone tether, cellular, satellite. If the connection in use is lost, the next available connection in that order is used, and when a higher-priority connection returns it can be selected again.")
P("The design is offline-first. No online connection is needed to boot the console, the companion screen {200} or the handheld {202}, and no online connection is needed to play local multiplayer by cord or local wireless. Online features are optional and are used only when a connection is available and chosen.")
P("Build chain for connectivity. Stage 1, buildable today: the user's phone hotspot provides internet access over the paired link, and off-the-shelf USB modems plugged into a USB port provide cellular access; a commercial low-earth-orbit satellite internet terminal can be attached to the Ethernet port {46} or joined over Wi-Fi. Stage 2, intermediate upgrade: an M.2 modem slot is added in the handheld display, and a commercial M.2 modem module is fitted in it. Stage 3, most advanced version: the commercial 5G and direct-to-cell satellite transceiver and the eSIM are integrated in the detachable handheld display, and the automatic link failover in the order wired, Wi-Fi, phone tether, cellular, satellite is provided across the console and the handheld display.")

P("Phone mode. In one embodiment, the companion screen {200} and the handheld {202} each work as a full phone that comes with the system, so that a user of a direct-to-cell satellite service that reaches ordinary phones has a ready-made phone supplied with the system. Through the commercial 5G and direct-to-cell satellite transceiver with eSIM, the companion screen {200} or the handheld {202} places and receives cellular voice calls, sends and receives SMS and MMS text messages, and sends and receives data, over ordinary cellular networks and over a direct-to-cell satellite service where that service is available.")
P("For handset use, the companion screen {200} or the handheld {202} has a built-in earpiece speaker, microphones and a proximity sensor that senses when the device is held to the ear. Alternatively, calls are made with a paired headset or through a controller paired with the device. The phone supports emergency calling through the commercial cellular network or the direct-to-cell satellite service where available. When undocked from the console, the companion screen {200} or the handheld {202} works as a standalone phone.")
P("Both screens have phone capability. The companion screen {200} and the handheld {202} each have the commercial 5G and direct-to-cell satellite transceiver with eSIM, the built-in earpiece speaker, the microphones and the proximity sensor. Each screen can run its own phone number, or the screens can share one phone number across devices, for example by separate eSIM or SIM profiles for different numbers, or by a shared-number, multi-device line in which the same number rings on more than one device. The choice is made by the user through the commercial cellular or satellite service.")
P("Build chain for phone mode. Stage 1, buildable today: calls, text messages and voice chat are carried through the paired smartphone over the Bluetooth, Wi-Fi Direct or USB-C link, so the companion screen {200} or the handheld {202} acts as a handset for the paired smartphone. Stage 2, intermediate upgrade: a commercial M.2 modem with VoLTE is fitted in the M.2 modem slot in the handheld display, giving cellular voice calls, SMS and MMS, and data from the device itself. Stage 3, most advanced version: a fully integrated phone, with the commercial 5G and direct-to-cell satellite transceiver, the eSIM, the earpiece speaker, the microphones and the proximity sensor built into the companion screen {200} and the handheld {202}, working over ordinary cellular networks and direct-to-cell satellite service, including emergency calling.")

H("AIRFLOW AND THERMAL OPERATION")
P("Air enters at the chin louver {30} through the filter cartridge {32}, is pushed by the front fan {28} and the side assist fans {38}, sweeps under and through the fin ring {20} above the vapor chamber {18}, and rises under the inverted-bowl ceiling {12} to the top fan {14}, which exhausts rearward through the 45 deg louvers {16}. The rear fans {36} exhaust through the rear-left and rear-right facets. Intake air also passes through the 6.0 mm gap under the base and takes heat from the full-base spreader {24}.")
P("Model conditions, quoted from the spec: " + m["conditions"] + ". Headline model: " + m["headline_model"] + ".")
rows = []
for mode in ("whisper", "performance", "overclock_boost"):
    v = m["variant_A_full_height_318p7x150"]["modes"][mode]
    rows.append([mode, R(v["W_CAL"]), R(v["W_R5law"]), R(v["W_abs_Al"]), R(v["W_abs_Cu"]), R(v["total_CFM"]), R(v["top_CFM"]), R(v["dBA"]), R(v["delta_vs_rev5_CAL"])])
P("Flagship, 318.697 x 150 mm (variant A), heat removed in watts and airflow [MODELED]:")
T(["Mode", "W CAL", "W R5law", "W abs Al", "W abs Cu", "Total CFM", "Top CFM", "dBA", "Delta vs Rev 5 CAL"], rows)
va = m["variant_A_full_height_318p7x150"]
P("Fin height " + R(va["fin_h_mm"]) + " mm, foot spreader area " + R(va["foot_spreader_m2"]) + " m2, foot shed " + R(va["modes"]["whisper"]["foot_shed_W"]) + " W, fin efficiency (CAL) " + R(va["modes"]["whisper"]["eta_f_CAL"]) + " [MODELED]. Whisper decomposition [MODELED]: " + "; ".join("%s %s W" % (k, R(v)) for k, v in m["variant_A_decomposition_whisper"].items()) + ".")
rr = m["rev5_reference"]
P("Rev 5 reference [MODELED]: " + "; ".join("%s %s W, %s total CFM, %s top CFM, fin height %s mm" % (k, R(v["W"]), R(v["total_CFM"]), R(v["top_CFM"]), R(v["fin_h_mm"])) for k, v in rr.items()) + ".")
P("Three-size lineup, quoted from the spec [MODELED]: " + "; ".join(d["three_sku_lineup_decision_2026_12_12"]["variants"]) + ".")
rows = []
for key, lab in (("H140", "Sleek 140 mm"),):
    v = m["variant_B_height_sweep"][key]
    for mode in ("whisper", "performance", "overclock_boost"):
        x = v["modes"].get(mode)
        if x: rows.append([lab, mode, R(x["W_CAL"]), R(x["W_R5law"]), R(x["total_CFM"]), R(x["top_CFM"])])
for key, lab in (("F290", "Compact 290 mm"), ("F300", "Compact 300 mm")):
    v = m["variant_C_footprint"][key]
    for mode in ("whisper", "performance", "overclock_boost"):
        x = v["modes"].get(mode)
        if x: rows.append([lab, mode, R(x["W_CAL"]), R(x["W_R5law"]), R(x["total_CFM"]), R(x["top_CFM"])])
P("Sleek and Compact sizes [MODELED]:")
T(["Size", "Mode", "W CAL", "W R5law", "Total CFM", "Top CFM"], rows)
P("Minimum sizes that still beat Rev 5 in whisper mode [MODELED]: height " + "; ".join("%s model %s mm (%s W)" % (x["model"], R(x["crossing_mm"]), R(x["W_at_crossing"])) for x in m["variant_B_min_height_beating_rev5_whisper"]) + "; footprint " + "; ".join("%s model %s mm (%s W)" % (x["model"], R(x["crossing_mm"]), R(x["W_at_crossing"])) for x in m["variant_C_min_F2F_beating_rev5_whisper"]) + ". Optional copper fins keep marginal fin efficiency at 0.5446 versus 0.3461 for aluminum at 69.74 mm [MODELED].")
P("These figures are model outputs, not test data. Bench checks remain open for the full-base spreader credit (+4.056 W whisper, [ASSUMED] full-base coverage), fin efficiency in aluminum versus copper, and the swirl coefficients.")

# ---------------- parts list ----------------
H("REFERENCE NUMERAL LIST")
PARTS = [
 (10,"Outer shell, 8.0 deg flare facets",1),(12,"Inverted-bowl internal ceiling",1),(14,"140 mm top exhaust fan, shifted 5.0 mm rearward",1),(16,"Top louvers, 45 deg, rear-pointing",1),
 (18,"Lowered central vapor chamber",1),(20,"Fin stack, 69.74 mm, r 45-75 mm",1),(22,"Hot-core hex FR-4 board",1),(24,"Full-base aluminum spreader",1),(26,"Feet, 6.0 mm under-base air gap",1),
 (28,"Front 92 mm intake fan in intake pocket",1),(30,"Chin louver, 140.0 x 44.0 mm",1),(32,"Pop-out dust filter cartridge",1),(34,"Flush dual-size cartridge bay, built to XL size 68 x 88 x 13 mm",1),
 (36,"Rear 120 mm exhaust fans, two",1),(38,"Lower-side 80 mm assist intakes, two",1),(40,"Middle rear facet I/O bay",1)]
PARTS += [(41 + i, n, 2) for i, n in enumerate(io)]
PARTS += [(60,"Flagship outline, 318.697 x 150 mm",2),(62,"Sleek outline, 318.697 x 140 mm",2),(64,"Compact outline, 290-300 x 150 mm",2),(70,"Flat middle rear facet",2),
 (72,"Rear-left 120 mm exhaust facet",2),(74,"Rear-right 120 mm exhaust facet",2),(76,"Full I/O bay panel",2),(80,"Companion screen dock case",2),(82,"Screen pocket, 270 x 190 x 12 mm",2),
 (84,"Charging pad, 100 x 110 mm",2),(86,"Pogo and USB-C tether",2),(90,"Universal cartridge, 60 x 45 x 8 mm",2),(92,"Optional XL cartridge, 68 x 88 x 13 mm",2),(94,"Spring-loaded side walls, parallel locking portion",2),(95,"Funnel lead-in taper, tangent arc",2),(96,"Side wall springs",2),(98,"Side wall lock",2),(99,"Shared back connector",2),
 (100,"Controller half (split mode)",3),(104,"Reinforced squeeze-proof bridge",3),(106,"Morph rail and seam",3),(108,"Lowered integrated thumb/button face",3),(110,"Christmas-tree thumbstick",3),
 (112,"Eight-wedge button ring, per side",3),(114,"Utility buttons, 2 per side",3),(116,"Top bumper, tucked furthest inward",3),(118,"Second bumper, mid-depth below it",3),
 (120,"Normal-C trigger, reinforced",3),(122,"Frontstrap finger pockets, 3 per grip",3),(124,"Palm flange, flared butt lip",3),(126,"Dust-shield skirt (pressure denier)",3),(128,"Hand grip",3),
 (132,"Groove bore, r 13.1 mm, 7.5 mm deep",3),(134,"Gimbal pivot, 5.0 mm below face",3),(136,"Crash-stop seat, 0.6 mm gap",3),(138,"Ribbed tiers, 18.4 down to 9.6 mm",3),
 (140,"Thick trigger root and hub",3),(142,"Steel pivot pin through both grip side walls",3),(144,"Pivot bosses, one at each side wall",3),(146,"Stiffening rib on back spine",3),
 (148,"Hard over-travel stop",3),(150,"Alternate reverse-C trigger, same reinforcement",3),
 (152,"3.5 mm TRRS headset jack, controller",3),(154,"USB-C charging port, controller",3),(156,"Wireless charging receiver, controller",3),
 (200,"Companion screen, 270 x 190 x 12 mm",4),(202,"Handheld, 8.0 in, 190 x 125 x 9 mm",4),(204,"Edge cartridge slot, 60 x 45 x 8 mm",4),(206,"Front stop foot, 74 mm",4),
 (208,"Sideways kickstand, 180 mm",4),(210,"Forearm, outline only",4),(212,"Adjustable cuff strap",4),(214,"Extended forearm brace",4),(216,"Inside-forearm swivel pivot",4),
 (218,"Outside-forearm flip-back hinge",4),(220,"Universal quick-release latch",4),(222,"Docked device",4),(224,"Swivel-down stow, inside mode",4),(226,"Flip-back stow, outside mode",4),
 (228,"Latch body",4),(230,"Dovetail rail",4),(232,"Center release button",4),(234,"Ambidextrous release tabs, L and R",4),(236,"Spring and locking pawl",4),
 (238,"3.5 mm TRRS headset jack, screens",4),(240,"USB-C port, power delivery and data",4),(242,"Extra USB-C or USB-A port, companion screen",4),
 (244,"Wireless charging receiver, screens",4),(246,"Side rail for controller half, handheld",4),
 (248,"Stereo speaker grilles, screens",4)]
T(["Numeral", "Part", "FIG."], [["{%d}" % n, t, "FIG. %d" % f] for n, t, f in PARTS])
P("Button indices B1-B32 on FIG. 3 label individual inputs: B1-B16 ring wedges (8 per side), B17-B20 utility buttons, B21-B22 triggers, B23-B26 bumpers (2 per side), B27-B32 frontstrap buttons (3 per side). They are input labels and not reference numerals.")

H("ASSEMBLY STEPS")
for i, s_ in enumerate([
 "Mount the feet {26} to the base and bond the full-base aluminum spreader {24} to the base inner face with thermal interface material.",
 "Fit the hot-core hex FR-4 board {22} on standoffs over the spreader {24}, with VRM and PSU pads in contact with the spreader through thermal pads.",
 "Place the thermal pad and lower the central vapor chamber {18} onto the processor and graphics dies; torque its spring screws in a cross pattern.",
 "Seat the fin stack {20} on the vapor chamber so the fins fill the ring between r 45 mm and r 75 mm.",
 "Install the front 92 mm fan {28} in its intake pocket behind the chin louver {30}; slide in the dust filter cartridge {32}.",
 "Install the two 80 mm assist fans {38} on the front-left and front-right lower facets and the two 120 mm exhaust fans {36} on the rear-left {72} and rear-right {74} facets.",
 "Fit the I/O bay panel {76} on the middle rear facet {70} and connect ports 41-53 to the board.",
 "Install the cartridge bay {34} on the upper front face with its thermal clamp and plenum wall; fit the spring-loaded side walls {94} with their funnel lead-in tapers {95}, the side wall springs {96} preloaded so that the parallel portions rest at 59.0 mm, the side wall locks {98}, the spring-loaded top guide and the shared back connector {99}.",
 "Cartridge check: insert the universal cartridge {90} and confirm that it pushes the side walls {94} back a little and locks; remove it, insert the XL cartridge {92} and confirm that the side walls {94} slide back and it locks; confirm that both cartridges mate the shared back connector {99}.",
 "Close the shell {10} with the inverted-bowl ceiling {12}; mount the 140 mm top fan {14} and the top louvers {16}.",
 "Run a positive-pressure check: confirm at least +3.0 CFM top flow in each mode; run the reverse-pulse purge test.",
 "Controller: press the steel pivot pin {142} through the first boss {144}, the trigger hub {140} and the second boss {144}; fit the stop {148}; check that trigger travel ends on the stop.",
 "Controller: fit the thumbstick {110} on its gimbal {134} in the bore {132}, then the skirt {126}; snap the halves {100} to the bridge {104} along the seam {106}.",
 "Holsters: fit the cuff strap {212} and brace {214}, attach the pivot {216} or hinge {218}, and mount the latch {220} with rail {230}, pawl {236}, button {232} and tabs {234}."]):
    P("Step %d. %s" % (i + 1, s_))

H("BILL OF MATERIALS (Stage 1, buildable today)")
T(["Item", "Qty", "Commercial example or spec", "Tag"], [
 ["Outer shell {10}, ceiling {12}", "1 set", "3D-printed ASA/PETG or injection-molded PC/ABS, 2.0-3.5 mm wall", "[NOMINAL]"],
 ["Main board {22}", "1", "Off-the-shelf mini-PC board with APU, or custom hex FR-4 carrier", "[ASSUMED]"],
 ["Vapor chamber {18}", "1", "Commercial copper vapor chamber, 3.0-5.0 mm thick", "[NOMINAL]"],
 ["Fin stack {20}", "1", "Aluminum fins (copper option), 59.74-69.74 mm high", "[DERIVED]"],
 ["Base spreader {24}", "1", "Aluminum 6061 plate, 3.0 mm", "[DERIVED]"],
 ["Top fan {14}", "1", "140 x 25 mm PWM axial fan", "[ASSUMED]"],
 ["Rear fans {36}", "2", "120 x 25 mm PWM axial fans", "[NOMINAL]"],
 ["Front fan {28}", "1", "92 x 25 mm PWM axial fan", "[DERIVED]"],
 ["Assist fans {38}", "2", "80 x 25 mm PWM axial fans", "[NOMINAL]"],
 ["Filter cartridge {32}", "1", "Fine mesh in a snap-in frame with magnets", "[NOMINAL]"],
 ["Cartridge {90}", "1+", "Aluminum shell 60 x 45 x 8 mm with M.2 2242 NVMe 1-4 TB", "[NOMINAL]"],
 ["Cartridge bay side walls {94}, springs {96}, locks {98}", "2 sets", "Steel or glass-filled nylon walls on steel compression springs, with molded locks", "[NOMINAL]"],
 ["I/O {41}-{53}", "13", "Commercial connectors per the I/O list", "[PUBLISHED]"],
 ["Dock case {80}, pad {84}", "1", "Molded case with foam pocket and Qi or pogo charging pad", "[NOMINAL]"],
 ["Controller halves {100}", "2", "Printed or molded shells, commercial hall-effect sticks, switches, magnets", "[NOMINAL]"],
 ["Trigger pin {142}", "2", "Stainless steel dowel pin, 2.5-4.0 mm diameter", "[NOMINAL]"],
 ["Holster set {212}-{236}", "2", "Nylon webbing cuff, aluminum or PA12 brace, molded latch with steel spring", "[NOMINAL]"]])

H("MATERIALS OPTIONS")
P("Shell {10}: PC/ABS, ASA, PETG, PA12 (printed), die-cast or machined aluminum, or a mix with aluminum crown facets. Spreader {24} and fins {20}: aluminum 6061 or 1050, or copper C1100 for higher fin efficiency. Vapor chamber {18}: copper with sintered wick. Controller shells: PC/ABS, PA12 or glass-filled nylon; bridge {104} in glass-filled nylon or aluminum insert. Trigger {120}, {150}: glass-filled nylon, POM or PC with the steel pin {142}; bosses {144} may be molded-in brass inserts. Cartridge shell {90}: aluminum 6063 anodized. Holster brace {214}: aluminum, carbon-fiber composite or PA12; cuff {212}: nylon webbing with hook-and-loop or ratchet strap; latch spring {236}: stainless steel.")

H("NOMINAL RANGES")
nr = dd["nominal_ranges"]
T(["Feature", "Drawn or spec value", "Broad range [NOMINAL]"], [
 ["Base flat-to-flat", R(g["base_F2F_mm"]) + " mm [DERIVED]", "250-360 mm"],
 ["Shell height", "150.0 / 140.0 mm", "115-170 mm"],
 ["Flare angle", "8.0 deg", "3.0-15.0 deg"],
 ["Waist height above base", "50.0 mm", "30.0-70.0 mm"],
 ["Top flat-to-flat", "191.218 mm", "150-230 mm"],
 ["Crown facets", "12 triangular", "6-24 facets"],
 ["Fin height", "69.74 / 59.74 mm [DERIVED]", "34.74-80.0 mm"],
 ["Fin ring radius", "45-75 mm", "35-95 mm"],
 ["Under-base air gap", "6.0 mm", "3.0-12.0 mm"],
 ["Top louver angle", "45 deg", "25-65 deg"],
 ["Top fan rearward offset", "5.0 mm", "0.0-15.0 mm"],
 ["Chin louver", "140.0 x 44.0 mm", "100-180 x 30-60 mm"],
 ["Vent cartridge magnet retention", "10-25 N net", "6-40 N"],
 ["Universal cartridge", "60 x 45 x 8 mm", "50-70 x 35-55 x 6-10 mm"],
 ["Cartridge capacity", "1-4 TB off the shelf; 8-16 TB custom", "0.5-32 TB"],
 ["Console internal NVMe", "2 TB", "1-8 TB"],
 ["Companion screen and handheld onboard M.2 2230 NVMe", "512 GB-2 TB", "256 GB-4 TB"],
 ["XL cartridge", "68 x 88 x 13 mm", "60-100 x 70-110 x 10-18 mm"],
 ["Side wall rest opening, parallel portion", "59.0 mm", "58.0-59.8 mm"],
 ["Side wall preload interference, total", "1.0 mm narrower than the universal cartridge", "0.2-2.0 mm"],
 ["Side wall outward travel per side", "0.5 mm universal; 4.5 mm XL [DERIVED]", "0.1-1.0 mm universal; 3.0-8.0 mm XL"],
 ["Bay mouth opening", "72.0 mm", "69.0-80.0 mm"],
 ["Side wall spring rate per side", "2.0 N/mm [ASSUMED]", "0.5-6.0 N/mm"],
 ["Side wall spring preload per side", "1.5 N [ASSUMED]", "0.5-5.0 N"],
 ["Funnel lead-in, tangent arc", "18.0 mm lead-in; radius 28.173076923076923 mm; mouth angle 39.71042873864212 deg [MODELED]", "lead-in 18.0-30.0 mm; radius 28.173076923076923-72.48076923076923 mm; mouth angle 24.45024535147151-39.71042873864212 deg"],
 ["Top guide travel, 8 mm vs 13 mm cartridges", "5.0 mm [DERIVED]", "5.0-8.0 mm"],
 ["Controller width x depth x height", "232.6 x 93.5 x 124.2 mm [DERIVED]", "200-260 x 80-110 x 100-145 mm"],
 ["Grip axis cant", "25.0 deg", "15.0-35.0 deg"],
 ["Handle toe-out, front view", R(ct["handle_toe_out_drawn_front_view_deg"]["value"]) + " deg [DERIVED]", "22.0-34.0 deg"],
 ["Grip rake", "19.0 deg", "10.0-28.0 deg"],
 ["Grip twist", "8.0 deg", "0.0-15.0 deg"],
 ["Thumb face tilt", "25.0 deg in, 16.0 deg back", "15-35 deg in, 8-24 deg back"],
 ["Stick spacing", "86.0 mm", "70-100 mm"],
 ["Thumbstick mound height", "flush to slightly raised", "0.0-3.0 mm"],
 ["Thumbstick mound fillet radius", "curved fillet", "1.0-6.0 mm"],
 ["Stick tier diameters", "18.4 to 9.6 mm", "8.0-22.0 mm"],
 ["Crash-stop gap", "0.6 mm", "0.3-1.5 mm"],
 ["Bumper steps", "3.121 / 5.897 mm [DERIVED]", "1.5-8.0 mm"],
 ["Trigger pin diameter", "3.0 mm [DERIVED]", "2.5-4.0 mm"],
 ["Trigger root thickness", R(ct["trigger_root_thickness_mm"]["drawn_normal_c"]) + " mm [DERIVED]", "6.0-10.0 mm"],
 ["Trigger rib thickness", "1.6 mm [DERIVED]", "1.2-2.5 mm"],
 ["Trigger travel to stop", "stop clearance " + R(ct["trigger_stop_clearance_mm"]["drawn_normal_c"]) + " mm [DERIVED]", "4.0-8.0 mm"],
 ["Bridge clearance", "67.15 mm", "55-80 mm"],
 ["Frontstrap pocket pitch", "17.0 mm", "14.0-22.0 mm"],
 ["Latch dovetail width / thickness", "schematic", "%s / %s mm" % ("-".join(R(x) for x in nr["universal_quick_release_latch"]["dovetail_rail_width_mm"]), "-".join(R(x) for x in nr["universal_quick_release_latch"]["dovetail_rail_thickness_mm"]))],
 ["Dovetail angle", "schematic", "-".join(R(x) for x in nr["universal_quick_release_latch"]["dovetail_angle_deg"]) + " deg"],
 ["Brace length", "schematic", "wrist cuff 150.0-250.0 mm; past elbow 300.0-450.0 mm"],
 ["Swivel range", "schematic", "inside 0.0-90.0 deg; outside flip-back 0.0-180.0 deg"],
 ["Kickstand", "180 mm wide", "thickness 2.0-4.0 mm; recess 2.0-5.0 mm; angle 30.0-75.0 deg"],
 ["USB-C port power and data, screens", "not specified", "15-240 W power delivery; 5-80 Gbps data [NOMINAL]"],
 ["USB-C ports per screen", "2 on companion screen, 1 on handheld [NOMINAL]", "1-3 [NOMINAL]"],
 ["Stereo speakers per screen", "2 [NOMINAL]", "2-4 [NOMINAL]"],])

H("A LA CARTE AND MODULAR CONFIGURATIONS")
P("The ecosystem is modular and sold a la carte. Every ecosystem piece is sold and works on its own or in any bundle chosen by the player, so that a buyer is not forced to take parts the buyer does not want and can get the parts the buyer needs. The pieces are: the console in each of its three sizes, Flagship {60}, Sleek {62} and Compact {64}; the separate companion dock case {80}; the companion screen {200}; the handheld {202}; the split Morph controller {100}; the Tank one-piece controller; the forearm-strap swivel holsters; the universal cartridge {90} and the optional XL cartridge {92}; and the connectivity modules, including the commercial 5G and direct-to-cell satellite transceiver with eSIM, the off-the-shelf USB modems, the commercial M.2 modem, and the low-earth-orbit satellite internet terminal.")
P("Pieces may be made by different makers and still interoperate, because each piece connects to the others through defined interfaces: the flush cartridge bay {34} and the edge cartridge slot {204}, both sized for the universal cartridge {90} of 60 x 45 x 8 mm; the side rails of the handheld {202} and the morph seam {106} of the controller halves {100}; the universal quick-release latch {220} of the holsters, which docks split controller halves, the unified controller, the handheld, split keyboard halves and a mouse; the rear I/O bay ports {41}-{53}, including the unified accessory/legacy ports and the All-in-One legacy converter dock port; USB-C; and the Bluetooth and Wi-Fi Direct pairing links. A piece made by another maker that meets the defined interface of a piece works with it.")
P("Examples of player-chosen bundles include a console alone; a console with the companion screen {200} for a player without a television; a handheld {202} with the Morph controller halves; a Tank one-piece controller alone; holsters alone; cartridges alone; and a connectivity module added later. Each piece keeps its own function when used on its own, and the offline-first design means that no online account or connection is needed to use a piece on its own.")
P("Storage is also a la carte. The console is offered with its internal NVMe drive of 2 TB [NOMINAL], in a range of 1-8 TB [NOMINAL], or as a cartridge-only configuration with no internal drive. In the cartridge-only configuration, the freed M.2 site and space on the center hot-core board {22} instead take an extra cooling module, an extra fan, or another module that fits the same mount and connects to the same M.2/PCIe connector, for example an extra accessory module or a modem module. The companion screen {200} and the handheld {202} are offered with an onboard M.2 2230 NVMe drive of 512 GB-2 TB [NOMINAL], in a range of 256 GB-4 TB [NOMINAL], and use the universal cartridge {90} in the edge slot {204} for more storage. The player can therefore choose built-in storage, cartridges only, or cartridges plus more cooling or another module.")

H("ALTERNATIVES")
for a in ["Reverse-C trigger {150} in place of the normal-C trigger {120}, with the same root {140}, pin {142}, bosses {144}, rib {146} and stop {148}.",
 "Handle toe-out anywhere in 22.0-34.0 deg [NOMINAL] around the drawn " + R(ct["handle_toe_out_drawn_front_view_deg"]["value"]) + " deg, set by sculpt and hand fit.",
 "Fan Layout G as drawn; Layout D (the same without the side assist intakes {38}) as a rear-only alternative; optional shrouded, vaned overlapping fan swirl.",
 "Top hexagon aligned with the base (6 crown facets) instead of rotated 30 deg (12 facets).",
 "Copper fins in place of aluminum fins on the same stack.",
 "Compact footprint anywhere in 290-300 mm, Sleek height 140.0 mm, or Flagship 150.0 mm.",
 "Universal cartridge with an off-the-shelf M.2 2242 drive or a custom wide PCB; optional XL cartridge.",
 "Dual-size cartridge bay with spring-loaded side walls and a funnel lead-in that is a tangent arc, a straight taper or a two-stage angle; a spring-loaded floor instead of a spring-loaded top guide, with the top face as the common datum.",
 "Legacy converters as three separate units on the unified ports or one All-in-One unit on the dock port.",
 "Games and saves moved by carrying the universal cartridge, by device-to-device sync or copy over Wi-Fi Direct, Bluetooth pairing, USB-C, the dock tether, OCuLink or USB4, or by cartridge-to-cartridge copy.",
 "Holster in wrist-cuff or extended past-elbow length; inside swivel-down or outside flip-back mode; latch on one or both sides of a device.",
 "Tank (one-piece) controller using the same face, grips and reinforced trigger as the Morph controller. The Tank one-piece controller has the same lowered integrated thumb and button face, the same curved-down bumpers and triggers that curve down and back toward the handles, the same reinforced trigger with the thick root and hub, the steel pivot pin through both grip side walls and the pivot bosses, the stiffening rib and the hard over-travel stop, and the same thumbstick housing formed as a rounded mound that blends into the face with a curved fillet and tucks under the flared dust-shield skirt. Its two hand grips are joined by a fixed rigid bridge with no seam, so there is no morph seam to wear; it is offered as a second controller type beside the split Morph controller for players who want a one-piece controller."]:
    P(a)

H("BUILD CHAIN")
P("Stage 1, buildable today with off-the-shelf parts: a 3D-printed or machined hex diamond shell {10}; an off-the-shelf APU mini-PC board standing in for the hex board {22}; a commercial vapor chamber {18} and aluminum fin block {20}; a flat aluminum plate as the spreader {24}; commodity 92, 80, 120 and 140 mm PWM fans in Layout G; a mesh filter in the chin louver; an aluminum cartridge shell holding a stock M.2 2242 NVMe drive and a USB or PCIe bridge; a foam-lined case with a commercial Qi pad as the dock {80}; printed controller halves with commercial hall-effect sticks, switches, magnets and a stainless dowel pin {142} through printed bosses {144}; webbing straps, an aluminum bar brace and a printed dovetail latch; a cartridge-only console configuration with no internal drive, in which the free M.2 site on the board takes an extra fan or a small added heat sink.")
P("Stage 2, intermediate upgrades: a custom hexagonal FR-4 hot-core board with the VRM and PSU placed over the full-base spreader; a vapor chamber lowered into the freed underside height and a full-height fin ring; injection-molded shell with magnetic vent cartridges and load-node ribs; molded cartridges with push-push eject, the 10,000-cycle blind-mate contacts and WP# save flash; a custom wide cartridge PCB for 8-16 TB; molded controller halves with the magnetic morph seam, tapered pins, bayonet hooks and the truss bridge {104}; molded holsters with the ambidextrous latch {220}.")
P("Stage 3, most advanced version: the full Flagship, Sleek and Compact lineup with copper fins, internal micro-riblets aligned to the swirl helix, ripple acoustic liner, reverse-pulse purge and cyclonic lint pocket; the One-cable PC tandem link; the legacy converter family; the companion screen {200} and handheld {202} as full systems sharing cartridges; and a controller sculpted to the final hand fit with the curved index trio, rounded thumbstick mound and reinforced trigger.")

H("EXAMPLE EMBODIMENTS")
P("The following examples only illustrate the disclosure. They are not claims; the claims follow the drawings section.")
for i, e in enumerate([
 "A game console having an upside-down hexagonal diamond shell {10} with no internal drawer, in which the underside height is used for a taller fin stack {20} above a lowered vapor chamber {18}, with a 140 mm top exhaust fan {14} in the crown.",
 "A console fan arrangement in which a front intake fan {28} stands in a pocket behind a lower chin louver {30}, two lower-side assist intakes {38} feed the fin ring, two rear-facet fans {36} exhaust, and a top fan {14} keeps positive outflow in every mode.",
 "A storage cartridge {90} that fits both a console bay {34} and a companion screen edge slot {204}.",
 "A split game controller {100} whose trigger {120} or {150} is held by a steel pin {142} through both grip side walls in bosses {144}, with a thick root {140}, a back-spine rib {146} and a hard stop {148}.",
 "A forearm holster with an inside swivel-down mode and an outside flip-back mode and one quick-release latch {220} shared by controller halves, a handheld, keyboard halves and a mouse."]):
    P("Example %d. %s" % (i + 1, e))

H("DRAWINGS")
P("Four drawing sheets (FIG. 1 to FIG. 4) are filed with this specification as a separate drawings PDF in sheet order.")

H("CLAIMS")
doc.append(("lead", "What is claimed is:"))
_raw = open(os.path.join(OUT, "claims_draft_for_review.txt"), encoding="utf-8").read()
_body = _raw.split("What is claimed is:\n", 1)[1]
CLAIMS = [b.strip("\n") for b in re.split(r"\n\s*\n", _body.strip()) if b.strip()]
assert len(CLAIMS) == 68, len(CLAIMS)
for _c in CLAIMS:
    doc.append(("claim", ref(_c)))

# ---------------- write DOCX ----------------
from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
D = Document()
sec = D.sections[0]
sec.page_width = Inches(8.5); sec.page_height = Inches(11)
for a in ("left_margin", "right_margin", "top_margin", "bottom_margin"): setattr(sec, a, Inches(1))
st = D.styles["Normal"]; st.font.name = "Times New Roman"; st.font.size = Pt(12)
st.element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
hp = sec.header.paragraphs[0]; hp.text = "Attorney Docket No. " + DOCKET + "    Provisional Application    Inventor: " + INVENTOR; hp.alignment = WD_ALIGN_PARAGRAPH.CENTER
for r_ in hp.runs: r_.font.size = Pt(9)
fp = sec.footer.paragraphs[0]; fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
def fld(p, code):
    r_ = p.add_run(); b = OxmlElement("w:fldChar"); b.set(qn("w:fldCharType"), "begin"); r_._r.append(b)
    r2 = p.add_run(); it = OxmlElement("w:instrText"); it.set(qn("xml:space"), "preserve"); it.text = code; r2._r.append(it)
    r3 = p.add_run(); e = OxmlElement("w:fldChar"); e.set(qn("w:fldCharType"), "end"); r3._r.append(e)
fp.add_run(DOCKET + "    Page "); fld(fp, "PAGE"); fp.add_run(" of "); fld(fp, "NUMPAGES")
for r_ in fp.runs: r_.font.size = Pt(9)
pn = 0
for kind, pl in doc:
    if kind == "title":
        p = D.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER; r_ = p.add_run(pl.upper()); r_.bold = True; r_.font.size = Pt(13)
    elif kind == "center":
        p = D.add_paragraph(pl); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    elif kind in ("h1", "h2"):
        p = D.add_paragraph(); r_ = p.add_run(pl); r_.bold = True; r_.font.size = Pt(12 if kind == "h1" else 11.5)
        if kind == "h2": r_.italic = True
        p.paragraph_format.space_before = Pt(10); p.paragraph_format.keep_with_next = True
    elif kind == "p":
        pn += 1
        p = D.add_paragraph("[%04d] " % pn + pl); p.paragraph_format.line_spacing = 1.5; p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    elif kind == "lead":
        p = D.add_paragraph(pl); p.paragraph_format.keep_with_next = True
    elif kind == "claim":
        lines = pl.split("\n")
        p = D.add_paragraph(); p.paragraph_format.line_spacing = 1.5; p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.left_indent = Inches(0.25); p.paragraph_format.space_after = Pt(8)
        for i, ln in enumerate(lines):
            if i: p.add_run().add_break()
            if i: p.add_run("    ")
            p.add_run(ln)
    elif kind == "t":
        head, rows = pl
        t = D.add_table(rows=1, cols=len(head)); t.style = "Table Grid"
        for i, x in enumerate(head):
            c = t.rows[0].cells[i]; c.text = x
            for r_ in c.paragraphs[0].runs: r_.bold = True; r_.font.size = Pt(8.5)
        for row in rows:
            cells = t.add_row().cells
            for i, x in enumerate(row):
                cells[i].text = x
                for r_ in cells[i].paragraphs[0].runs: r_.font.size = Pt(8.5)
        D.add_paragraph()
docx_path = os.path.join(OUT, "Rev6_Provisional_Specification_" + DOCKET + ".docx")
for f in os.listdir(OUT):
    if f.startswith("Rev6_Provisional_Specification_") and f.endswith((".docx", ".pdf")): os.remove(os.path.join(OUT, f))
D.save(docx_path)
subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", OUT, docx_path], check=True, capture_output=True, timeout=300)
# ---------------- drawings PDF ----------------
from PIL import Image
ims = [Image.open(os.path.join(SCH, f)).convert("RGB") for f in ["FIG_1_console_rev6_internal_cutaway.png", "FIG_2_console_3sizes_rear_io_dock.png", "FIG_3_controller_morph_unified_2d.png", "FIG_4_handheld_and_forearm_holsters.png"]]
dp = os.path.join(OUT, "Rev6_Provisional_Drawings_FIG1-4.pdf")
# USPTO 37 CFR 1.84: letter sheet, margins top 2.5 cm, left 2.5 cm, right 1.5 cm, bottom 1.0 cm.
# Landscape figures are turned so the top of each figure sits at the left side of the portrait sheet.
from reportlab.pdfgen import canvas as rlc
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import cm
from reportlab.lib.utils import ImageReader
cv = rlc.Canvas(dp, pagesize=letter)
pw, ph = letter
L, Rm, Tm, B = 2.5 * cm, 1.5 * cm, 2.5 * cm, 1.0 * cm
aw, ah = pw - L - Rm, ph - Tm - B
import io as _io
for im in ims:
    rim = im.rotate(90, expand=True)
    s = min(aw / rim.width, ah / rim.height)
    w, hh = rim.width * s, rim.height * s
    buf = _io.BytesIO(); rim.save(buf, "PNG"); buf.seek(0)
    cv.drawImage(ImageReader(buf), L + (aw - w) / 2, B + (ah - hh) / 2, w, hh)
    cv.showPage()
cv.save()
# ---------------- cover sheet ----------------
cov = "\n".join([
 "PATENT CENTER COVER SHEET INFORMATION - PROVISIONAL APPLICATION FOR PATENT",
 "",
 "Application type: Utility, Provisional (35 U.S.C. 111(b))",
 "Title of invention: " + TITLE,
 "Inventor: " + INVENTOR,
 "Applicant: " + INVENTOR,
 "Entity status: Micro Entity (Micro option selected under Large/Small; certification required)",
 "Provisional filing fee, micro entity: $65 (to be confirmed on the Patent Center fee screen at filing)",
 "Correspondence: Customer Number REDACTED_CUSTOMER_NUMBER",
 "Attorney Docket Number: " + DOCKET,
 "  (To switch, for example to HEXDIAMOND-R6-001, edit DOCKET at the top of build_packet.py and rerun it.)",
 "Government interest: none",
 "",
 "Documents to upload:",
 "  1. Specification: " + os.path.basename(docx_path).replace(".docx", ".pdf") + " (document description: Specification)",
 "  2. Drawings: " + os.path.basename(dp) + " (document description: Drawings-only black and white line drawings), 4 sheets",
 "  3. Cover sheet: filled in on the Patent Center web form (or form PTO/SB/16) from this file",
 " 4. Micro entity certification: PTO/SB/15A, signed by the owner",
 "",
 "Notes: claims 1-68 are included at the end of the specification.",
 "Residence, mailing address and other personal data are entered by the owner directly in Patent Center and are intentionally not stored in this packet.",
]) + "\n"
open(os.path.join(OUT, "Cover_Sheet_Info_PatentCenter.txt"), "w").write(cov)
json.dump({"docket": DOCKET, "used_numerals": sorted(USED, key=int), "parts": [n for n, _, _ in PARTS], "paragraphs": pn}, open(os.path.join(OUT, "build_check.json"), "w"), indent=1)
print("ok", docx_path, pn)
