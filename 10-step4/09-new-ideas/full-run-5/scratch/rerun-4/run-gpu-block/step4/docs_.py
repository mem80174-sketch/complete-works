import json,sys,markdown,subprocess,os
sys.path.insert(0,'../../packet-JX-PPA-037-PN-9A/src')
from figs import NUM
L=json.load(open('LADDER-.json')); LED=json.load(open('LEDGER-.json'))
CI=json.load(open('SIM-CRYSTAL-IMPROVE-.json')); CB=json.load(open('COMBINE-.json'))
import datetime; NOW=datetime.datetime.now.strftime('%A, %B %-d, %Y, about %-I:%M %p PT (America/Los_Angeles)')
f3=lambda v:' / '.join(f'{x:g}' for x in v) if v else '—'
W={ # the words, verbatim with dates (words master)
'':('','.'),
'':('',''),
'#0753':('',''),
'#0944':('','.'),
'':('','... .'),
'':('','?'),
'':('',''),
'':('',''),
'':('','.'),
'':('','...  ... .'),
'':('',''),
'':('','.'),
'':('',''),
'':('','?'),
'':('','.'),
'':('','.'),
'':('','Ok now can this be improved?'),
'':('','.'),
'':('',''),
'':('',''),
'':('',''),
'':('',''),
}
q=lambda k:f'"{W[k][1]}" ({k}, {W[k][0]})'
def html(md,title,css_extra=''):
    css='body{font-family:"Times New Roman",serif;font-size:11.5pt;line-height:1.45;margin:22mm 20mm}table{border-collapse:collapse;font-size:8.6pt;width:100%}td,th{border:1px solid #777;padding:2px 4px;vertical-align:top}th{background:#eee}h1{font-size:15pt}h2{font-size:12.5pt}h3{font-size:11.5pt}pre{white-space:pre-wrap;border:1px solid #999;padding:4px;font-size:10pt;background:#f6f6f6}'+css_extra
    return f'<html><head><meta charset="utf-8"><title>{title}</title><style>{css}</style></head><body>'+markdown.markdown(md,extensions=['tables','fenced_code'])+'</body></html>'
def pdf(md,path,title):
    h=path.replace('.pdf','.html'); hd=os.path.join(os.path.dirname(path),'src' if 'packet' in path else 'scratch',os.path.basename(h))
    open(hd,'w').write(html(md,title)); subprocess.run(['google-chrome','--headless','--no-sandbox','--disable-gpu','--no-pdf-header-footer',f'--print-to-pdf={path}',hd],capture_output=True)
    os.chmod(hd,0o600); os.chmod(path,0o600)
    return int([l for l in subprocess.run(['pdfinfo',path],capture_output=True,text=True).stdout.splitlines if l.startswith('Pages')][0].split[1])
# ================= LADDER doc =================
R=L['rungs']; nfig=sum(1 for r in R if r['PF'])
beats=[r for r in R if r['market'].startswith('BEATS') or r['market'].startswith('EQUAL PF')]
md=f"""# BUILD-CHAIN-LADDER-: every rung and option, lowest to highest (-)

CONFIDENTIAL. the project, sole inventor. Private work notes, not filed, not sent, not paid. Model-only figures from the registered sims, needing bench tests; ranges are worst / mid / best. Written {NOW}.

## The words (verbatim; logged to the words master after backups)
- **** (Dec 1, 2026, between 1:54 and ): ""
- **** (same window): ""
- ****: {q('')}
- ****: {q('')}
- ****: {q('')}
- ****: {q('')}
- ****: {q('')}
- Rules this ladder follows: **** {q('')}; tier names **#0753** {q('#0753')}; **#0944** {q('#0944')}.

## Plain answer
**Yes, the chain is now complete, with {len(R)} rungs across sizes T1-T4.** Every rung has numbers except two that cannot be filled from existing sims: the CoPoS panel crystal and the superunit's link losses (both needs_sim). No rung was dropped.
- **Gaps found: 6.** Five were filled from the existing sims:
  1. Step 0 had no per-size numbers.
  2. The crystal C and M rungs had no rows of their own.
  3. The gel-cube burst existed only for T4-M; it is now filled for all 12 crystal-improved rungs.
  4. The old "P run harder" caps had no delivery design; the designed caps are now on the ladder, and the old rung stays as a superseded record.
  5. The market comparison was missing for T1/T2; public anchors were added.
- **One gap is a labelling clash, now fixed:** "#171 channels" in the GPU and crystal reports means **pick #171 "cooling channels first"** ( card), **not** inventions-master row #171 (springs and coils).
- **Rungs that beat today's market: {len(beats)} of {nfig} rungs with figures.** All four step-0 rungs match today's part at 15.6-29.3 % less power. Every T1, T2 and T3 rung beats its market part in all cases. On T4, the rungs at 1.8 kW beat Rubin in the mid and best cases, but not in the worst case.
- **Only one rung is below market:** T4 C with all options off (, 9.6 / 13.5 / 24.8 PF at 1.8 kW against Rubin's 17.5 PF). It still beats B200 / MI355X per watt and stays a buyer option as the "options off" mode.
- The point holds: **the lowest rungs already beat today's edge, workstation and datacentre parts.** At 130 W, T1 C gives 0.69-1.79 PF against Jetson Thor's 0.517 PF. At 600 W, T2 C gives 3.2-8.3 PF against the RTX PRO 6000's 1.01 PF.

## Tier classes (the C / M / P)
| Tier | The meaning | Who gets it | In filings |
|---|---|---|---|
| Step 0 / C | **Commercial**, the lowest ("worst to best", #0753) | open market. Outside the US, "the lowest or couple" (#0944) | yes (C hardware is civilian) |
| M | **Military** label (#0753), US only (#0944) | US only. The M performance hardware is the same civilian hybrid design. Military-specific variants (robust / secure-domain) are **sealed** and **held for counsel** | the hardware tier yes, described as the "second version" with no military wording. Military variants: no |
| P | **Private**, the best, US only | US only | yes, except the wafer-scale P-max (held, conservative) |
| Sealed | nuclear-instrument compute, military records / signature, qubit-side altermagnet | none | never |

## Market anchors (public, FP8 dense)
| Size | Today's part | PF | W | TF/W |
|---|---|---|---|---|
"""
for s,(n,pf,w) in L['market'].items: md+=f"| {s} | {n} | {pf} | {w} | {pf*1000/w:.2f} |\n"
md+="\nSources: NVIDIA Jetson  datasheet DS-11945-001 (517 TFLOPS FP8 dense, 130 W); NVIDIA RTX PRO Blackwell architecture whitepaper v1.1 (1,007.6 TFLOPS FP8 dense, 600 W); NVIDIA Blackwell datasheet (B200 in GB200 5 PF FP8 dense, up to 1,200 W); NVIDIA Rubin (17.5 PF FP8 dense, official; ~1.8 kW reported, not official).\n\n## The ladder (lowest to highest per size)\n"
for size in L['market']:
    md+=f"\n### {size}\n| Rung | Tier | Class | W | PF FP8 | TF/W | vs today's market | Source / note |\n|---|---|---|---|---|---|---|---|\n"
    for r in [x for x in R if x['size']==size]:
        md+=f"| {r['rung']} | {r['tier']} | {r['cls']} | {r['W'] if r['W'] else '—'} | {f3(r['PF'])} | {f3(r['TFW'])} | {r['market']} | {r['src']}{'; '+r['note'] if r['note'] else ''} |\n"
