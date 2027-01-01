# Phase 4 claim catalog (). optional proposals for the approval. Not filed.
# Every independent is meant to sit on the clearest combination, not on a crowded standalone feature.

FAMILIES = []

def F(**k):
    FAMILIES.append(k)
    return k

# ---------- helpers for compact claims ----------
# kind: unfiled-update | extras | filed-np
# All claim text is optional PROPOSAL unless noted as already in an unfiled draft and carried forward.

F(
    id="U-PN4-PPA21", kind="unfiled-update", dest="PN-4 / PPA-21 (unfiled improvements draft)",
    title="PN-4 (PPA-21) improvements, including FIG. 12 / measuring part",
    traces="P13,,,,P57,,,,,PN-4 existing claims",
    phase2="Several PN-4 families were CROWDED or NEAR on the earlier free screen (diodes, dampers, black walls, ledgers standing alone). Cup+light-path (F13) was the most open. Ledger standing alone is crowded; the FIG. 12 addition is the ledger + the measuring methods + Syldrun display combo. FIG. 12 goes into PN-4 when the owner files it; new matter only relative to the 18 filed (takes PN-4's date).",
    independents=[
        dict(n="proposed A", plain="Dot ledger counted by the measuring methods and shown by Syldrun (FIG. 12 combo).",
             text="A counting apparatus comprising: a dot ledger / tally (1210) that keeps a count; a measuring method (1212) selected from the measuring methods (tests choose which method fits); Syldrun software (1214) configured to run the ledger and to show the count using the methods and equipment (1218); wherein a standalone mechanical counter or a generic software tally, standing alone, is not the claimed combination. (P13, , , ; Phase 3 A-PN4-FIG12.)",
             parts="1210,1212,1214,1218", figs="A-PN4-FIG12 FIG. 6", sources="P13,,,,"),
        dict(n="proposed B", plain="Vehicle level-enough measuring part as a test-chosen method, no numeric threshold.",
             text="A vehicle-level apparatus comprising a level measuring part (426 / 1216 context as the vehicle application) configured to report whether the vehicle is level enough, the method being test-chosen among gyro, upright, the other measuring methods, and nose or eye sensors, optionally run by Syldrun; no degree or numeric threshold is claimed. (P57, ; Phase 3 FIG. 7.)",
             parts="426,1212,1214", figs="A-PN4-FIG12 FIG. 7; A-PPA-1 FIG. 7", sources="P57,"),
        dict(n="carried F13", plain="Cup-shaped carrier joined with a light path (already the more open PN-4 family).",
             text="Carry forward existing PN-4 independent directed to a cup-shaped carrier with a light path (524 / F13), as already narrowed in the unfiled draft. optional PROPOSAL: keep this as a core independent; do not broaden it to a clear carrier standing alone (crowded). Source: existing PN-4 claims; P14.",
             parts="524", figs="B-A3 FIG. 2 / modes", sources="P14,PN-4 F13"),
    ],
    dependents=[
        dict(n="d1", of="proposed A", text="The apparatus of proposed A, wherein a hedged optional mode allows Syldrun to  — optional, not required ().", lesser=False, optional=False, parts="1214", sources=""),
        dict(n="d2", of="proposed A", text="The apparatus of proposed A, further comprising prism techs and HoldGate techs (1216), hedged as to diodes, as already in the words.", lesser=False, optional=False, parts="1216", sources="PN-4 parts / "),
    ],
    changes=[
        "Add FIG. 12 / measuring-part claims (proposed A, B) to the unfiled PN-4 draft when the owner approves.",
        "Do not hang a new independent on a ledger standing alone (Phase 2 / earlier screen: crowded).",
        "Existing PN-4 independents for crowded families stay narrowed as in the  draft; six crowded families remain dependents. optional PROPOSAL: do not re-widen those reserved three-part wordings into the claim set without counsel.",
        "P62 steered layer is not added as a PN-4 independent (older/public optional mode only; no inventorship claim on the layer).",
    ],
    approvals=["Add FIG. 12 combo as a PN-4 independent (proposed A)?", "Add level-enough measuring claim (proposed B)?", "Keep F13 cup+path as a core independent?"],
    counsel=["FIG. 12 is new matter only relative to the 18 filed; it takes PN-4's filing date.", "Earlier PN-4 narrowing and reserved wordings: counsel should review whether to keep, further narrow, or drop after a professional search.", "Hedged diode language stays hedged."],
    notes="Unfiled draft not overwritten in the  folder; this is a Phase 4 amendment proposal.",
)

F(
    id="U-PN5A", kind="unfiled-update", dest="PN-5A (unfiled)",
    title="PN-5A water, waste, and protective works",
    traces="PN-5A draft, P21,P30,P31,P32,Q11,Q22,,,,Phase 2 A7",
    phase2="Generic flood doors, backup-powered reserves, and commercial antimicrobial liners are PUBLIC. Open ground, if any: sectional lock doors + per-section drains + maintenance access + master flush (auto and manual; pump/gravity/plumbing modes kept), and a vacuum-sealed reserve with the leak-sensing option.",
    independents=[
        dict(n="proposed A", plain="Sectional tunnel locks with per-section drains, access, and master flush.",
             text="A utility-tunnel flood-control system comprising: a plurality of sectional lock doors (912) dividing a tunnel into sections; a per-section drain (914) in each section; a maintenance access (916) to each section; and a master flush (918) operable automatically and manually, in pump, gravity, or plumbing modes (all kept; tests choose). A generic flood door standing alone is not the claimed combination. (P32, Q11; Phase 3 B-A7 FIG. 6; Phase 2.)",
             parts="912,914,916,918", figs="B-A7 FIG. 6", sources="P32,Q11,,"),
        dict(n="proposed B", plain="Vacuum-sealed potable reserve with the leak-sensing option.",
             text="A potable-reserve apparatus comprising a vacuum-sealed reserve (920) and a leak-sensing arrangement (922) for that reserve. A reserve tank with backup power, or a commercially lined tank, standing alone, is not claimed as the distinguishing combination. Hold-time sealed vs vented remains test-chosen and needs bench (Q22). (P30, Q22; Phase 3 B-A7.)",
             parts="920,922", figs="B-A7", sources="P30,Q22"),
    ],
    dependents=[
        dict(n="d1", of="proposed A", text="A lesser single flood-door embodiment stays as a buyer option () and is not a distinguishing core claim.", lesser=True, optional=False, parts="", sources=",Phase 2"),
        dict(n="d2", of="proposed B", text="A lesser vented tank, or a commercially lined tank, stays as a buyer option () and is not a distinguishing core claim.", lesser=True, optional=False, parts="", sources=",Phase 2"),
    ],
    changes=["Focus independents on the sectional-lock combo and the vacuum-seal + leak-sense combo, not on generic flood doors or liners.", "Existing PN-5A coastal-barrier and tier-frame independents: optional PROPOSAL to counsel — keep as filed-in-draft only if they still read on the words; do not hang novelty on a generic deployable barrier standing alone (crowded protective-works class)."],
    approvals=["Keep proposed A and B as the core water/flood independents?", "Existing PN-5A coastal-barrier independent: keep, narrow, or drop?"],
    counsel=["Professional search still needed on tunnels, flood doors, and potable reserves.", "Q11 pressure-handling and Q22 hold-time need bench; no invented hold-time figures in claims."],
    notes="PN-5A  draft is not overwritten; this is the Phase 4 claim-update proposal.",
)

