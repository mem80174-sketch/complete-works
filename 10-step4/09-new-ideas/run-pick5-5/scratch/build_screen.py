import sys; sys.path.insert(0,'/workspace/legal/09-new-ideas/run-pick5-/scratch'); sys.path.insert(0,'/workspace/legal/09-new-ideas/run-pick5-/screen')
from art_pn4 import ART4
from art_pn5 import ART5
from art_pn123 import ART123
from narrow_data import NAR4,DEMOTE4,NAR5,G,GNAME
from ppa21_data import FAM
from twin_data import ITEMS
from docgen import topdf
R='/workspace/legal/09-new-ideas/run-pick5-/'
L=[]; w=L.append
w('# PRIOR-ART CLAIM SCREEN — all drafts ()\n')
w('**PRIVATE. Free web-search screen only.** Prepared Sat Nov 28, 2026 (Pacific time). Claim text was read where the search result showed it; otherwise the abstract or summary was read. NOT a freedom-to-operate opinion, NOT a legal-status or expiry check, NOT a counsel search. A hit means "read this before filing and narrow the claim", not "blocked". Links are the public pages the search returned; a few are search-index copies (exa.ai library, patents.justia, freepatentsonline, Google Patents), and non-patent items are labelled (paper / article).\n')
w('Verdicts: **NEAR** = a public document claims or shows something close to one independent claim; **CROWDED** = the general idea is well known, only a specific combination can be claimed; **OPEN** = no close document found in this screen (that does not prove novelty).\n')
cnt={}
def tally(v): cnt[v]=cnt.get(v,0)+1
def table(rows,hdr):
    w('| '+' | '.join(hdr)+' |'); w('|'+'---|'*len(hdr))
    for r in rows: w('| '+' | '.join(str(x) for x in r)+' |')
def arts(a): return '<br>'.join(('[%s](%s) — %s'%(i,l,n) if l else '%s — %s'%(i,n)) for i,n,l in [(x[0],x[1],x[2]) for x in a])
w('## 1. PN-1 and PN-2 (existing drafts, rechecked; protected text not edited)\n')
rows=[]
treat={'PN-1 (PPA-19) factory system / building in order / work units':'PN-1 narrowing addendum: keep road-legal sections + park-and-level interlock; fixed build order + step-complete sensors',
'PN-1 universal coupler / terrain kit':'do not lead with the coupler; family of size classes sharing one coupler as dependent',
'PN-1 flying work units / aerial carrier':'carrier and swarm release are published; keep the carrier as a dependent; see cl 77 row',
'PN-1 flying work units searching by probability per unit area (cl 77)':'add: the finding unit then does work and returns to a hive unit (77N)',
'PN-1 supervising method with one-action token and undo store (cl 29)':'lead with token + undo store (29A) and restore-state limitation (29N)',
'PN-1 road-legal sections, park-and-level rejoin (cl 1)':'keep both limits in the lead; add level + joint-closure sensor (1N); do not use fallback 1F',
'PN-2 (20A) floating module, buoyancy cells, thermosyphon':'keep the whole combination; add embedded-sensor chiller control (3N)',
'PN-2 (20B) concentrating intake with sequenced release':'lead on cone / inner door / index member / catch; gate sequencing alone is old',
'PN-2 (20B) rack frame / shared cooling medium / enclosure':'lead on recycle unit at a loss node, and flood ports + tile channels',
'PN-2 (20A) service/care vehicle with deployable work space':'keep every safety channel in the lead; do not shorten',
'PN-2 (20A) multi-fab industrial park / fab building':'lead on precast + waffle slabs + corridors sized for full build-out; island alone is old'}
for k,(v,a) in ART123.items():
    if k.startswith('PN-3'): continue
    tally(v); rows.append((k,v,arts(a),treat.get(k,'')))
table(rows,['Claim group','Verdict','Closest documents','Treatment (options; in strength/PN-1-NARROWING-ADDENDUM and PN-2-NARROWING-APPENDIX)'])
w('\nNot screened this pass: PN-1 claim 22 (space-capable cluster) and PN-2 20B-2A (path system); both go to the lawyer\'s list.\n')
w('## 2. PN-3 fin block\n')
v,a=ART123['PN-3 fin block (mode table, headers, hybrid)']; tally(v)
table([('PN-3 claims 1-23',v,arts(a),'claim 1 now needs a mode table keyed by liquid class AND pump class (US 5,983,997 picks fin geometry from the pump curve only); thin header only above 2 mm and below 5 mm (US 7,353,859 claims 0.5-2 mm); tree and interdigitated headers stay alternatives; hybrid narrowed to about 1 kPa or less with a 5 kPa fallback')],['Claim group','Verdict','Closest documents','Treatment'])
w('\n## 3. PN-4 (PPA-21) families\n')
rows=[]
for fid,title,*_ in FAM:
    v,a=ART4[fid]; tally(v)
    t='dependent feature of %s (crowded art)'%DEMOTE4[fid] if fid in DEMOTE4 else 'independent claim narrowed with a 4th part: %s'%NAR4[fid][0][0]
    rows.append((fid,title,v,arts(a),t))
table(rows,['Family','Title','Verdict','Closest documents','Treatment'])
w('\n## 4. PN-5 twin systems (split into PN-5A to PN-5D)\n')
rows=[]
for tw,sid,title,*_ in ITEMS:
    v,a=ART5[tw]; tally(v)
    rows.append((tw,'PN-5'+G[tw],title,v,arts(a),'independent claim narrowed with a 4th part: %s'%NAR5[tw][0][0]))
table(rows,['System','Draft','Title','Verdict','Closest documents','Treatment'])
w('\n## 5. PN-6 and PN-7 (new drafts; full tables in their own files)\n')
w('PN-6 (steam-riser retrofit, B1): overall NEAR; the open-ish part is the swing connection with feed interlock and the leak-up gate (table in the PN-6 draft and b1/DEEP-SCREEN-B1-PN6 of ). PN-7 (water-side retrofits): overall NEAR to CROWDED; claim-by-claim table, named ids and links in screen/DEEP-SCREEN-PN7-.md (27 patent documents and one product page opened this run).\n')
w('\n## 6. Totals\n')
w('Screened items: %d (PN-1/2 groups 11, PN-3 1, PN-4 16 families, PN-5 28 systems). Verdicts: %s. Every PN-4 and PN-5 claim now has a narrowing limitation; six PN-4 families became dependent features. No item is left UNSCREENED except PN-1 claim 22 and PN-2 20B-2A.\n'%(sum(cnt.values()),', '.join('%s %d'%(k,v) for k,v in sorted(cnt.items()))))
w('Honest limits: the screen read what free search returned (top few documents per idea); it does not prove novelty, does not check whether any patent is in force, and cannot see unpublished applications. A paid or counsel search should follow before nonprovisional drafting.\n')
open(R+'screen/PRIOR-ART-CLAIM-SCREEN-.md','w').write('\n'.join(L))
topdf(R+'screen/PRIOR-ART-CLAIM-SCREEN-.md',landscape=True,css_extra='td,th{font-size:7.2px}')
import json; json.dump(cnt,open(R+'screen/screen-stats.json','w'))
print(cnt)
