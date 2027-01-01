import json,re,collections,csv
import gen,merge,bundle_d,entries as EN
from docs2 import md2pdf,TODAY,FEEURL,APPROVAL,S
ROOT='/workspace/legal/09-new-ideas/chain-coverage-'
FP=json.load(open('final_packets.json'))
R=list(csv.DictReader(open(f'{ROOT}/CHAIN-LEDGER-.csv')))
def cat(b):
    if '§9' in b: return 'placed in a packet'
    if b.startswith('duplicate'): return 'duplicate (already covered)'
    return re.sub(r' —.*| \(.*','',b) or '(none)'
VG=[x for x in R if x['kind']=='VERSION' and x['filed_status']=='GAP']
vc=collections.Counter(cat(x['bundle']) for x in VG)
order=['A','BC','D','X1','X2']
tot=sum(FP[k]['total'] for k in order); fee=sum(FP[k]['fee'] for k in order)
# ledger header note
md=open(f'{ROOT}/CHAIN-LEDGER-.md').read
note=f'> **Update / ({TODAY}):** packets are now PN-8A, PN-8BC, PN-8D, PN-8E1, PN-8E2 (PN-8B and PN-8C superseded, kept in packets/superseded-). All 752 version gaps placed or logged with a reason. **All claims of PN-8A, PN-8BC and PN-8D APPROVED via chat:** {APPROVAL[0]} ({APPROVAL[1]}). Approval is taken in chat, not by ticking boxes.\n\n'
if 'Update ' not in md:
    i=md.index('\n')+1; open(f'{ROOT}/CHAIN-LEDGER-.md','w').write(md[:i]+'\n'+note+md[i:])
# GAP LIST
g=[f'# GAP-LIST — chain coverage (updated )\n\n{TODAY}. Every gap and where it now goes. Nothing filed, sent or paid. Claims in PN-8A, PN-8BC, PN-8D approved via chat ({APPROVAL[1]}).\n',
'## Remaining gaps after these five packets are filed\n',
'- **None** in the item rows except #320 (HOLD) and the sealed items (kept out on purpose).',
f'- **Versions:** {vc.get("VERIFY",0)} held for verification (the words not found in the words index): '+', '.join(x['id'] for x in VG if x['bundle'].startswith('VERIFY'))+'.',
'- Everything else is either in a packet, already covered by a filed row (duplicate), a public part the owner combines but does not own alone, a process note, sealed, or on HOLD (lists below).\n',
'## Item rows\n','| Item | Status before | Goes in |','|---|---|---|']
for x in R:
    if x['kind'] in('ROW','CHAIN-LINK') and x['filed_status'] in('GAP','GENERAL'):
        g.append(f"| {x['id'].replace('INV','#').lstrip('#0') if x['kind']=='ROW' else x['id']} {x['plain_name'][:90].replace('|','/')} | {x['filed_status']} | {x['bundle'] or 'kept out (policy/security/not a product)'} |")
g+=['\n## Version gaps (752) — where each went\n','| Where | Count |','|---|---|']+[f'| {k} | {v} |' for k,v in vc.most_common]
g+=['\n| ID | Version | Where |','|---|---|---|']+[f"| {x['id']} | {x['plain_name'][:100].replace('|','/')} | {x['bundle']} |" for x in VG]
open(f'{ROOT}/GAP-LIST-.md','w').write('\n'.join(g)); md2pdf(f'{ROOT}/GAP-LIST-.md')
# BUNDLING PLAN
p=[f'# BUNDLING PLAN (updated )\n\n{TODAY}. project chose all three filings (). Adding the 556 chain versions and adopted picks with parts, assembly and drawings put PN-8A and PN-8BC over 100 sheets, so the overflow goes into two companion packets — the cheapest way. **Nothing filed, sent or paid.**\n',
f'Fees checked live: {FEEURL} (effective Jan 19, 2025, last revised Nov 1, 2026): provisional filing fee code 3005 **$65 micro**; size fee code 3085 **$90 micro per extra 50 sheets over 100**.\n',
'| Packet | Docket | Contents | Spec pages | Drawing sheets | Total sheets | Micro fee | Claims |','|---|---|---|---|---|---|---|---|']
desc={'A':'chain links K1–K7 + 38 gap rows (rack, path, signal, compute) + 12 versions','BC':'29 gap rows (energy, buildings, vehicle, materials, field platforms) + 101 versions','D':'60 rows filed only in general wording, written out specifically','X1':'276 chain versions and adopted picks (companion)','X2':'167 chain versions and adopted picks (companion)'}
for k in order:
    f=FP[k]; p.append(f"| {f['code']} | {f['docket']} | {desc[k]} | {f['spec']} | {f['draw']} | {f['total']} | ${f['fee']} | {f['claims']}{' (approved via chat)' if f['claims'] else ''} |")