F(
    id="U-PN5B", kind="unfiled-update", dest="PN-5B (unfiled)",
    title="PN-5B remote power and fuel, including store-and-fill",
    traces="PN-5B draft,P17,P18,P19,,,,,P20,,Phase 2 A5",
    phase2="Station battery/fuel-cartridge swap and containerized microgrids are public. Flying helpers that serve ground units, and a hive that also scouts/directs people, are narrower. P19 store-and-fill (spare fuel not already on the equipment, safe enclosure near arms/tools, fill when needed, company-from-depot hedged) had no dedicated exact-layout patent among named docs; depot art generally is still crowded. P20 is HELD — no claims.",
    independents=[
        dict(n="proposed A", plain="Spare-fuel store-and-fill near arms/tools storage, filled when needed.",
             text="A fuel store-and-fill system comprising: a spare-fuel store (710) of fuel that is not already on or in the equipment; a safe enclosure (712) for that store, placed near arms/tools storage; and a fill arrangement (714) that fills proper machines and tools when needed; a restock mode being company-from-depot as the hedged default, with flown resupply and later restocks kept as modes (tests choose). (P19, , ; Phase 3 B-A5.)",
             parts="710,712,714", figs="B-A5", sources="P19,,,"),
        dict(n="proposed B", plain="Flying helpers that serve ground units, and/or a hive that scouts and directs people (narrower than a public depot swap).",
             text="A service system comprising flying helpers (716) configured to serve ground units, and a hive (718) configured also to scout and direct people, used with a fuel or power depot. A station cartridge-swap, or a containerized microgrid, standing alone, is not the claimed combination. (P17, P18; Phase 2 A5; Phase 3 B-A5.)",
             parts="716,718", figs="B-A5", sources="P17,P18,Phase 2"),
    ],
    dependents=[
        dict(n="d1", of="proposed A", text="Lesser depot-swap and container-only kit embodiments stay as buyer options () and are not distinguishing core claims.", lesser=True, optional=False, parts="", sources=",Phase 2"),
    ],
    changes=["P20 (aluminum and seawater power for boats) remains HELD () and is omitted from this claim set.", "Do not hang an independent on a public station swap or container microgrid alone.", "Existing PN-5B fuel-cell / reformer independents: optional PROPOSAL — keep only where they still match the words; fuel-cell stacks standing alone are a crowded class."],
    approvals=["Keep store-and-fill (proposed A) as a core independent?", "Keep flying-helpers / scouting-hive (proposed B)?"],
    counsel=["P20 stays out until the owner lifts the hold and supplies a closed difference.", "Fuel-storage safety / fire-hazmat / depot-transport codes: counsel only; no decision here."],
    notes="P20 listed only, not claimed.",
)

F(
    id="U-PN5C", kind="unfiled-update", dest="PN-5C (unfiled)",
    title="PN-5C space services and civil HelioMesh (counsel-gated items stay out)",
    traces="PN-5C draft,P16,P23,P33,P34,P35,P36,,,,,Q24,Q51",
    phase2="SBSP and orbital compute standing alone are crowded. Narrower: HelioMesh combo (nodes, ground hub, on-board coordination comms — not a standalone comms relay). Sun ring is a hedged mode. #322 / #323 counsel-gated: not placed in PPA-19 and not required here. Civil only. Public HelioMesh share is a counsel flag.",
    independents=[
        dict(n="proposed A", plain="Civil HelioMesh chain: nodes, ground hub, and on-board coordination comms.",
             text="A civil beamed-power system comprising: a plurality of HelioMesh nodes (810); a ground hub (812); and on-board coordination communications (814) used to coordinate the nodes (not a standalone communications-relay product). Orbits and which bodies merit a node are test-chosen from design rule (earth, moon, and bodies that merit a node). Mercury/Venus/L1 are not the named picks and are not claimed. Civil use only. No power figure is claimed. (P23, P33, , ; Phase 3 B-A6 FIG. 6.)",
             parts="810,812,814", figs="B-A6 FIG. 6", sources="P23,P33,,"),
    ],
    dependents=[
        dict(n="d1", of="proposed A", text="A sun ring (820) as a hedged optional mode ( / ), not a required first build.", lesser=False, optional=False, parts="820", sources=","),
        dict(n="d2", of="proposed A", text="Lesser Earth-only, dock-only, or pack-only embodiments stay as buyer options () and are not distinguishing core claims if they overlap named SBSP art.", lesser=True, optional=False, parts="", sources=",Phase 2"),
        dict(n="d3", of="proposed A", text="Capture-vehicle / tug / receiver modes (816, 818, 822) as test-chosen options; toss-only-empty-pod after people are inside remains as already answered ( / Q24).", lesser=False, optional=False, parts="816,818,822", sources="P16,P35,P36,,Q24"),
    ],
    changes=["Do not include #322 HelioMesh Prime or #323 sun ring as required PPA-19 or PN-5C core claims (counsel-gated / hedged).", "Existing PN-5C on-orbit grappling/tow independents: optional PROPOSAL — keep only as civil service modes that match the words; do not broaden into a generic on-orbit tug standing alone (crowded)."],
    approvals=["Keep proposed A as the core civil HelioMesh independent?", "Keep sun ring only as a hedged dependent?"],
    counsel=["Public HelioMesh share (X, 26 Sep 2026) and new-matter limits.", "FCC/ITU, ITAR/export, dual-use, civil-use-only.", "#322/#323 remain counsel-gated / deferred."],
    notes="Military/sealed/nuclear named-only; not in these claims.",
)

F(
    id="U-PN5D", kind="unfiled-update", dest="PN-5D (unfiled)",
    title="PN-5D logistics vehicles and methods, including P41 replacement-chain",
    traces="PN-5D draft,P26,P39,P41,,,,Q54,,Phase 2 A4",
    phase2="Plant transporters and carting a failed unit to service are public. Narrower: spider-chain + ground-leader combo, with backup store (buyer option, hedged 'I would'). Lesser cart-off / people-move / omit-store stay as buyer options and are closer to the public class. Not a repair or sharpen method. Air delivery uses the crane-style carrier; 'airship' was optional wording and is not claimed as the.",
    independents=[
        dict(n="proposed A", plain="Replacement-chain logistics: spider-chain, else cart-off or ground-leader decision, else people-move, with backup store as a buyer option.",
             text="A replacement-chain logistics method comprising: when a line unit is down, replacing it by a spider-family replacement chain (620) if that family is running; otherwise carting the downed unit off by another unit if available, or as a ground leader decides (622); otherwise people moving it (624); and, as a buyer option, keeping a storage of backup units (626) (hedged as what the owner would do, up to buyers). This is not a method of repairing or sharpening a unit. (P41, , Q54; Phase 3 B-A4.)",
             parts="620,622,624,626", figs="B-A4", sources="P41,,Q54"),
    ],
    dependents=[
        dict(n="d1", of="proposed A", text="Lesser cart-off-only, people-move-only, or omit-store embodiments stay as buyer options () and are not distinguishing core claims.", lesser=True, optional=False, parts="622,624", sources=",Phase 2"),
        dict(n="d2", of="proposed A", text="Air delivery, where used, uses a crane-style carrier (). optional wording 'airship' is not claimed.", lesser=False, optional=True, parts="618", sources=""),
    ],
    changes=["Focus the core independent on the spider-chain + ground-leader combination, not on cart-off standing alone.", "Existing PN-5D water-land module independents: optional PROPOSAL — keep only if they still match the words; amphibious hulls standing alone are a crowded class."],
    approvals=["Keep proposed A as the core P41 independent?"],
    counsel=["Not a repair/sharpen claim.", "Optional 'airship' wording stays out."],
    notes="",
)

