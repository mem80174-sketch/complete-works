#!/usr/bin/env python3
# Dec 11, 2026 rebuild of the 17 built Batch 2 / 2b packets after the delta, chaos, numeral and prior-art sync.
import sys, os, re, json, glob, shutil, subprocess
sys.path.insert(0,'/workspace/legal/09-new-ideas/released-four-dec10')
from build_common import md_html, pdf, pages
B='/workspace/legal/09-new-ideas/'
PK={
 'PN9C':dict(d='packet-JX-PPA-039-PN-9C',spec='src/PN-9C-spec-v5-dec11.md',out='PN-9C-specification-v5-dec11.pdf',draw='PN-9C-drawings-v4-dec10.pdf',pa='PN-9C-prior-art-check.md',card='PN-9C-filing-card.md',dk='JX-PPA-039'),
 'p386':dict(d='ppa-386-lanes-draft',spec='src/PPA-386-spec-v8-dec11.md',out='JX-PPA-040-specification-v8-dec11.pdf',draw='JX-PPA-040-drawings-v5-dec10.pdf',pa='PRIOR-ART-CHECK-JX-PPA-040.md',card='FILING-CARD.md',dk='JX-PPA-040'),
 'p383':dict(d='packet-383-hybrid-store',spec='src/PPA-383-spec.md',out='PPA-383-specification.pdf',draw='PPA-383-drawings.pdf',pa='PRIOR-ART-CHECK.md',card='FILING-CARD.md',dk='JX-PPA-041'),
 'p384':dict(d='packet-384-desiccant-cooling',spec='src/PPA-384-spec.md',out='PPA-384-specification.pdf',draw='PPA-384-drawings.pdf',pa='PRIOR-ART-CHECK.md',card='FILING-CARD.md',dk='JX-PPA-042'),
 'p382':dict(d='packet-382-interlocking-layers',spec='src/PPA-382-spec.md',out='PPA-382-specification.pdf',draw='PPA-382-drawings.pdf',pa='PRIOR-ART-CHECK.md',card='FILING-CARD.md',dk='JX-PPA-043'),
 'p044':dict(d='packet-B2-gel-ring-lightgate',spec='src/PPA-044-spec.md',out='PPA-044-specification.pdf',draw='PPA-044-drawings.pdf',pa='PRIOR-ART-CHECK.md',card='FILING-CARD.md',dk='JX-PPA-044'),
 'p045':dict(d='packet-B2-waste-energy-hubs',spec='src/PPA-045-spec.md',out='PPA-045-specification.pdf',draw='PPA-045-drawings.pdf',pa='PRIOR-ART-CHECK.md',card='FILING-CARD.md',dk='JX-PPA-045'),
 'p046':dict(d='packet-B2-pipe-protection-sensing',spec='src/PPA-046-spec.md',out='PPA-046-specification.pdf',draw='PPA-046-drawings.pdf',pa='PRIOR-ART-CHECK.md',card='FILING-CARD.md',dk='JX-PPA-046'),
 'p047':dict(d='packet-B2-gravity-uses',spec='src/PPA-047-spec.md',out='PPA-047-specification.pdf',draw='PPA-047-drawings.pdf',pa='PRIOR-ART-CHECK.md',card='FILING-CARD.md',dk='JX-PPA-047'),
 'HY':dict(d='packet-B2-hyperid-gel-medium',spec='src/PPA-B2-HY-spec.md',out='PPA-B2-HY-specification.pdf',draw='PPA-B2-HY-drawings.pdf',pa='PRIOR-ART-CHECK.md',card='FILING-CARD.md',dk='JX-PPA-048'),
 'CX':dict(d='packet-B2-unit-arrays-light-source',spec='src/PPA-B2-CX-spec.md',out='PPA-B2-CX-specification.pdf',draw='PPA-B2-CX-drawings.pdf',pa='PRIOR-ART-CHECK.md',card='FILING-CARD.md',dk='JX-PPA-049'),
 'DC':dict(d='packet-B2-earth-sheltered-data-center',spec='src/PPA-B2-DC-spec.md',out='PPA-B2-DC-specification.pdf',draw='PPA-B2-DC-drawings.pdf',pa='PRIOR-ART-CHECK.md',card='FILING-CARD.md',dk='JX-PPA-050'),
 'V':dict(d='packet-B2-vessel-gyro',spec='src/B2-vessel-gyro-spec.md',out='B2-vessel-gyro-specification.pdf',draw='B2-vessel-gyro-drawings.pdf',pa='PRIOR-ART-CHECK.md',card='FILING-CARD.md',dk='JX-PPA-051',redraw=True),
 'T':dict(d='packet-B2-two-note-trumpet',spec='src/B2-trumpet-spec.md',out='B2-trumpet-specification.pdf',draw='B2-trumpet-drawings.pdf',pa='PRIOR-ART-CHECK.md',card='FILING-CARD.md',dk='JX-PPA-052',redraw=True),
 'C':dict(d='packet-B2-chaos-uses',spec='src/B2-chaos-spec.md',out='B2-chaos-specification.pdf',draw='B2-chaos-drawings.pdf',pa='PRIOR-ART-CHECK.md',card='FILING-CARD.md',dk='JX-PPA-053',redraw=True),
 'F7':dict(d='packet-B2-anatomy-sensing',spec='src/PPA-B2F7-spec-built.md',out='PPA-B2F7-specification.pdf',draw='PPA-B2F7-drawings.pdf',pa='PRIOR-ART-CHECK.md',card='FILING-CARD.md',dk='JX-PPA-054',redraw=True),
 'F8':dict(d='packet-B2-see-through-relay',spec='src/PPA-B2F8-spec-built.md',out='PPA-B2F8-specification.pdf',draw='PPA-B2F8-drawings.pdf',pa='PRIOR-ART-CHECK.md',card='FILING-CARD.md',dk='JX-PPA-055',redraw=True)}
WRAP='<html><head><meta charset="utf-8"><style>@page{size:8.5in 11in;margin:0}body{margin:0}div{page-break-after:always;width:8.5in;height:11in;overflow:hidden}</style></head><body>%s</body></html>'
R={}
for k,c in PK.items():
    P=B+c['d']+'/'
    # spec
    md=P+c['spec']; h=P+'src/'+c['out'][:-4]+'.html'
    md_html(open(md).read(), c['dk']+' specification', h); pdf(h, P+c['out']); sp=pages(P+c['out'])
    # drawings
    if c.get('redraw'):
        svgs=[open(f).read() for f in sorted(glob.glob(P+'src/figs/FIG-*.svg'))]
        dh=P+'src/figs/drawings.html'; open(dh,'w').write(WRAP % ''.join('<div>%s</div>'%s for s in svgs)); pdf(dh, P+c['draw'])
    dp=pages(P+c['draw'])
    # prior art
    pah=P+'src/'+c['pa'][:-3]+'.html'
    md_html(open(P+c['pa']).read(), c['dk']+' prior-art check', pah); pdf(pah, P+c['pa'][:-3]+'.pdf'); pp=pages(P+c['pa'][:-3]+'.pdf')
    claims=len(re.findall(r'^\d+\. ', open(md).read().split('## 7. CLAIMS')[1].split('\n## 8.')[0], re.M))
    R[k]=dict(spec_pages=sp, drawing_sheets=dp, total=sp+dp, claims=claims, prior_art_pages=pp)
    print(k, R[k], flush=True)
json.dump(R, open(B+'packet-B2-runs/dec11-sync/REBUILD-PAGES.json','w'), indent=1)
