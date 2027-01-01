"""Claim review, prior-art check, held list, filing card and README for PN-9B and PN-9C ()."""
import json, os
from pk import *
BASE = '/workspace/legal/09-new-ideas/'
PA = {}
PA['PN-9B'] = dict(rows=[
 ('US 10,928,585 B2 (Micron, granted 2021-02-23)', 'https://patents.google.com/patent/US10928585B2/en', 'a DIMM whose board has an optical routing layer; memories optically coupled to an optical connector, powered through the board', 'optical memory on a DIMM (claims 1, 2, 4)', 'towers sized to the slot link ceiling; hold-until-change towers of the filed PPA-FS-A; three-path buyer family with and without the control layer'),
 ('US 9,697,883 (optical links to memory modules)', 'https://cmosedu.com/jbaker/patents/US9697883.pdf', 'memory modules on optical links that keep standard DIMM connectors for power and low-speed signals', 'claims 1-2', 'same as row 1'),
 ('US 2015/0026397 A1', 'https://patents.google.com/patent/US20150026397A1/en', 'a module in DIMM-socket form with photonic transmitter / receiver bypassing the socket connectors', 'claims 1-2', 'the module keeps the slot link and sizes towers to it'),
 ('US 2009/0304389 A1', 'https://patents.google.com/patent/US20090304389A1/en', 'optical connection between memory controller and module through an optical-electrical module in the socket', 'claim 2', 'same as row 3'),
 ('US 12,664,087 (CXL memory device with HBM)', 'https://thepatentplace.com/iplibrary/patent-grant/12664087/', 'stacked HBM-type core dies on a CXL base die, as a CXL memory device / system in package', 'path B (claim 3) — closest', 'the towers; tower count and height sized to the x8 / x16 link; offered as one tier in a three-path family'),
 ('US 2025/0252074 A1', 'https://www.patents-review.com/a/20250252074-memory-module-computing-system-including.html', 'a CXL memory module that adds memory-cluster packages, each with its own controller, to add channels and bandwidth', 'the sizing step of claims 1 and 9 (bandwidth by number of packages)', 'matching tower count and height to the slot link ceiling and stopping there; height limit (claim 6)'),
 ('US 12,602,341 (Samsung)', 'https://patents.google.com/patent/US12602341B2/en', 'CXL memory expander with separately powered sub-modules (gating for fault isolation)', 'claim 5 (partial)', 'idle gating plus reroute of idle / extra energy, selectable on or off, sold both ways'),
 ('US 11,748,249 B2', 'https://patents.google.com/patent/US11748249B2/en', 'fine-grain memory power control: per-bank power-down by sleep counters and wake handshake', 'claim 5 (idle gating)', 'with / without selector and both-way tiers (claims 5, 8, 10)'),
 ('US 7,840,748 B2', 'https://patents.google.com/patent/US7840748', 'buffered memory module with several memory data interface ports', 'claim 2 (bridge on a stick)', 'the towers and the link sizing'),
 ('Micron CZ120 CXL memory module (public product, launched Aug 7, 2023: E3.S 2T, PCIe 5.0 x8; 27 W typical 128 GB / 31 W 256 GB per vendor page)', 'https://investors.micron.com/news/press-release/2023/Micron-Launches-Memory-Expansion-Module-Portfolio-to-Accelerate-CXL-2-0-Adoption-08-07-2023/default.aspx ; https://qscompute.com/products/dram/micron-cz120-cxl-memory-module/', 'own-protocol memory module in drive form, on sale', 'path B form factor (claim 3)', 'the towers, sizing and family'),
], src='Google Patents, Justia / patent-review sites, exa.ai legal index; generic topic words only (no claim text was used in any search).',
 strength='Claims 2 and 3 alone read on public practice (memory bridge on a stick; CXL module in E3.S). Claim 1 sizing is crowded by row 6. The strongest parts are claim 4 (the filed hold-until-change towers in a stick), claim 6 (height-limited tower stack in a stick outline) and the family / both-way claims 7, 8 and 10 as combinations. Overall novelty is modest: this packet mainly gives the filed memory a buyer-tier stick form. counsel should run the formal search.',
 internal='Internal check against all 32 filed packets (text corpus): "memory stick", "plug-in memory", "DIMM", "E3.S / EDSFF" and "smaller stacks" appear in none. "CXL" appears once in PPA-4 (64/204,991) in a general list. #378 is new matter against the filed work. The towers themselves are filed (PPA-FS-A and others) and are incorporated, not re-claimed.')