F(
    id="U-PN6", kind="unfiled-update", dest="PN-6 (unfiled)",
    title="PN-6 isolated steam-riser retrofit and credit modes",
    traces="PN-6 draft,P42,P43,,Phase 2 A8,",
    phase2="Leftover or pressure-dropped steam to electricity standing alone is PUBLIC / NEAR (US 7,870,734 B2, US 7,458,219 B2, US 7,975,483 B2). Open ground, if any: isolated-riser retrofit with tenant credit, owner credit, or tools/hydraulics (all kept), plus optional worker warmth and a tenant vote if the saving is small. A lesser 'just make power from leftover steam' option stays () and is not distinct. Sim kW stays out of claims.",
    independents=[
        dict(n="carried / proposed A", plain="Isolated-riser leftover-steam hookup with selectable credit modes (not electricity-from-leftover-steam standing alone).",
             text="Carry forward the existing PN-6 independent directed to isolating a first existing steam riser (1020 / 1400-series in the PN-6 draft) and hooking leftover / pressure-dropped steam, AND add (optional PROPOSAL) that the hookup is operable in tenant-credit (1022A), owner-credit (1022B), and tools/hydraulics (1022C) modes, all kept, tests choose. Generating electricity from leftover steam, standing alone, is not the distinguishing claim. No kW or assumed pressure/temperature figure is claimed. (P43, PN-6, Phase 3 B-A8 FIG. 7.)",
             parts="1020,1022A,1022B,1022C", figs="B-A8 FIG. 7", sources="P43,PN-6,Phase 2"),
    ],
    dependents=[
        dict(n="d1", of="carried / proposed A", text="Optional worker-warmth mode, and a tenant vote if the saving is small, as already in the later words / Phase 2 note, if and only as the words support — optional PROPOSAL to confirm against the PN-6 draft and later answers before including.", lesser=False, optional=True, parts="", sources="Phase 2 A8 note"),
        dict(n="d2", of="carried / proposed A", text="A lesser leftover-steam-to-power-only embodiment stays as a buyer option () and is not a distinguishing core claim.", lesser=True, optional=False, parts="", sources=",Phase 2"),
    ],
    changes=["optional PROPOSAL: drop or move out of the claim set existing PN-6 claim 5 (assumed 0.25–0.75 bar / 65–92 C model range). Tests choose pressure; no invented or assumed operating figures in claims.", "Do not add a new independent on leftover-steam-to-electricity standing alone."],
    approvals=["Keep isolated-riser + credit modes as the core independent?", "Drop assumed pressure/temperature numbers from existing claim 5?"],
    counsel=["Professional search still needed on riser retrofits and steam-to-power art.", "Credit / tenant-vote features may raise non-technical or method-of-doing-business questions; counsel to advise."],
    notes="PN-6  draft not overwritten; this is the Phase 4 claim-update proposal.",
)

F(
    id="U-PN7", kind="unfiled-update", dest="PN-7 (unfiled; updated draft in this run folder)",
    title="PN-7 water-side retrofits — ice above, fire below",
    traces="PN-7 draft,P52,P53,,,,,Phase 2 A8,Q17",
    phase2="Ice tank and hypocaust / wall loop standing alone are crowded (US 4,411,255 A, US 7,066,239 B2, US 6,041,613 A; labelled IceBank-class tanks). Narrower: ice always above + Roman-style loop mixed with the materials, with fire / heat source below; sides a test-placed mode. In-unit isolated backflow-safe loop rejecting into a fibre-ice store with a remainder cap remains the draft's F3 combo. Assumed hour and cubic-metre figures removed from claims.",
    independents=[
        dict(n="amended 21", plain="In-unit isolated loop rejecting into a fibre-ice store that is always above, with fire / heat source below, and a remainder cap.",
             text="Existing PN-7 claim 21, as amended in the Phase 4 updated draft: in-unit heat pump (1660); isolated loop (1662) and loop pump (1672); isolating heat exchanger (1664); backflow break (1666); fibre-ice store (1668) placed always above with store coil (1670); fire / heat source (1026) placed below (sides a test-placed mode; tests find optimal placement) (, ); draw valve set (1676); remainder cap controller (1674). A generic ice tank, or a wall loop, standing alone, is not the distinguishing combination. No store-size figure is claimed.",
             parts="1660,1662,1664,1666,1668,1670,1026,1676,1674", figs="B-A8 FIG. 6", sources="P52,P53,,,PN-7"),
        dict(n="carried 1", plain="Sewage-rated ride-through with solar trickle and a spider dock that removes solids (existing F1).",
             text="Carry forward existing PN-7 claim 1 (sewage-rated pump, ride-through store, solar trickle, spider dock and solids haul). optional PROPOSAL: keep as a combination independent; do not hang novelty on battery backup for a sewage pump standing alone (crowded). Claim 3 no longer recites assumed hour figures.",
             parts="1600,1602,1604,1606,1608,1610,1612,1614,1616,1618,1620", figs="PN-7 draft FIGS.", sources="PN-7 F1"),
    ],
    dependents=[
        dict(n="d-sides", of="amended 21", text="Heat also at the sides as a placement mode ( ); tests find optimal placement.", lesser=False, optional=False, parts="1012,1026", sources=","),
        dict(n="d-wall", of="amended 21", text="Existing wall-channel / gel-pad dependents (claims 27–29) stay as modes. The wall loop standing alone remains crowded and is not promoted to an independent.", lesser=False, optional=False, parts="1686,1688,1690,1692", sources="PN-7,Phase 2"),
        dict(n="d-lesser", of="amended 21", text="A lesser IceBank-class or ordinary ice tank stays as a buyer option () and is not a distinguishing core claim. No labelled market capacity figures are claimed.", lesser=True, optional=False, parts="1024", sources=",Phase 2"),
    ],
    changes=[
        "Updated draft: /workspace/legal/09-new-ideas/run-claims-phase4-/updated-drafts/PN-7-WATER-SIDE-RETROFITS-PROVISIONAL-DRAFT-.md",
        "Parts list 1668 and assembly steps 1 and 6: ice always above; fire / heat source below; sides a test-placed mode.",
        "Added part 1026 (fire / heat source below).",
        "Claims 21 and 30 amended for placement. Claims 3 and 26: assumed hour and cubic-metre figures removed; tests choose size/duration.",
        "Routing of the isolated *loop* through wall, attic, basement, slab or crawl remains a routing mode; that is not ice-store placement.",
        "The original  PN-7 file was not overwritten.",
    ],
    approvals=["Approve the ice-above / fire-below wording and claim amendments?", "Approve removal of assumed hour and cubic-metre figures from claims 3 and 26?", "Keep sewage ride-through combination (claim 1) as a core independent?"],
    counsel=["Obviousness risk on F3 remains high (Phase 2 / earlier screen). Professional search still needed.", "Do not treat CALMAC / IceBank capacities as claim figures."],
    notes="Canonical Phase 4 PN-7 draft is the updated file in updated-drafts/.",
)

