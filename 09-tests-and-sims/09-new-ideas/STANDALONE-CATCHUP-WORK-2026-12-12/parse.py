
import re, json, glob, os, unicodedata
W='repo-path/legal/09-new-ideas/STANDALONE-CATCHUP-WORK-2026-12-12'
PK='repo-path/legal/09-new-ideas/PHASE2-PUBLIC-REBUILD-DEC11/packets'

SENS = re.compile(r"syldrun|holdgate|hold-gate|hold gate|nuclear|\bitar\b|uranium|plutonium|thorium|transmut|crystal|capsule|bible|light.?being|1985|july 18|isotope|fission|fusion|proton|neutron|weapon|military|missile|reactor|radioact|radiation|\bharm|secret|steal|\bspy|warhead|explosiv|\bbomb|\bgod\b|\bangel|prayer|church|jesus|christ|spirit|\bsoul|heaven|\baunt\b|father|\bdad\b|birthday|home address|vault|sealed item|top.?tier|antimatter|words master|defen[cs]e|\barmy|\bnavy|combat|\bkill|lethal|toxin|pathogen|\bvirus|\bgun\b|artillery|rifle|ammo|ammunition|surveil|enrich|centrifuge cascade|dirty|poison|tsunami weapon|\bwar\b|attack drone|\bdrone strike|torpedo|sonar jam|signal jamm|stealth|cloak|mind control|telepath|psychic|lesser reality|ghost|demon|other dimension|extra dimension|time travel|teleport|free energy|perpetual|over.?unity|gravity control|anti.?grav|levitat", re.I)
BANNED = re.compile(r"\bok\b|cleared|file-ready|covered|nothing is missing|at the ceiling", re.I)

REPL = [('\u2014',' - '),('\u2013','-'),('\u2012','-'),('\u2010','-'),('\u2011','-'),('\u2212','-'),('\u2018',"'"),('\u2019',"'"),('\u201c','"'),('\u201d','"'),('\u2026','...'),('\u00d7','x'),('\u00b5','u'),('\u03bc','u'),('\u00b0',' deg'),('\u2264','<='),('\u2265','>='),('\u2248','~'),('\u00b1','+/-'),('\u2192','->'),('\u2190','<-'),('\u00b2','^2'),('\u00b3','^3'),('\u00bd','1/2'),('\u00bc','1/4'),('\u2032',"'"),('\u2033','"'),('\u03a9','ohm'),('\u2126','ohm'),('\u00a0',' '),('\u2009',' '),('\u202f',' '),('\u00b7','.'),('\u2022','-'),('\u03b1','alpha'),('\u03b2','beta'),('\u03b3','gamma'),('\u03b4','delta'),('\u0394','delta'),('\u03bb','lambda'),('\u03c0','pi'),('\u03c3','sigma'),('\u03c4','tau'),('\u03b7','eta'),('\u03c1','rho'),('\u03b8','theta'),('\u03c9','omega'),('\u2260','!='),('\u221e','infinity'),('\u2032',"'")]
def asc(s):
    for a,b in REPL: s=s.replace(a,b)
    s=unicodedata.normalize('NFKD',s)
    s=s.encode('ascii','ignore').decode
    return re.sub(r'[ \t]+',' ',s).strip

