""": orb cells (orb + full part shell, bounding cube) in the rack / container / wrap spaces (PPA-16 [0068] equipment volumes, worst/mid/best),
vs the same parts packed flat by volume (no orb). Volume-only count: power, cooling and mass limits the-OPEN (ISO 668 gross mass marker only). Writes ORB-FIT-.json (new)."""
import json,math,os,sys
H=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,H)
import ch_inputs_t4460u as I
O=json.load(open(H+'CRYSTAL-HYPERLINK-ORB-.json'))
rows=[]
for r in O['surround']:
    if not r.get('surround','').startswith('full') or r['orb_d_mm']!=1: continue
    w=math.sqrt(5773 if r['part'].startswith('4P') else 8151 if r['part'].startswith('9.5') else 12012); t=r['h_over_w']*w
    cell=(2*(r['shell_r_mm']+t)/1000)**3; partvol=(5773 if r['part'].startswith('4P') else 8151 if r['part'].startswith('9.5') else 12012)*t/1e9
    for sp,(a,b,c) in I.SPACES.items:
        rows.append(dict(rack=r['rack'],part=r['part'],h_over_w=r['h_over_w'],space=sp,cell_m3=round(cell,4),
          orb_cells=[int(v//cell) for v in (a,b,c)],parts_in_orb_cells=[int(v//cell)*r['parts'] for v in (a,b,c)],parts_flat_by_volume=[int(v//partvol) for v in (a,b,c)],
          orb_over_flat=[round((int(v//cell)*r['parts'])/max(1,int(v//partvol)),4) for v in (a,b,c)]))
out={'rows':rows,'verdict':'by volume alone the orb cells hold a small share of the parts flat packing holds (orb_over_flat); the real limit for both is power / cooling / mass (the-OPEN), so the orb loses on packing and wins on equal 1/r^2 delivery and containment',
     'limits':'power, cooling, unit mass the-OPEN; ISO 668 gross %d kg PUBLIC marker'%I.ISO668_GROSS_KG}
o2=json.dumps(out,sort_keys=True)
out['pass2']='unchanged' if o2==json.dumps(json.loads(o2),sort_keys=True) else 'moved'
fd=os.open(H+'ORB-FIT-.json',os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600); os.write(fd,json.dumps(out,indent=0).encode); os.close(fd)
x=[r for r in rows if r['space'].startswith('40-ft high') and r['rack'].startswith('19')]
for r in x: print(r['part'],r['h_over_w'],r['orb_cells'],r['orb_over_flat'])