F(
    id="U-PPA19", kind="unfiled-update", dest="PPA-19 (unfiled packet; this folder only — packet files not edited)",
    title="PPA-19 modular self-building factory (counsel-gated items stay deferred)",
    traces="PPA-19 draft,,,,,,,Phase 2",
    phase2="Modular factory units are a public class (US 11,809,200 B1 retrieved). Rely on the draft's already-written combinations (split sections, additive construction, multi-size work units, aerial carrier, coastal sliver, waste-feedstock loop, drones as already added). counsel-gated and deferred: #322, #323, #321 v2, #317 — not added to claims here.",
    independents=[
        dict(n="outline A", plain="Keep the draft's core combination of a modular self-building factory with road-legal split sections, additive construction of facility structures, and multi-size work units (as already in the unfiled packet) — not a generic modular factory standing alone.",
             text="optional PROPOSAL / outline only (full claim text remains in the unfiled PPA-19 packet, which is not edited here): focus independents on the drafted combination (road-legal split sections + additive construction of facility structures + multi-size work units, with already-accepted riders), and do not hang novelty on a modular factory unit standing alone (Phase 2: public class). counsel-gated #322, #323, #321 v2, and #317 stay out of the claim set until the owner and counsel lift that gate.",
             parts="see unfiled PPA-19 parts lists", figs="unfiled PPA-19 FIG. 1–21 (packet not edited)", sources="PPA-19 draft,Phase 2"),
    ],
    dependents=[
        dict(n="d1", of="outline A", text="Already-added waste-feedstock loop, mobile kits / driver units, no-petroleum energy option, and small flying work units stay as modes already in the draft, to the extent the cards accepted them.", lesser=False, optional=False, parts="", sources=",,"),
        dict(n="d2", of="outline A", text="Lesser single-building or ordinary modular-factory embodiments stay as buyer options () and are not distinguishing core claims.", lesser=True, optional=False, parts="", sources=",Phase 2"),
    ],
    changes=["No edit to /workspace/legal/ppa-19-packet-2026-11-27/ (checksummed packet). This is a claim-direction proposal only.", "Do not import counsel-gated items into the independents."],
    approvals=["Keep independents focused on the drafted combo rather than a generic modular factory?", "Confirm #322/#323/#321 v2/#317 stay deferred?"],
    counsel=["Professional search on modular factory art.", "Inventorship on accepted optional design choices already flagged in COUNSEL-DEC7-QUESTIONS.md.", "counsel-gated items stay out until expressly lifted."],
    notes="Packet is DRAFT, not filed. Nothing sent.",
)

F(
    id="U-PPA20A", kind="unfiled-update", dest="PPA-20A (unfiled build-detail draft; packet not edited)",
    title="PPA-20A build-detail methods (inherits family screens)",
    traces="PPA-20A draft,,,,,Phase 2,Phase 3 parts lists",
    phase2="No separate counterpart patent was treated as a complete match; PPA-20A inherits the family screens of the systems it describes. Update is a method-of-making outline tied to Phase 3 parts/assembly lists, not new structure.",
    independents=[
        dict(n="outline A", plain="Method of making: little sections, then joined by fusing, welding, or the appropriate method; tests choose order.",
             text="optional PROPOSAL / outline only (full text stays in the unfiled PPA-20A packet, not edited here): a method of making the systems described, comprising making little sections and then joining them by fusing, welding, or the appropriate method (), the order being test-chosen (, ). No invented dimensions, kW, or assumed numeric process figures are claimed. Material and join methods for shells remain test-chosen modes (Q7 / ).",
             parts="Phase 3 family parts lists", figs="Phase 3 FIG. 3–4 of each family", sources=",,,,Q7"),
    ],
    dependents=[
        dict(n="d1", of="outline A", text="C<M<P and lesser buyer-option modes of each described system stay as method modes ().", lesser=True, optional=False, parts="", sources=""),
    ],
    changes=["No edit to /workspace/legal/ppa-20-build-detail-draft/.", "Align later method claims with Phase 3 assembly-step sheets when the owner approves those drawings."],
    approvals=["Use  little-sections-then-join as the core method outline?"],
    counsel=["Method claims should not import assumed model numbers from unfiled build-detail tables.", "Inherit family prior-art risks of the systems described."],
    notes="Checksummed packet not edited.",
)

F(
    id="U-PPA20B", kind="unfiled-update", dest="PPA-20B (unfiled build-detail draft; packet not edited)",
    title="PPA-20B build-detail methods (inherits family screens)",
    traces="PPA-20B draft,,,,,Phase 2,Phase 3",
    phase2="Same as PPA-20A: inherit family screens; no separate complete counterpart treated this turn.",
    independents=[
        dict(n="outline A", plain="Same making-method outline as PPA-20A, applied to the PPA-20B set of systems.",
             text="optional PROPOSAL / outline only (packet not edited): a method of making the PPA-20B systems, comprising making little sections and then joining them by fusing, welding, or the appropriate method (), order test-chosen. No invented dimensions or kW in claims.",
             parts="Phase 3 family parts lists", figs="Phase 3 FIG. 3–4", sources=",,"),
    ],
    dependents=[
        dict(n="d1", of="outline A", text="Lesser / lower-tier making options stay as buyer options ().", lesser=True, optional=False, parts="", sources=""),
    ],
    changes=["No edit to /workspace/legal/ppa-20b-build-detail-draft/."],
    approvals=["Use the same  method outline for PPA-20B?"],
    counsel=["Same as PPA-20A."],
    notes="Checksummed packet not edited.",
)

# ---------- extras claim sets ----------
F(
    id="X-A1-cooling", kind="extras", dest="Extras / later inclusion (PN-3 territory; PN-3 file not rewritten this phase)",
    title="Cooling / fins / pumps / liquid blocks (P01–P04, P08)",
    traces="P01,P02,P03,P04,P08,PN-3,,Phase 2 A1,Phase 3 B-A1",
    phase2="Liquid-cooled heads, cold plates, pin-fins, wavy fins, and hybrid fin shapes standing alone are a crowded public class. A uniform-pitch wavy plate does not automatically read on a particular narrowed PN-3 claim, but wavy/pin/hybrid fins standing alone are crowded. Lesser standard blocks stay as buyer options and are generally not distinct as claims.",
    independents=[
        dict(n="proposed A", plain="The hybrid / mixed cooling block combination (P03), not a standard plate standing alone.",
             text="A cooling apparatus comprising a hybrid / mixed block (as in P03 / Phase 3 B-A1), using the cooling arrangement rather than a standard pumped plate standing alone. Fin shape, spacing, and working fluid remain test-chosen modes. No invented fin pitch, kW, or assumed model figure is claimed. (P03; Phase 3 B-A1; Phase 2 Top-5 item 1.)",
             parts="see B-A1 parts list (312 and related)", figs="B-A1 FIG. 6–7", sources="P03,P01,P02,P04,P08,Phase 2"),
    ],
    dependents=[
        dict(n="d1", of="proposed A", text="Both-sides wrapped mode (P08) as a dependent mode.", lesser=False, optional=False, parts="", sources="P08"),
        dict(n="d2", of="proposed A", text="A lesser standard pumped plate or ordinary fin block stays as a buyer option () and is not a distinguishing core claim.", lesser=True, optional=False, parts="", sources=",Phase 2"),
    ],
    changes=["Do not hang novelty on a wavy, pin, or hybrid fin standing alone.", "PN-3 existing draft claims are not silently rewritten here; this extras set is the Phase 4 direction for later PN-3 alignment."],
    approvals=["Keep the hybrid/mixed block combo as the core cooling independent, with standard blocks only as lesser options?"],
    counsel=["Professional search still needed; this class is crowded.", "Abandoned US 2026/0052645 A1 remains prior art even if abandoned (Phase 2)."],
    notes="Needs bench. No sim figures in claims.",
)