md+="\n## Buyer ladder (simple)\n| Buyer | Rung to offer | What they get (mid case) | vs today |\n|---|---|---|---|\n"
BUY=[('Maker licensing into today\'s GPUs','Step 0 GPU-v5 partial','same PF as their part at ~26 % less power','beats per watt'),
('Edge / robots / cars (130 W)','T1 C crystal-improved','1.34 PF, 10.3 TF/W','2.6x Jetson Thor'),
('Workstation / creators (600 W)','T2 C or M crystal-improved','6.2-6.7 PF, 10.3-11.1 TF/W','6x RTX PRO 6000'),
('Enterprise datacentre (1.2 kW)','T3 C or M crystal-improved','12.4-13.3 PF','2.5-2.7x B200 (GB200)'),
('Hyperscale (1.8 kW)','T4 M crystal-improved','20.0 PF, 11.1 TF/W','1.14x Rubin (mid)'),
('Hyperscale, two-face (3.6 kW)','T4 P crystal-improved','40.2 PF','2.3x Rubin'),
('US private top tier','T4 P run harder, designed feed (8-8.8 kW) / 9.5- or 14-reticle crystal','93 / 130 / 184 PF','5.3-10.5x Rubin'),
('Seconds of extra speed','Any rung + gel cube','+0 (best case already clock-capped) to +11 % PF for 4.6-46 s','—')]
for b in BUY: md+=f"| {b[0]} | {b[1]} | {b[2]} | {b[3]} |\n"
md+="\n## Every option as on/off (per rung)\n| Option | Type | Gain (registered sims) | Default by tier |\n|---|---|---|---|\n"
for o in L['options']: md+=f"| {o[0]} | {o[1]} | {o[2]} | {o[3]} |\n"
md+=f"""
## Picks per tier (shapes, surfaces, prism, cooling, power feed, spares, water cube, package)
| Tier | Body | Surfaces / ducts | Prism | Cooling | Power feed | Spares | Water cube | Package |
|---|---|---|---|---|---|---|---|---|
| Step 0 | vendor package | the fins / cold plate | prism at off-package I/O | cold plate | vendor | vendor + PICK265 | clip-on module | vendor |
| C | rectangular or hex chiplets | wavy plate + dimples, one face | reverse prism at I/O (glass) | one-face liquid | 4-side through pads, 48 V | 0-1 spare unit | base pocket / pad | 2.5D on #11 base |
| M | hex hybrid stack, solid or 5 % core | louvered + dimples; slot tunnels; H-tree manifold | both at edge (SiN) + PIN catch | two-face, memory-cooling layer | base converters + pads | 1 spare | cap + pad | hybrid 3.5D |
| P | hex-capsule, hollow 5 % core, 4-8 layers | dimple+pimple in hottest layers; grooves; rifled feeds; non-stick feeds | both + colours on long hops | two-face, two-phase at run-hard, memory-cooling layer | base + pads + H-tree power grid | 1-2 spares + Syldrun reroute | caps + base + pads | 4-layer stack; 9.5 / 14-reticle; superunit |
| P-max (held) | wafer-scale hex tiles | same | same | same | same | spare tiles | same | wafer-scale |

## Gaps found and filled
| # | Gap | Fix | Source |
|---|---|---|---|
| 1 | Step 0 had no per-size figures | same PF as today's part at 15.6 / 25.8 / 29.3 % less power (registered GPU-v5 loop × public parts) | RESULTS- PK0 |
| 2 | Crystal C / M rungs not listed separately | rows added; core = IMPROVE-; crystal adds headroom 1.03 / 1.17 / 1.36x | CRYSTAL- |
| 3 | Gel burst only for T4-M | filled for all 12 crystal-improved rungs with the registered solve | sims_crystal_improve_ |
| 4 | Old P-hard caps had no delivery design | designed sustained + burst rungs added; old rung kept as superseded | CRYSTAL-IMPROVE- |
| 5 | No T1 / T2 market check | Jetson Thor and RTX PRO 6000 anchors added | public datasheets |
| 6 | "#171" label clash | pick #171 = cooling channels first (); row #171 = springs/coils | inventions master |
| — | Cannot fill: CoPoS panel PF; superunit link losses | needs_sim, kept | — |

## Full combine loop to max ()
- {CB['items']:,} items; {CB['ordered_pairs_scored']:,} ordered pairs scored both ways; **0 skipped**.
- {CB['all_new_knobs_since_']} knobs since , of which {CB['new_knobs__']} are new in -.
- **Loop:** each round, every knob absorbs its top-5 partners (combo of combos). The loop ran {len(CB['rounds'])} rounds and reached a **fixed point** (knobs changing per round: {', '.join(str(r['knobs_changed']) for r in CB['rounds'])}).
- The hub-fair scorer kept top-10 concentration at {CB['rounds'][-1]['top10_concentration']}. {CB['low_or_zero_pairs_cycled_back']:,} low or zero pairs were cycled back and listed.
- **New best partners pulled in, all already in the files:**
  - #347 dimples and diodes along the beam (PN-8D 8.54) → PIN catch points
  - PICK--2 two dimple depths (PN-8E1 5912) → channel walls
  - PICK253 spare stem modules (PN-8E1 4942) → spare units
  - #56 small power cube → water cube in the base pocket
  - #149 feed doors → the base and pad power entries
  - K4 super path (PN-8A) → W2
- Sealed partners (military qubit lines) came up for the altermagnet sensor knob. They stay sealed and out of filings.

## Paths
- Chain ledger: CHAIN-LEDGER-.md / .csv
- Gap list: GAP-LIST-.md / .pdf
- New packet: ../packet-JX-PPA-037-PN-9A/
- Data: step4/LADDER-.json, step4/LEDGER-.json, step4/COMBINE-.json
"""
open('../BUILD-CHAIN-LADDER-.md','w').write(md); os.chmod('../BUILD-CHAIN-LADDER-.md',0o600)
pl=pdf(md,os.path.abspath('../BUILD-CHAIN-LADDER-.pdf'),'BUILD-CHAIN-LADDER-')
print('ladder pages',pl,len(R),len(beats),nfig)
# ================= LEDGER md + GAP LIST =================
from collections import Counter
cnt=Counter(r['filed_status'] for r in LED)
md=f"""# CHAIN-LEDGER-: crystal unit and everything since , checked against all 32 filed applications

CONFIDENTIAL. Private, mode 600. Written {NOW}. The 32 filed texts were read-only (27 earlier provisionals plus PN-8A, PN-8BC, PN-8D, PN-8E1 and PN-8E2, filed Dec 1, 2026 ET). No filed packet was touched.

The asks: {q('')}; {q('')}; {q('')}; {q('')}.

**Counts:** {len(LED)} entries (parts, sub-assemblies, assembly steps, drawings, materials, connections, levers, rungs).
- FILED (specific text in a filed application): {cnt['FILED']}
- GENERAL (the concept is filed, this arrangement is not): {cnt['GENERAL']}
- NEW (no filed text): {cnt['NEW']}
- HELD for counsel: {cnt['HELD']}
- SEALED: {cnt['SEALED']}

Every NEW and GENERAL civilian entry is placed in the new packet **PN-9A (JX-PPA-037)**, except four that are left out on purpose:
- A07 and A11: the sims failed them.
- E04 (backside power) and E05 (higher-voltage input): these are public options, not the words. They are described in PN-9A but not claimed.

The grep hits column comes from an automatic search of the 32 filed texts. The status column was set by reading those hits.

| ID | Category | Item | The words (tags) | Numbers | Filed status | Grep hits (app no.) | Goes in |
|---|---|---|---|---|---|---|---|
"""
for r in LED: md+=f"| {r['id']} | {r['category']} | {r['item']} | {r['his_words']} | {r['numbers']} | **{r['filed_status']}** | {r['grep_hits'] or '—'} | {r['placement']} |\n"
open('../CHAIN-LEDGER-.md','w').write(md); os.chmod('../CHAIN-LEDGER-.md',0o600); os.chmod('../CHAIN-LEDGER-.csv',0o600)
gl=f"""# GAP-LIST-: what the filed packets do not cover (crystal unit + everything since )

Written {NOW}. Read-only audit of the 32 filed applications. Nothing filed, sent or paid.

## Result
- **Covered already:** {cnt['FILED']} entries are covered by filed text, and {cnt['GENERAL']} more are covered in general wording only. The filed coverage includes:
  - the GPU-v5 partial (4866) and the-GPU concept (4958)
  - spare cores (PICK265), the raster pipeline and the cube floorplan
  - hybrid bonds and dimples
  - louvered / wavy plates and the prism spacer
  - rack pads + wrap (approved claims)
  - the converter pair, SUPERUNIT / RACKLINK, the H-tree and Syldrun
  - W2 (K4 super path) and W7 (diodes)
  - the catch-net packing (K7)
- **Not covered (NEW): {cnt['NEW']} entries.** The main ones:
  - **all altermagnet uses** (no filed text mentions altermagnets, CrSb or MnTe)
  - the crystal single unit as one unit
  - the hex-capsule body
  - pimples and dimple+pimple
  - the gelled water cube burst buffer
  - multi-side power through the rack pads
  - the detailed GPU block design and the ladder with on/off options
  - wide-and-slow reinvest
  - the assembly method and the 16 drawings
- **All NEW and GENERAL civilian entries are now in PN-9A (JX-PPA-037)**, a draft that is not filed. The exceptions are the two failed items and the two public options listed in the ledger.
- **Held for counsel (not in PN-9A):** {cnt['HELD']+cnt['SEALED']} entries.
  - A08: altermagnet next to qubits (quantum screen)
  - A10: altermagnet cache for CUDA W2 (CUDA is on hold)
  - G04: the wafer-scale P-max crystal (conservative)
  - A09 and G03: sealed military and nuclear entries

## After PN-9A is filed
- **Remaining gaps in civilian items: none**, apart from the two items the sims failed (kept out on purpose).
- **Still open (needs_sim / needs_bench):**
  - CoPoS panel crystal PF
  - superunit link losses
  - converter efficiency
  - field failure rate
  - W2 / W7 figures
  - pure altermagnet read margin
  - CrSb film readout at temperature

## Gap list
| ID | Item | Status | Goes in |
|---|---|---|---|
"""
for r in LED:
    if r['filed_status'] in ('NEW','GENERAL','HELD','SEALED') and r['category'] not in ('DRAWING',): gl+=f"| {r['id']} | {r['item']} | {r['filed_status']} | {r['placement']} |\n"
