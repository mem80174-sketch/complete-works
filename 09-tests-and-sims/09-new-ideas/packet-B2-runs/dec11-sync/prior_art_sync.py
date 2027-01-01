#!/usr/bin/env python3
# Dec 11, 2026 prior-art sync for the 17 built Batch 2 / 2b packets. Re-confirms every USPTO link (PDF retrieved Dec 11), labels every row OPENED / INTERNAL / LISTING, and adds rows for subject matter added to the specs on Dec 11.
import re, json, subprocess
B='/workspace/legal/09-new-ideas/'
US=json.load(open(B+'packet-B2-runs/dec11-sync/uspto_status.json'))
NOW=subprocess.run(['date','+%a %b %-d, %Y, %-I:%M %p'],capture_output=True,text=True).stdout.strip+' PT (America/Los_Angeles)'
PA={'C':'packet-B2-chaos-uses/PRIOR-ART-CHECK.md','p384':'packet-384-desiccant-cooling/PRIOR-ART-CHECK.md','V':'packet-B2-vessel-gyro/PRIOR-ART-CHECK.md','F8':'packet-B2-see-through-relay/PRIOR-ART-CHECK.md','p044':'packet-B2-gel-ring-lightgate/PRIOR-ART-CHECK.md','p382':'packet-382-interlocking-layers/PRIOR-ART-CHECK.md','p046':'packet-B2-pipe-protection-sensing/PRIOR-ART-CHECK.md','HY':'packet-B2-hyperid-gel-medium/PRIOR-ART-CHECK.md','T':'packet-B2-two-note-trumpet/PRIOR-ART-CHECK.md','F7':'packet-B2-anatomy-sensing/PRIOR-ART-CHECK.md','p383':'packet-383-hybrid-store/PRIOR-ART-CHECK.md','p045':'packet-B2-waste-energy-hubs/PRIOR-ART-CHECK.md','PN9C':'packet-JX-PPA-039-PN-9C/PN-9C-prior-art-check.md','p047':'packet-B2-gravity-uses/PRIOR-ART-CHECK.md','p386':'ppa-386-lanes-draft/PRIOR-ART-CHECK-JX-PPA-040.md','CX':'packet-B2-unit-arrays-light-source/PRIOR-ART-CHECK.md','DC':'packet-B2-earth-sheltered-data-center/PRIOR-ART-CHECK.md'}
SPECNAME={'p386':'PPA-386-spec-v8-dec11.md','PN9C':'PN-9C-spec-v5-dec11.md'}
SYNC=json.load(open(B+'packet-B2-runs/dec11-sync/SYNC-LOG.json'))['log']
NEW={
'p383':[('US 9,452,683 (Ford, traction battery thermal plate with longitudinal channel configuration)','https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/9452683','OPENED (PDF retrieved Dec 11; existence confirmed; content from the search listing)','battery cold plates with shaped coolant channels','alternating-turn coolant channels inside interlocking hex store layers (placement CH1-P02)'),
        ('Mahamud and Park, J. Power Sources 196:5685 (2011), reciprocating air flow for Li-ion battery thermal management','https://doi.org/10.1016/j.jpowsour.2011.02.076','LISTING (search listing; not opened)','reversing the cooling flow direction in a battery pack evens cell temperature','reversal is known for packs; the placement in the interlocking hex layers with the run-set mode selector is what is added'),
        ('US 5,311,932 (chaotic mixing in coiled tubes with rotated coil axes)','https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/5311932','OPENED (PDF retrieved Dec 11; existence confirmed; content from the search listing)','chaotic advection by successive rotated sections raises in-tube heat transfer','general principle; cited only')],
'p384':[('US 5,351,497 (low-flow internally cooled liquid-desiccant absorber)','https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/5351497','OPENED (PDF retrieved Dec 11; existence confirmed; content from the search listing)','internally cooled liquid-desiccant contactor','closes the Dec 10 gap "internally cooled contactors are known (not itemized)"; the cooled contactor of claim 1 is known, so value sits in the dependents'),
        ('WO 2013/094206 (heat and mass exchanger for liquid desiccant air conditioners)','https://patentscope.wipo.int/search/en/WO2013094206','LISTING (search listing; not opened)','plate heat and mass exchanger for liquid desiccant','background'),
        ('Static-mixer chaotic advection literature (for example "On chaotic advection in a static mixer")','search listing','LISTING','chaotic mixing of liquids in static mixers is known','chaotic mixing of the salt liquid (placement CH5-P28) is cited as public method only'),
        ('US 5,311,932 (chaotic mixing in coiled tubes)','https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/5311932','OPENED (PDF retrieved Dec 11; existence confirmed; content from the search listing)','alternating-section chaotic advection for heat transfer','alternating cooling channels behind the contactor face (placement CH1-P03) apply this public principle in the contactor')],
'p386':[('Stroock et al., Science 295:647 (2002), chaotic mixer for microchannels (staggered herringbone)','https://doi.org/10.1126/science.1066238','LISTING (search listing; not opened)','alternating groove patterns reverse transverse flow each half cycle and give chaotic stretching at low Reynolds number','alternating-turn sections inside the wide and thin lanes, with the shaper still setting width (placement CH1-P04)'),
        ('US 5,311,932 (chaotic mixing in coiled tubes)','https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/5311932','OPENED (PDF retrieved Dec 11; existence confirmed; content from the search listing)','chaotic advection by rotated sections','cited only')],
'PN9C':[('Chen and Cheng, Int. J. Heat Mass Transfer 45:2643 (2002), fractal tree-like microchannel nets','https://doi.org/10.1016/s0017-9310(02)00013-3','LISTING (search listing; not opened)','branching tree channel nets lower pressure drop and raise heat transfer against parallel channels','tree-vein and alternating-turn channels in the warm-side loop and jacket (placement CH1-P01)'),
        ('US 5,311,932 (chaotic mixing in coiled tubes)','https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/5311932','OPENED (PDF retrieved Dec 11; existence confirmed; content from the search listing)','chaotic advection for in-tube heat transfer','cited only'),
        ('Calcia-stabilised zirconia conductivity (for example White Rose eprint 171100, J. Eur. Ceram. Soc. 2020)','https://eprints.whiterose.ac.uk/id/eprint/171100/','LISTING (search listing; not opened)','CSZ is a known oxide-ion conductor; a search summary gave about 3e-3 to 1e-2 S/cm at 1000 C, below the 0.055 S/cm used in the Dec 10 run','leftover to watch: recheck the CSZ conductivity against a primary table before the CSZ option number is relied on; CSZ itself is a known material and is an option only')],
'p382':[],
}
NOTE382='No subject matter was added to this specification on Dec 11 beyond analysis of the structure already described (tab bending, square grid against hex comb off-axis, furnace-rate wording, a mechanism sentence). Those are numbers about the existing lamella locks and routes, so no new search terms arise. The Fong and Glover spacing values remain unread (paywall).'
def status(link, line=''):
    low=line.lower
    cells=[c.strip for c in line.split('|')]
    own=[c for c in cells if re.match(r'^(OPENED|LISTING|READ)\b', c)]
    if own: return own[0].split(' (')[0]+' (as labelled in this file: '+own[0]+')'
    line=re.sub(r'(?<![/\w])downloadPdf/(\d+)', r'https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/\1', line)
    if re.search(r'\b(opened|read)\b', line, re.I) and 'not opened' not in low and 'not read' not in low:
        us=re.findall(r'https://image-ppubs\.uspto\.gov/dirsearch-public/print/downloadPdf/\d+', line)
        return 'OPENED (marked opened or read in the Dec 10-11 file'+('; USPTO PDF re-retrieved Dec 11' if us and all(US.get(u)==200 for u in us) else '')+')'
    if 'image-ppubs.uspto.gov' in line: link=line
    if 'the' in low or link.strip.lower=='internal': return 'INTERNAL (inventor\'s own filed text)'
    if 'image-ppubs.uspto.gov' in link:
        us=[u for u in re.findall(r'https://image-ppubs\.uspto\.gov/dirsearch-public/print/downloadPdf/\d+', link)]
        ok=all(US.get(u)==200 for u in us)
        return 'OPENED (USPTO PDF retrieved Dec 10 and again Dec 11; existence confirmed; content as summarized Dec 10)' if ok else 'CHECK (PDF did not return Dec 11)'
    if link.strip.lower in ('internal',): return 'INTERNAL (inventor\'s own filed text)'
    return 'LISTING (citation from a search listing or secondary page; not re-opened Dec 11)'