F(
    id="X-A2-latch-shells", kind="extras", dest="Extras / PPA-1 later NP and PN-4 latch family",
    title="Latch stack, split-body shells, and level sensing",
    traces="P09,P56,P57,,,,,,,Q7,,",
    phase2="Latch and body-opening classes are crowded in related vehicle art (see PPA-1). Open ground, if any, is the latch-stack combo (double latch / snap-gate / HoldGate, all kept, per-use winner test-chosen) together with sides-and-roof shells and the lift. Shell material is test-chosen; common steel and aluminum are public classes and are not distinguishing core claims.",
    independents=[
        dict(n="proposed A", plain="Split-body vehicle: side and roof shells with the lift and related equipment, plus a latch stack whose mode is test-chosen.",
             text="A split-body service or care vehicle comprising: side shells (420); a roof shell (422); a lift and related equipment (424) carried with the shells (P56, ); and a latch stack (410) operable in double-latch (412), single snap-gate (414), and HoldGate (416) modes, all kept, the per-use winner being test-chosen (P09). Material class of the shells is test-chosen (Q7, ) and is not used as a numeric claim figure. (Phase 3 B-A2, A-PPA-1.)",
             parts="420,422,424,410,412,414,416", figs="B-A2 FIG. 6–9; A-PPA-1 FIG. 6, 9", sources="P09,P56,,,Q7"),
    ],
    dependents=[
        dict(n="d-mat", of="proposed A", text="Shell material modes, all kept: common steel frame and skin (428A); common aluminum extrusion frame and aluminum skin (428B); common metal frame with the CFRP skin MS-14 (428C); the CFRP shell standing alone (428D); ordinary bought body panels (428E); joining by welding, fusing, or the appropriate method (430, ). Common steel or aluminum standing alone is not a distinguishing core claim.", lesser=True, optional=False, parts="428A,428B,428C,428D,428E,430", sources="Q7,,,,"),
        dict(n="d-level", of="proposed A", text="Level measuring part (426) as a test-chosen method; no numeric threshold claimed (P57).", lesser=False, optional=False, parts="426", sources="P57"),
        dict(n="d-lesser", of="proposed A", text="Lesser single latch or conventional body stays as a buyer option ().", lesser=True, optional=False, parts="", sources=""),
    ],
    changes=["Do not claim steel or aluminum as the invention.", "Model-only C/M/P material placement is not a claim figure."],
    approvals=["Keep split-body shells + latch stack as the core extras independent?"],
    counsel=["Compare carefully to already-filed PPA-1 to avoid improper new matter in a later NP, or place truly new combinations in PN-4 / a later filing."],
    notes="P56 material needs bench.",
)

F(
    id="X-A3-optical", kind="extras", dest="Extras / FS-A later NP and PN-4 optical",
    title="Whole-combo optical (P62 layer is not a core claim)",
    traces="P10,P11,P12,P13,P14,P62,,,,,",
    phase2="Optical memory and path-switching art is crowded standing alone (US 6,151,428 A and related). The invention is the whole combination (). The steered layer is an older/public optional lesser mode only (, ), test-placed, Syldrun-controlled (). No inventorship claim on the layer. P62 is closed (, , , ).",
    independents=[
        dict(n="proposed A", plain="The whole optical combination: package, hold-until-change, two paths, and prism/shutter/switch.",
             text="An optical memory apparatus comprising the combination of: an optical memory package (510); a hold-until-change function (512); a first light path (514) and a second light path (516); and a prism, shutter, or switch (518) for keeping or steering a beam among the paths. The claimed invention is this whole combination (). A more ordinary optical package standing alone is not the core claim. (P10, P11, P12; Phase 3 B-A3 FIG. 7, A-FS-A FIG. 7.)",
             parts="510,512,514,516,518", figs="B-A3 FIG. 7; A-FS-A FIG. 7", sources=",P10,P11,P12"),
    ],
    dependents=[
        dict(n="d-p62", of="proposed A", text="Optionally, an older/public signal-steered layer (520) as a lesser/older mode only, not core and not claimed as the new contribution; tests place it; Syldrun may run it (, , ). No inventorship claim is made on the steered layer.", lesser=True, optional=False, parts="520", sources=",,,"),
        dict(n="d-lesser", of="proposed A", text="A lesser ordinary optical package stays as a buyer option () and is likely public standing alone (Phase 2).", lesser=True, optional=False, parts="", sources=",Phase 2"),
        dict(n="d-cup", of="proposed A", text="Cup-shaped carrier with a light path (524) as a mode / related combination (P14).", lesser=False, optional=False, parts="524", sources="P14"),
    ],
    changes=["Do not draft a core independent on the steered layer.", "Origin note stays in the figure trace only, not as an inventorship claim."],
    approvals=["Approve the whole-combo independent as the optical core?", "Approve treating P62 only as an optional older/public dependent?"],
    counsel=["No inventorship claim on the steered layer.", "Professional search still needed on optical-memory combinations.", "Compare to already-filed FS-A to place only new matter correctly (PN-4 or a later filing)."],
    notes="P62 closed. Not a needs-the-words item.",
)

F(
    id="X-A4-hive", kind="extras", dest="Extras / PN-5D",
    title="Hive / spider / line units and P41 logistics",
    traces="P26,P39,P41,,,,Q54,",
    phase2="See U-PN5D. This extras set uses the same core independent so the two stay aligned.",
    independents=[
        dict(n="proposed A", plain="Same replacement-chain combination as U-PN5D proposed A.",
             text="Same text as U-PN5D proposed A (spider-chain, else cart-off or ground-leader, else people-move; backup store a buyer option; not a repair method). (P41, ; Phase 3 B-A4.)",
             parts="620,622,624,626", figs="B-A4", sources="P41,,Q54"),
    ],
    dependents=[
        dict(n="d1", of="proposed A", text="Lesser cart-off / people-move / omit-store stay as buyer options ().", lesser=True, optional=False, parts="", sources=""),
        dict(n="d2", of="proposed A", text="Air delivery uses a crane-style carrier (); optional 'airship' wording is not claimed.", lesser=False, optional=True, parts="618", sources=""),
    ],
    changes=["Align with U-PN5D; do not issue a conflicting independent."],
    approvals=["Same approval as U-PN5D."],
    counsel=["See U-PN5D."],
    notes="Cross-reference U-PN5D.",
)

F(
    id="X-A5-fuel", kind="extras", dest="Extras / PN-5B; P20 held",
    title="Fuel / depot / multi-fuel and P19 store-and-fill — P20 held, not claimed",
    traces="P17,P18,P19,,,,,P20,",
    phase2="See U-PN5B. P20 remains HELD and is not drawn or claimed as a closed embodiment.",
    independents=[
        dict(n="proposed A", plain="Same store-and-fill combination as U-PN5B proposed A.",
             text="Same text as U-PN5B proposed A. (P19, ; Phase 3 B-A5.)",
             parts="710,712,714", figs="B-A5", sources="P19,"),
        dict(n="proposed B", plain="Same flying-helpers / scouting-hive combination as U-PN5B proposed B.",
             text="Same text as U-PN5B proposed B. (P17, P18; Phase 3 B-A5.)",
             parts="716,718", figs="B-A5", sources="P17,P18"),
    ],
    dependents=[
        dict(n="d1", of="proposed A", text="Lesser depot-swap / container-only kits stay as buyer options ().", lesser=True, optional=False, parts="", sources=""),
    ],
    changes=["P20 omitted from the claim set (held, )."],
    approvals=["Same as U-PN5B.", "Confirm P20 stays out?"],
    counsel=["P20 out until the hold is lifted and a closed difference is supplied."],
    notes="P20 listed only.",
    held="P20",
)

F(
    id="X-A6-heliomesh", kind="extras", dest="Extras / PN-5C; counsel-gated items out",
    title="Civil HelioMesh / space services",
    traces="P16,P23,P33,P34,P35,P36,,,,,Q24,Q51",
    phase2="See U-PN5C.",
    independents=[
        dict(n="proposed A", plain="Same civil HelioMesh combination as U-PN5C proposed A.",
             text="Same text as U-PN5C proposed A. (Phase 3 B-A6 FIG. 6.)",
             parts="810,812,814", figs="B-A6 FIG. 6", sources="P23,P33,,"),
    ],
    dependents=[
        dict(n="d1", of="proposed A", text="Sun ring (820) hedged optional mode only; not a required first build.", lesser=False, optional=False, parts="820", sources=""),
        dict(n="d2", of="proposed A", text="Lesser Earth-only / dock-only / pack-only stay as buyer options ().", lesser=True, optional=False, parts="", sources=""),
    ],
    changes=["#322/#323 counsel-gated, not required here."],
    approvals=["Same as U-PN5C."],
    counsel=["Public share, export/ITAR, civil-use-only. See U-PN5C."],
    notes="Civil only. No kW claimed.",
)