p.append(f"| **Total** | | | | | **{tot}** | **${fee}** | |")
p+=['\n## Why five filings and not three',
'| Option | Filings | Micro total |','|---|---|---|',
f'| **Chosen: five filings, each ≤ 100 sheets** | 5 | **${fee}** |',
'| Three filings with everything inside (PN-8A ≈ 159 sheets, PN-8BC ≈ 204, PN-8D 95) | 3 | $65+$180 + $65+$270 + $65 = $645 |',
f'| One omnibus ({tot} sheets) | 1 | $65 + {-(-(tot-100)//50)} × $90 = ${65+90*(-(-(tot-100)//50))} |',
'\nA separate $65 filing is always cheaper than a $90 size-fee block, so each packet is filled to just under 100 sheets.',
'\n## Before filing',
'- PN-8BC (and the space/qubit entries listed in each README): export check first — HelioMesh #322, #323, #365, #369, #375; trapped-ion #341 is in PN-8A.',
'- **#321 water tunnel: URGENT** — US bar date Sep 29, 2027 (v1 public on X Sep 29, 2026). Water-plan v1 versions in PN-8E1/PN-8E2 carry the same date.',
'- #320 hurricane stoppers and storm-family versions: HOLD. Sealed, military, nuclear and PN-5: out.',
'- PN-8B and PN-8C are superseded drafts (packets/superseded-) — do not file.']
open(f'{ROOT}/BUNDLING-PLAN-.md','w').write('\n'.join(p)); md2pdf(f'{ROOT}/BUNDLING-PLAN-.md')
# SEALED list append
s=open(f'{ROOT}/SEALED-LIST-.md').read
s=re.split(r'\n## Update ',s)[0]+'\n## Update  — also kept out (names / IDs only)\n\n'+'\n'.join(f'- {i}: {why}' for i,k,why,_ in EN.LOG if k in('SEALED','HOLD'))+'\n'
open(f'{ROOT}/SEALED-LIST-.md','w').write(s)
# FUTURE LOG append
f=open(f'{ROOT}/FUTURE-LOG-RULES-.md').read
f=re.split(r'\n## 7\. ',f)[0]+f'''
## 7. Approval is taken in chat
project approves claims in chat, not by ticking boxes ({APPROVAL[0]}, {APPROVAL[1]}). Every claim-review sheet records the chat words, date and time, and marks each claim APPROVED / CHANGED / DROPPED (via chat). Log the approval in the ledger "bundle" column.

## 8. Picks and versions go in with their source
Every adopted pick and chain version goes into the next packet with: numeral, host it fits, tier (lesser tiers kept), assembly step, the words with tid and date, the test or sim that chose it, a family prior-art reference fetched by general-term search, and a group figure. If the words can't be found in the words index, mark it VERIFY and hold it — never fill in words.

## 9. Sheet budget
Fill each packet to just under 100 sheets and open a companion packet for the rest ($65 per filing is cheaper than $90 per extra 50 sheets). Next free docket after this run: JX-PPA-036.
'''
open(f'{ROOT}/FUTURE-LOG-RULES-.md','w').write(f)
# README top
rd=open(f'{ROOT}/README-.md').read
rd=re.split(r'\n## Update ',rd)[0]+f'''
## Update  / 
- Packets now: {', '.join(FP[k]['code']+' ('+FP[k]['docket']+', '+str(FP[k]['total'])+' sheets, $'+str(FP[k]['fee'])+')' for k in order)} — total {tot} sheets, **${fee} micro**.
- PN-8B and PN-8C superseded (kept in packets/superseded-).
- Version gaps (752): '''+', '.join(f'{k} {v}' for k,v in vc.most_common)+f'''.
- Claims of PN-8A (12) and PN-8BC (16) **APPROVED via chat** ({APPROVAL[1]}); PN-8D, PN-8E1, PN-8E2 have no claims.
'''
open(f'{ROOT}/README-.md','w').write(rd)
print(vc,tot,fee)
