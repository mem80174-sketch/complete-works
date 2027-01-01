#!/usr/bin/env python3
import sys, re, json, os
sys.path.insert(0, '/workspace/legal/09-new-ideas/released-four-dec10')
from build_common import *
P = '/workspace/legal/09-new-ideas/packet-B2-earth-sheltered-data-center'
B = P + '/backups/pre-dec11-update'
res = json.load(open('/tmp/dc_res.json'))
spec = open(P + '/src/PPA-B2-DC-spec.md').read()
title = re.search(r'## TITLE\n(.*)\n', spec).group(1)
old = open(B + '/FILING-CARD.md').read()
oldtitle = re.search(r'Title of invention\*\*\n```\n(.*)\n```', old).group(1)
card = old.replace(oldtitle, title)
card = card.replace('Thursday, Dec 10, 2026 (America/Los_Angeles).', 'Friday, Dec 11, 2026 (America/Los_Angeles); updated from the Dec 10 version (old files kept in backups/pre-dec11-update/).')
card = card.replace('- Specification PDF: **15 pages**, 27 claims', f"- Specification PDF: **{res['spec_pages']} pages**, {res['claims']} claims (rough placeholders)")
card = card.replace('- Drawings PDF: **10 sheets**', f"- Drawings PDF: **{res['sheets']} sheets**")
card = card.replace('- Size-fee count: **25 sheets**', f"- Size-fee count: **{res['total']} sheets**")
card = card.replace('README, PRIOR-ART-CHECK, RUNS, src/.', 'README, PRIOR-ART-CHECK, RUNS, src/, backups/.')
assert str(res['total']) in card and title in card and 'backups/' in card
open(P + '/FILING-CARD.md', 'w').write(card)
md_html(card, 'JX-PPA-050 FILING-CARD', P + '/src/FILING-CARD.html'); pdf(P + '/src/FILING-CARD.html', P + '/FILING-CARD.pdf')
readme = f'''# packet-B2-earth-sheltered-data-center (docket JX-PPA-050, proposed)

NOT FILED, NOT SIGNED, NOT SENT. Built Dec 10, 2026; updated Dec 11, 2026 (backup of the Dec 10 version: backups/pre-dec11-update/).

**Claims status:** ROUGH PLACEHOLDERS. Final claims only after the max-ceiling runs and the big all-against-all run (the rule).

- PPA-B2-DC-specification.pdf: {res['spec_pages']} pages; abstract {res['abstract_words']} words; {res['claims']} placeholder claims
- PPA-B2-DC-drawings.pdf: {res['sheets']} sheets (total {res['total']}, under 100: micro fee $65)
- FILING-CARD.md/.pdf, PRIOR-ART-CHECK.md/.pdf (Dec 10; not yet extended to the Dec 11 additions), RUNS-DEC10-B2.md (with a Dec 11 addendum), PTO-SB-15A-blank-unsigned.pdf (project signs the owner)
- src/: spec markdown, HTML and figure SVGs; build scripts src/build_dc_figs_dec11.py and src/build_dc_spec_dec11.py (the Dec 10 build script is ../b2-work/build_b2.py; its copy before this update is ../b2-work/prev-dec11/)
- Reference numerals: 10700-10799
- Dec 11 additions (project, , , , plus R2 items 406 and 407): placement at any site (mountain, desert, water-covered, plain buried), sealed all-underground public shelter use, lifting existing places in stages, hanging tarps and foam, origami or paper-mache forms with drone-sprayed concrete and pulsed drying, upward city building, mounds, roads and walkways; sections 6.14 to 6.20; FIG. 11 to FIG. 17; new title. The Dec 10 drawings used old 103xx numerals; they now use the 107xx numerals of the spec.
'''
open(P + '/README.md', 'w').write(readme)
runs = open(B + '/RUNS-DEC10-B2.md').read()
runs += '''
## Dec 11, 2026 addendum (no new runs)

Added to the spec from earlier results, quoted exactly: DC1 and DC2 and DC6 figures in 6.14 (damping depth 1.736 to 3.1694 m; 90 percent damping at 3.9972 to 7.2978 m; cover 4 to 50 W/m2; fill 0.3646 fully buried and 0.1571 half buried); DCX4-FORM from the R2 super combine (5.88399 / 11.76798 / 23.53596 kPa under wet layers of 0.25 / 0.5 / 1.0 m, DERIVED, concrete 2400 kg/m3 ASSUMED); DCX3-CURE (faster curing, Nurse-Saul maturity, PUBLISHED method) used only to size curing.
Check on the R2 note: the carried wet layer at 10 and 20 kPa recomputes to 0.424882 and 0.849764 m (p = rho g h, rho 2400, g 9.80665); the R2 note text says 0.424845 and 0.84969. The spec uses the recomputed figures.

Leftovers to watch (Dec 11): prior-art search not yet run for lifting sections by tunnels and forms, upward building on existing buildings, mountain and water-covered placement, and the shelter use; water-covered version has no number yet; shelter protection levels need public civil-defense data and site soil or rock (the thermal depths are not shielding figures); lift-stage size and hold-level limits need a model or bench test; drone spray and pulse-dry sequence need a bench test.
'''
open(P + '/RUNS-DEC10-B2.md', 'w').write(runs)
print(res)
