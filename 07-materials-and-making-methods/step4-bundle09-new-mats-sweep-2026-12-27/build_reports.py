#!/usr/bin/env python3
import json, os
os.umask(0o077)
OUT = "/workspace/legal/step4-bundle09-new-mats-sweep-2026-12-27"
d = json.load(open(os.path.join(OUT, "STEP4-B09-MATS-SWEEP-MATRIX.json")))
M = d["models"]
VC = {"H": "HELPS", "C": "CONDITIONAL", "N": "NEUTRAL", "X": "HURTS/DISQUALIFIED", "S": "OUT OF SCOPE"}

tiers = [
 dict(rank=1, part="Part I - HelioMesh / Space Spiders", value="High: space-power and orbital-compute buyers; radiation vaults and crew shelters are named B09 uses",
  items=[
   ("Localized Tier P graded-Z vault (piano-key Gd + B-10 + W/WB4 + ion-peened skin) around potted tamper vaults 306/308 and vacuum-channel control electronics 1900", "H04+M4/M5"),
   ("Crew shelter / space aid unit 1400: regolith-basalt + Tier M ceramic shell (700B) backing the corner water-wall 1006", "H05+M1/M2/M7/M4"),
   ("PCM buffer 208 encapsulated in ion-peened slag-basalt/SiC ceramic shell", "H03+M1/M2/M5/N4"),
   ("Flexible woven high-silica/SiC deployable radiator face for radiator 210 (emissivity unmeasured)", "H02+M2"),
   ("Cryogenic tank hot-cold hybrid wall on orbital tug 1720", "H09+M6"),
   ("Lunar sintering hood / furnace lining in Tier M", "H08+M2"),
  ],
  C=["Commercial Tier C slag-basalt ceramic shell panels for ground receiver hubs 800 and desalination housings 810", "Commercial PCM (paraffin) in ceramic shell for eclipse buffering", "Off-the-shelf aluminum radiator kept, ceramic only as debris-armor strips"],
  Mm=["Tier M woven SiO2/SiC radiator face with high-emissivity coating", "Tier M sintering-hood lining", "Localized Tier P vault of 0.25-1 m2 around controllers (about 50-200 kg at 20 g/cm2)"],
  P=["Regolith-basalt 700B habitat vault + Tier P storm shelter behind water wall", "Hot-cold hybrid cryogenic tank wall with 304L/Al-Li liner", "Rescue spider 2080 crew-haven vault liner only (no whole-body heavy shell)"]),
 dict(rank=2, part="Part II - Marine and underwater barge tunnels", value="High: subsea infrastructure, corrosion life, coastal works",
  items=[
   ("Tunnel pressure hull 13012: Tier C slag-basalt + La/Ce ceramic corrosion-proof liner/skin with ion-peened closed-pore face, over a ductile liner", "R01+M1/M5"),
   ("Vessel hulls, floating modules, coastal breakwaters/pile belts: Tier C marine facing", "R04/R06/R07+M1/M5"),
   ("Trim cells 13020: fluid-gas trim already; ceramic-lined cell walls conditional on trim margin", "R03+N1/N2"),
   ("Joint seals 13031: woven mesh only as a fabric reinforcement ply inside elastomer (conditional)", "R02+M2"),
  ],
  C=["Tier C ceramic facing tiles on tunnel exterior and coastal walls", "Ion-peened skin for salt-water ingress closure"],
  Mm=["Braided slag-basalt ceramic composite liner segments with ductile steel/composite pressure liner", "Woven high-silica fabric ply in joint gaskets; baleen-type screen fabric option"],
  P=["Full ceramic-composite shell segments with interlocking keyways 260 and mortarless assembly", "Trim-cell ceramic lining plus tuned water/air trim mix"]),
 dict(rank=3, part="Part III - Oil, remediation, furnaces", value="High: refinery retrofit buyers; hot, sour, buried service",
  items=[
   ("Buried refinery vaults (B08 5.8): Tier C / precast 700A corrosion-proof walls in wet soil", "O04+M1/M5/M7"),
   ("Sawtooth chamber walls/floors: Tier C ceramic sour-corrosion lining (process temps within Tier C envelope)", "O01+M1/M2"),
   ("#451 coal-stack and #453 steel furnace hot faces: Tier M woven SiO2/SiC", "E06+M2"),
   ("#451 pond-ash remediation: woven mesh dewatering/sifting screen (conditional)", "O06+M2/N5"),
  ],
  C=["Tier C lining tiles for buried vaults and chamber walls", "Mesh screen for ash dewatering"],
  Mm=["Tier M hot-face lining for furnace/FCC zones above 880 C", "Ceramic-lined leach vessels for V/Ni/La/Ce recovery"],
  P=["Integrated buried vault: 700A precast + slag-basalt rebar grid + ceramic lining + leak sumps", "Tier M+ encapsulated wear hybrid only in erosive slurry zones"]),
 dict(rank=4, part="Part IV - Energy, power, thermal, civil infrastructure", value="Medium-high: grid hardening, furnaces, precast construction",
  items=[
   ("Hexformer vault and buried cable coverings: non-magnetic Tier C ceramic / 700A precast", "E01+M1/M7"),
   ("SOFC hot bay: Tier M surrounds; molten-salt / PCM thermal store", "E02+M2/N4"),
   ("Earth-sheltered data centers, power island, water-side retrofits: corrosion-proof ceramic", "E03/E04/E05+M1/M5/M7"),
   ("Quick-fab precast walls for factory/fab shells", "I02/I03+M1/M2/M7"),
  ],
  C=["700A precast wall with slag-basalt rebar grid", "Tier C facing for buried vaults"],
  Mm=["Tier M fire-rated hot-face panels for SOFC/furnace bays", "PCM/salt-thermal jacket in ceramic containment"],
  P=["Hardened Hexformer vault: ceramic + precast + salt-thermal PCM jacket", "Buried energy-storage vaults per B09 [0028]"]),
 dict(rank=5, part="Part V - Medical / consumer (non-toxic subset only)", value="Medium: lead-free medical/NDT room shielding",
  items=[
   ("Medical radiotherapy / NDT room walls: Tier P lead-free graded-Z (facility walls, no body contact)", "C03+M4"),
   ("Medical robot / care vehicle shells: Tier C ceramic (modest)", "C01/C04+M1"),
  ],
  C=["Tier C cleanable shell panels", "Lead-free room panels"],
  Mm=["Lead-free graded-Z room panels with ion-peened skin, standard wall thickness"],
  P=["Full graded-Z room + door assemblies with optimized piano-key Gd / B-10 balance"]),
]