gl+="| DR01-DR16 | 16 drawing sheets | NEW | PN-9A drawings |\n"
open('../GAP-LIST-.md','w').write(gl); os.chmod('../GAP-LIST-.md',0o600)
pg=pdf(gl,os.path.abspath('../GAP-LIST-.pdf'),'GAP-LIST-'); print('gap pages',pg,cnt)
# ================= PN-9A SPEC =================
PK='../../packet-JX-PPA-037-PN-9A/'
APPS=json.load(open('LEDGER-.json')) and __import__('ledger_').APPNO
def n(k): return f'{NUM[k]} {k}'
ladder_rows=[r for r in R if r['PF'] and 'wafer' not in r['rung'] and 'superseded' not in r['rung']]
CLAIMS=[
('1','A computing unit comprising: a sealed body that holds, as one unit, a processor stack of bonded logic layers, one or more memory stacks, a processor core chiplet, power converters in a base under the processor stack, an optical edge block, and a coolant network; wherein the body is hexagonal or hex-capsule in plan; and wherein the base rests on rack pads and a flexible wrap surrounds the unit.',['','','','']),
('2','The computing unit of claim 1, wherein the body has a hollow coolant core, and the coolant network includes slot tunnels between the logic layers fed from an equal-length branching manifold whose root is a ring around the hollow core.',['','']),
('3','The computing unit of claim 1, wherein walls of the coolant network carry dimples, protrusions, or dimples combined with protrusions, the combination being placed in the hottest layers.',['','']),
('4','The computing unit of claim 1, wherein the coolant network includes grooved walls, rifled feed tubes, or both, and feed tubes with non-stick walls.',['','']),
('5','The computing unit of claim 1, further comprising a lightly gelled water body placed in a domed cap, a base pocket, a rack pad or a clip-on module, wherein a controller allows a power burst sized to the heat the gelled water body can absorb.',['','']),
('6','The computing unit of claim 1, wherein the optical edge block comprises a prism that splits light by colour and a reverse prism that catches and recombines the colours, placed at the package edge and on hops longer than the copper crossover length and not inside the processor stack, with a PIN photodiode at each catch point.',['','']),
('7','The computing unit of claim 1, further comprising a memory-cooling layer with coolant tunnels between the processor stack and the memory stacks, so that heat from the logic layers does not pass through the memory stacks.',['','']),
('8','The computing unit of claim 1, wherein power enters through the converters in the base and through two or more sides of the unit by way of the rack pads, and is spread by an equal-length branching power grid.',['','','']),
('9','The computing unit of claim 1, wherein the processor stack is built from pre-tested sub-stacks and includes one or more spare units, and a controller maps a failed unit out to a spare unit and replaces failed cores with spare cores in the field.',['']),
('10','The computing unit of claim 1, further comprising an altermagnetic layer that holds the state of idle blocks with their power off, the controller choosing per block between keeping a block on and holding its state in the altermagnetic layer.',['','']),
('11','The computing unit of claim 1, wherein a memory store or memory stack of the unit uses a hybrid hold layer having an altermagnetic reference layer and a ferromagnetic free layer.',['','']),
('12','The computing unit of claim 1, further comprising a nonvolatile event record for the controller stored in altermagnetic material.',['','']),
('13','The computing unit of claim 1, further comprising altermagnetic heat-flux or field sensors that feed the controller\'s cooling timing.',['','']),
('14','A family of computing units offered as a ladder of selectable versions from lowest to highest: a partial version fitted around a third-party processor; an own-processor version on a 2.5D base; a hybrid version with bonded logic on a base die; a stacked version with more logic layers; a single-unit version according to claim 1; and run-harder and larger versions; wherein every lower version remains available as a buyer option.',['','','']),
('15','The family of claim 14, wherein each version is set by selectable options including number packing with a catch net, reinvesting saved power into more units at a lower clock, hold-until-change latches, idle state hold, spare cores, cold coolant, body shape, wall surface, prism mode, power feed and spare-unit count.',['','']),
('16','The computing unit of claim 1, wherein messages between processors of the unit travel inside the unit and not across a board.',['','']),
('17','The computing unit of claim 1, wherein long hops use a light path that removes store-and-feed stages, and any wire still needed carries a diode.',['']),
('18','A method of assembling the computing unit of claim 1, comprising: testing sub-stacks; bonding the logic layers with tunnel layers; bonding the memory-cooling layer and the memory stacks; mounting the result on the base with the converters and the core chiplet; attaching the optical edge block; fitting domed caps holding a gelled water body; connecting the manifold and the feed tubes; fitting the rack pads and the wrap; running burn-in and mapping spare units; and inserting the unit in a rack.',['','']),
]
inc='\n'.join(f'- {k}: U.S. Provisional Application No. {v}' for k,v in APPS.items)
sp=f"""# PROVISIONAL APPLICATION FOR PATENT

**Docket:** JX-PPA-037 (PN-9A) · **Inventor:** the project, California

## TITLE
Single-unit stacked processor ("crystal unit") and its build-chain ladder: hex and hex-capsule stacked body with hollow coolant core, textured interlayer tunnels, gelled water burst buffer, prism and reverse-prism edge optics, memory-cooling layer, multi-side pad power feed, spare units, and altermagnetic hold, record and sensing layers

## 1. CROSS-REFERENCE TO RELATED APPLICATIONS
This application incorporates by reference in their entirety the following U.S. provisional applications of the same inventor:

{inc}

Reference numerals in this application are 9101-9262 and do not reuse numerals of those applications.

## 2. FIELD
Computing hardware: processors, memory, packaging, cooling, power delivery and optics, built and sold as a ladder of versions.

## 3. BACKGROUND
Today's large processors place compute dies and high-bandwidth memory side by side on an interposer, or stack compute dies on base dies. Several limits remain:
- delivery current reaches thousands of amperes;
- memory stacked on hot logic must refresh more often;
- parts cannot be swapped once bonded;
- package size is capped by reticle multiples;
- light loses to copper bonds over short hops.

Public examples include 2.5D packages, hybrid 3.5D stacks, wafer-scale processors, interlayer microfluidic cooling, vertical power modules and backside power networks. the earlier applications listed above already cover the rack board (SUPERUNIT, RACKLINK), equal-length branching superlink, hold-until-change latches, split paths, prism and reverse-prism converters, rack feet, pads and wrap, and the partial and own-processor GPU concepts. This application joins those parts into one unit and adds the new parts and the ladder described below.

## 4. SUMMARY
In the words: {q('')} {q('')} {q('')}

The unit holds the processor stack, memory, core chiplet, converters, optics and coolant network in one sealed body, modular inside. Its body is hexagonal or hex-capsule with a hollow coolant core. The interlayer tunnels have textured walls. A lightly gelled water body acts as a burst buffer. Prism and reverse-prism optics sit at the edge. A memory-cooling layer sits between logic and memory. Power enters from the base and from several sides through the rack pads. Spare units sit inside, and altermagnetic layers hold state, keep records and sense. The unit is offered as one rung of a ladder of versions in which every lower version remains a buyer option: {q('')}

## 5. BRIEF DESCRIPTION OF THE DRAWINGS
- FIG. 1: the build-chain ladder, lowest to highest.
- FIG. 2: section of the single unit.
- FIG. 3: top view of the hex body, with the hollow core, ring root and equal-length manifold.
- FIG. 4: the hex-capsule body and the kept body shapes.
- FIG. 5: channel-wall surfaces.
- FIG. 6: ducts.
- FIG. 7: prism and reverse-prism modes with PIN catch points.
- FIG. 8: water cube placements.
- FIG. 9: the power feed.
- FIG. 10: the memory-cooling layer.
- FIG. 11: sub-stacks, spare units and reroute.
- FIG. 12: package-size options and a superunit of crystals.
- FIG. 13: altermagnetic layers, recorder and sensors.
- FIG. 14: the assembly method.
- FIG. 15: one-unit chip-to-chip links.
- FIG. 16: the light path without store-and-feed stages, and a diode on a necessary wire.

## 6. DETAILED DESCRIPTION
All figures below are illustrative model estimates from first-order calculations. They are not measurements, and they are given as worst / mid / best ranges. Every part may be made in a first (C), second (M) or third (P) version, and every lesser version stays selectable.

### 6.1 The single unit (FIG. 2)
The processor is a single unit ({W[''][0]}), and later the fully combined package {q('')}.

Parts of the unit, from top to bottom:
1. The {n(9120)} surrounds the unit.
2. A {n(9112)} at the top holds a {n(9113)}.
3. Each {n(9114)} alternates with an {n(9123)}.
4. A {n(9115)} runs through the stack.
5. The {n(9116)} lies under the logic layers.
6. Each {n(9117)} and the {n(9118)} sit under the memory-cooling layer.
7. The {n(9119)} carries each {n(9124)}.
8. Each {n(9122)} sits under the base.
9. The {n(9121)} sits at the sides.

The unit is sealed as one SKU but is built from pre-tested modules inside. In a model, bonding all of about 107 dies as one stack gives a unit yield of 0.21 / 0.50 / 0.87, against 0.76 / 0.89 / 0.98 for 19 pre-tested sub-stacks.

### 6.2 Body shapes (FIG. 3, FIG. 4)
- **Hex ({n(9130)}).** the owner ." (, Nov 21, 2026). The hex reaches 0.620 from centre to edge, against 0.707 for a square of the same area (−12 %).
- **Hex-capsule ({n(9140)}).** A hex column with a {n(9141)} on each face ().
- **Hollow core ({n(9131)}).** {q('')} A hollow core of 5 % of the area cuts the longest distance to coolant by 57 % at a 5 % area cost. Cores of 10-15 % are kept.
- **Kept shapes:** the {n(9142)}, {n(9143)}, {n(9144)}, {n(9145)}, triangle, rhombus and circle.

### 6.3 Coolant network (FIG. 3, FIG. 5, FIG. 6)
The words: {q('')}

- **Ducts:** {n(9160)} for feeds; {n(9161)} between layers, which ranks first on heat transfer per pumping power (Nu/(fRe)^1/3 of 1.80 / 1.49 / 1.09 in the model); and {n(9162)} at 8:1. They are joined in a {n(9163)}.
- **Manifold:** the {n(9133)} starts at the {n(9132)}. Its path is 0.25 of a straight path, with tree/vein at 0.5 and web at 0.6 kept.
- **Surfaces:**
  - {n(9150)} are the default;
  - {n(9151)} go at hot spots;
  - the {n(9152)} goes in the hottest layers;
  - {n(9153)} go in silicon;
  - {n(9154)} goes in metal feed tubes;
  - a {n(9155)} is used in water, and elliptical pins in oil.
- **Headroom:** same-temperature power headroom is 1.03 / 1.17 / 1.36×.
- **Feed walls:** feed tubes and trunks may have non-stick (slip) walls, which cut pump power by 10-30 %.
- **Two-sided cooling:** both faces of the stack are cooled. Two-phase cooling is used in run-harder versions. Package skin coefficients of 3,500-12,500 W/m²K are reached with direct liquid, two-phase cooling or the tunnels.

### 6.4 Gelled water body ("water cube") (FIG. 8)
The water cube can be placed in four ways: as a {n(9180)}, a {n(9181)}, a {n(9182)} or a {n(9183)}. A {n(9184)} (the controller) sizes each burst to the cube.

The cube is 10-100 cm³ of lightly gelled water. At a 20 K rise it absorbs a +10 % power burst for 4.6-46 s. Example: a 1.8 kW second-version unit at +10 % power gives 13.2 / 21.9 / 41.7 PF FP8 for that time, against 12.0 / 20.0 / 41.7 PF steady. The cube is a buffer, not the main cooling path. Evaporative edge pads are a low-power option.

### 6.5 Edge optics (FIG. 7)
The words: {q('')}

Light comes in on an {n(9170)}. A {n(9171)} splits it, a {n(9172)} catches and recombines it, and it leaves on an {n(9173)}. A {n(9174)} sits at each catch point, and {n(9175)} lock colours without heaters. All of these sit in the {n(9176)}, never inside the stack, because short vertical hops on copper hybrid bonds (0.015-0.05 pJ/b, public) beat light by 5.4-12.7×.

- **Colour tags:** splitting by colour raises channel count and gives each channel an identity: 2 / 12 / 64 IDs with LEDs, or 8 / 32 / 256 with a laser comb.
- **Heat:** a passive splitter removes the ring-heater share, 8-11 % of link energy.
- **Clear medium:** glass or fused silica in C, silicon nitride in M and P.
- **Refocus points:** passive refocus points may be used. An active boost is used only on runs of metres or more.
- **Spacer:** the prism-face spacer of the incorporated application JX-PPA-035 may be fitted.

### 6.6 Memory-cooling layer (FIG. 10)
A {n(9201)} with {n(9203)} lies between the {n(9200)} and each {n(9202)}, so the logic heat leaves through the tunnels and the hollow core instead of passing through the memory ().

In a model with 30 °C coolant, compare memory stacked directly on logic:

| Memory on logic | Memory temperature | Refresh | Bandwidth |
|---|---|---|---|
| Microbump joints | 95-145 °C | 4× | 0.73 |
| Hybrid bonds | 49-63 °C | 1× | full |
| With the tunnel layer and hollow core | about 32 °C at any logic flux | 1× | full |

### 6.7 Power feed (FIG. 9)
Power enters in two ways: through a {n(9191)} under the stack, and at each {n(9190)} around a {n(9194)}. It is spread by an {n(9192)} from a {n(9193)}.

The pads are the rack pads of the incorporated application JX-PPA-030 (: "the pads were a good idea"). Modelled delivery loss at 1.8 kW (2,769 A):

| Feed | Loss |
|---|---|
| Two-side lateral | 21.3 % |
| Four sides through the pads | 10.7 % |
| Base converters | 2.1 % |
| Base plus pads plus equal-length grid | 1.4 % |

With 1,000 A modules of 33 × 30 mm under the base and at the pad sides, a 5,773 mm² unit carries 13,000 A, which is 8.1-8.8 kW sustained and about 1.8× that in bursts. Known options that may be used include 48 V or higher input and on-die backside power networks.

### 6.8 Sub-stacks, spare units and reroute (FIG. 11)
The array has each {n(9210)} plus at least one {n(9211)}. The {n(9212)} (the controller of the incorporated applications) maps out a failed unit. Each {n(9213)} is tested before bonding, and a {n(9214)} replaces a failed core in the field ().

In a model of 19 units, adding one spare gives a unit yield of 0.966 / 0.993 / 0.9997 (+5.3 % silicon), and two spares give 0.997 / 0.9997 / 1.0. Spare stem modules of the incorporated JX-PPA-034 may be used.

### 6.9 Altermagnetic layers (FIG. 13)
The words: {q('')} and {q('')}

Altermagnets have zero net magnetisation, no stray field and spin-split bands (public). The unit can use them in five places:
- **Idle hold:** a {n(9230)} and a {n(9231)} hold the state of idle blocks with power off. The controller chooses this or idle-on per block. Average power saved is 0.25 / 3.6 / 14.25 %.
- **Hybrid hold layer:** a {n(9232)} goes in memory stores and towers. It keeps the ferromagnetic read margin and removes the reference-layer stray field.
- **Event recorder:** an {n(9233)} keeps the controller's records, with 10 / 167 / 2,000× the field tolerance of ferromagnetic records.
- **Sensors:** {n(9234)} for heat flux and field feed the cooling timing. Any trickle of harvested power is routed to stores, losses counted.
- **Materials:** CrSb-class material (Néel temperature about 705 K, public) on hot sides, keeping 0.68-0.76 of its order at 25-105 °C. MnTe-class (about 307 K) only on cooled sides. Other families are kept pending verification.

### 6.10 One-unit chip-to-chip (FIG. 15)
A {n(9250)} talks to another across a {n(9251)}. A {n(9252)} replaces this with an {n(9253)}. In a model, keeping chip-to-chip messages inside one unit gives 1.04 / 1.17 / 1.50× decode throughput and saves 88.9-97.8 % of inter-chip data-movement energy. One package or one stack is used, never one die, because one die costs 1.9-33× more per good unit.

### 6.11 Light path and diodes (FIG. 16)
The words: {q('')}

A {n(9260)} carries long hops and replaces the {n(9261)}, as in the super path of JX-PPA-030. A {n(9262)} is placed on any necessary wire.

### 6.12 Processor block design
Peak throughput = 2 × units × MAC per unit per cycle × clock. Units are fixed in silicon, and in worse cases the unit is power-capped and runs at a lower clock.

| Version | Unit | Memory | Package |
|---|---|---|---|
| C | 4,096 FP8 MAC per cycle; 512 KB on-tile SRAM; 0.5 MB last-level cache per unit | high-bandwidth memory plus towers | 2.5D |
| M | 8,192 FP8 MAC per cycle; 768 KB; 1 MB | towers plus high-bandwidth memory | 2 bonded logic layers on a base die |
| P | 8,192 FP8 MAC per cycle; 1 MB; 2 MB | towers as main memory | 4-8 layers in a cube layout |

- **Formats:** all public formats, plus block-shared scale with a catch net (JX-PPA-030 K7). FP6 with the catch net gives 1.13-1.15× FP8-accuracy throughput.
- **Wiring:** electrical below the 7.5-11 mm crossover; light paths and hold-until-change latches above it.
- **Shared parts:** the processor core chiplet sits in the base. The raster pipeline and cube floorplan of JX-PPA-034 may be used.
- **Wide-and-slow:** saved power is reinvested into 1.15-1.32× more units at a lower voltage and clock, giving 1.146 / 1.214 / 1.284× perf/W.

### 6.13 Ladder of versions and options (FIG. 1)
In the words: {q('')} and {q('')}

The rungs are:
1. a {n(9101)};
2. the {n(9102)}, {n(9103)} and {n(9104)};
3. the {n(9105)};
4. the {n(9106)} and {n(9107)};
5. the {n(9108)};
6. the {n(9109)};
7. the {n(9110)}.

Under the {n(9111)}, every lower rung remains selectable. Model estimates, FP8 dense, worst / mid / best:

| Size | Rung | Power W | PF | TF/W |
|---|---|---|---|---|
"""
for r in ladder_rows: sp+=f"| {r['size']} | {r['rung']} | {r['W']} | {f3(r['PF'])} | {f3(r['TFW'])} |\n"
sp+="\nSelectable options per rung:\n\n| Option | Choices | Model effect |\n|---|---|---|\n"
for o in L['options']:
    if 'CUDA' in o[0]: continue
    sp+=f"| {o[0].replace(' / wafer-scale','')} | {o[1]} | {o[2].replace(' / 17.4-35.6 %','')} |\n"