PA['PN-9C'] = dict(rows=[
 ('the PPA-17, 64/206,028 (filed)', 'internal', 'waste heat (including exhaust heat, claim 42) into a phase-change store, then a thermoelectric harvester to a sink; Carnot and ZT relation; heat-recapture path; electrolyser, hydrogen store and fuel cell on surplus power', 'claims 4, 5, 6 and the C / M lanes', 'the heat-activated split cell (claims 1-3), its host placements (8-11), the three-lane family (7) and the method (12)'),
 ('the PPA-FS-D, 64/205,065 [S02] (filed)', 'internal', '"Increasing or excess heat may be used to help conversions, with diverted energy sent, under control, to that stage or to others"', 'claim 9 (heat used in the unit\'s process); control-layer routing', 'the split cell and the lanes'),
 ('the PN-8BC, 64/209,404 and PN-8E1, 64/209,409 (filed)', 'internal', 'PN-8BC: cooling and heat reuse sent to where the hottest things are (#348 / #350). PN-8E1: SOFC waste heat pays the release heat of a liquid carrier (pick 4953)', 'claims 5, 11 (heat reuse; grid backup)', 'split cell kept conducting by the host\'s own exhaust heat'),
 ('US 5,492,777 (Westinghouse, 1996)', 'https://patents.justia.com/patent/5492777', 'a sealed iron / iron-oxide bed with a reversible solid-oxide cell: charge by electrolysis, discharge as a fuel cell', 'claims 1-3 — CLOSEST: sealed, both reactants held, both directions', 'heat supplied by a host\'s waste exhaust instead of its own heaters; placement by exhaust temperature; host-specific lane; three-lane family'),
 ('OSTI 2418256 (solid oxide iron-air battery, 10+ h storage) and OSTI 1779289 (SOMARB review)', 'https://www.osti.gov/servlets/purl/2418256', 'lab sealed solid-oxide metal-air redox batteries', 'claims 2-3', 'same as row 4'),
 ('WO 2026/135311 A1 (POSCO)', 'https://patents.google.com/patent/WO2026135311A1/en', 'solid-oxide electrolysis using sorted industrial waste heat for steam and preheat', 'claim 3 (heat-assisted reverse)', 'sealed split cell recharged in place on a host\'s exhaust; no fuel production claimed'),
 ('EP 4835144 (TotalEnergies)', 'https://exa.ai/library/legal/patent/f9wfcmdnj13', 'solid-oxide electrolyser integrated with power-plant waste-heat steam, 650-950 C', 'claim 3', 'same as row 6'),
 ('US 11,566,541', 'https://patents.google.com/patent/US11566541B2/en', 'solid-oxide electrolysis system with thermal energy storage', 'claims 3, 5', 'same as row 6'),
 ('US 9,006,556 B2; US 8,297,238; CN 102016256 A', 'https://patents.google.com/patent/US9006556B2/en ; https://exa.ai/library/legal/patent/jcdxwncpfpt ; https://patents.google.com/patent/CN102016256A/en', 'exhaust thermoelectric generators whose cold-side coolant heats the engine, cabin or parts, or goes to a radiator', 'claims 4-5 (TE skin; warm-side loop used as heat)', 'nothing new in claims 4-5 alone; they lean on claim 1'),
 ('CN 102041097; US 5,159,899; WO 2002/031408 A1', 'https://patents.google.com/patent/CN102041097A/en ; https://patents.google.com/patent/US5159899A/en ; https://patents.google.com/patent/WO2002031408A1/en', 'engine or turbine exhaust heat used to heat gasifiers and pyrolysis of biomass and waste', 'claims 9-10', 'the split cell and its store on that host'),
 ('Duan et al., Science 349:1321 (2015), doi 10.1126/science.aab3987', 'https://doi.org/10.1126/science.aab3987', 'proton-conducting ceramic cells at 350-550 C', 'operating range used in 6.2', 'background only'),
 ('NIST-JANAF table H-064 (water, gas)', 'https://janaf.nist.gov/tables/H-064.txt', 'enthalpy and Gibbs energy of water formation by temperature', 'source of the heat-share ceiling in 6.3', 'background only'),
], src='Google Patents, Justia, OSTI, exa.ai legal index, NIST; generic topic words only (no claim text was used in any search).',
 strength='The C and M lanes (claims 4-6) are not new: they are in the filed PPA-17 (exhaust heat into a store, then a thermoelectric harvester) and in public exhaust-TEG patents with the coolant used as heat. Claims 1-3 are crowded by US 5,492,777 and public sealed solid-oxide batteries and waste-heat electrolysis. What may stay the is the combination: a sealed split cell placed on a host\'s exhaust so that heat the host already rejects keeps it conducting, the three-lane family with routing (claim 7), the host placements (8-11) and the method with fallback (12). Novelty is weak to modest. counsel should judge whether it is worth $65.',
 internal='#379 against the filed text: "heat-activated" appears in none; "split cell" only in PPA-17 (spectrum-split solar cells, unrelated); "solid oxide / SOFC" only in PN-8E1 / PN-8E2 (SOFC waste heat paying a carrier release; SOFC-GT). #106 is filed in PPA-17 (64/206,028): the exhaust-heat store and thermoelectric harvester are FILED, so the C lane and storage are NOT new. The #106 words "cooking" are not in the filed text, but heat reuse is filed in general (PPA-17 heat-recapture path; PN-8BC). #210 is filed in PPA-FS-D [S02] (heat-assisted conversion), so heat routed to help conversions is NOT new. NEW against the filings: the heat-activated split cell on host exhaust, sealed both / one-and-one / combos, two-direction with the same heat, the C / M / P lane family with fallback, and the four host placements.')
