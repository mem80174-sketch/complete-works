""" wall walk. The words: "." and
"Upper wall number is to highest ... ."
Walk: 1 in, then every 1 in upward, on the outlines (photo + 3 sketches), the heights 120-128 m (none locked), the diameters 6,7,8,9,10,11,12,15,18,21 m
(none locked; the 'proportional diameter' is NOT used as one of the diameters), the filed material CFRP (PPA-3 claim 7; property values PUBLIC).
The walk does NOT stop at the PUBLIC thin-shell marker (t <= R/10); that is reported as a public model marker only. It runs until the wall leaves no inside
(geometric end of the walk). Every check the run has is reported per step; the highest step that passes each check is reported; nothing is locked as the number or the only best."""
import sys,json; sys.path.insert(0,'/workspace/legal/09-new-ideas/full-run-/step4'); import guard_t4448u
sys.path.insert(0,'/workspace/legal/09-new-ideas/full-run-/step4'); import sims_t4128u as S
INCH=S.INCH; cf=[m for m in S.WALL_MATS if m.startswith('CFRP')][0]
keys=[S.PHOTO_KEY]+list(S.SKETCH_KEYS); out=[]
def hi(seq,cond):
    s=[x for x in seq if cond(x)]; return s[-1]['wall_in'] if s else None
def lo(seq,cond):
    s=[x for x in seq if cond(x)]; return s[0]['wall_in'] if s else None
for key in keys:
    w=S._grid(S.BASES[key])
    for hk,H in S.HISH.items:
        for vk,vw in S._variants(w,H,True).items:
            if vk.startswith('proportional'): continue
            seq=[]; n=1
            while True:
                r=S._rows(vw,H,[n])['%d in'%n]; m=r['materials'][cf]
                bm=next(x for k,x in m.items if k.startswith('buckling_margin'))
                seq.append({'wall_in':n,'inside_m3':r['inside_capacity_m3 (wall subtracted, derived)'],'inside_share':r['inside_capacity_share_of_outer'],
                            'buckling_margin':bm,'thin_shell_marker_PUBLIC':r['thin_shell_valid (t <= R/10, PUBLIC rule)'],'flying_10pct_marker_PUBLIC':m['within_flying_10pct_practice'],
                            'shell_mass_t':m['shell_mass_t (derived)']})
                if r['inside_capacity_m3 (wall subtracted, derived)']<=0 or n>2000: break
                n+=1
            out.append({'outline':key.split(' (')[0],'height':hk,'diameter':vk.split(' (')[0],'steps_walked':len(seq),
              'walk_end_in (wall leaves no inside; geometric end of the walk)':seq[-1]['wall_in'],
              'first_step_that_stands_full_in (buckling margin >= 1)':lo(seq,lambda x:x['buckling_margin'] is not None and x['buckling_margin']>=1),
              'highest_step_inside_PUBLIC_thin_shell_marker_in (public model marker, NOT the number)':hi(seq,lambda x:x['thin_shell_marker_PUBLIC']),
              'highest_step_inside_PUBLIC_flying_10pct_marker_in (public practice marker, NOT the number)':hi(seq,lambda x:x['flying_10pct_marker_PUBLIC']),
              'highest_step_that_stands_and_passes_every_run_check_in':hi(seq,lambda x:x['buckling_margin'] is not None and x['buckling_margin']>=1 and x['thin_shell_marker_PUBLIC'] and x['flying_10pct_marker_PUBLIC']),
              'buckling_margin_rises_every_step':all(b['buckling_margin']>=a['buckling_margin'] for a,b in zip(seq,seq[1:]) if a['buckling_margin'] and b['buckling_margin']),
              'inside_falls_every_step':all(b['inside_m3']<=a['inside_m3'] for a,b in zip(seq,seq[1:])),
              'steps':seq[::max(1,len(seq)//60)]})
res={'pass':'','his_words':{'start':'.','upper':'.'},
 'class':'SWEEP (walked from the start; not a question; not a card; no number invented; nothing locked)',
 'finding':'Strength (buckling margin) rises at every step and inside room falls at every step, so along the wall line each step trades one for the other; the run reports, per case, the first step that stands, the highest step that passes every run check, the public markers, and the walk end. Which of strength or room counts as best for the large size is the same trade at every case; no single thickness is written as the or as the only best.',
 'cases':len(out),'rows':out}
json.dump(res,open('/workspace/legal/09-new-ideas/full-run-/WALL-WALK-.json','w'),indent=1)
print(len(out)); print({k:v for k,v in out[0].items if k!='steps'})
L=[o for o in out if o['height'].startswith('option 128') and o['diameter']=='the diameter 21 m']; print([{k:v for k,v in o.items if k!='steps'} for o in L])