L = []
a = L.append
a("# STEP 4 - BUNDLE 09 NEW-MATERIALS CROSS-APPLICATION SWEEP (CIVILIAN)")
a("")
a("**Inventor:** the project | **Date:** Sunday, December 27, 2026 (PT) | **Private working file, mode 600**")
a("**Source materials:** MYSTERIUM-BUNDLE-09, U.S. Provisional 64/235,176 (filed Dec 26, 2026)")
a("**Scope:** remaining filed and unfiled families OUTSIDE Bundle 10 (compute/console) and Bundle 11 (rockets). Nothing was filed, sent, paid, or published. Bundle 10, Bundle 11, Patent Center and billing were not modified.")
a("**Honesty:** every quantitative delta below is a FIRST-ORDER PHYSICS MODEL, or is carried from Bundle 09's own first-order modeling summary. None is a lab, field, or flight measurement. Bundle 09 materials are new, untested and not yet made (project, : \"\").")
a("")
a("## 1. the instructions this sweep follows")
a("-  (Dec 27, 2026): \"?\"")
a("-  (Dec 27, 2026): \"\"")
a("-  item 8 (Nov 28, 2026), non-solids: \".\"")
a("-  item 6 (Nov 28, 2026): \".\"")
a("-  item 1 (Nov 28, 2026): \"\"")
a("- A8 (): \"\"")
a("")
a("## 2. Material systems swept (from the Bundle 09 specification)")
a("| ID | Material system | Source | Heavy phase |")
a("|---|---|---|---|")
for m in d["materials"]:
    a(f"| {m['id']} | {m['name']} | {m['src']} | {'yes' if m['heavy'] else 'no'} |")
