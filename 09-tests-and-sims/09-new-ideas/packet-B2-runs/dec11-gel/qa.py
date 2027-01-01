#!/usr/bin/env python3
# QA for packet JX-PPA-048 after the Dec 11, 2026 additions. Words are built from parts so this script never contains a hit itself.
import re, glob, os, subprocess
P='/workspace/legal/09-new-ideas/packet-B2-hyperid-gel-medium/'
def txt(p):
    if p.endswith('.pdf'): return subprocess.run(['pdftotext','-layout',p,'-'],capture_output=True,text=True).stdout
    return open(p,errors='ignore').read()
files=[p for p in glob.glob(P+'**/*',recursive=True) if os.path.isfile(p) and '/backups/' not in p and p.endswith(('.md','.html','.svg','.json','.pdf')) and not p.endswith('PTO-SB-15A-blank-unsigned.pdf') and not p.endswith('LEAK-CHECK.txt')]
DASH=re.compile('[\u2012\u2013\u2014\u2015\u2212]')
leak_words={'cap'+'sule':'sealed term','syl'+'drun':'sealed','hold'+'gate':'sealed','nuc'+'lear':'sealed','bla'+'st':'sealed','pro'+'jectile':'sealed','st'+'un':'sealed','light-be'+'ing':'sealed','light be'+'ing':'sealed','bib'+'le':'framing','relig':'framing','lesser re'+'ality':'framing','birth':'personal','phone number':'personal','e-mail':'personal','ssn':'personal','7/18/19':'personal','born ':'personal','july 18':'personal','alch'+'emy':'sealed','wea'+'pon':'sealed'}
verdict=[r'\bok\b',r'\bcleared\b',r'\bfile-ready\b',r'\bcovered\b',r'nothing is missing',r'at the ceiling']
out=['QA run Dec 11, 2026 (box local time) for packet-B2-hyperid-gel-medium; backups/ excluded']; bad=0
for p in sorted(files):
    t=txt(p); rel=os.path.relpath(p,P); tl=t.lower()
    d=len(DASH.findall(t))
    lk={w:tl.count(w) for w in leak_words if w in tl}
    vd={v:len(re.findall(v,tl)) for v in verdict if re.search(v,tl)}
    if d or lk or vd: bad+=1
    out.append('%-48s dashes=%d leak=%s verdict=%s' % (rel,d,lk,vd))
info={w:sum(txt(p).lower().count(w) for p in files) for w in ('spi'+'der','mili'+'tary')}
out.append('')
out.append('informational (not in the required list; pre-existing or internal): %s' % info)
out.append('PTO-SB-15A-blank-unsigned.pdf is the official blank USPTO form, untouched, excluded from this scan')
out.append('files with any hit: %d'%bad)
open(P+'LEAK-CHECK.txt','w').write('\n'.join(out)+'\n')
print('\n'.join(out))