sp+=f"""
### 6.14 Package sizes (FIG. 12)
Three sizes are described: a {n(9220)}; a {n(9221)} of about 8,151 mm² (9.5 reticles) or about 12,012 mm² (14 reticles); and each {n(9222)} joined by a {n(9223)}, as in the SUPERUNIT, RACKLINK and equal-length branching superlink of the incorporated applications.

In a model, a 9.5-reticle crystal gives 85 / 130 / 205 PF at about 11-12 kW, and a 14-reticle crystal gives 112 / 184 / 291 PF at about 15-16 kW. Panel-size crystals may be used as they become available.

### 6.15 Assembly method (FIG. 14)
The steps are:
1. {n(9240)}
2. {n(9241)}
3. {n(9242)}
4. {n(9243)}
5. {n(9244)}
6. {n(9245)}
7. {n(9246)}
8. {n(9247)}
9. {n(9248)}
10. {n(9249)}

Joints: hybrid bonds (copper or nanotwinned copper) between layers; through-silicon vias; sealed coolant ports at the caps and base; optical ports at the edge block; power through the pads and base.

### 6.16 Materials
| Part | Materials |
|---|---|
| Logic and memory layers | silicon |
| Joints | copper or nanotwinned-copper hybrid bonds; solder or microbumps in C |
| Optics | glass, fused silica or silicon nitride; germanium PIN photodiodes |
| Coolant | water or dielectric; two-phase dielectric in run-harder versions |
| Water cube | lightly gelled water |
| Caps, feed tubes and base | metal or ceramic; slip coatings on feeds |
| Pads and wrap | flexible materials of JX-PPA-030 |
| Altermagnetic layers | CrSb-class films on hot sides; MnTe-class on cooled sides |

### 6.17 Connections
- **Data:** vertical copper bonds inside the stack; light beyond the crossover; RACKLINK to the rack.
- **Power:** higher-voltage input to the base converters and pad side entries, then the equal-length grid, then the layers.
- **Coolant:** feed tubes to the ring-root manifold, then the slot tunnels and memory-cooling layer, then the hollow core, then the domed caps holding the water cube, then the return.
- **Control:** the controller of the incorporated applications times bursts, pumps, colours, spare mapping and idle hold.

### 6.18 Reference numerals
| Numeral | Element |
|---|---|
"""
for k in sorted(NUM): sp+=f"| {k} | {NUM[k]} |\n"
sp+="\n## 7. CLAIMS\nWhat is claimed is:\n\n"+''.join(f"{c[0]}. {c[1]}\n\n" for c in CLAIMS)
sp+="""## 8. ABSTRACT
A single-unit stacked processor holds its logic stack, memory, core chiplet, base converters, edge optics and coolant network in one sealed hexagonal or hex-capsule body. The body has a hollow coolant core, textured interlayer tunnels fed by an equal-length manifold, and a lightly gelled water burst buffer. Prism and reverse-prism optics with PIN catch points sit at the edge. A memory-cooling layer separates logic and memory. Power enters through the base and through the rack pads on several sides. Spare units sit inside the stack, and altermagnetic layers hold state, keep records and sense. The unit is one rung of a ladder of selectable versions, and every lower version stays available.
"""
open(PK+'src/PN-9A-spec.md','w').write(sp)
psp=pdf(sp,os.path.abspath(PK+'PN-9A-specification.pdf'),'PN-9A specification')
print('spec pages',psp)
json.dump(dict(spec_pages=psp,claims=CLAIMS),open(PK+'src/meta.json','w'),indent=1)
# ================= claim review, filing card, prior art, held, README =================
sheets_d=16; tot=psp+sheets_d
cr=f"""# Claim-review sheet — PN-9A (JX-PPA-037)

{NOW}. **Approval is taken in chat, not by ticking boxes**, as with PN-8A, PN-8BC and PN-8D (). These 18 claims are **not approved yet**. To approve, project says in chat, for example, "Approve all PN-9A claims", or "Approve 1-9, drop 10-13". Changes and drops are recorded here.

"""
for c in CLAIMS:
    cr+=f"## Claim {c[0]}\n\n> {c[1]}\n\n**Your words:**\n\n"+''.join(f"- {q(t) if t in W else t}\n" for t in c[2])+"\n**Status: AWAITING YOUR APPROVAL IN CHAT**\n\n"
