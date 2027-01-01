#!/usr/bin/env python3
# JX-PPA-045 cross-note to the standalone elevator bin of JX-PPA-050, Dec 11, 2026. Starts from backups/pre-dec11-standalone-bin so re-runs give the same result.
import sys, re, json
sys.path.insert(0, '/workspace/legal/09-new-ideas/released-four-dec10')
from build_common import *
P = '/workspace/legal/09-new-ideas/packet-B2-waste-energy-hubs'
B = P + '/backups/pre-dec11-standalone-bin'
s = open(B + '/src/PPA-045-spec.md').read()
def rep(old, new):
    global s
    assert old in s, old[:70]
    s = s.replace(old, new, 1)
rep('Reference numerals in this application are 10200-10299.', '''Reference numerals in this application are 10200-10299.

The waste-factory elevator bin of the application with docket JX-PPA-050 (a factory 10780 with an elevator bin 10781 having a shaft 10782, a bin car or skip 10783, a gravity inlet 10784, a factory floor 10785 and a drive 10786), disclosed there as a unit that works coupled to an earth-sheltered facility or as a standalone unit 10789 placed anywhere it fits, is cross-referenced here and incorporated by reference in its entirety, and may be paired with any hub of this application as set out in 6.10. Its reference numerals (10780 to 10799) are used here as they are used there.''')
rep('A build chain joins them (6.6). Only ordinary energy-conversion routes are used.', 'A build chain joins them (6.6). Only ordinary energy-conversion routes are used.\n\nAny hub 10200 may also be paired with the standalone elevator bin and waste factory 10780 and 10781 disclosed in JX-PPA-050, wherever the site geometry fits, with or without a data center beside it (6.10).')
NEW610 = '''### 6.10 Pairing a hub with the standalone elevator bin of JX-PPA-050
This application is about the hub 10200, the mobile units 10260, the gravity receiving floor of the receiving station 10210 and the dispatcher 10270. Separately, JX-PPA-050 discloses a waste-to-fuel factory 10780 with an elevator bin 10781 (shaft 10782, bin car or skip 10783, gravity inlet 10784 at the bottom, factory floor 10785 at the top, drive 10786, optional regenerative hybrid store of JX-PPA-041) that is built coupled to an earth-sheltered computing facility or as a standalone unit 10789 anywhere it fits, with its own shaft spoil kept as a berm and fill 10794 at the site. Any hub 10200 of this application may be paired with that unit wherever the site geometry fits, with or without an adjacent data center: sorted or unsorted waste leaves the receiving floor of the hub by a chute, conveyor or mobile-unit route 10799 to the inlet 10784, and the fuel or heat of the factory 10780 may be taken by the hub, or the hub may be placed beside the bin to share the waste flow. The dispatcher rule of 6.4 is not changed; a bin is one more destination whose yield and haul distance are put in the rule. The hub and the bin also work apart from each other.

'''
rep('## 7. CLAIMS', NEW610 + '## 7. CLAIMS')
rep('## 8. ABSTRACT', '''17. The system of claim 1, wherein a hub is paired with a waste-factory elevator bin having a shaft, a gravity inlet at its bottom and a factory floor at its top, placed beside the hub or elsewhere where the site fits, with or without a data center adjacent. (ROUGH PLACEHOLDER)

## 8. ABSTRACT''')
ABS_OLD = s.split('## 8. ABSTRACT')[1].strip()
opt_old = "Options include a salt-liquid dryer, split cells on the hot part of the exhaust, a battery and capacitor store, and the work units collecting on return legs."
assert opt_old in ABS_OLD
ABS = ABS_OLD.replace(opt_old, "Options include a salt-liquid dryer, split exhaust cells, a battery and capacitor store, and the work units. A hub may also be paired with a standalone waste-factory elevator bin.")
s = s.split('## 8. ABSTRACT')[0] + '## 8. ABSTRACT\n' + ABS + '\n'
open(P + '/src/PPA-045-spec.md', 'w').write(s)
n = md_pdf(P + '/src/PPA-045-spec.md', P + '/PPA-045-specification.pdf', 'JX-PPA-045 specification')
claims = len(re.findall(r'^\d+\. ', s.split('## 7. CLAIMS')[1].split('## 8.')[0], re.M))
sheets = pages(P + '/PPA-045-drawings.pdf')
res = dict(spec_pages=n, sheets=sheets, total=n + sheets, claims=claims, abstract_words=len(ABS.split()))
print(res); json.dump(res, open('/tmp/hub_res.json', 'w'))
card = open(B + '/FILING-CARD.md').read()
card = re.sub(r'- Specification PDF: \*\*\d+ pages\*\*, \d+ claims', f"- Specification PDF: **{n} pages**, {claims} claims", card)
card = re.sub(r'- Size-fee count: \*\*\d+ sheets\*\*', f"- Size-fee count: **{res['total']} sheets**", card)
open(P + '/FILING-CARD.md', 'w').write(card)
md_html(card, 'JX-PPA-045 FILING-CARD', P + '/src/FILING-CARD.html'); pdf(P + '/src/FILING-CARD.html', P + '/FILING-CARD.pdf')
rd = open(B + '/README.md').read()
rd += '''
## Dec 11, 2026 update (cross-note)
The specification now cross-references JX-PPA-050: any hub of this application may be paired with the standalone, anywhere-it-fits waste-factory elevator bin (10780 and 10781) disclosed there, with or without an adjacent data center (new section 6.10, cross-reference paragraph in section 1, one sentence in the summary and abstract, one rough placeholder dependent claim). Backup of the Dec 10 files: backups/pre-dec11-standalone-bin/. Still nothing filed, signed, uploaded or paid.
'''
open(P + '/README.md', 'w').write(rd)
runs = open(B + '/RUNS-DEC10.md').read()
runs += '''
## Dec 11, 2026 addendum: cross-note to JX-PPA-050 (no new runs)
The line above ("The waste-factory elevator bin and raised community belong to the data-center group items (#6, #8); only the gravity receiving floor is used here") still holds for the runs. Added only as text: any hub can be paired with the standalone elevator bin and waste factory (10780, 10781) of JX-PPA-050 wherever the site geometry fits, with or without a data center beside it (spec section 6.10). No numbers were added; the dispatcher rule is unchanged, and a bin is treated as one more destination whose yield and haul distance would be put into the rule. Open: when either application has a number, put it in the cross-reference so the incorporation by reference works.
'''
open(P + '/RUNS-DEC10.md', 'w').write(runs)
