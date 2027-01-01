import json, os, hashlib
G='/workspace/legal/11-go-to-market'; W='/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20'
rows=json.load(open(G+'/tiers-/TIERS--ROWS.json'))
by=lambda tag:[r for r in rows if tag in r['tiers'].split]
def nums(rs): return ', '.join('#%d'%r['n'] for r in rs)
partner=[r for r in rows if r['lp']=='PARTNER-ABLE']; lonly=[r for r in rows if r['lp']=='LICENSE-ONLY']
HDR="As of  (America/Los_Angeles). 100% the project, sole inventor. review is not a co-inventor. Public face: independent inventor, California, computing hardware, patents pending."
OFF="Official efficiency leftovers UNCHANGED: energy door 1.875 vs the 2.8 pass bar (internal units, not a public HBM4 number), ev 1.609, path 1.167, store-feed 1.198 / 1.258, stack 1.969, CARD1 mid 4.888 vs 5.000, best 18.476 vs 21.238, #238 29.792 of 32, caps 32 and 20."
ROY="Royalty bands (ESTIMATE, not quotes; sources already on file: LES USA & Canada High Tech Royalty Survey 2021 — average 4.82%, median 4.75%; PatentAuditor field compilation 5 Mar 2026 — telecom often 1–3%, aerospace/defense often 3–7%): C about 0.5–5%; M about 3–7% (1–5% feature-only); P about 3–8% plus possible NDA know-how fee. Honest floor until a real deal: $0. Deal sizes and unit prices: OPEN."
FIG="""## Figures (new / updated) — all from the runs or cited public sources

**F1. Normal vs the in one 40 ft high-cube container** (76.1 m³ internal, public approx. dims; 19-inch EIA-310 racks, 42U, 0.6×1.2 m; SUPERUNIT- run; aisle / channel / access fractions are labeled assumptions):

| run | normal racks | the superunit | the count in rack-equivalents | ratio |
|---|---|---|---|---|
| worst | 15 racks, 10.8 m³ gear (14.2%) | 17.3 m³ (22.8%), 0.5 m hex cells, 30% gel/fluid channels, 45% access | about 24 racks' worth | 1.6× |
| mid | 16 racks, 13.0 m³ (17.1%) | 34.7 m³ (45.7%), 0.25 m hex, 20% channels, 20% access | about 43 racks' worth | 2.7× |
| best | 18 racks, 16.2 m³ (21.3%) | 59.4 m³ (78.1%), 0.1 m box cells, 10% channels, no aisle (the drain-and-open) | about 66 racks' worth | 3.7× |

Rack-equivalents = the equipment volume ÷ that run's per-rack gear volume (public math on the run's own numbers). Other spaces: see F1b ().

**F2. Best chamber shape per space** (area fill, SUPERUNIT run): rectangular containers / wall unit / open room → box cells (40 ft HC 0.946 / 0.890 / 0.791 at 0.10 / 0.25 / 0.50 m), hex a close second; the hex cases → hexagons (0.926 / 0.825 / 0.637); round cases and the cable cross-section → wrap-around ring sectors (1.0 when ring thickness divides R); flood / gel setups → capsules (public ceilings: FCC spheres 0.7405; aligned capsules 0.756–0.879 toward 0.9069).

**F3. Wrap-around hop distance** (672 parts, SUPERUNIT run): avg hop normal → the: worst 6.23 m → 0.54 m; mid 1.73 m → 0.40 m; best 0.45 m → 0.36 m. Direct straight-path share: worst 0.15% → 15.9%; mid 2.4% → 23.1%; best 100% (vertical bus per rack) → 86.5% (needs the staggered tiles + radial channels).

**F4. Rack-link loss delta** (RACKLINK-; Friis free-space formula, isotropic, same band): about 12.8 dB less than tray-fed racks (1.733 vs 0.399 m) and about 23.9 dB less than end-fed racks (6.233 vs 0.399 m). Data rate, energy per bit, crosstalk: OPEN. Best where: IR light through silicon/glass on the board (≤5 cm); 60–140 GHz through plastic/ceramic/gel across the rings; solid links for power and behind metal; near-field / the priming pin for wake and sensing.

**F5. Choice 2 = BOTH, by section** (the pick ; public ITU-T G.657 08/2024 bend figures 0.75 / 0.5 / 0.15 dB at 10 / 7.5 / 5 mm): pinch carrier chambers, fluid/gel cooling and self-healing sections; no-pinch glass fibre core, light channels, waveguides, superconductors, link ends; gentle pinch only at or above G.657 radius on bendable fibre.

**F6. Published-data path estimates** (ESTIMATE, not official; IEC 61753-1 connector, ~0.05 dB fusion splice, G.652.D / G.657): taut best ev 1.593, flex best 1.586, mid 1.550 / 1.535, worst fails. Joints and bends only add loss; the pick 1 (fusion splice at mid chambers) keeps it lowest.

**F7. TOTAL delivered (separate from efficiency):** full FCC stack-cup fill 5.5–7× in the 4D×10D×4D example window, about 47× in the 10D³ window (the #258 runs). N rises with path size only if the envelope can grow.

**F8.** """+OFF+"""

**F9. Fees on record:** PPA-16 $65 micro entity (37 CFR 1.16(d), code 3005), 62 sheets (28 spec/claims/abstract + 34 drawings), no size fee.
"""
COMBOS="""## Best combos per tier (the items only; families by filed app no.)

- **MAX tier — best combo ("Superunit Full Stack", P, NDA flagship):** PPA-16 #258–#266 (stack-cup fill, no-fade fuel, stripped thick path, hose/snake both-by-section, fins/liners/mag strips under Syldrun timing, super cable to the energy door, superunit with best-fit chambers and wrap-around rack board, prism radio-optic rack links) + 64/205,038 optical memory + 64/205,061 paths + 64/205,050 energy/inner door + 64/205,075 rack frame + 64/205,090 container/flood/gel + 64/205,084 control + 64/204,991 campus, with the picks 1 and 3 and choice 2 BOTH. Optional 64/205,065 store only where a buffer is truly needed. Hardest, priciest (multi-party build + lab characterization), biggest upside.
- **MAX — runner-up combos:** (a) Superunit + 64/204,991 campus + 64/205,021 fab park (site-scale); (b) Superunit + 64/205,008 orbital blocks (export review first).
- **UPPER:** Superunit (#265) + rack links (#266) + super cable (#264) in a 40 ft container (64/205,090) with control (64/205,084). No campus. Medium-hard, mid-high cost.
- **MAX PROFIT (licensing, not building):** Core Path Suite (64/205,038 +,061 +,084) + Dense Pack and Rack now carrying the superunit (64/205,090 +,075 + PPA-16) + Campus Architecture (64/204,991), licensed non-exclusively to many US licensees (the no-exclusivity rule; more licensees = more royalty streams). Low cost to the owner; long time to revenue.
- **MID:** super cable + chambers (#261–#264) on 64/205,061 paths, light-only or capsules-or-both; or stack-cup fill (#258–#260) as a path add-on. Medium, mid cost.
- **FASTEST TO BUILD:** box-cell superunit (#265) in a standard container (64/205,090) using public rack parts, plus #262 hose/snake on fluid/gel lines (peristaltic pumping is public) and #266 links on public 60 GHz / IR transceivers. Geometry-only demo; thermal and power limits OPEN.
- **CHEAPEST:** paid evaluation / software license of the control layer (64/205,084) and the GPU software platform (64/205,094); light-only #261 thick light cable as a feature license; shape menu (#152) and chamber-shape results as a design license. Lowest cost, lowest upside.
- **SUPPLY-CHAIN (US + allies + others):** every hardware combo above in three BOM variants per the #20 (United States / allied, China-free / world). Licensees: US companies only (design rule). Outside-US = parts suppliers only until counsel clears foreign licensing. Specific allied country list and supplier names: OPEN.
- **MILITARY (M, middle, counsel / export gated):** 64/204,907 service vehicle; 64/204,951 + 64/204,976 marine/hull; control-only 64/205,084; superunit-in-container as a fieldable package. Counsel flag: export-control classification (EAR 15 CFR 730–774 / ITAR 22 CFR 120–130, public regs) before any defense or foreign talk. No nuclear details.
- **MOST OPTIONS:** Full Portfolio Look (time-limited NDA look at all 16 families) + à-la-carte packs B1–B8 + new **B9 PPA-16 pack** (cable / chamber / superunit / rack-link options, each licensable alone).
"""
TIERS="""## Tier headlines (floor → ceiling; no worth-it filter)

| Tier | What it is | How hard / pricey | Mode |
|---|---|---|---|
| Cheapest | software / control / design-option licenses and paid evaluations | easy, low | license |
| Fastest to build | container superunit, enclosures, rack frame, hose/snake on fluid lines, links on public transceivers | medium, low-mid | license or partner |
| Supply chain | US / allied / world BOM variants (#20) for every hardware item | medium, mid | license (US cos only) |
| Mid | component and option add-ons across paths, store, materials, chambers | medium, mid | license |
| Upper | superunit + rack links + super cable in a container | medium-hard, mid-high | partner (JDA / paid build) + license |
| Max | full superunit stack + campus / fab / orbital | hard, high | partner + license |
| Max profit | non-exclusive licensing of the core suites to many US licensees | low cost to the owner, slow | license |
| Most options | Full Portfolio Look + B1–B9 packs | easy, low | license / evaluation |

C / M / P (): **C** Commercial = floor, widest non-exclusive; **M** Military = middle, counsel / export gated; **P** Private = ceiling, NDA flagship. Under the standing rule no one gets exclusivity, so P is NDA-flagship non-exclusive (older catalog "exclusive" wording is superseded — counsel flag).

**License / sell / partner.** License = default for everything. Partner (JDA, paid build, co-development) = items needing a physical build and test. **Sell (assignment) = counsel flag on every item:** it ends the royalties and amounts to exclusivity, which conflicts with the no-exclusivity rule unless the owner lifts it for that item.

**Row counts:** PARTNER-ABLE %d rows; LICENSE-ONLY %d rows (row-level features / add-ons; they still ride along inside any partner deal for their family); not sold %d (names / governance rules).
"""%(len(partner),len(lonly),len([r for r in rows if r['lp']=='—']))
LP="""## Partner-able vs license-only

**PARTNER-ABLE (need a build; license + JDA / paid development):** %s.

**LICENSE-ONLY:** trade-secret pointers #30 and #43 (NDA know-how fee only, never sold, no details); control-layer and software rows on 64/205,084 / 64/205,094; security rows (64/205,101, counsel confirm) incl. #142–#144, #254–#256; rows whose filed-text coverage is OPEN (license only after counsel confirms coverage); and all remaining component / option rows (feature or add-on licenses). Full list in the row table.

**Not sold:** #41, #88, #90, #120, #124 (names / governance).
"""%(', '.join('#%d %s'%(r['n'],r['title'][:40]) for r in partner))
table="## Every row, single component → full system\n\nTier tags: CHEAP, FAST, SUPPLY, MID, UPPER, MAX, MAXPROFIT, OPTIONS, M-GATED. Placement is planning judgment from catalog fields (difficulty, C/M/P, TOP PROFIT) — not a measurement.\n\n| # | Item | Level | Filing | C/M/P | Deal | L/P | Tiers | Hard / cost | Connects to / works with |\n|---|---|---|---|---|---|---|---|---|---|\n"
for r in rows: table+="| %d | %s | %s | %s | %s | %s | %s | %s | %s | %s |\n"%(r['n'],r['title'].replace('|','/'),r['level'],r['filed'],r['cmp'],r['deal'],r['lp'],r['tiers'],r['diff'],r['conn'])
CH="""## Choices kept out (not the; never in headlines or tiers)

CHOICE 1 (19-inch-rail adapter face); CHOICE R1 (per-link frequency plan + shields); CHOICE A (chamber measurement tap); stack-cup CHOICES 1–4, stripath 1–3, losscut 1–5. No new choices added this pass.

## Step4 check

No step4 run needed (the guess was right):  is a business / tier request with no new invention. Master has rows 1–266, no gaps. Logged gap (not rerun): STEP4-MASTER-INGEST-REGISTRY.json row_map stops at 260 rows (last written Nov 22); rows 261–266 live in the inventions master and their run files (SUPERCABLE, SUPERUNIT, RACKLINK).

## Counsel flags

- Filed-text coverage of rows marked OPEN (incl. #247–#253, #257 and Nov-22 NOT-YET-FILED rows) — check against the 15 filed texts.
- Security rows likely in 64/205,101 — confirm.
- PPA-16 rows #258–#266: patent pending — filed Nov 24, 2026, 64/205,358.
- Export control (EAR / ITAR) before any M-tier or foreign discussion; outreach US companies only; no exclusivity; Sell = assignment flag.
- Trade secrets and nuclear: by name only, sealed file for project and counsel.
"""
doc="# TIERS  — every invention, single component to full system\n\n"+HDR+"\n\nVerbatim : \"\"\n\nFiling status: 15 provisionals filed Nov 23 2026 (64/204,907 … 64/205,101). PPA-16 (#258–#266) is being filed by project now; treat as pending until on record the receipt.\n\n"+TIERS+"\n"+ROY+"\n\n"+COMBOS+"\n"+LP+"\n"+FIG+"\n"+CH+"\n"+table
open(G+'/TIERS--2026-11-24.md','w').write(doc)
open(W+'/TIERS--2026-11-24.md','w').write(doc)
# ---------- catalog updates (append sections; prepend status banner)
BAN="\n> **STATUS UPDATE  ():** 15 provisionals were FILED Nov 23 2026 (64/204,907; 64/204,951; 64/204,976; 64/204,991; 64/205,008; 64/205,021; 64/205,038; 64/205,050; 64/205,061; 64/205,065; 64/205,075; 64/205,084; 64/205,090; 64/205,094; 64/205,101). PPA-16 64/205,358 FILED Nov 24 2026. PPA-16 (rows #258–#266) FILED Nov 24 2026 (64/205,358). Older 'unfiled' wording below is historical. Updated tiers, combos and figures: TIERS--2026-11-24.md and the  section at the end. No exclusivity (design rule) supersedes older 'exclusive' deal wording — counsel flag.\n"
NEWROWS="".join("| %d | %s | %s | %s | %s | %s | %s |\n"%(r['n'],r['title'],r['level'],r['filed'],r['cmp'],r['lp'],r['tiers']) for r in rows if r['n']>=247)
def banner(p):
    s=open(p).read
    if 'STATUS UPDATE ' in s: return s
    i=s.find('\n',s.find('# '))+1
    return s[:i]+BAN+s[i:]