a("")
a("Note: Bundle 09 itself names noble gases only as the ion-peening process gas (Ar+/He+), and liquids only as cryogens (LOX/LH2/LN2) and slurries. The wider non-solid classes come from the  item 8.")
a("")
a("## 3. Portfolio hosts swept")
a("| ID | Domain | Host invention | Source |")
a("|---|---|---|---|")
for h in d["hosts"]:
    a(f"| {h['id']} | {h['dom']} | {h['name']} | {h['src']} |")
a("")
c = d["verdict_counts"]
a(f"## 4. Everything-vs-everything matrix: {d['matrix_cells']} cells ({len(d['materials'])} material/substance systems x {len(d['hosts'])} hosts)")
a(f"Verdict counts: HELPS {c.get('H',0)}, CONDITIONAL {c.get('C',0)}, NEUTRAL {c.get('N',0)}, HURTS/DISQUALIFIED {c.get('X',0)}, OUT OF SCOPE (Bundle 10/11) {c.get('S',0)}.")
a("Full cell-by-cell matrix with reasons: STEP4-B09-MATS-CIVILIAN-SWEEP.json (civilian cells) and STEP4-B09-MATS-SWEEP-MATRIX.json (all cells). Condensed grid below (H helps, C conditional, N neutral, X hurts/disqualified, S out of scope).")
a("")
mids = [m["id"] for m in d["materials"]]
a("| Host | " + " | ".join(mids) + " |")
a("|---|" + "---|"*len(mids))
idx = {(r["host"], r["material"]): r["verdict"] for r in d["matrix"]}
for h in d["hosts"]:
    a(f"| {h['id']} | " + " | ".join(idx[(h['id'], m)] for m in mids) + " |")
a("")
a("## 5. Top-value civilian pairings with 3 build tiers")
for t in tiers:
    a(f"### {t['rank']}. {t['part']} - {t['value']}")
    for it, key in t["items"]:
        a(f"- {it} ({key})")
    a("- **Tier C (commercial):** " + "; ".join(t["C"]) + ".")
    a("- **Tier M (middle):** " + "; ".join(t["Mm"]) + ".")
    a("- **Tier P (top-end private):** " + "; ".join(t["P"]) + ".")
    a("")
a("## 6. First-order model results")
am = M["areal_mass"]
a(f"- **Areal mass (same 1/4 in thickness):** Tier C {am['tierC_kg_m2']} kg/m2 vs A36 steel {am['A36_kg_m2']} kg/m2 ({am['tierC_vs_A36_mass_pct']}%). {am['note']}")
op = M["orbital_tierP_mass"]
a(f"- **Tier P orbital mass penalty:** {op['kg_per_m2']} kg/m2 at the 20 g/cm2 benchmark. " + "; ".join(f"{k}: {v} kg" for k, v in op["cases"].items()) + ". This is why Tier P is kept to small vaults in orbit.")
rr = M["radiator_rejection_W_m2"]
a("- **Radiator rejection (one side, 3 K sink), W/m2:** " + "; ".join(f"{T}: " + ", ".join(f"{e} = {v}" for e, v in vals.items()) for T, vals in rr["values"].items()) + ". Area for 1 kW at 350 K: " + ", ".join(f"{e} = {v} m2" for e, v in rr["heat_1kW_area_m2_at_350K"].items()) + f". {rr['note']}")
a("- **PCM storage per 100 kg (MJ):** " + "; ".join(f"{k}: {v[0]}-{v[1]}" for k, v in M["pcm_storage"]["MJ_per_100kg"].items()) + f". {M['pcm_storage']['note']}")
mb = M["marine_skin_buoyancy"]
a(f"- **Marine skin swap:** {mb['mass_saved_kg_m2']} kg/m2 saved vs A36 at same thickness, about {mb['added_net_buoyancy_N_m2']} N/m2 added net buoyancy. {mb['note']}")
a("- **Trim-cell water/air mix density (kg/m3):** " + "; ".join(f"{k}: {v}" for k, v in M["trim_cell_mix_density_kg_m3"]["values"].items()) + ".")
a(f"- **Oil temperature fit:** {M['oil_temperature_fit']['note']} {M['oil_temperature_fit']['conclusion']}")
a(f"- **Filter caution:** {M['filter_peening_caution']['note']}")
a(f"- **Corrosion life:** {M['corrosion_life']['note']}")
a(f"- **Furnace lining:** {M['furnace_lining']['note']}")
a("- **Plasma (N3):** no first-order structural or lining benefit found on any swept host; kept as needs_sim, not dropped.")
a("")
a("## 7. Honest disqualifications and hurts")
seen = set()
for r in d["matrix"]:
    if r["verdict"] == "X":
        key = (r["host"], r["reason"])
        if key in seen: continue
        seen.add(key)
        mats = [q["material"] for q in d["matrix"] if q["host"] == r["host"] and q["verdict"] == "X" and q["reason"] == r["reason"]]
        a(f"- {r['host']} {r['host_name']} x {', '.join(mats)}: {r['reason']}")
