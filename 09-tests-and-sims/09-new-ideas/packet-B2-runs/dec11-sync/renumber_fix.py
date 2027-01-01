
import re, glob
B='/workspace/legal/09-new-ideas/'
PK={'V':('packet-B2-vessel-gyro','src/B2-vessel-gyro-spec.md',100,299,11000,3),'T':('packet-B2-two-note-trumpet','src/B2-trumpet-spec.md',300,399,11000,3),'C':('packet-B2-chaos-uses','src/B2-chaos-spec.md',400,499,11000,3),'F7':('packet-B2-anatomy-sensing','src/PPA-B2F7-spec-built.md',10100,10399,1400,5),'F8':('packet-B2-see-through-relay','src/PPA-B2F8-spec-built.md',10400,10699,1400,5)}
FIX={'V':[(r'\b162 in\b','11162 in'),(r'\b140 V\b','11140 V'),(r'\b142 W\b','11142 W'),(r'\b145 in plan','11145 in plan')],'T':[(r'Junction 320 in section','Junction 11320 in section')],'F7':[(r'\b10364 in\b','11764 in'),(r'\b10326 in the wick','11726 in the wick')],'F8':[(r'\b10420 in front','11820 in front')],'C':[]}
pat=lambda w: re.compile(r'(?<![\d.,/\-])\b(\d{%d})\b(?![.,]\d)'%w)
for k,(d,sp,lo,hi,add,w) in PK.items():
    files=[B+d+'/'+sp]+sorted(glob.glob(B+d+'/src/figs/FIG-*.svg'))
    if k in ('F7','F8'): files.append(B+d+'/'+sp.replace('-built',''))
    for f in files:
        t=open(f).read(); t0=t
        for a,b in FIX[k]: t=re.sub(a,b,t)
        if t!=t0: open(f,'w').write(t)
        if f.endswith('.svg'):
            texts=re.findall(r'<text[^>]*>([^<]*)</text>', t); seg=' | '.join(texts)
        else: seg=t
        left=[seg[max(0,m.start()-30):m.end()+15].replace('\n',' ') for m in pat(w).finditer(seg) if lo<=int(m.group(1))<=hi]
        if left: print(k, f.split('/')[-1], len(left)); [print('   ', x) for x in left[:25]]