HELD = {
 'PN-9B': ['Bridge / controller part choices (named PHYs, register drivers, CXL controllers), board stack-up and outline mm (sealed options OI-M5 to OI-M7 in OPTIONAL-IMPLEMENTATIONS-.md and OI--1 to 3)', 'Tower making recipes and the tier-to-chip map: trade secrets', 'Any military, rad-tolerant or secure-domain memory variant: sealed', 'Export note: the memory towers are commodity-class in a stick; counsel to confirm no 3A090 / 4A090 issue for the on-package path C'],
 'PN-9C': ['Space and spider-family versions of the hosts (#318, #330 / #331 space links): held / sealed', 'HelioMesh (#322): sealed', 'New-fuel and carrier choices (#319 held fuel part; heat-paid carrier release): held. The packet claims no fuel production', 'Electrolysis-for-storage at power sites with a Bloom-class cell: my sealed OI-H7, not the', 'Any military or nuclear host: sealed', 'Bloom Energy (about 380 US patents), SOFC and thermoelectric patent territory: counsel to screen freedom to operate', 'Reactant pairs and hazard screen for the sealed cells: bench and counsel'],
}
NOTES = {('PN-9B', '6'): 'Note: the heat spreader and thermal pad are a standard build detail I added so the stick can be made (sealed OI--3). Change or Drop if you do not want them claimed.',
         ('PN-9B', '1'): 'Note: sizing the towers to the slot link is your "smaller stacks and or less" applied to the stick; the Nov 17 words were about laptops.',
         ('PN-9C', '12'): 'Note: the fallback step (cool exhaust goes to the skin or cascade) is my wording of how the routing works (sealed OI--4). Change or Drop if you prefer.',
         ('PN-9C', '7'): 'Note: the C / M / P grouping comes from the #379 row tiers; the routing is your  /  words.',
         ('PN-9C', '4'): 'Note: already in your filed PPA-17 (thermoelectric harvester on exhaust heat). Kept only as a dependent claim.',
         ('PN-9C', '5'): 'Note: heat reuse is already filed in general (PPA-17, PN-8BC). Kept only as a dependent claim.'}
