#!/usr/bin/env python3
import sys, os, re, json, glob, shutil, subprocess
sys.path.insert(0,'/workspace/legal/09-new-ideas/released-four-dec10')
from build_common import md_html, pdf, pages
B='/workspace/legal/09-new-ideas/'
R=json.load(open(B+'packet-B2-runs/dec11-sync/REBUILD-PAGES.json'))
SY=json.load(open(B+'packet-B2-runs/dec11-sync/SYNC-LOG.json'))['log']
NOW=subprocess.run(['date','+%a %b %-d, %Y, about %-I:%M %p'],capture_output=True,text=True).stdout.strip()+' PT (America/Los_Angeles)'
D={'PN9C':'packet-JX-PPA-039-PN-9C','p386':'ppa-386-lanes-draft','p383':'packet-383-hybrid-store','p384':'packet-384-desiccant-cooling','p382':'packet-382-interlocking-layers','p044':'packet-B2-gel-ring-lightgate','p045':'packet-B2-waste-energy-hubs','p046':'packet-B2-pipe-protection-sensing','p047':'packet-B2-gravity-uses','HY':'packet-B2-hyperid-gel-medium','CX':'packet-B2-unit-arrays-light-source','DC':'packet-B2-earth-sheltered-data-center','V':'packet-B2-vessel-gyro','T':'packet-B2-two-note-trumpet','C':'packet-B2-chaos-uses','F7':'packet-B2-anatomy-sensing','F8':'packet-B2-see-through-relay'}
NUMFIX={'V':'reference numerals shifted by 11000 to 11100-11299 (spec and drawings); docket JX-PPA-B2V to JX-PPA-051','T':'reference numerals shifted by 11000 to 11300-11399; docket JX-PPA-B2T to JX-PPA-052','C':'reference numerals shifted by 11000 to 11400-11499 (placements 11470-11497); docket JX-PPA-B2C to JX-PPA-053','F7':'reference numerals shifted by 1400 to 11500-11799; docket JX-PPA-B2F7 to JX-PPA-054','F8':'reference numerals shifted by 1400 to 11800-12099; docket JX-PPA-B2F8 to JX-PPA-055','p386':'declared numeral range corrected to 9500-9613 (9613 was used, declared range ended at 9612)'}
LOG={}
for k,d in D.items():
    P=B+d+'/'; r=R[k]; notes=[]
    card={'PN9C':'PN-9C-filing-card.md'}.get(k,'FILING-CARD.md'); t=open(P+card).read(); t0=t
    t=re.sub(r'Specification PDF: \*\*\d+ pages\*\*', 'Specification PDF: **%d pages**'%r['spec_pages'], t)
    t=re.sub(r'Drawings PDF: \*\*\d+ sheets\*\*', 'Drawings PDF: **%d sheets**'%r['drawing_sheets'], t)
    t=re.sub(r'Size-fee count: \*\*\d+ sheets\*\*', 'Size-fee count: **%d sheets**'%r['total'], t)
    upd='\n\n**Dec 11, 2026 sync (%s):** specification rebuilt with the Dec 10-11 run results%s%s. Specification %d pages, drawings %d sheets, total %d sheets, under 100, so no size fee; fee with micro certification $65.00 (code 3005). Claims are unchanged rough placeholders (%d), not reviewed or polished. Nothing filed, signed, uploaded or paid.\n' % (NOW, (', chaotic-path placements '+', '.join(SY[k]['picks'])) if SY[k]['picks'] and k!='C' else (', the 28 chaotic-path placements of Dec 10 (Dec 10 chaos draft folded in)' if k=='C' else ''), ('; '+NUMFIX[k]) if k in NUMFIX else '', r['spec_pages'], r['drawing_sheets'], r['total'], r['claims'])
    if k=='PN9C':
        t=t.replace('PN-9C-specification-v4-dec10.pdf','PN-9C-specification-v5-dec11.pdf'); upd=upd.replace('specification rebuilt','specification rebuilt as v5 (PN-9C-specification-v5-dec11.pdf; v4 moved to superseded-v4/)')
    if k=='p386':
        upd=upd.replace('specification rebuilt','specification rebuilt as v8 (JX-PPA-040-specification-v8-dec11.pdf; v7 kept beside it; review copy JX-PPA-040-REVIEW-COMBINED-v8-dec11.pdf)')
    lines=t.split('\n'); i=next(j for j,l in enumerate(lines) if l.startswith('# '))
    lines.insert(i+1, upd.rstrip('\n')); t='\n'.join(lines)
    open(P+card,'w').write(t)
    ch=P+'src/'+('FILING-CARD-v8-dec11.html' if k=='p386' else card[:-3]+'.html')
    md_html(t, card[:-3], ch); pdf(ch, P+card[:-3]+'.pdf')
    # README
    rd=P+'README.md'; t=open(rd).read()
    t=t.replace('PN-9C-specification-v4-dec10.pdf','PN-9C-specification-v5-dec11.pdf') if k=='PN9C' else t
    t=t.rstrip('\n')+'\n\n## Dec 11, 2026 sync (%s)\n- Backup of every file before this sync: backups/pre-dec11-delta-chaos-sync/ (earlier backups untouched).\n- Specification: Dec 10-11 run results added (section %s)%s%s; exact labelled numbers, nothing rounded from its source.\n- %s\n- Prior-art file synced with the updated specification (every row labelled OPENED / INTERNAL / LISTING; USPTO links re-retrieved Dec 11).\n- PDFs rebuilt: specification %d pages, drawings %d sheets (total %d, under 100). Claims unchanged rough placeholders (%d). PTO-SB-15A-blank-unsigned.pdf untouched.\n- Scripts: ../packet-B2-runs/dec11-sync/ (sync_deltas_chaos.py, renumber.py, prior_art_sync.py, rebuild.py).\n' % (NOW, SY[k]['sections'][0], (' and chaotic-path placements %s (section %s)'%(', '.join(SY[k]['picks']), SY[k]['sections'][1])) if SY[k]['picks'] and k!='C' else '', ' plus the Dec 10 chaos draft with all 28 placements (sections 6.10, 6.11)' if k=='C' else '', NUMFIX.get(k,'No numeral collision in this packet; numerals unchanged.'), r['spec_pages'], r['drawing_sheets'], r['total'], r['claims'])
    if '../packet-B2-runs' in t and d.startswith('ppa-386'): t=t.replace('../packet-B2-runs/dec11-sync/','/workspace/legal/09-new-ideas/packet-B2-runs/dec11-sync/')
    open(rd,'w').write(t)
    LOG[k]=dict(card=card, card_changed=(t0!=open(P+card).read()))
# PN-9C supersede v4
P=B+'packet-JX-PPA-039-PN-9C/'; os.makedirs(P+'superseded-v4',exist_ok=True)
for f in ['PN-9C-specification-v4-dec10.pdf','src/PN-9C-spec-v4-dec10.md','src/PN-9C-specification-v4-dec10.html']:
    if os.path.exists(P+f): shutil.move(P+f, P+'superseded-v4/'+os.path.basename(f))
# 386 combined review v8
P=B+'ppa-386-lanes-draft/'
subprocess.run(['pdfunite',P+'CLAIM-REVIEW.pdf',P+'JX-PPA-040-specification-v8-dec11.pdf',P+'JX-PPA-040-drawings-v5-dec10.pdf',P+'JX-PPA-040-REVIEW-COMBINED-v8-dec11.pdf'],check=True)
LOG['p386_combined_pages']=pages(P+'JX-PPA-040-REVIEW-COMBINED-v8-dec11.pdf')
print(json.dumps(LOG))
