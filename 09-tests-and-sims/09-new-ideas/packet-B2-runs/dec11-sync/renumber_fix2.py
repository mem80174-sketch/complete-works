
import re, glob
B='/workspace/legal/09-new-ideas/'
f=B+'packet-B2-vessel-gyro/src/B2-vessel-gyro-spec.md'; t=open(f).read()
print(re.findall(r'[^\n]{0,60}Reference numerals in this application are[^\n]{0,60}', t))
t=t.replace('Reference numerals in this application are 11100-11299 and 200-299.','Reference numerals in this application are 11100-11299.'); open(f,'w').write(t)
for d,mp in [('packet-B2-anatomy-sensing',{10391:11791,10392:11792,10393:11793}),('packet-B2-see-through-relay',{10691:12091,10692:12092,10693:12093})]:
    for f in glob.glob(B+d+'/src/*.md')+glob.glob(B+d+'/src/figs/FIG-*.svg'):
        if 'spec' not in f and 'FIG' not in f: continue
        t=open(f).read(); t0=t
        for a,b in mp.items(): t=re.sub(r'(?<!\d)%d(?!\d)'%a, str(b), t)
        if t!=t0: open(f,'w').write(t); print('fixed', f.split('/')[-1])
for d,sp in [('packet-B2-anatomy-sensing','PPA-B2F7-spec-built.md'),('packet-B2-see-through-relay','PPA-B2F8-spec-built.md'),('packet-B2-two-note-trumpet','B2-trumpet-spec.md'),('packet-B2-chaos-uses','B2-chaos-spec.md')]:
    t=open(B+d+'/src/'+sp).read()
    print(sp, re.findall(r'Reference numerals in this application are[^\n]{0,40}', t), re.findall(r'### 6\.\d+ Reference numerals\n[^\n]{0,160}', t)[:1])