upd_full="\n\n##  update — rows #247–#266, new tiers, combos, figures (Tue Nov 24 2026)\n\nUnique rows now **266** (was 246). New PPA-16 family (filed Nov 24, 2026, 64/205,358): super cable / chambers / superunit / rack links.\n\n| # | Item | Level | Filing | C/M/P | L/P | Tiers |\n|---|---|---|---|---|---|---|\n"+NEWROWS+"\n"+TIERS+"\n"+COMBOS+"\n"+LP+"\n"+FIG+"\n"+CH+"\nFull per-row table for all 266 rows: TIERS--2026-11-24.md.\n"
for name,add in [('CATALOG-FULL-PRIVATE.md',upd_full),('CATALOG-BUYERS-SELLERS-PRIVATE.md',None),('CATALOG.md',None),('MARKET-TIER-TREES.md',None),('CATALOG-BUYER-SAFE.md',None)]:
    p=G+'/'+name; s=banner(p)
    if ' update' not in s:
        if name=='CATALOG-BUYERS-SELLERS-PRIVATE.md':
            add="\n\n##  update — PPA-16 family (filed Nov 24, 2026, 64/205,358): integrated cable, chamber and rack-board unit\n\n### (a) Potential customers and licensees (classes only; US companies only; names OPEN)\nRack and server OEMs, data-center operators, container data-center builders, cable and optical-interconnect makers, memory / package-substrate makers, cooling and fluid-handling suppliers.\n\n### (b) End products it goes into / works with\n"+'PPA-16: '+'super cable ↔ energy door ↔ chambers ↔ rack board ↔ parts; containers, the cases, open room, wall unit, flood/gel'+".\n\n### (c) Suppliers the owner would buy parts from (classes; US / allied / world per #20; names OPEN)\nFiber and cable, connectors and fusion-splice tooling, RF / mm-wave and IR transceivers, enclosure and container fabricators, gels / fluids, magnet strip and superconducting tape vendors.\n\n### Deal mode\nLicense (non-exclusive) + partner (JDA / paid build) for #260, #261, #264, #265, #266; license-only add-ons for #258, #259, #262, #263. Sell = counsel flag.\n\n"+COMBOS+"\n"+FIG
        elif name=='CATALOG.md':
            add="\n\n##  update (Tue Nov 24 2026)\n\n### A+. Filed families now 15 (Nov 23) + PPA-16 pending\nAdds 64/205,094 GPU software platform, 64/205,101 malicious-agent containment, and PPA-16 (filed Nov 24, 2026, 64/205,358): integrated super cable, shaped chambers, wrap-around rack-board superunit, light / radio rack-to-part links.\n\n### B9. PPA-16 pack (cable, chambers, superunit, rack links) — rows #258–#266\nEach option licensable alone or inside the pack.\n\n"+TIERS+"\n"+COMBOS
        elif name=='MARKET-TIER-TREES.md':
            add="\n\n##  update — 16th tree: PPA-16 (filed Nov 24, 2026, 64/205,358)\n\n- **Flagship:** Superunit Full Stack (#258–#266 + filed families) — P, partner + non-exclusive license.\n- **Lesser-mine:** super cable + chambers (#261–#264) as a path add-on — C/P, license.\n- **Lesser-commons:** container superunit on public rack parts and public transceivers — C, fastest to build.\n\n"+TIERS+"\n"+ROY+"\n\n"+COMBOS
        elif add is None: # buyer-safe: generic only
            add="\n\n##  update (generic only)\n\nPatent pending: 16 US provisional applications filed (15 on Nov 23 2026; one on an integrated cable, chamber and rack-board computing unit on Nov 24 2026). Deal modes: non-exclusive license, paid evaluation, joint development. US companies only. Mechanism details only under NDA after counsel review.\n"
        s+=add
    open(p,'w').write(s)
# INDEX
p=G+'/INDEX.md'; s=open(p).read
if 'TIERS-' not in s:
    s+="\n\n| `TIERS--2026-11-24.md` |  (Nov 24 2026): every row #1–#266 from single component to full system; cheapest / fastest / supply-chain / mid / upper / max / max-profit / most-options tiers; license vs partner; best combos per tier; new figures (container counts, hop, rack-link dB). Catalogs above carry a  section and status banner. Older catalog PDFs predate this update; see TIERS--ADDENDUM.pdf. |\n"
open(p,'w').write(s)
for f in os.listdir(G):
    if f.endswith('.md'): os.chmod(G+'/'+f,0o600)
os.chmod(W+'/TIERS--2026-11-24.md',0o600)
print('ok', len(doc))