cr+="""## Note on the altermagnet claims (10-13)
The specific uses (idle hold, hybrid hold layer, record and sensors) came out of the  run on the ask "". requested for them to be included in . Approving these claims in chat confirms the owner adopts them as the, like the earlier adopted picks.
"""
open(PK+'PN-9A-claim-review.md','w').write(cr); pdf(cr,os.path.abspath(PK+'PN-9A-claim-review.pdf'),'PN-9A claim review')
title="PN-9A — Single-unit stacked processor (crystal unit) and its build-chain ladder: hex and hex-capsule stacked body with hollow coolant core, textured interlayer tunnels, gelled water burst buffer, prism and reverse-prism edge optics, memory-cooling layer, multi-side pad power feed, spare units, and altermagnetic hold, record and sensing layers"
boxes=[('Application type','Provisional application for patent (35 U.S.C. 111(b))'),('Title of invention',title),('Attorney docket number','JX-PPA-037'),
('Inventor given name','project'),('Inventor middle initial','A.'),('Inventor family name','project'),('Inventor residence (city, state, country)','California, US'),
('Applicant','the project (inventor-applicant)'),('Entity status','Micro entity (certify on PTO/SB/15A)'),('Correspondence address','Your home address (until counsel\'s office or a PO box is set up)'),
('Domestic benefit / foreign priority','None. The specification incorporates the 32 filed provisionals by reference; this application takes its own filing date.'),
('Fee code','3005 provisional filing fee, micro entity: $65.00'),('Upload 1: document description','Specification'),('Upload 1: file','PN-9A-specification.pdf'),
('Upload 2: document description','Drawings-only black and white line drawings'),('Upload 2: file','PN-9A-drawings.pdf'),('Upload 3: document description','Certification of Micro Entity Status (Gross Income Basis) — PTO/SB/15A'),('Upload 3: file','your signed SB/15A')]
fc=f"""# Patent Center filing card — JX-PPA-037 (PN-9A)

{NOW}. **Draft packet only. Nothing has been filed, sent or paid.** File only after you approve the claims in chat.

## Totals
- Specification PDF: **{psp} pages**
- Drawings PDF: **{sheets_d} sheets** (16 figures)
- Size-fee count: **{tot} sheets**, under 100, so no size fee
- Fee with micro certification: **$65.00** (code 3005)

## Boxes (copy each block)
"""
for b,v in boxes: fc+=f"**{b}**\n```\n{v}\n```\n"
fc+="""
## Micro entity (PTO/SB/15A)
- You certify the gross-income basis: you, and anyone you have assigned rights to, are under the USPTO gross-income limit for the prior calendar year. You have not been named on more than 4 earlier non-provisional applications; provisionals do not count. You hold no obligation to assign to a company over the limit.
- Sign it yourself, download it from uspto.gov (form PTO/SB/15A), and upload it with the filing. If you cannot certify, the small-entity fee applies instead.

## Fees (USPTO fee schedule, as checked on Nov 30, 2026)
- 3005 provisional filing fee: $65.00 micro
- 3085 size fee: $90.00 micro per extra 50 sheets over 100 (not due here)

Confirm both at https://www.uspto.gov/learning-and-resources/fees-and-payment/uspto-fee-schedule when filing.

## Do not upload
The claim-review sheet, prior-art check, README, held list or this card.

## Before you press Submit
1. Approve or change claims 1-18 in chat.
2. Check that the title box matches the specification title.
3. Make sure the held items (HELD-FOR-COUNSEL.md) are **not** in any upload; they are not in these PDFs.
"""
open(PK+'PN-9A-filing-card.md','w').write(fc); pdf(fc,os.path.abspath(PK+'PN-9A-filing-card.pdf'),'PN-9A filing card')
pa=f"""# Prior-art check — PN-9A (JX-PPA-037)

{NOW}. A real search on public patent and paper databases (Google Patents, Justia, FreePatentsOnline, OSTI, exa.ai legal), using **generic topic words only; no claim text was used in any search**. This is not a legal opinion or a full search. counsel should run the formal search.

| # | Reference | What it shows | Overlap with PN-9A | What stays the |
|---|---|---|---|---|
| 1 | US 10,201,109 | hexagonal / dodecagonal 3D modules with a central cavity, an optional central cooling duct, radial cooling tubes and louvers | hex body + central cooling (claims 1-2) | the hex-capsule stacked processor with a hollow core feeding interlayer slot tunnels from an equal-length manifold; textures; one sealed unit with all parts |
| 2 | US 11,462,512 B2; US 7,928,563 B2; EP 3,168,869; US 2009/0057881 | coolant channels inside 3D chip stacks, fluidic TSVs, micropipes | interlayer cooling (claim 2) | hollow core + ring-root manifold + textures + memory-cooling layer in one unit |
| 3 | US 2023/0338948 A1; US 2023/0341910 A1; CN 104112736 B; US 9,875,953 | protrusions and recesses for boiling in interlayer volumes; scalloped / triangular grooved microchannels | dimples / protrusions / grooves (claims 3-4) | dimple+pimple placed by layer heat, with rifled non-stick feeds, inside the single unit (combination) |
| 4 | US 2003/0157342; US 2020/0219789; US 2015/0043161; US 2026/0231763 | phase-change gel encapsulant; package PCM chambers for turbo bursts; PCM with a burst duty cycle; Ga PCM TIM for bursty AI loads | burst heat buffer (claim 5) | a lightly gelled **water** body in domed caps, base pocket, rack pad or clip-on, with a burst sized to the cube; narrow claim 5 to these placements if needed |
| 5 | US 4,335,933; US 4,279,464; US 12,455,423 | prism / grating demultiplexer with a photodiode array; integrated thin-film prism demux; edge-coupled co-packaged optics | prism + PIN catch points (claim 6) | the prism-out / reverse-prism-in pair at the edge only, the copper-crossover placement rule, monitor PINs for heater-free locking, the earlier filed #19 / #96 |
| 6 | US 12,199,001; US 2024/0203827 A1; US 2026/0372090 A1; EP 4823313 (cooling die between) | a thermal-management layer between logic and HBM; microchannels under a GPU-HBM package; interposer microchannel coolers | memory-cooling layer (claim 7) | tunnels joined to the hollow core and caps in the sealed unit; also the filed PPA-20A cooling layer (numeral 200) predates the new use |
| 7 | US 7,298,628 / 7,095,619 (Molex); US 2021/0183846 (Intel); ECTC 2022 multi-sided VR; Vicor, Infineon, TDK vertical power | power to the base of the processor, VRMs on several sides, vertical power modules | power feed (claim 8) | entry **through the rack pads** around the hex body with the equal-length grid; claim 8 should keep "rack pads" |
| 8 | US 9,030,227 (Altera); US 2010/0015732; US 10,748,852; US 2013/0168672 | spare regions on multi-chip devices, repair chiplets, rerouted die-to-die links | spare units (claim 9) | spare units inside the sealed crystal with controller map-out + field spare cores (the PICK265 filed) |
| 9 | US 11,342,500 (antiferromagnetic TMD memory); Nature Materials 2024 FeS room-temperature altermagnet with nonvolatile function (U. Tokyo); Science 394:541 (2026) MnTe | nonvolatile AFM memory; altermagnet memory as material research | altermagnet claims (10-13) | no altermagnet **device** patent found in this search; idle-hold choice by the controller, AM-pinned hybrid hold layer in the towers, AM event record and AM sensors feeding cooling timing; risk is **medium** (a fast-moving field) |
| 10 | AMD MI300 / MI355 (3D on 2.5D); Cerebras WSE-3 (46,225 mm²); TSMC CoWoS-L 9.5-reticle, SoW-X; Intel PowerVia (VLSI 2023) | public package and power routes | ladder rungs (claims 14-15) | the ladder with every lower rung kept, the on/off option set, and the pieces on top (combination) |

**Disclosure check:** none of this work was posted.  ask is in private chat only. The public X post the owner saw was about the MnTe paper, not the work.

**Strength (first look):** claims 1, 5, 6, 8 and 14 read as combinations not seen in one reference. Claims 3, 7 and 9 are crowded and lean on the combination with claim 1. Claims 10-13 have no device prior art in this search but sit in a fast-moving field.
"""
open(PK+'PN-9A-prior-art-check.md','w').write(pa); pdf(pa,os.path.abspath(PK+'PN-9A-prior-art-check.pdf'),'PN-9A prior-art check')
held="""# HELD FOR COUNSEL — not in PN-9A, not to be filed without counsel

project (): "".

| Item | Why held |
|---|---|
| Wafer-scale crystal P-max (about 43-47 kW, 328 / 538 / 1,000 PF) | conservative export / secrecy screen for the largest compute tier |
| Altermagnet next to qubits (HAMQUBIT1); MnTe qubit-side placement | quantum screen (same rule as PN-8H) |
| Altermagnet cache for CUDA W2 (HAMCUDA1) | CUDA on hold by the word |
| Military-tier variants (robust / rad-tolerant; secure-domain) | sealed () |
| Nuclear-instrument compute and altermagnet records | sealed |
| Military records / low magnetic signature / defensive sensors | sealed, ITAR / EAR flag |
| Making recipes (stack, channels, capsule seals, altermagnet films, layer order) and the tier-to-chip map | trade secrets |

**Export note for counsel:** the processor tiers in PN-9A sit in the advanced-computing class under export rules (ECCN 3A090 / 4A090 type). Filing a US provisional is not an export, but any foreign filing or sharing of technical data abroad needs the foreign-filing license and an export check. The C / M / P labels mean commercial / military / private (#0753). PN-9A describes the M hardware as the "second version", with no military wording; counsel should confirm that is fine.
"""
open(PK+'HELD-FOR-COUNSEL.md','w').write(held)
rd=f"""# PN-9A (JX-PPA-037) — draft provisional packet, NOT FILED

{NOW}. . Built from the - runs. No filed packet was changed.

| File | Upload? |
|---|---|
| PN-9A-specification.pdf ({psp} pages, 18 claims) | YES, as "Specification" |
| PN-9A-drawings.pdf (16 sheets) | YES, as "Drawings-only black and white line drawings" |
| your signed PTO/SB/15A | YES, if you certify micro |
| PN-9A-claim-review.md / .pdf | no (approve in chat) |
| PN-9A-filing-card.md / .pdf | no (copy the boxes) |
| PN-9A-prior-art-check.md / .pdf | no |
| HELD-FOR-COUNSEL.md | no |
| src/ (spec markdown, SVG figures, generator) | no |

Total {tot} sheets, so no size fee. Fee: $65 micro (code 3005). Next free docket after this one: JX-PPA-038.
"""
open(PK+'README.md','w').write(rd)
for f in os.listdir(PK):
    p=PK+f
    if os.path.isfile(p): os.chmod(p,0o600)
for f in os.listdir(PK+'src'): os.chmod(PK+'src/'+f,0o600)
print('total sheets',tot)