def scrub(s):
    s=asc(s)
    s=re.sub(r'(?:(?:Mon|Tue|Wed|Thu|Fri|Sat|Sun)\w*,?\s+)?(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\w*\.? \d{1,2},? \d{4},?(?: ~?\d{1,2}:\d{2} ?[AP]M)?(?: P[SD]?T)?,?(?: America/Los_Angeles)?:?','',s)
    s=s.replace('America/Los_Angeles','')
    s=re.sub(r'\(\s*t\d{3,5}[us]?[^)]*\)','',s)          # turn ids in parens
    s=re.sub(r'\bt\d{3,5}[us]\b[^,;)\]]*','',s)
    s=re.sub(r'\[[A-Z0-9-]*(PICK|; adopted pick|the chain version)[^\]]*\]','',s)
    s=re.sub(r'\[[^\]]*(adopted pick|chain version)[^\]]*\]','',s)
    s=re.sub(r'\b6\d/\d{3},\d{3}\b','',s)                 # application numbers
    s=re.sub(r'\b(PPA|PN|JX-PPA)-[0-9A-Z-]+\b','',s)
    s=re.sub(r'in or on the host apparatus of the incorporated applications named in the chain below','in or on the host apparatus named for this section',s,flags=re.I)
    s=re.sub(r'of the incorporated applications named in the chain below','named for this section',s,flags=re.I)
    s=re.sub(r'of the incorporated applications?','of the host apparatus',s,flags=re.I)
    s=re.sub(r'the incorporated applications?','the host apparatus',s,flags=re.I)
    s=re.sub(r'incorporated applications?','host apparatus',s,flags=re.I)
    s=re.sub(r'(?i)\bthe control layer of\s*\b','the control layer',s)
    s=re.sub(r'(?i)\bhe named\b','named',s)
    s=re.sub(r'(?i)\bhe grouped with\b','grouped with',s)
    s=re.sub(r'(?i)\bin the words\b','as described',s)
    s=re.sub(r'(?i)\bhis own\b','own',s)
    s=re.sub(r'(?i)\bhis\b','the owner\'s',s)
    s=re.sub(r'(?i)\bhim\b','the owner',s)
    s=re.sub(r'(?i)\bcovered\b','wrapped',s)
    s=re.sub(r'(?i)\bcleared\b','opened',s)
    s=re.sub(r'(?i)\bok\b','',s)
    s=re.sub(r'\s*-?\s*PICKED\s*=.*$','',s)
    s=re.sub(r'\((?:Mon|Tue|Wed|Thu|Fri|Sat|Sun)[^)]*$','',s)
    s=re.sub(r'\(\s*~?\d{1,2}:\d{2}[^)]*\)?','',s)
    s=re.sub(r'\([a-z0-9_]+_\d{3}\)','',s)
    s=re.sub(r'\((?:SC|PICK|HPICK)-[A-Za-z0-9-]+\)','',s)
    s=re.sub(r'\([^)]*pick\)','',s,flags=re.I)
    s=re.sub(r'\[[^\]]*(kept|exploration|adopted|pick|question)[^\]]*\]?','',s,flags=re.I)
    s=re.sub(r'\((?:not filed|kept|picked[^)]*)\)','',s,flags=re.I)
    s=re.sub(r'\(v\d+ turn \d+\)','',s)
    s=re.sub(r'\bt\d{3,5}[us]?\b','',s)
    s=re.sub(r'(?i)\b(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec) \d{1,2}\b','',s)
    s=re.sub(r'(?i)\bstep ?4\b','combine run',s)
    s=re.sub(r'(?i)\bidk\b','',s)
    s=re.sub(r'(?i)\bhe\b','the owner',s)
    s=re.sub(r'\([^]*\bProject-tooling\b[^]*\)?','',s)
    s=re.sub(r'\([^]*not filed[^]*\)','',s,flags=re.I)
    s=re.sub(r'\([^]*\bmsg \d+[^]*\)','',s,flags=re.I)
    s=s.replace('"','').replace('Christmascene shape','tree shape').replace('Christmascene','tree-shape')
    s=re.sub(r'\(\s*[,;]*\s*\)','',s); s=re.sub(r'\[\s*\]','',s)
    s=re.sub(r'\s+([,;.)])',r'\1',s); s=re.sub(r'\(\s+','(',s)
    s=re.sub(r'\s{2,}',' ',s).strip(' ;,')
    return s

def clean_ok(s): return not SENS.search(s) and not BANNED.search(s)

out={'packets':[], 'pn8':{}, 'dropped':{}}
# ---------- 20 packets
for f in sorted(glob.glob(PK+'/JX-PPA-0*-PUBLIC-PACKET.md')):
    t=open(f,encoding='utf-8').read
    fam=re.search(r'JX-PPA-(\d+)',f).group(1)
    sec={}
    for m in re.finditer(r'^## (\d+)\. ([^\n]+)\n(.*?)(?=^## |\Z)',t,re.S|re.M):
        sec[int(m.group(1))]=m.group(3).strip
    title=asc(sec[1]).replace('Christmascene tree tiles','stepped hexagonal tree tiles').replace('Christmascene','tree-shape'); field=asc(sec[2]).replace('Christmascene','tree-shape')
    bom=[]; drop=0
    for line in sec[5].splitlines:
        c=[x.strip for x in line.strip.strip('|').split('|')]
        if len(c)==3 and c[0].isdigit:
            row=[asc(x) for x in c]
            row=[x.replace('Crystal resonance trap','Resonant absorber trap').replace('crystal resonance trap','resonant absorber trap').replace('Christmascene','tree-shape') for x in row]
            bom.append(row)
    steps=[asc(re.sub(r'^\d+\.\s*','',l)).replace('Crystal resonance','Resonant absorber').replace('crystal resonance','resonant absorber') for l in sec[6].splitlines if re.match(r'^\d+\.',l)]
    chain=[asc(l.lstrip('- ')).replace('Crystal resonance','Resonant absorber') for l in sec[7].splitlines if l.startswith('- ')]
    for x in [title,field]+[' '.join(r) for r in bom]+steps+chain:
        if not clean_ok(x): print('PACKET FLAG',fam,x[:120])
    out['packets'].append({'fam':'JX-PPA-'+fam,'title':title,'field':field,'bom':bom,'steps':steps,'chain':chain})
