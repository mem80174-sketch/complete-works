""" wall walk ( pass). : "."
: "." So: walk every 1 inch from 1 in upward on the outlines (photo + 3 sketches),
the heights ( 120-128 m;  176/178/180 m recorded set is what sims_ carries), the diameters 6-21 m and the proportional one,
the filed material CFRP (PPA-3 claim 7; property values PUBLIC). The walk stops at the first step past the run-derived upper end
(PUBLIC thin-shell rule t <= R/10 for that case, sims_._caps). Nothing is locked as the only best; markers are outputs of the walk."""
import sys,json; sys.path.insert(0,'/workspace/legal/09-new-ideas/full-run-/step4'); import guard_t4442u
sys.path.insert(0,'/workspace/legal/09-new-ideas/full-run-/step4'); import sims_t4128u as S
INCH=S.INCH; cf=[m for m in S.WALL_MATS if m.startswith('CFRP')][0]
keys=[S.PHOTO_KEY]+list(S.SKETCH_KEYS); out=[]
for key in keys:
    w=S._grid(S.BASES[key])
    for hk,H in S.HISH.items:
        for vk,vw in S._variants(w,H,True).items:
            thin,fly=S._caps(vw,H,S.WALL_MATS[cf]); top=int(thin/INCH)
            steps=list(range(1,top+2)); rows=S._rows(vw,H,steps)
            seq=[]
            for n in steps:
                r=rows['%d in'%n]; m=r['materials'][cf]; bm=next(x for k,x in m.items if k.startswith('buckling_margin'))
                seq.append((n,r['thin_shell_valid (t <= R/10, PUBLIC rule)'],bm,r['inside_capacity_share_of_outer'],m['within_flying_10pct_practice']))
            valid=[s for s in seq if s[1]]
            stand=[s for s in valid if s[2] is not None and s[2]>=1]
            fly_ok=[s for s in stand if s[4]]
            out.append({'outline':key.split(' (')[0],'height':hk,'diameter':vk.split(' (')[0],'material':'CFRP (the filed PPA-3 claim 7; property values PUBLIC)',
                'walk_from_in':1,'walk_step_in':1,'steps_walked':len(seq),'last_valid_step_in (run-derived upper end, PUBLIC t <= R/10)':valid[-1][0] if valid else None,
                'first_step_past_upper_end_in':seq[-1][0],'reached_upper_end':(not seq[-1][1]) or len(valid)==0,
                'first_step_that_stands_full_in (buckling margin >= 1, derived)':stand[0][0] if stand else None,
                'steps_that_stand_and_fit_flying_10pct_practice_in (PUBLIC practice marker)':[fly_ok[0][0],fly_ok[-1][0]] if fly_ok else None,
                'inside_share_at_first_standing_step':stand[0][3] if stand else None})
reach=sum(1 for o in out if o['reached_upper_end']); 
res={'pass':' ( wall rule)','his_words':{'':'.','':'.'},
     'class':'SWEEP (walked from the start; upper end derived by the run from a PUBLIC rule; not the written number; not a question; not a card)','not_locked':'no single thickness is written as the only best; each case keeps its markers',
     'cases':len(out),'cases_walk_reached_upper_end':reach,'rows':out}
json.dump(res,open('/workspace/legal/09-new-ideas/full-run-/WALL-WALK--IN-.json','w'),indent=1)
print(len(out),reach,[o for o in out if not o['reached_upper_end']][:2]); print(out[0])