F(
    id="X-A7-water", kind="extras", dest="Extras / PN-5A",
    title="Water, tunnels, flood, and reserve",
    traces="P21,P30,P31,P32,Q11,Q22,,,",
    phase2="See U-PN5A.",
    independents=[
        dict(n="proposed A", plain="Same sectional-lock combo as U-PN5A proposed A.",
             text="Same text as U-PN5A proposed A. (Phase 3 B-A7 FIG. 6.)",
             parts="912,914,916,918", figs="B-A7 FIG. 6", sources="P32,Q11"),
        dict(n="proposed B", plain="Same vacuum-seal + leak-sense combo as U-PN5A proposed B.",
             text="Same text as U-PN5A proposed B.",
             parts="920,922", figs="B-A7", sources="P30,Q22"),
    ],
    dependents=[
        dict(n="d1", of="proposed A", text="Lesser single flood door stays as a buyer option ().", lesser=True, optional=False, parts="", sources=""),
        dict(n="d2", of="proposed B", text="Lesser vented or commercially lined tank stays as a buyer option ().", lesser=True, optional=False, parts="", sources=""),
    ],
    changes=["Align with U-PN5A."],
    approvals=["Same as U-PN5A."],
    counsel=["See U-PN5A. Needs bench on pressure and hold-time; no invented figures."],
    notes="Cross-reference U-PN5A.",
)

F(
    id="X-A8-ice-steam", kind="extras", dest="Extras / PN-6 and PN-7",
    title="Ice above, fire below, apartment loop, and isolated-riser credits",
    traces="P42,P43,P52,P53,P44,Q17,,,,",
    phase2="See U-PN6 and U-PN7. Align with those amended independents.",
    independents=[
        dict(n="proposed A", plain="Ice store always above, fire / heat source below, wall channels, and Roman-style loop mixed with the materials.",
             text="A building heat-move system comprising: an ice store (1010) placed always above; a fire / heat source (1026) placed below; wall channels (1012); and a Roman-style loop mixed with the materials (1014). Sides remain a placement mode; tests find optimal placement (, ). A generic ice tank or a hypocaust loop standing alone is not the distinguishing combination. No kW or store-size figure is claimed. (Q17; Phase 3 B-A8 FIG. 6; aligns with amended PN-7 claim 21.)",
             parts="1010,1026,1012,1014", figs="B-A8 FIG. 6", sources=",,P53,Q17"),
        dict(n="proposed B", plain="Isolated-riser hookup with tenant / owner / tools credit modes (aligns with U-PN6).",
             text="Same direction as U-PN6 carried/proposed A: isolated leftover-steam riser hookup (1020) with credit modes 1022A/B/C, all kept. Leftover-steam-to-electricity standing alone is not a distinguishing claim. No kW claimed. (P43; Phase 3 B-A8 FIG. 7.)",
             parts="1020,1022A,1022B,1022C", figs="B-A8 FIG. 7", sources="P43,Phase 2"),
    ],
    dependents=[
        dict(n="d-sides", of="proposed A", text="Heat also at the sides as a placement mode ().", lesser=False, optional=False, parts="", sources=""),
        dict(n="d-apt", of="proposed A", text="In-apartment heat-pump loop (1016) and household hot-water / venting uses (1018) as modes of the same family; tests choose ().", lesser=False, optional=False, parts="1016,1018", sources="P52,"),
        dict(n="d-lesser", of="proposed A", text="Lesser IceBank-class tank, and lesser leftover-steam-to-power-only, stay as buyer options () and are not distinguishing core claims.", lesser=True, optional=False, parts="1024", sources=""),
    ],
    changes=["Align with the Phase 4 updated PN-7 draft and the PN-6 claim-update proposal."],
    approvals=["Approve ice-above / fire-below as a core extras independent?", "Approve isolated-riser credits as a separate independent?"],
    counsel=["See U-PN6 and U-PN7."],
    notes="PN-7 wording fix is in updated-drafts/.",
)

F(
    id="X-A9-hazmat", kind="extras", dest="Extras only (no distinguishing decon claim is closed)",
    title="Hazmat / decontamination (P27) — standard practice; hedged methods as modes only",
    traces="P27,,,,,,Q52,Q53,",
    phase2="Vortex baths, enzyme/cleaner breakdown, and ion / electrolyzed-water decon are each crowded. The method words stay hedged (first-time words /; 'not sure', 'might'). Baseline remains standard government practice (). No distinguishing decon claim is closed. Secrets not drawn.",
    independents=[
        dict(n="none proposed as core", plain="No distinguishing independent is proposed as a closed novel decon system.",
             text="optional PROPOSAL: do not put a core independent on vortex + cleaners, or on ions, or on 'standard government practice' standing alone. Those are crowded or non-distinguishing. The hedged method words are kept as selectable modes only, not as a claimed closed difference. Civilian / ordinary safety practice is not treated as a patentably distinct core claim in this draft. (P27, , , ; Phase 2 A9; Phase 3 B-A9.)",
             parts="1110,1112,1114,1116,1118", figs="B-A9", sources="P27,,,"),
    ],
    dependents=[
        dict(n="m1", of="none proposed as core", text="Mode (kept, hedged): cellular breakdown with cleaners for the degradation mixed with a vortex bath ().", lesser=False, optional=False, parts="1114", sources=""),
        dict(n="m2", of="none proposed as core", text="Mode (kept, hedged): ions ().", lesser=False, optional=False, parts="1116", sources=""),
        dict(n="m3", of="none proposed as core", text="Mode (kept): follow standard government practices;  — that goal stays hedged (). No specific regulation is named as the.", lesser=True, optional=False, parts="1112", sources=""),
    ],
    changes=["No core independent on crowded or hedged decon methods."],
    approvals=["Agree that no distinguishing decon independent should be put forward now?", "Keep the hedged methods only as modes / buyer options?"],
    counsel=["A standard-practice answer shows no distinguishing claim vs older decontamination systems.", "Hedged first-time words should not be rewritten as confident claim scope.", "Secrets / sealed recipes stay named-only and out of claims."],
    notes="Needs bench (Q52/Q53). Nothing filed.",
)

# ---------- 18 filed families: nonprovisional-ready claim OUTLINES (new files only; filed packets not edited) ----------
# Best pick remains the already-filed embodiment (Phase 2). Outlines tie later NP claims to Phase 3 drawings/parts.
# New matter relative to a filed provisional must not be slipped into that family's NP without a proper later filing / PN-4 date.

