#!/usr/bin/env python3
# Dec 11, 2026: apply the proposed reference-numeral and docket map of SUPER-COMBINE-DEC10-R2/DOCKET-MAP.md (V, T, C add 11000; F7, F8 add 1400; 386 declared range to 9500-9613; B2 dockets to JX-PPA-051 to 055).
import re, json, glob, os, sys
B='/workspace/legal/09-new-ideas/'
UNIT=r'(?:\s?(?:mm|cm|km|m|kg|g|t|s|ms|h|K|C|deg|degrees|%|Pa|kPa|MPa|GPa|W|kW|MW|J|kJ|MJ|Hz|kHz|nit|nits|L|V|A|mAh|kn|rpm|times|percent|ton|tonnes|years|Wh|kWh|N|configs|configurations|tracers|rays|periods|layers|cells|notes|draws|micro|um|nm|uW|mW|ppm|bar|psi|lb|ft|in)\b|\s?x\s?\d|/)'
PK={
 'V':dict(d='packet-B2-vessel-gyro', spec='src/B2-vessel-gyro-spec.md', lo=100, hi=299, add=11000, old='JX-PPA-B2V', new='JX-PPA-051', w=3),
 'T':dict(d='packet-B2-two-note-trumpet', spec='src/B2-trumpet-spec.md', lo=300, hi=399, add=11000, old='JX-PPA-B2T', new='JX-PPA-052', w=3),
 'C':dict(d='packet-B2-chaos-uses', spec='src/B2-chaos-spec.md', lo=400, hi=499, add=11000, old='JX-PPA-B2C', new='JX-PPA-053', w=3),
 'F7':dict(d='packet-B2-anatomy-sensing', spec='src/PPA-B2F7-spec-built.md', lo=10100, hi=10399, add=1400, old='JX-PPA-B2F7', new='JX-PPA-054', w=5),
 'F8':dict(d='packet-B2-see-through-relay', spec='src/PPA-B2F8-spec-built.md', lo=10400, hi=10699, add=1400, old='JX-PPA-B2F8', new='JX-PPA-055', w=5)}
REPORT={}
def numeral_set(s):
    i=re.search(r'^### 6\.\d+ Reference numerals\s*$', s, re.M); j=s.index('\n### ', i.end())
    sec=s[i.end():j]; out=set()
    for a,b in re.findall(r'\b(\d{3,5})\s*-\s*(\d{3,5})\b', sec):
        out|=set(range(int(a),int(b)+1))
    for a in re.findall(r'\b(\d{3,5})[a-z]?\b', sec): out.add(int(a))
    return out, (i.start(), j)
def renum_text(s, S, add, lo, hi, w, ctxlog, protect_sec=None):
    pat=re.compile(r'(?<![\d.,/\-+])\b(\d{%d})([a-z]?)\b(?![.,]\d)' % w)
    def rep(m):
        n=int(m.group(1))
        if not (lo<=n<=hi) or n not in S: return m.group(0)
        tail=s[m.end():m.end()+12]
        if re.match(UNIT, tail): 
            ctxlog.append('SKIP(unit) ...'+s[max(0,m.start()-40):m.end()+20].replace('\n',' ')+'...'); return m.group(0)
        ctxlog.append('...'+s[max(0,m.start()-30):m.end()+12].replace('\n',' ')+'...')
        return str(n+add)+m.group(2)
    return pat.sub(rep, s)
for k,c in PK.items():
    P=B+c['d']+'/'; s=open(P+c['spec']).read(); S,_=numeral_set(s)
    S={n for n in S if c['lo']<=n<=c['hi']}
    log=[]; s2=renum_text(s, S, c['add'], c['lo'], c['hi'], c['w'], log)
    # declared range sentences
    s2=re.sub(r'Reference numerals in this application are %d-%d' % (c['lo'] if k not in ('V','T','C') else c['lo'], c['hi'] if k in ('F7','F8') else c['lo']+99),
              'Reference numerals in this application are %d-%d' % ((c['lo']+c['add']), (c['hi']+c['add'] if k in ('F7','F8') else c['lo']+c['add']+(199 if k=='V' else 99))), s2)
    s2=s2.replace(c['old'], c['new'])
    open(P+c['spec'],'w').write(s2)
    # plain spec md (unbuilt source) for F7 / F8 kept in step
    extra=[]
    if k in ('F7','F8'):
        src=P+c['spec'].replace('-built','')
        t=open(src).read(); l2=[]; t2=renum_text(t, S, c['add'], c['lo'], c['hi'], c['w'], l2).replace(c['old'], c['new'])
        t2=re.sub(r'Reference numerals in this application are %d-%d'%(c['lo'],c['hi']), 'Reference numerals in this application are %d-%d'%(c['lo']+c['add'],c['hi']+c['add']), t2)
        open(src,'w').write(t2); extra.append((os.path.basename(src), len(l2)))
    # drawings svg
    figlog=[]
    for f in sorted(glob.glob(P+'src/figs/FIG-*.svg')):
        t=open(f).read()
        def trep(m):
            body=m.group(2); l=[]
            nb=renum_text(body, S, c['add'], c['lo'], c['hi'], c['w'], l)
            figlog.extend(l); return m.group(1)+nb+m.group(3)
        t=re.sub(r'(<text[^>]*>)([^<]*)(</text>)', trep, t).replace(c['old'], c['new'])
        open(f,'w').write(t)
    # docket in side files
    side={}
    for f in ['README.md','FILING-CARD.md','PRIOR-ART-CHECK.md','RUNS-DEC10.md','src/FILING-CARD.html','src/PRIOR-ART-CHECK.html']:
        if os.path.exists(P+f):
            t=open(P+f).read(); n=t.count(c['old']); n2=0
            for o2,n_ in [('JX-PPA-B2V','JX-PPA-051'),('JX-PPA-B2T','JX-PPA-052'),('JX-PPA-B2C','JX-PPA-053'),('JX-PPA-B2F7','JX-PPA-054'),('JX-PPA-B2F8','JX-PPA-055')]:
                n2+=t.count(o2); t=t.replace(o2,n_)
            open(P+f,'w').write(t); side[f]=n2
    REPORT[k]=dict(numerals=len(S), spec_replacements=len([x for x in log if not x.startswith('SKIP')]), spec_skips=[x for x in log if x.startswith('SKIP')], fig_replacements=len([x for x in figlog if not x.startswith('SKIP')]), fig_skips=[x for x in figlog if x.startswith('SKIP')], docket_side=side, extra=extra, sample=[x for x in log if not x.startswith('SKIP')][:0])
    open(B+'packet-B2-runs/dec11-sync/renumber-context-%s.txt'%k,'w').write('\n'.join(log+['--- figs']+figlog))
# 386 declared range
f=B+'ppa-386-lanes-draft/src/PPA-386-spec-v8-dec11.md'; t=open(f).read()
m=re.findall(r'[^\n]{0,80}9612[^\n]{0,40}', t)
REPORT['386_9612_contexts']=m
json.dump(REPORT, open(B+'packet-B2-runs/dec11-sync/RENUMBER-REPORT.json','w'), indent=1)
print(json.dumps(REPORT, indent=0)[:6000])
