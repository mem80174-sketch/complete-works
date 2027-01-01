""": run every distinct option line of the not-held items through its idea model and rank on that model's metric."""
import sys,json,re
sys.path.insert(0,'/workspace/legal/09-new-ideas/full-run-/step4'); import guard_t4448u as G
sys.path.insert(0,'/workspace/legal/09-new-ideas/full-run-/step4/ideas-'); import models_t4452u as M
R='/workspace/legal/09-new-ideas/full-run-/'
D=json.load(open(R+'scratch-distinct-.json'))
S=sorted(D.items,key=lambda x:(int(x[1]['t'][1:-1]),x[0]))
MAP={}
for l in open(R+'step4/ideas-/line_map_.txt'):
    p=l.rstrip('\n').split('|'); MAP[int(p[0])]=p
out={}; cnt={'walked as SWEEP (run walk; linked)':0,'ranked on its idea model':0,'ranked by direction in the words':0,'not a design-option line (no alternatives; recorded)':0,'relay / record text (not the option line)':0}
for n,(h,v) in enumerate(S):
    p=MAP[n]; rec={'his_words':v['t'],'items':sorted(set(v['items'])),'line':v['w'][:220]}
    if p[1]=='Q': rec.update({'class':'not a design-option line (no alternatives; recorded)','fact':p[2]}); cnt[rec['class']]+=1
    elif p[1]=='P': rec.update({'class':'relay / record text (not the option line)','fact':p[2]}); cnt[rec['class']]+=1
    elif p[1]=='DIR':
        rec.update({'class':'ranked by direction in the words','options':p[2].split(';'),'rank':p[2].split(';'),'basis':p[3]}); cnt[rec['class']]+=1
    else:
        f=M.MODELS[p[1]]; opts=p[2].split(';')
        res,unit,better,key=f(opts)
        miss=[o for o in opts if o not in res]
        vals={o:res[o].get(key) for o in opts if o in res and isinstance(res[o].get(key),(int,float))}
        rank=sorted(vals,key=lambda o:vals[o],reverse=(better=='higher')) if better in ('higher','lower') else list(vals)
        ties=len(set(round(x,9) for x in vals.values))<len(vals)
        groups=[]
        for o in rank:
            if groups and abs(vals[o]-vals[groups[-1][0]])<=1e-9*max(1,abs(vals[o])): groups[-1].append(o)
            else: groups.append([o])
        rec['rank_groups (tied options share a group)']=groups
        rec.update({'class':'ranked on its idea model','model':p[1],'model_doc':(f.__doc__ or '').strip[:600],'options (the, in the order)':opts,'metric':unit,'better':better,
                    'values':{o:vals.get(o) for o in opts},'rank (model metric)':rank,'ties':ties,'options_without_a_value_in_the_model':miss,'detail':res,
                    'P (top of the rank on this metric; not locked)':rank[0] if rank else None,'single_option_line':len(opts)<2,'note_single':('one option of the on this line: walked on its own open input(s) in the model (see detail); nothing to order' if len(opts)<2 else '')})
        if p[1]=='rocket_walks': rec['class']='walked as SWEEP (run walk; linked)'
        cnt[rec['class']]+=1
    out[h]=rec
json.dump({'counts':cnt,'distinct_lines':len(S),'lines':out},open(R+'IDEA-RANKS-.json','w'),indent=1,default=str)
print(cnt,len(S),G.report)
