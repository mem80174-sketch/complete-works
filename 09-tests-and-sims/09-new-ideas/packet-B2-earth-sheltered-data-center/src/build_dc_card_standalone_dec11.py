#!/usr/bin/env python3
# JX-PPA-050 card, README, RUNS addendum and prior-art HTML/PDF, standalone-bin update, Dec 11, 2026 (run after build_dc_standalone_dec11.py).
import sys, re, json
sys.path.insert(0, '/workspace/legal/09-new-ideas/released-four-dec10')
from build_common import *
P = '/workspace/legal/09-new-ideas/packet-B2-earth-sheltered-data-center'
B = P + '/backups/pre-dec11-standalone-bin'
res = json.load(open('/tmp/dc_res.json'))
spec = open(P + '/src/PPA-B2-DC-spec.md').read()
title = re.search(r'## TITLE\n(.*)\n', spec).group(1)
old = open(B + '/FILING-CARD.md').read()
oldtitle = re.search(r'Title of invention\*\*\n```\n(.*)\n```', old).group(1)
card = old.replace(oldtitle, title)
card = re.sub(r'- Specification PDF: \*\*\d+ pages\*\*, \d+ claims', f"- Specification PDF: **{res['spec_pages']} pages**, {res['claims']} claims", card)
card = re.sub(r'- Drawings PDF: \*\*\d+ sheets\*\*', f"- Drawings PDF: **{res['sheets']} sheets**", card)
card = re.sub(r'- Size-fee count: \*\*\d+ sheets\*\*', f"- Size-fee count: **{res['total']} sheets**", card)
card = card.replace('old files kept in backups/pre-dec11-update/', 'earlier versions kept in backups/pre-dec11-update/ and backups/pre-dec11-standalone-bin/')
assert title in card and str(res['total']) in card
open(P + '/FILING-CARD.md', 'w').write(card)
md_html(card, 'JX-PPA-050 FILING-CARD', P + '/src/FILING-CARD.html'); pdf(P + '/src/FILING-CARD.html', P + '/FILING-CARD.pdf')
pa = open(P + '/PRIOR-ART-CHECK.md').read()
md_html(pa, 'JX-PPA-050 PRIOR-ART-CHECK', P + '/src/PRIOR-ART-CHECK.html'); pdf(P + '/src/PRIOR-ART-CHECK.html', P + '/PRIOR-ART-CHECK.pdf')
rd = open(B + '/README.md').read()
rd = rd.replace('updated Dec 11, 2026 (backup of the Dec 10 version: backups/pre-dec11-update/).', 'updated Dec 11, 2026 twice (backups: backups/pre-dec11-update/ is the Dec 10 version; backups/pre-dec11-standalone-bin/ is the version before the standalone elevator bin, civil-defense shielding figures and prior-art extension).')
rd = re.sub(r'- PPA-B2-DC-specification.pdf: .*', f"- PPA-B2-DC-specification.pdf: {res['spec_pages']} pages; abstract {res['abstract_words']} words; {res['claims']} placeholder claims", rd)
rd = re.sub(r'- PPA-B2-DC-drawings.pdf: .*', f"- PPA-B2-DC-drawings.pdf: {res['sheets']} sheets (total {res['total']}, under 100: micro fee $65)", rd)
rd = rd.replace('PRIOR-ART-CHECK.md/.pdf (Dec 10; not yet extended to the Dec 11 additions)', 'PRIOR-ART-CHECK.md/.pdf (rows 1 to 12 from Dec 10; rows 13 to 50 added Dec 11 for the new scope, each marked OPENED or LISTING)')
rd = rd.replace('src/build_dc_figs_dec11.py and src/build_dc_spec_dec11.py', 'src/build_dc_figs_dec11.py and src/build_dc_spec_dec11.py (first Dec 11 update), then src/build_dc_figs_standalone_dec11.py, src/build_dc_standalone_dec11.py and src/build_dc_card_standalone_dec11.py (standalone-bin update)')
rd += '''
- Dec 11 standalone-bin update (project,  "Please"): section 6.21 and FIG. 18 teach the waste-factory elevator bin as a coupled unit, a standalone unit placed anywhere it fits (own spoil as berm and fill, optional tunnel link), and paired with a hub of JX-PPA-045 (cross-noted there); section 6.15 now carries the public civil-defense shielding figures (PUBLISHED, sources S8 to S11) kept apart from the thermal depths of 6.14; new numerals 10789, 10794, 10799.
- Research files for the prior-art extension (downloaded USPTO image PDFs): ../b2-standalone-research/.
'''
open(P + '/README.md', 'w').write(rd)
runs = open(B + '/RUNS-DEC10-B2.md').read()
runs += '''
## Dec 11, 2026 addendum 2: standalone elevator bin, shielding figures, prior-art extension (no new runs)

- Section 6.21 and FIG. 18: the unit of 6.5 (factory 10780, bin 10781, shaft 10782, car 10783, inlet 10784, floor 10785, drive 10786) as coupled, standalone (10789, berm and fill 10794 from its own spoil) or paired with a hub of JX-PPA-045 (link 10799). DERIVED, from the 6.5 inputs (30 m wide, 40 m deep shaft, shrink 0.85 to 0.95, all ASSUMED): shaft volume 28274.33 m3, kept fill 24033.18 to 26860.62 m3, a 27 m2 berm section 890.1 to 994.8 m long; neighborhood of 2,000 people: 4.4452 t per day, 0.6057 kWh per day, 103.72 to 51.86 m3 of bin.
- Section 6.15: PUBLISHED shielding figures quoted from Kearny ORNL-5037 (earth halving-thickness about 3.6 in, concrete about 2.4 in; 3 ft earth or 2 ft concrete about 99.9 percent of fallout gamma), FEMA TR-87 (PF 40 public, PF 100 hospital) and ICC 500 305.2.2 (12 in and 36 in soil, storm debris). DERIVED: PF 40 = 5.3219 halving-thicknesses = 19.159 in (48.66 cm) earth or 12.773 in (32.44 cm) concrete; 30 in earth = PF 322.54 (S8 says over 300); the 2 to 3 m cover = 21.8723 to 32.8084 halving-thicknesses.
- Leftover to watch: the AFNA digest example (45 cm earth for PF 40) is a little below the simple halving figure (48.66 cm) because the real PF method (TR-20) is not a plain halving of thickness; no value from the digest is used in a derived line.
- Leftovers to watch (prior art): rows 22, 25, 32 and 46 of PRIOR-ART-CHECK.md are listing-only; FEMA P-361 B3.2.6.4 figures not opened; US 3,462,521 abstract not read; interlocking multi-level deck art and non-repeating spot-sequence curing art not yet found.
- Open for filing: JX-PPA-045 and this packet name each other by docket; once either has an application number, put it in the cross-reference so the incorporation by reference works.
'''
open(P + '/RUNS-DEC10-B2.md', 'w').write(runs)
print(res)
