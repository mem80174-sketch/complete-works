
import re, glob, json
B='/workspace/legal/09-new-ideas/'
PK={'V':('packet-B2-vessel-gyro','src/B2-vessel-gyro-spec.md',100,299,11000,3),'T':('packet-B2-two-note-trumpet','src/B2-trumpet-spec.md',300,399,11000,3),'C':('packet-B2-chaos-uses','src/B2-chaos-spec.md',400,499,11000,3),'F7':('packet-B2-anatomy-sensing','src/PPA-B2F7-spec-built.md',10100,10399,1400,5),'F8':('packet-B2-see-through-relay','src/PPA-B2F8-spec-built.md',10400,10699,1400,5)}
for k,(d,sp,lo,hi,add,w) in PK.items():
    files=[B+d+'/'+sp]+sorted(glob.glob(B+d+'/src/figs/FIG-*.svg'))
    if k in ('F7','F8'): files.append(B+d+'/'+sp.replace('-built',''))
    for f in files:
        t=open(f).read()
        # fix ranges like 11201-205
        t2=re.sub(r'\b(\d{%d})-(\d{%d})\b'%(w+len(str(add))-(1 if k in('F7','F8') else 0) if False else w+2 if k in('V','T','C') else w, w), lambda m: m.group(0), t)
        if k in ('V','T','C'):
            t2=re.sub(r'\b(11\d{3})-(\d{3})\b', lambda m: '%s-%d'%(m.group(1), int(m.group(2))+add) if lo<=int(m.group(2))<=hi else m.group(0), t2)
            t2=re.sub(r'\b(11\d{3}), (\d{3})\b', lambda m: '%s, %d'%(m.group(1), int(m.group(2))+add) if lo<=int(m.group(2))<=hi else m.group(0), t2)
        else:
            t2=re.sub(r'\b(1\d{4})-(\d{5})\b', lambda m: '%s-%d'%(m.group(1), int(m.group(2))+add) if lo<=int(m.group(2))<=hi and int(m.group(1))>hi else m.group(0), t2)
        if t2!=t: open(f,'w').write(t2)
        left=[(m.group(0), t2[max(0,m.start()-35):m.end()+15].replace('\n',' ')) for m in re.finditer(r'(?<![\d.])\b(\d{%d})\b(?!\.\d)'%w, t2) if lo<=int(m.group(1))<=hi]
        if left: print(k, f.split('/')[-1], len(left)); [print('   ', x[1]) for x in left[:40]]