OUT={}
for k,f in PA.items:
    t=open(B+f).read
    if '\n## Dec 11, 2026 sync' in t: t=t[:t.index('\n## Dec 11, 2026 sync')]+'\n'
    rows=[]
    for line in t.split('\n'):
        m=re.match(r'^\|\s*(\d+[a-z]?)\s*\|\s*([^|]*)\|\s*([^|]*)\|', line)
        if m: rows.append((m.group(1), m.group(2).strip[:90], status(m.group(3), line)))
    if k=='PN9C':
        rows=[(n,r,(s if not n in ('9','10','11','12') else s+'; row carried from the Dec 1 check, not reopened on Dec 10')) for n,r,s in rows]
    sec=['','## Dec 11, 2026 sync with the updated specification ('+NOW+')','',
         'This section brings this prior-art file in step with the specification rebuilt on Dec 11, 2026 (%s). Added to the specification: %s. Generic topic words only; no claim text was searched; not a legal opinion or a full search. Status labels: OPENED = the document itself was retrieved; INTERNAL = filed text; LISTING = known only from a search listing or a secondary page.' % (SPECNAME.get(k,'same file name'), 'sections '+', '.join(SYNC[k]['sections'])+' (Dec 10-11 run results'+(', chaotic-path placements '+', '.join(SYNC[k]['picks']) if SYNC[k]['picks'] and k!='C' else (', the 28 chaotic-path placements of Dec 10' if k=='C' else ''))+')'),'',
         '### Status of every row above','','| Row | Reference | Status |','|---|---|---|']
    sec+=['| %s | %s | %s |'%(n,r.replace('|','/'),s) for n,r,s in rows]
    new=NEW.get(k)
    if new:
        sec+=['','### Rows added Dec 11 for subject matter added Dec 11','','| # | Reference | Link | Status | What it shows | What this application adds |','|---|---|---|---|---|---|']
        start=len(rows)+1
        for i,(r,l,s,w,a) in enumerate(new): sec.append('| D11-%d | %s | %s | %s | %s | %s |'%(i+1,r,l,s,w,a))
        sec+=['','Strength (honest): alternating, chaotic and tree-like channels and mixing are public in general (rows above). What may stay the is each placement inside the host and its combination with the host\'s own parts, made by public methods; this does not change the strength statement above for the host itself.']
    elif k=='p382':
        sec+=['',NOTE382]
    else:
        extra=''
        if SYNC[k]['picks'] or k=='C':
            extra=' The chaotic-path placements added are public principles (alternating-section chaotic advection, for example US 5,311,932, PDF retrieved Dec 11; tree-like channel nets; bistable harvesters; meander paths) placed in this host; they are cited as public methods only and the search for the host is unchanged.'
        sec+=['','Dec 11 additions are run results (numbers about the parts already described)'+(' plus chaotic-path placements' if (SYNC[k]['picks'] or k=='C') else '')+'. No new host subject matter was added, so the rows above still cover the search topics.'+extra]
    t=t.rstrip('\n')+'\n'+'\n'.join(sec)+'\n'
    open(B+f,'w').write(t); OUT[k]=dict(rows=len(rows), opened=sum(1 for r in rows if r[2].startswith('OPENED')), internal=sum(1 for r in rows if r[2].startswith('INTERNAL')), listing=sum(1 for r in rows if r[2].startswith('LISTING')), check=sum(1 for r in rows if r[2].startswith('CHECK')), added=len(new or []))
json.dump(OUT, open(B+'packet-B2-runs/dec11-sync/PRIOR-ART-SYNC.json','w'), indent=1)
print(NOW); print(json.dumps(OUT))