FILED = [
    dict(id="N-PPA1", filing="PPA-1", title="Self-propelled service and care vehicle",
         traces=",,,P56,P66,P57,,,,,Q7",
         phase2="Service/lift vehicles and opening or elevating service bodies are a crowded class; rely on the already-filed embodiment.",
         plain="Filed service-and-care vehicle: self-propelled body with split side/roof shells, work bay or care-space mode, lift, ramp, and interlocks.",
         text="OUTLINE (later nonprovisional; filed PPA-1 not amended). A self-propelled service and care vehicle comprising a self-propelled body (10); side and roof shells that slide apart (420 / P56, P66); a work bay with lift, bins, ramp and rail (20, 24, 28, 55, 58) and/or a care-space embodiment (60A); and interlocks / latches including mechanical load-retention on the lift (48A, 42, 44, 46, 52). Lesser towed-body stays a buyer option (). Shell material and joining are test-chosen modes (428A–E, 430) and are not used as invented figures. Level-enough measuring (P57) claims no numeric threshold. New combinations that first appear only in later words or PN-4 (for example FIG. 12) take the later filing's date, not PPA-1's date.",
         parts="10,420,20,24,28,55,58,60A,48A,42,44,46,52,428A-E,430,426", figs="A-PPA-1 FIG. 2, 6–9",
         lesser="Lesser towed-body embodiment ().",
         counsel="Compare every later NP claim element to the filed PPA-1 disclosure. P56 material classes that were not in the filed text may be new matter."),
    dict(id="N-PPA2", filing="PPA-2", title="Fibre-reinforced ice module",
         traces="PPA-2,P68,",
         phase2="Fibre-ice as a material is crowded (US 6,099,208 A). Lesser unreinforced ice stays as an option ().",
         plain="Filed fibre-reinforced ice module, not unreinforced ice standing alone as the core later claim.",
         text="OUTLINE (later NP; filed PPA-2 not amended). A fibre-reinforced ice module as already filed (102, 104, 110) with envelope / skin (120, 126). A lesser unreinforced ice module stays a buyer option () and is not a distinguishing core claim. Warm-water pontoon remains a mode. No composition recipe and no invented thickness or cure figure is claimed on these outlines.",
         parts="102,104,110,120,126,200,202,206", figs="A-PPA-2",
         lesser="Lesser unreinforced ice ().",
         counsel="Material class is crowded standing alone; rely on the filed embodiment and any already-disclosed combination."),
    dict(id="N-PPA3", filing="PPA-3", title="Lightweight sandwich hull",
         traces="PPA-3,,MS-14",
         phase2="Sandwich hulls standing alone are crowded; foreign art still needs a professional pull.",
         plain="Filed lightweight sandwich hull, not a sandwich panel standing alone.",
         text="OUTLINE (later NP; filed PPA-3 not amended). A lightweight sandwich hull as already filed, including the CFRP (MS-14) to the extent already in the filed text (PPA-3 cl. 7). A lesser conventional hull section stays a buyer option () and is not a distinguishing core claim. No invented panel sizes.",
         parts="see A-PPA-3 parts list", figs="A-PPA-3",
         lesser="Lesser conventional hull section ().",
         counsel="Foreign sandwich art still needs a professional pull. Do not import later material tests as PPA-3 original-date matter if they were not filed."),
    dict(id="N-PPA4", filing="PPA-4", title="Power island and modular compute campus",
         traces="PPA-4,",
         phase2="Flexible datacenter power is a public class; filed embodiment is the comparison set.",
         plain="Filed co-located power-island and modular compute campus, not a generic datacenter power system.",
         text="OUTLINE (later NP; filed PPA-4 not amended). A co-located power island and modular compute campus as already filed, including closed cooling loop (60B) to the extent already disclosed. A lesser separate-hall layout stays a buyer option (). No kW claimed.",
         parts="60B and A-PPA-4 parts list", figs="A-PPA-4",
         lesser="Lesser separate-hall layout ().",
         counsel="Do not hang a later independent on flexible datacenter power standing alone."),
    dict(id="N-PPA5", filing="PPA-5", title="Orbital solar compute blocks and return packs",
         traces="PPA-5,,150,180",
         phase2="Orbital compute and SBSP standing alone are crowded; return-pack / assembly story is the filed comparison set.",
         plain="Filed on-orbit assemble / return-pack combination, not SBSP standing alone.",
         text="OUTLINE (later NP; filed PPA-5 not amended). Orbital solar compute blocks and return packs as already filed, including satellite-internet / backup terminals (150) and ground computing facility (180) to the extent already disclosed. A lesser ground-heavy mode stays a buyer option (). No kW claimed. Civil / named-only for sealed items.",
         parts="150,180 and A-PPA-5 parts list", figs="A-PPA-5",
         lesser="Ground-heavy lesser mode ().",
         counsel="Do not hang novelty on SBSP or orbital compute standing alone."),
    dict(id="N-PPA6", filing="PPA-6", title="Multi-fab industrial park",
         traces="PPA-6,,48C,60C",
         phase2="Modular clean rooms and multi-building fab/park layouts standing alone are a crowded class.",
         plain="Filed repeating-kit multi-fab park, not a generic clean-room park.",
         text="OUTLINE (later NP; filed PPA-6 not amended). A multi-fab industrial park as already filed, including distribution piping from island to each building (48C) and a tool-staging hall (60C) to the extent already disclosed. A lesser single-building fab stays a buyer option ().",
         parts="48C,60C and A-PPA-6 parts list", figs="A-PPA-6",
         lesser="Lesser single-building fab ().",
         counsel="US 10,703,631 B2 is a fab-utility (neon recovery) document, not a park-layout patent — do not mis-cite it."),
    dict(id="N-FSA", filing="FS-A", title="Optical memory package, hold-until-change",
         traces="FS-A,P60,P61,P62,P63,P64,P65,P74,,,,,,",
         phase2="Optical memory art is crowded standing alone. The later words () confirm the whole combo is the invention. P62 layer is not a core claim.",
         plain="Filed whole-combo optical memory with hold-until-change and two paths; steered layer only as an optional older/public mode.",
         text="OUTLINE (later NP; filed FS-A not amended). An optical memory package with hold-until-change and value-dependent / two-path arrangement as already filed, framed as the whole combination (; 510, 512, 514, 516, 518). A lesser ordinary optical package stays a buyer option (). An optional older/public signal-steered layer (520 / P62) may appear only as a lesser/older mode, test-placed, Syldrun-controlled; no inventorship claim on the layer (, , ). FIG. 12 / ledger measuring-part matter goes into PN-4 when the owner files it, not into FS-A's original date.",
         parts="510,512,514,516,518,520", figs="A-FS-A FIG. 7; B-A3 FIG. 7",
         lesser="Lesser ordinary optical package; P62 older/public optional mode (, ).",
         counsel="New matter vs filed FS-A (including FIG. 12) takes PN-4's date. No inventorship claim on the steered layer."),
    dict(id="N-FSB", filing="FS-B", title="Intake cone, inner door, and indexing release",
         traces="FS-B,",
         phase2="Intake / indexing mechanisms standing alone are a public class.",
         plain="Filed intake-cone / inner-door / indexing-release combination, not a generic intake.",
         text="OUTLINE (later NP; filed FS-B not amended). An intake cone, inner door, and indexing release as already filed. A lesser simple intake stays a buyer option () and is not a distinguishing core claim.",
         parts="see A-FS-B parts list", figs="A-FS-B",
         lesser="Lesser simple intake ().",
         counsel="Do not hang novelty on an intake or indexer standing alone."),
    dict(id="N-FSC", filing="FS-C", title="Multi-lane path family, loss-map, branching",
         traces="FS-C,",
         phase2="Multi-lane / NoC / path-placement art is crowded; filed embodiment is the comparison set.",
         plain="Filed multi-lane path with loss-map and branching, not a generic multi-lane interconnect.",
         text="OUTLINE (later NP; filed FS-C not amended). A multi-lane path family with loss-map and branching as already filed. A lesser single-lane path stays a buyer option ().",
         parts="see A-FS-C parts list", figs="A-FS-C",
         lesser="Lesser single-lane path ().",
         counsel="Crowded NoC class; rely on the filed embodiment."),
    dict(id="N-FSD", filing="FS-D", title="Edge-length store, front buffer, local recycle",
         traces="FS-D,",
         phase2="Buffer / cache / local-store management is a public class.",
         plain="Filed edge-length store, front buffer, and local recycle as a combination, not a generic buffer.",
         text="OUTLINE (later NP; filed FS-D not amended). An edge-length store, front buffer, and local recycle as already filed. A lesser simple buffer stays a buyer option ().",
         parts="see A-FS-D parts list", figs="A-FS-D",
         lesser="Lesser simple buffer ().",
         counsel="Do not hang novelty on a buffer or cache standing alone."),
    dict(id="N-FSE", filing="FS-E", title="Function-placed regions and rack frame",
         traces="FS-E,",
         phase2="Function-placed regions / racks standing alone need counsel’s certified comparison to the filed text.",
         plain="Filed function-placed regions and rack frame, not a generic rack.",
         text="OUTLINE (later NP; filed FS-E not amended). Function-placed regions and a rack frame as already filed. A lesser ordinary rack stays a buyer option ().",
         parts="see A-FS-E parts list", figs="A-FS-E",
         lesser="Lesser ordinary rack ().",
         counsel="Certified comparison of named rack art to the filed text is still needed."),
    dict(id="N-FSF", filing="FS-F", title="Control layer coordinating the foregoing",
         traces="FS-F,",
         phase2="General industrial-control and datacenter-control art is crowded. Syldrun stays a control-layer mode, named generally. Professional search if a standalone control-layer claim is ever broadened. Military/sealed named-only.",
         plain="Filed control layer that coordinates the foregoing families, with Syldrun as a named-general mode — not a generic industrial controller standing alone.",
         text="OUTLINE (later NP; filed FS-F not amended). A control layer coordinating the foregoing as already filed. Syldrun is a control-layer mode, named generally. Do not broaden into a standalone industrial-control claim. Military/sealed details stay named-only and out of claim text. A lesser ordinary controller stays a buyer option ().",
         parts="see A-FS-F parts list", figs="A-FS-F",
         lesser="Lesser ordinary controller; Syldrun as a mode ().",
         counsel="Do not broaden a standalone control-layer claim without a professional search. Secrets/military named-only."),
    dict(id="N-FSG", filing="FS-G", title="Container and rack enclosures, flood / empty / seal",
         traces="FS-G,,956",
         phase2="Containerized data-center enclosures are a public class; liquid-immersion containers are a neighboring class, not a flood-door patent.",
         plain="Filed container/rack enclosure with flood / empty / seal functions, including wall-as-rack, not a generic containerized hall.",
         text="OUTLINE (later NP; filed FS-G not amended). Container and rack enclosures with flood / empty / seal functions as already filed, including a wall used as a rack (956) to the extent already disclosed. A lesser open-room / no-rack embodiment stays a buyer option ().",
         parts="956 and A-FS-G parts list", figs="A-FS-G",
         lesser="Lesser open-room / no-rack ().",
         counsel="Do not confuse US 12,336,140 B2 (immersion cooling container) with a flood-seal enclosure claim."),
    dict(id="N-PPA14", filing="PPA-14", title="Compatibility-bridging GPU translator",
         traces="PPA-14,",
         phase2="Compatibility / translation layers standing alone are a public class.",
         plain="Filed compatibility-bridging GPU translator as already disclosed, not a generic shim.",
         text="OUTLINE (later NP; filed PPA-14 not amended). A compatibility-bridging GPU translator as already filed. A lesser compatibility shim stays a buyer option () and is not a distinguishing core claim.",
         parts="see A-PPA-14 parts list", figs="A-PPA-14",
         lesser="Lesser compatibility shim ().",
         counsel="Do not hang novelty on a translation layer standing alone."),
    dict(id="N-PPA15", filing="PPA-15", title="Marking, one-way containment, owner-controlled stop",
         traces="PPA-15,",
         phase2="No clean single counterpart was re-read as a full claim set this turn beyond the earlier named list. Needs a professional search if selected for a new or corrected filing.",
         plain="Filed marking, one-way containment, and owner-controlled stop (named only where secret).",
         text="OUTLINE (later NP; filed PPA-15 not amended). Marking, one-way containment, and an owner-controlled stop as already filed. Owner-controlled stop remains named generally; no secret detail is claimed or drawn. Do not invent a closest patent in this outline.",
         parts="see A-PPA-15 parts list", figs="A-PPA-15",
         lesser="No lesser standalone 'stop button' is treated as a distinguishing core claim.",
         counsel="Professional search still needed. Sealed/secret details stay named-only."),
    dict(id="N-PPA16", filing="PPA-16", title="Chambered super-cable / superunit",
         traces="PPA-16,",
         phase2="Combined power/data/cooling cables are a public class.",
         plain="Filed chambered super-cable / superunit, not a generic combined cable.",
         text="OUTLINE (later NP; filed PPA-16 not amended). A chambered super-cable / superunit as already filed. A lesser ordinary cable stays a buyer option ().",
         parts="see A-PPA-16 parts list", figs="A-PPA-16",
         lesser="Lesser ordinary cable ().",
         counsel="Do not hang novelty on a combined power/data/cooling cable standing alone."),
    dict(id="N-PPA17", filing="PPA-17", title="Light-decoded hybrid core and converter",
         traces="PPA-17,P73,",
         phase2="Light-decoded / optical-core ideas sit near optical-memory art; filed embodiment is the comparison set; dimpled-surface leftover remains a counsel flag.",
         plain="Filed light-decoded hybrid core, multi-lane converter, and recapture, not a converter-only device as the core claim.",
         text="OUTLINE (later NP; filed PPA-17 not amended). A light-decoded hybrid core (17-10), multi-lane three-way signal converter body (17-12), and recapture arrangement (17-14) as already filed. A lesser converter-only build stays a buyer option (). Dimpled-surface leftover remains a counsel flag and is not newly designed or newly claimed here. Filed FIG. 59 is not reproduced or re-claimed as new matter.",
         parts="17-10,17-12,17-14", figs="A-PPA-17",
         lesser="Lesser converter-only ().",
         counsel="Dimpled-surface leftover. Compare carefully to optical-memory art and to FS-A."),
    dict(id="N-PPA18", filing="PPA-18", title="Equal-length superlink, accounting, loss-follower, test cores",
         traces="PPA-18,P73,",
         phase2="Equal-length or delay-matched links standing alone are crowded.",
         plain="Filed equal-length superlink with accounting, loss-follower, and test cores, not a delay-matched link standing alone.",
         text="OUTLINE (later NP; filed PPA-18 not amended). An equal-length superlink with accounting, loss-follower, and test cores as already filed (18-10 through 18-18). A lesser ordinary link stays a buyer option ().",
         parts="18-10,18-12,18-14,18-16,18-18", figs="A-PPA-18",
         lesser="Lesser ordinary link ().",
         counsel="Do not hang novelty on equal-length or delay-matched links standing alone."),
]

for row in FILED:
    F(
        id=row["id"], kind="filed-np", dest=f"{row['filing']} later nonprovisional (filed packet not edited)",
        title=f"{row['filing']}: {row['title']} — later NP claim outline",
        traces=row["traces"], phase2=row["phase2"],
        independents=[dict(n="outline 1", plain=row["plain"], text=row["text"], parts=row["parts"], figs=row["figs"], sources=row["traces"])],
        dependents=[dict(n="d-lesser", of="outline 1", text=row["lesser"], lesser=True, optional=False, parts="", sources=",Phase 2")],
        changes=["New outline only. Filed packet not edited. Elements that were not in the filed provisional must not be given that provisional's date."],
        approvals=[f"Approve this later-NP outline direction for {row['filing']}?", "Confirm that any later-only matter is placed in PN-4 or another later filing?"],
        counsel=[row["counsel"], "Professional search still needed before a nonprovisional is filed."],
        notes="Draft outline for the approval. Not file-ready.",
    )
