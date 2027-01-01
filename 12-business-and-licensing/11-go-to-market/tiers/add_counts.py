import json,os
W='/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20'; G='/workspace/legal/11-go-to-market'
d=json.load(open(W+'/COUNTS--2026-11-24.json'))['results']
lab={'20ft':'20 ft container','40ft':'40 ft high-cube (reference)','the hex':'The hex case (R 1.2 m, per m)','the round':'The round case (R 1.2 m, per m)','open room':'Open room 10×3 m (per m)','wall unit':'Wall unit 0.6×2.7 m (per m of wall)','flood':'Flood / gel setup in 40 ft HC','one standard':'Inside one 42U cabinet space'}
def L(n): return next(v for k,v in lab.items if n.startswith(k))
def cell(r):
    rt=r['ratio']; rt=('%.1f×'%rt) if isinstance(rt,(int,float)) else 'racks don’t fit'
    nr=r['normal_racks']; nr=('%g'%nr)
    return "%s racks (%.2f m³) vs %.1f racks' worth (%.2f m³, %s) — %s"%(nr,r['normal_gear_m3'],r['his_rack_equiv'],r['his_m3'],r['his_shape'],rt)
T="\n## F1b. Normal vs the — every space ()\n\nSized from the shapes via public math (ISO 668 approx. container internals; EIA-310 19-inch 42U, 0.6×1.2 m; common 600 mm-deep wall cabinets; public capsule packing). Same worst / mid / best cell sizes (0.5 / 0.25 / 0.1 m), channel (30/20/10%), access (45/20/0%) and rack aisle / gear-depth assumptions as SUPERUNIT- — labeled assumptions, not the numbers. The shape = best-fit shape per space. \"Racks' worth\" = the equipment volume ÷ one 42U rack's gear volume. Case sizes for the hex / round cases, open room and wall unit are the hypothetical sizes from the SUPERUNIT run. In the curved cases normal racks only fit shortened (12–32U), per metre of case length.\n\n| Space | worst | mid | best |\n|---|---|---|---|\n"
for n,r in d.items: T+="| %s | %s | %s | %s |\n"%(L(n),cell(r['worst']),cell(r['mid']),cell(r['best']))
T+="\n**Reading.** The superunit wins in every container, case, room and flood / gel setup (about 1.6–5.1×). Where normal racks don't fit at all (the hex case, worst run), only the shape works. It **loses** in tight small spaces with big cells and heavy channels / access: the wall unit worst (0.7×) and one rack-cabinet space worst / mid (0.5× / 0.8×). It wins there only at small cells (best: wall 1.7×, cabinet 1.4×). 40 ft row here uses best-fit shape (box cells), so mid reads 2.8× vs 2.7× in the hex-only SUPERUNIT run. OPEN: real case sizes, heat and power limits per volume, service access, immersion-tank rack formats, and other enclosures on record not sized. Geometry only; no official efficiency number moves. Data: COUNTS--2026-11-24.json; script s4b_counts_.py.\n"
OLD="20 ft container, the hex/round cases, wall unit, open room and flood/gel setups: shape-fill fractions only (below); rack-vs-the counts there are OPEN (not run)."
NEW="Other spaces: see F1b ()."
for p in [G+'/TIERS--2026-11-24.md',W+'/TIERS--2026-11-24.md',G+'/CATALOG-FULL-PRIVATE.md',G+'/CATALOG-BUYERS-SELLERS-PRIVATE.md',G+'/CATALOG.md']:
    s=open(p).read
    if 'F1b. Normal vs the' in s: continue
    s=s.replace(OLD,NEW)
    if '**F2. Best chamber shape' in s: s=s.replace('**F2. Best chamber shape',T.strip+'\n\n**F2. Best chamber shape',1)
    else: s+='\n'+T
    open(p,'w').write(s); os.chmod(p,0o600)
s=open(G+'/tiers-/write_docs.py').read.replace(OLD,NEW); open(G+'/tiers-/write_docs.py','w').write(s)
print(T)
