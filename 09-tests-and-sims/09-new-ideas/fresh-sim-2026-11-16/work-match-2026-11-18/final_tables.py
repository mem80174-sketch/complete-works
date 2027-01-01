#  final: mesh-family table at the winning matcher / arithmetic / transport of the FULL DMZ class, per size. Chain ties at ~99.9999% so the families differ in latency, energy, key-forgery work and false accept.
import json, re, copy, numpy as np
src=open('full_space2.py').read; src=src[:src.index("final={}")].replace("LOG=open('full_space2.log','w')","LOG=open('/dev/null','w')")
exec(src)
import engine as E
FAMF=lambda n: n.split(' + ink: ')[0].split(' | ')[0] if ' | ' in n else ('no key mesh' if n.startswith('no key mesh') else '1D keys (the two-key and multi-key rows)')
F=json.load(open('full_space.json')); out={}
for need in ("300","2000","20000"):
    d=F[need]; w=d['classes']["FULL DMZ (key mesh + shielded moving volleys)"]; m=w['matcher']
    names,ms,ml,me,md,mg=meshes(need)
    rt=m['route']; mt=re.match(r'([a-z]+?)(\d*)(-steer|-broadcast)?$',rt); kind=mt.group(1); b=int(mt.group(2) or 1); mode=(mt.group(3) or '-').lstrip('-') or '-'
    route=(kind,b,mode) if kind not in('none','table') else (kind,1,'-')
    mods=tuple(int(x) for x in m['mods'])
    sid=np.array([E.evaluate(,route,mods,int(need),c)['success'] if E.evaluate(,route,mods,int(need),c)['covers'] else 0.0 for c in CASES]); mlat=np.array([E.evaluate(,route,mods,int(need),c)['latency_ns'] for c in CASES])
    ia=AN.index(w['arithmetic']); j=TN.index(w['transport']); n=w['repeats']
    rows=[]
    for i,nm in enumerate(names):
        p0=sid*ms[i]*A_seq[ia]*tw[j]; tot=p0.copy; fail=1-p0
        for _ in range(n): tot=tot+fail*md[i]*p0; fail=fail*md[i]*(1-p0)
        mult=1+(1-p0)*(1 if n>=1 else 0)+((1-p0)**2 if n>=2 else 0)
        rows.append(dict(mesh=nm,chain=[float(x) for x in tot],latency_ns=[float((mlat[k]+ml[i][k]+tl[j][k])*mult[k]) for k in range(3)],energy_pJ=[float((me[i][k]+te[j][k])*mult[k]) for k in range(3)],guess_bits=[float(x) for x in mg[i]],false_accept_share=[float(1-md[i][k]) for k in range(3)],family=FAMF(nm)+(" + ink" if " + ink: " in nm else "")))
    out[need]=dict(matcher=m,transport=w['transport'],arithmetic=w['arithmetic'],repeats=n,rows=rows)
    best=max(r['chain'][0] for r in rows); ok=[r for r in rows if r['chain'][0]>=best-1e-6 and not r['mesh'].startswith('no key mesh')]
    minlat=min(r['latency_ns'][1] for r in ok)
    cand=[r for r in ok if r['latency_ns'][1]<=1.5*minlat]; cand.sort(key=lambda r:(-r['guess_bits'][0],r['latency_ns'][1]))
    out[need]['recommended_by_guess_work_within_1.5x_fastest']=cand[:8]
    out[need]['fastest']=sorted(ok,key=lambda r:r['latency_ns'][1])[:5]
    out[need]['most_guess_work']=sorted(ok,key=lambda r:(-r['guess_bits'][0],r['latency_ns'][1]))[:5]
    fam={}
    for r in rows:
        k=r['family']; 
        if k not in fam or (round(r['chain'][0],6),r['guess_bits'][0],-r['latency_ns'][1])>(round(fam[k]['chain'][0],6),fam[k]['guess_bits'][0],-fam[k]['latency_ns'][1]): fam[k]=r
    out[need]['by_family']=fam
json.dump(out,open('final_tables.json','w'),indent=1)
for need in out:
    print(need,out[need]['matcher']['route'],out[need]['transport'])
    for r in out[need]['recommended_by_guess_work_within_1.5x_fastest'][:3]: print("  REC",r['mesh'][:80],r['chain'],[round(x,2) for x in r['latency_ns']],r['guess_bits'][0],r['false_accept_share'][2])
    for r in out[need]['fastest'][:2]: print("  FAST",r['mesh'][:80],[round(x,2) for x in r['latency_ns']],r['guess_bits'][0])
    for r in out[need]['most_guess_work'][:2]: print("  GUESS",r['mesh'][:80],[round(x,2) for x in r['latency_ns']],r['guess_bits'][0])