for SH, DK in (('PN-9B', 'JX-PPA-038'), ('PN-9C', 'JX-PPA-039')):
    PK = BASE + f'packet-{DK}-{SH}/'
    M = json.load(open(PK + 'src/meta.json')); Wd = M['words']
    def q(k): return f'"{Wd[k][1]}" ({k.split("-")[0]}, {Wd[k][0]})'
    # claim review
    cr = f"""# Claim-review sheet — {SH} ({DK})

{NOW}. **Approval is taken in chat, not by ticking boxes** (). **None of these {M['nclaims']} claims is approved yet.** Reply in chat with Approve / Change / Drop for each claim, or for all of them, and for the title.

Built because you asked: {q('')}

**Title:** {M['title']}

"""
    for c, t, ks in M['claims']:
        cr += f"## Claim {c}\n\n> {t}\n\n**Your words:**\n\n" + ''.join(f"- {q(k)}\n" for k in ks) + (f"\n*{NOTES[(SH, c)]}*\n" if (SH, c) in NOTES else '') + "\n**Status: AWAITING YOUR APPROVAL IN CHAT (Approve / Change / Drop)**\n\n"
    p_cr = mdpdf(cr, PK, f'{SH}-claim-review', f'{SH} claim review')
    # prior art
    pa = PA[SH]
    md = f"""# Prior-art check — {SH} ({DK})

{NOW}. A real search on public patent and paper databases ({pa['src']}). This is not a legal opinion or a full search. counsel should run the formal search.

| # | Reference | Link | What it shows | Overlap with {SH} | What stays the |
|---|---|---|---|---|---|
""" + ''.join(f"| {i} | {r[0]} | {r[1]} | {r[2]} | {r[3]} | {r[4]} |\n" for i, r in enumerate(pa['rows'], 1)) + f"""
**Internal check against the filed packets:** {pa['internal']}

**Strength (first look):** {pa['strength']}

**Disclosure check:** nothing about this item was posted. No claim text was put into any search.
"""
    p_pa = mdpdf(md, PK, f'{SH}-prior-art-check', f'{SH} prior-art check')
    # held
    hd = f"# HELD FOR COUNSEL — not in {SH}, not to be filed without counsel\n\nDesign (): \"\".\n\n" + ''.join(f'- {x}\n' for x in HELD[SH])
    open(PK + 'HELD-FOR-COUNSEL.md', 'w').write(hd); os.chmod(PK + 'HELD-FOR-COUNSEL.md', 0o600)
    # filing card
    fc, tot = filing_card(DK, SH, f"{SH} — {M['title']}", M['psp'], M['nclaims'], M['sheets'], 8, 'File with PN-9A (JX-PPA-037) as you said; each is its own application with its own $65 fee.')
    p_fc = mdpdf(fc, PK, f'{SH}-filing-card', f'{SH} filing card')
    rd = f"""# {SH} ({DK}) — draft provisional packet, NOT FILED

{NOW}. . Built at  from the max-improve run in ../file-ready-/. No filed packet and no part of PN-9A was changed.

| File | Upload? |
|---|---|
| {SH}-specification.pdf ({M['psp']} pages, {M['nclaims']} claims) | YES, as "Specification" |
| {SH}-drawings.pdf ({M['sheets']} sheets) | YES, as "Drawings-only black and white line drawings" |
| your signed PTO/SB/15A | YES, if you certify micro |
| {SH}-claim-review.md / .pdf | no (approve in chat) |
| {SH}-filing-card.md / .pdf | no (copy the boxes) |
| {SH}-prior-art-check.md / .pdf | no |
| HELD-FOR-COUNSEL.md | no |
| src/ (spec markdown, SVG figures, meta) | no |

All {M['nclaims']} claims wait for Approve / Change / Drop in chat. Total {tot} sheets, so {'no size fee' if tot <= 100 else 'SIZE FEE DUE'}. Fee: $65 micro (code 3005). Next free docket after JX-PPA-039: JX-PPA-040.
"""
    open(PK + 'README.md', 'w').write(rd); os.chmod(PK + 'README.md', 0o600)
    print(SH, DK, 'spec', M['psp'], 'sheets', M['sheets'], 'total', tot, 'claims', M['nclaims'], 'cr pages', p_cr, 'pa pages', p_pa, 'fc pages', p_fc)