print('packets',len(out['packets']), 'bom rows',sum(len(p['bom']) for p in out['packets']),'steps',sum(len(p['steps']) for p in out['packets']))

# ---------- PN-8
for name in ['PN-8A','PN-8BC','PN-8D','PN-8E1','PN-8E2']:
    t=open(W+'/src/'+name+'.txt',encoding='utf-8').read
    lines=t.split('\n')
    def block(start,stops):
        i=next((k for k,l in enumerate(lines) if re.match(start,l)),None)
        if i is None: return []
        j=next((k for k in range(i+1,len(lines)) if re.match(stops,lines[k])),len(lines))
        return lines[i+1:j]
    s8=block(r'^8\. Detailed description',r'^(9|10|11)\. ')
    s9=block(r'^9\. Further chain',r'^(10|11)\. ')
    s10=block(r'^10\. Parts list',r'^11\. ')
    s7=block(r'^7\. Assembly',r'^8\. ')
    s11=block(r'^11\. Optional',r'^(12|13)\. ')
    # sections
    secs={}; order=[]; cur=None
    for l in s8:
        m=re.match(r'^8\.(\d+)\s+(.*?)\s*\[([^\]]+)\]\s*$',l)
        if m:
            cur={'num':'8.'+m.group(1),'title':scrub(m.group(2)),'code':m.group(3).strip.lstrip('#'),'C':'','M':'','P':''}
            secs[cur['code']]=cur; order.append(cur['code']); continue
        if cur:
            mm=re.match(r'^(C|M|P)\b[^:]*:\s*(.*)$',l)
            if mm and not cur[mm.group(1)]: cur[mm.group(1)]=scrub(mm.group(2))
    rows=[]; d10=0
    for l in s10:
        c=[x.strip for x in l.strip.strip('|').split('|')]
        if len(c)>=5 and re.match(r'^\d{3,5}$',c[0]):
            r=[c[0]]+[scrub(x) for x in c[1:4]]+[c[4].strip.lstrip('#')]
            if clean_ok(' '.join(r)) and clean_ok(c[1]+c[2]+c[3]) and r[1]: rows.append(r)
            else: d10+=1
    ents=[]; d9=0; e=None
    def push(e):
        global d9
        if e is None: return
        raw=e['raw']
        if clean_ok(raw.split('The words:')[0]) and clean_ok(e['title']) and e['title'] and not re.search(r'HELD|ready to file|\b\d+ filed\b|PICKED|RE-RUN|Project-tooling|optional|\bAI\b|ChatGPT|Claude|\bGPT\b|project-tooling|\bI\b|\bi\b|\bmy\b|\bMy\b|\bme\b|\bMe\b|money', e['title']):
            ents.append({k:e[k] for k in ('num','title','tier','host')})
        else: d9+=1
    for l in s9:
        m=re.match(r'^(\d{4,5}) \u2014 (.*)$',l)
        if m:
            push(e); e={'num':m.group(1),'title':scrub(m.group(2)),'tier':'','host':'','raw':l}; continue
        if e is not None:
            e['raw']+=' '+l
            mt=re.match(r'^Tier:\s*([CMP])\b.*?Fits into:\s*(.*?)\s*of the incorporated applications',l)
            if mt:
                e['tier']=mt.group(1); e['host']=scrub(mt.group(2))
                e['host']=re.sub(r'^item #\d+\s*','',e['host']).strip(' ')
    push(e)
    # section titles: drop dirty ones
    dsec=0; dcodes=set
    for k in list(secs):
        s=secs[k]
        txt=s['title']+' '+s['C']+' '+s['M']+' '+s['P']
        if not clean_ok(txt):
            mm=SENS.search(txt) or BANNED.search(txt)
            print('  DROP SEC',name,k,'|',s['title'][:70],'| term:',mm.group(0))
            dsec+=1; dcodes.add(k); del secs[k]
    order=[k for k in order if k in secs]
    # remove parts rows whose section was dropped (unless code is unknown numeric)
    rows2=[]; d10b=0
    for r in rows:
        if r[4] in dcodes: d10b+=1
        else: rows2.append(r)
    assembly=scrub(' '.join(s7))
    opt=scrub(' '.join(s11))
    out['pn8'][name]={'sections':[secs[k] for k in order],'rows':rows2,'entries':ents,'assembly':assembly,'optional':opt if clean_ok(opt) else ''}
    out['dropped'][name]={'sec8':dsec,'sec10':d10+d10b,'sec9':d9}
    print(name,'secs',len(order),'rows',len(rows2),'entries',len(ents),'dropped',out['dropped'][name], 'optclean',clean_ok(opt))
json.dump(out,open(W+'/parsed.json','w'),indent=1)
