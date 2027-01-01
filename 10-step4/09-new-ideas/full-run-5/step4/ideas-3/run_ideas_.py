""": run every distinct line (359) on the item its words are about (line_map_.txt). Option lines are ranked on that item's model, walked as SWEEP,
or ordered by the words; a name choice stays open (no physics metric). Ties stay ties (tie groups). Options a model cannot place on its metric are listed as
'walked, not placed' with the reason. Pass 2 re-runs every model and compares the rank groups."""
import sys,json,collections
sys.path.insert(0,'/workspace/legal/09-new-ideas/full-run-/step4'); import guard_t4448u as G
sys.path.insert(0,'/workspace/legal/09-new-ideas/full-run-/step4/ideas-'); import models_t4454u as M
R='/workspace/legal/09-new-ideas/full-run-/'
D=json.load(open(R+'scratch-distinct-.json'))
S=sorted(D.items,key=lambda x:(int(x[1]['t'][1:-1]),x[0]))
MAP={}
for l in open(R+'step4/ideas-/line_map_.txt'):
    p=l.rstrip('\n').split('|'); MAP[int(p[0])]=p
L512=open('/workspace/legal/WORDS-MASTER.txt',errors='replace').read.split('\n')[511][:40]
def rank_once(model,opts):
    f=M.MODELS[model]; res,unit,better,key=f(opts)
    vals={o:res[o].get(key) for o in opts if o in res and isinstance(res[o],dict) and isinstance(res[o].get(key),(int,float))}
    unplaced={o:(res[o].get('note') or res[o].get('its_ZT') or 'no value on this metric') if o in res and isinstance(res[o],dict) else 'no form for this word in the model' for o in opts if o not in vals}
    if better not in ('higher','lower'): return {'groups':[],'vals':vals,'unplaced':unplaced,'res':res,'unit':unit,'better':better,'doc':(f.__doc__ or '').strip}
    rank=sorted(vals,key=lambda o:vals[o],reverse=(better=='higher')); groups=[]
    for o in rank:
        if groups and abs(vals[o]-vals[groups[-1][0]])<=1e-9*max(1,abs(vals[o])): groups[-1].append(o)
        else: groups.append([o])
    return {'groups':groups,'vals':vals,'unplaced':unplaced,'res':res,'unit':unit,'better':better,'doc':(f.__doc__ or '').strip}
def run:
    out={}; cnt=collections.Counter; per_item=collections.defaultdict(collections.Counter)
    for n,(h,v) in enumerate(S):
        p=MAP[n]; item=p[1]; kind=p[2]
        line=v['w'][:220]
        if L512 and L512 in line: line='[blanked]'
        rec={'n':n,'his_words':v['t'],'item (what the words are about)':item,'rows_citing_the_message (fact)':sorted(set(v['items'])),'line':line}
        if kind=='NOTOPT': rec.update({'class':'not an option line (process / chat / instruction / record text, verbatim kept)','reason':p[3]})
        elif kind=='SWEEP': rec.update({'class':'walked as SWEEP (try-all / start-here; linked)','linked_to':p[3],'note':p[4]})
        elif kind=='DIR': rec.update({'class':'ordered by the words','options':p[3].split(';'),'rank':p[3].split(';'),'basis':p[4]})
        elif kind=='NAME': rec.update({'class':'name choice (open: no physics metric; not dropped)','options':p[3].split(';'),'note':p[4]})
        else:
            model=p[3]; opts=p[4].split(';'); r=rank_once(model,opts)
            rec.update({'class':'ranked on its item model' if r['groups'] else 'walked on its item model; reported side by side (no common metric)','model':model,'model_doc':r['doc'][:900],
                        'options (the, in the order)':opts,'note':p[5],'metric':r['unit'],'better':r['better'],'values':r['vals'],'rank_groups (tied options share a group)':r['groups'],
                        'tie_groups':[g for g in r['groups'] if len(g)>1],'walked_not_placed (reason)':r['unplaced'],'detail':r['res'],
                        'P (top group on this metric; not locked)':r['groups'][0] if r['groups'] else None,'single_option_line':len(opts)<2})
        cnt[rec['class']]+=1; per_item[item][rec['class']]+=1
        out[h]=rec
    return out,cnt,per_item
o1,c1,pi=run; o2,c2,_=run
moved=[h for h in o1 if o1[h].get('rank_groups (tied options share a group)')!=o2[h].get('rank_groups (tied options share a group)')]
# extras ( lines that live outside the 359): heights fix
EX=json.load(open(R+'IDEA-RANKS-EXTRA-.json'))
ex_lines={}
for k,v in EX['lines'].items:
    v=dict(v)
    if k.startswith('|'):
        v={'class':'recorded, NOT the current set: the later heights are 120-128 m (none locked); 176 / 178 / 179 / 180 m stay recorded and are not put back into the live wall / rocket walk','model':v.get('model')}
    elif k.startswith('|'):
        v['class']='walked as SWEEP: the current heights 120-128 m (124, 121, 127, up or down by one) x the diameters 6,7,8,9,10,11,12,15,18,21 m; volume and H/D reported (they pull opposite ways); none locked'
    ex_lines[k]=v
json.dump({'run':'','counts':dict(c1),'per_item':{k:dict(v) for k,v in sorted(pi.items)},'distinct_lines':len(S),'pass2_rank_groups_changed':len(moved),'pass2_changed_keys':moved,
           'extra_lines (, heights fixed)':ex_lines,'extra_items ( item models kept)':EX['items_with_no_option_phrase'],'extra_walks':EX['walks'],
           'rocket_extensions':{'split_legs':M.split_legs_ext,'mixed_size_packing':M.packing_mixed},'lines':o1},open(R+'IDEA-RANKS-.json','w'),indent=1,default=str)
print(dict(c1),'pass2 moved',len(moved),G.report)
