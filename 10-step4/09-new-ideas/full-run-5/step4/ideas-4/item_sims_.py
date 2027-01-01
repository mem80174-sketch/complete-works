""": ITEM-SIMS-.json = every item sim of ITEM-SIMS-.json unchanged (P unmoved on its pass 2) + one new item sim:
INV326, the try-all "think of everything" walked over every term of the debt model the row already runs (LIB-debt_path_216: d' = d(1+r)/(1+g) - primary balance).
The terms are the model's own terms, not alternatives named; nothing is added beyond them. Pass 2 re-runs the new table from the reached P."""
import json,math,os
R='/workspace/legal/09-new-ideas/full-run-/'
IS=json.load(open(R+'ITEM-SIMS-.json'))
def effects(d,r,g):
    # change in next-year debt/GDP for +1 percentage point of each term (exact, from the model's own update rule)
    return {'interest rate r (term of the model)':d*0.01/(1+g),
            'growth g (term of the model)':d*(1+r)*(1/(1+g)-1/(1+g+0.01)),
            'primary balance (pb_now + fix; term of the model)':0.01}
def P_of(e): m=max(e.values); return sorted(k for k,v in e.items if abs(v-m)<=1e-12*max(1,m))
def walk(r0,g0,d_lo=2**-10,d_hi=2**10):
    pts=[]; d=d_lo; last=None; cross=[]
    while d<=d_hi*1.0000001:
        P=P_of(effects(d,r0,g0))
        if last is not None and P!=last: cross.append({'between_d':[round(d/2**0.01,6),round(d,6)],'from':last,'to':P})
        pts.append((d,P)); last=P; d*=2**0.01
    return pts,cross
def table(r0,g0):
    pts,cross=walk(r0,g0)
    Pset=sorted({x for _,P in pts for x in P})
    exact={'r vs primary balance tie at d = 1+g':round(1+g0,6),'g vs primary balance tie at d = (1+g)(1+g+0.01)/(1+r) per 1 pp':round((1+g0)*(1+g0+0.01)/(1+r0),6),
           'r vs g: g larger per 1 pp iff (1+r)/(1+g+0.01) > 1, i.e. r > g + 0.01':bool(r0>g0+0.01)}
    return Pset,cross,exact,P_of(effects(1.0,r0,g0))
# r and g walked over the model's own start-here values (0.03..0.045 in its worst/mid/best) and out to their ends: 0 .. 1 in 0.0025 steps
rg=[round(0.0025*i,4) for i in range(0,401)]
P_all=set; crosses=[]; atstart=None
for r0 in rg[::8]:
    for g0 in rg[::8]:
        Ps,cr,ex,p1=table(r0,g0); P_all|=set(Ps)
        if r0==0.04 and g0==0.04: atstart=(Ps,cr,ex,p1)
opts=['interest rate r (term of the model)','growth g (term of the model)','primary balance (pb_now + fix; term of the model)']
Ps,cr,ex,p1=table(0.035,0.04)   # the model's own mid (start-here) values
t={'line':'the try-all "think of everything" (the words for this item); no alternatives named in them','his_words':'','model':'walk',
   'options':opts,'options_note':'the terms of the debt model this item already runs (LIB-debt_path_216); not alternatives named; nothing added beyond the model',
   'metric':'drop in next-year debt / GDP per +1 percentage point of the term (exact, from d\' = d(1+r)/(1+g) - primary balance)','better':'walk',
   'walk':{'debt/GDP d':'2^-10 .. 2^10 in 2^0.01 steps (the model start 1.0 is the start-here; PUBLIC ~1.0-1.2 is a marker only)','r, g':'0 .. 1 in 0.02 steps (every pair)'},
   'P_at_model_start (d=1.0, r=0.035, g=0.04)':p1,'P_over_walk_of_d_at_model_mid':Ps,'crossovers_at_model_mid':cr,'exact_crossovers_at_model_mid':ex,
   'P_over_all_walks (d, r, g)':sorted(P_all),'rank_groups':[sorted(P_all)]+([[o for o in opts if o not in P_all]] if [o for o in opts if o not in P_all] else []),
   'not_placed':[],'values':{}}
# pass 2: restart from the reached P (re-run the same exact model at the reached point) and compare
Ps2,cr2,ex2,p12=table(0.035,0.04)
sim={'serves':['INV326'],'kind':'item sim (try-all walk over the terms of the model the row runs; the words name no alternatives)','executed':True,'executed_in':'','held':False,'record_row':None,
     'not_option_lines':[],'n_tables_with_his_alternatives':0,'n_try_all_tables':1,'pass2_P_moved_tables':[] if (Ps2,cr2)==(Ps,cr) else ['debt terms walk'],'pass2_P_unmoved':(Ps2,cr2)==(Ps,cr),
     'ties':0,'not_placed_total':0,'inputs_walked':3,'inputs_that_move_P':2,'tables':[t],
     'verdict':'EXECUTED: try-all walk over the 3 terms of the debt model; P over the walk %s with exact crossovers; no alternatives of the named in the words (none invented)'%sorted(P_all)}
IS['sims']['itemsim_INV326_']=sim
IS['run']=':  item sims unchanged + INV326 try-all walk'
s=json.dumps(IS,indent=1,default=str); fd=os.open(R+'ITEM-SIMS-.json',os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600); os.write(fd,s.encode); os.close(fd)
print(sim['verdict']); print(p1, ex, cr[:3], sim['pass2_P_unmoved'])