a("- Overlap caution: Bundle 07 (64/234,306) already claims braided hex-basalt rebar in 45Q precast, and Bundle 09 claim 23 already names marine hulls, buried vaults and spacecraft structures. Bundle 12 should claim the specific combinations (host mechanism + B09 tier + non-solid loop), and counsel should check overlap before conversion.")
a("- Overlap caution: Bundle 08 already uses graded conductive ceramic/SiC meshes and a porous SiC filter backbone, so B09 mesh there is incremental.")
a("")
a("## 8. Recommended Bundle 12 shortlist (civilian, under 100 sheets, $65 micro-entity target)")
a("| Rank | Standalone Part | Est. spec pages | Est. drawing sheets |")
a("|---|---|---|---|")
est = [(8,3),(6,3),(6,2),(6,2),(3,1)]
tot_s = 0; tot_d = 0
for t, (s, dr) in zip(tiers, est):
    tot_s += s; tot_d += dr
    a(f"| {t['rank']} | {t['part']} | {s} | {dr} |")
forms = 5
a(f"| - | PTO/SB/16 + PTO/SB/15A (unsigned until project signs) | - | {forms} |")
a("")
a(f"Estimated total: {tot_s} spec + {tot_d} drawings + {forms} forms = **{tot_s+tot_d+forms} sheets**, well under 100, so **$65.00** micro entity and $0 size fee (estimate only; recount after drafting). Each Part stays standalone with its own claim set so it can be split into separate non-provisionals within 12 months under 35 U.S.C. 119(e). Before drafting: real prior-patent search AND prior-art search, then drawings, then claims.")
a("Private/sealed crossings are NOT in this shortlist; see STEP4-B09-MATS-PRIVATE-SEALED-ONLY.md.")
a("")
a("## 9. Choices")
a("Per project (): \"Any choices give at end.\" No decision is needed to finish this sweep. Whether to draft Bundle 12 is the call.")
txt = "\n".join(L) + "\n"
for bad in ["\u2014", "\u2013", "\u2212"]:
    txt = txt.replace(bad, "-")
open(os.path.join(OUT, "STEP4-B09-MATS-CIVILIAN-SWEEP.md"), "w").write(txt)

civ = dict(run=d["run"], date=d["date"], honesty=d["honesty"], materials=d["materials"],
           hosts=[h for h in d["hosts"]],
           matrix=[r for r in d["matrix"]],
           verdict_counts=c, models=M,
           bundle12_shortlist=[dict(rank=t["rank"], part=t["part"], value=t["value"], items=[i[0] for i in t["items"]], tier_C=t["C"], tier_M=t["Mm"], tier_P=t["P"]) for t in tiers],
           bundle12_sheet_estimate=dict(spec=tot_s, drawings=tot_d, forms=forms, total=tot_s+tot_d+forms, fee="$65.00 micro entity"))
s = json.dumps(civ, indent=1)
for bad in ["\u2014", "\u2013", "\u2212"]:
    s = s.replace(bad, "-")
open(os.path.join(OUT, "STEP4-B09-MATS-CIVILIAN-SWEEP.json"), "w").write(s)
print("ok", tot_s+tot_d+forms)
