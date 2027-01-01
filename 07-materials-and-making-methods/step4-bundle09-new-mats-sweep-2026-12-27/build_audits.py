import os, json
os.umask(0o077)
OUT = "/workspace/legal/step4-bundle09-new-mats-sweep-2026-12-27"
d = json.load(open(os.path.join(OUT, "STEP4-B09-MATS-SWEEP-MATRIX.json")))
c = d["verdict_counts"]

incl = ["# INCLUSION-MATRIX - Step 4 Bundle 09 new-mats sweep (Dec 27, 2026 PT)", "",
"| Idea / instruction | Verbatim words | Earliest id and date | Where included | Sims and tests | Status | PUBLIC flag | Wording fixes |",
"|---|---|---|---|---|---|---|---|",
"| Apply new mats to all filed and unfiled | \"?\" | , Dec 27, 2026 | Civilian sweep sections 3-5; private file section 2 | 520-cell matrix | Included (outside Bundle 10/11 scope) | no | none |",
"| Step 4 sweep incl. HelioMesh and others | \"\" | , Dec 27, 2026 | Hosts H01-H10 and all other domains | matrix + models | Included | no | none |",
"| Non-solids | \".\" |  item 8, Nov 28, 2026 | Materials N1-N6 | trim mix, PCM, radiator loop models | Included | classes are PUBLIC substances; the instruction is the | none |",
"| Apply new mats to all things always, keep options | \" ... and apply this to all things always.\" |  item 6, Nov 28, 2026 | 3 tiers with multiple options per Part | tier lists | Included | no | none |",
"| Focus on real things, mats untested | \"\" |  item 1, Nov 28, 2026 | Honesty labels throughout | all deltas labeled first-order | Included | no | none |",
"| Everything incl. fluids, gases, solids | \"...\" | A8 /  | N1, N2, solids M1-M7 | matrix | Included | no | none |",
"| Choices at end | \"\" | , Dec 20, 2026 | Section 9 | n/a | Included | no | none |",
"| Syldrun out of commercial packages until built | \"\" | , Dec 21, 2026 | Private file only, not crossed | n/a | Included | no | none |",
]
open(os.path.join(OUT, "INCLUSION-MATRIX.md"), "w").write("\n".join(incl) + "\n")

sim = ["# SIM-COVERAGE - Step 4 Bundle 09 new-mats sweep", "",
"| Item | Sim / test | Cases | Status |", "|---|---|---|---|",
"| Every material x host cell | verdict rule matrix, 520 cells | worst/middle/best reflected as X / C / H | done |",
"| Areal mass Tier C vs A36 | models.areal_mass | carried B09 | done (same-thickness caveat) |",
"| Orbital Tier P mass penalty | models.orbital_tierP_mass | 0.25, 1, 20, 100 m2 | done |",
"| Radiator rejection | Stefan-Boltzmann | 300/350/400 K; eps 0.6/0.8/0.9 | done (eps assumed, mesh emissivity unmeasured) |",
"| PCM storage | latent heat per 100 kg | published ranges | done |",
"| Marine skin buoyancy | mass saved per m2 | same thickness | done (pressure equivalence not established) |",
"| Trim-cell mix | linear mixture density | 0-100% water | done |",
"| Oil temperature fit | envelope comparison | B08 temps vs B09 tiers | done |",
"| Plasma N3 | none quantified | - | needs_sim (kept, not dropped) |",
"| Private crossings | qualitative only | - | needs_sim (no private recipe data used) |",
]
open(os.path.join(OUT, "SIM-COVERAGE.md"), "w").write("\n".join(sim) + "\n")

nm = ["# NO-MISSES AUDIT - Step 4 Bundle 09 new-mats sweep", "",
"Scope note: this is a scoped cross-application sweep, not a full day-one Step 4 combine. A message-by-message pass of the entire words history was NOT performed in this run. Sources checked:",
"- Bundle 09 specification (04-SPECIFICATION-BUNDLE-09.pdf, text extracted) - material tiers, ion-peening, 5.9 cryogenic/buried/cross-platform.",
"- DAY-ONE-FULL-AUDIT-FILED-AND-UNFILED-2026-12-23.md - filed ledger and unfiled buckets.",
"- HelioMesh bundle 03 (64/225,565), Bundle 005 marine (64/224,727), Bundle 07 (64/234,306), Bundle 08 (64/235,175), filed-spec corpus titles.",
"- Dec 26 words supplements (basalt/silica ceramic; layered radiation shielding) and Dec 27 Bundle 10/11 words supplements (read only).",
"- WORDS-MASTER.txt for  item 8 non-solids.",
"- Trade-secret vault folder notes and media file headings (names only).",
"",
"Instructions found and included: , ,  items 6 and 8,  item 1,  A8, , .",
"Limitation: the Dec 27 messages after , if any, were not available on disk to this run.",
]
open(os.path.join(OUT, "NO-MISSES.md"), "w").write("\n".join(nm) + "\n")

sk = ["# SKIPPED-AND-LOW-RANKED - Step 4 Bundle 09 new-mats sweep", "",
f"Matrix cells: {d['matrix_cells']}. Verdicts: " + ", ".join(f"{k}={v}" for k, v in sorted(c.items)) + ".",
"No cell was skipped for volume: every material/substance system was scored against every host.",
"Low-ranked / disqualified cells stay listed in the matrix with reasons (verdict X or N).",
"Out of scope by task: Bundle 10 compute/console hosts (X01) and Bundle 11 rocket hosts (X02), 26 cells marked S.",
"needs_sim kept: plasma N3 on all hosts; private media crossings.",
]
open(os.path.join(OUT, "SKIPPED-AND-LOW-RANKED.md"), "w").write("\n".join(sk) + "\n")

safe = ["# SAFE SUMMARY - Step 4 Bundle 09 new-mats sweep (Dec 27, 2026 PT)", "",
"the Bundle 09 materials and the non-solid substance classes were checked against the remaining filed and unfiled families outside Bundles 10 and 11.",
f"{d['matrix_cells']} pairings scored: {c.get('H',0)} help, {c.get('C',0)} conditional, {c.get('N',0)} neutral, {c.get('X',0)} hurt or disqualified, {c.get('S',0)} out of scope.",
"Best civilian fits: localized radiation vaults and crew shelters for HelioMesh, corrosion-proof ceramic liners for marine tunnels and hulls, buried refinery vaults and furnace hot faces, Hexformer/energy vaults and precast walls, lead-free medical room shielding.",
"Honest limits: heavy tungsten shields hurt on large orbital areas, mirror films, floating marine structures and wearables; rigid panels cannot replace tunnel joint gaskets; ion-peening would clog a filter's active layer.",
"Recommended Bundle 12: 5 standalone civilian Parts, about 45 sheets, $65 micro entity (estimate).",
"All numbers are first-order models. Nothing filed, sent, paid or published.",
]
open(os.path.join(OUT, "SAFE-SUMMARY.md"), "w").write("\n".join(safe) + "\n")
print("audits written")
